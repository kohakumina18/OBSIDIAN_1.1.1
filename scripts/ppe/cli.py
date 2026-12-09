"""Unified PPE command line (scripts/ppj_engine.py). Default output is compact; --json for agents."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import VERSION
from .core import PROJECTS, ROOT, RUNTIME, PPEError, Run, emit, rel


def _p(path: str) -> Path:
    p = Path(path)
    return p if p.is_absolute() else (Path.cwd() / p)


def cmd_status(a) -> tuple[dict, int]:
    from . import index, facts, txn
    return {"engine": VERSION, "vault": str(ROOT), "index": index.status().get("state"),
            "cache": facts.cache_status()["entries"], "recent_transactions": [f"{t['run_id']} {t['state']}" for t in txn.list_transactions(5)],
            "runtime": rel(RUNTIME)}, 0


def cmd_query(a) -> tuple[dict, int]:
    from .index import query
    return query(project=a.project, alias=a.alias, domain=a.domain, status_=a.status, stage=a.stage,
                 artifacts=a.artifacts, records=a.records), 0


def cmd_context(a) -> tuple[dict, int]:
    from .context import build
    print(build(a.project, a.purpose, a.level, a.ids.split(",") if a.ids else None))
    return {}, 0


def cmd_onboard(a) -> tuple[dict, int]:
    from .onboard import onboard, prepare
    run = Run("onboard")
    mode = "prepare" if a.prepare else ("apply" if a.apply else "dry-run")
    res = prepare(_p(a.manifest), run) if mode == "prepare" else onboard(_p(a.manifest), mode, run)
    rec = run.finish(res.get("result", "PREPARED" if not res.get("errors") else "INVALID_MANIFEST"))
    res["run_id"], res["duration_s"] = rec["run_id"], rec["duration_s"]
    return res, 1 if res.get("errors") or res.get("result") in ("INVALID_MANIFEST", "BLOCKED", "ROLLED_BACK") else 0


def cmd_update(a) -> tuple[dict, int]:
    from .events import apply_event
    run = Run("update")
    res = apply_event(_p(a.event), "apply" if a.apply else "dry-run", run)
    rec = run.finish(res["result"])
    res["run_id"], res["duration_s"] = rec["run_id"], rec["duration_s"]
    return res, 1 if res["result"] == "INVALID_EVENT" else 0


def cmd_adopt(a) -> tuple[dict, int]:
    from .adopt import adopt
    run = Run("adopt", a.project)
    res = adopt(a.project, a.source, a.profile, "apply" if a.apply else "dry-run", run)
    run.finish(res["result"])
    return res, 0


def cmd_validate(a) -> tuple[dict, int]:
    from .validate import validate_portfolio, validate_project
    if a.all:
        res = validate_portfolio()
        return res, 1 if res["fail"] else 0
    res = validate_project(a.project)
    return res, 0 if res["status"] == "PASS" else 1


def cmd_index(a) -> tuple[dict, int]:
    from . import index
    return (index.rebuild() if a.action == "rebuild" else index.status()), 0


def cmd_cache(a) -> tuple[dict, int]:
    from . import facts
    if a.action == "clear":
        return {"removed": facts.cache_clear()}, 0
    return facts.cache_status(), 0


def cmd_transaction(a) -> tuple[dict, int]:
    from . import txn
    if a.action == "rollback":
        if not a.run_id:
            raise PPEError("--run-id is required")
        return txn.rollback_committed(a.run_id), 0
    if a.action == "show":
        return txn.load_journal(a.run_id), 0
    return {"transactions": [f"{t['run_id']} | {t['state']} | {t['project']} | files {t['files']} | created {t['created_by_external']}"
                             for t in txn.list_transactions(a.limit)]}, 0


def cmd_benchmark(a) -> tuple[dict, int]:
    from .bench import run_benchmarks
    return run_benchmarks(a.scenario), 0


def cmd_telemetry(a) -> tuple[dict, int]:
    from .telemetry import session_usage, transcript_dir
    d = transcript_dir(ROOT)
    path = d / f"{a.session}.jsonl" if a.session else max(d.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    return session_usage(path, a.split.split("|") if a.split else None), 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="ppj_engine.py", description=f"PPJ Project Provisioning Engine {VERSION}")
    out = argparse.ArgumentParser(add_help=False)
    g = out.add_mutually_exclusive_group()
    g.add_argument("--json", dest="mode", action="store_const", const="json")
    g.add_argument("--verbose", dest="mode", action="store_const", const="verbose")
    g.add_argument("--quiet", dest="mode", action="store_const", const="quiet")
    g.add_argument("--debug", dest="mode", action="store_const", const="debug")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", parents=[out]).set_defaults(fn=cmd_status)
    q = sub.add_parser("query", parents=[out])
    for k in ("--project", "--alias", "--domain", "--status", "--stage"):
        q.add_argument(k)
    q.add_argument("--artifacts", action="store_true")
    q.add_argument("--records", nargs="?", const="all", help="record type, or all")
    q.set_defaults(fn=cmd_query)
    c = sub.add_parser("context", parents=[out])
    c.add_argument("--project", required=True); c.add_argument("--purpose", default="status_update")
    c.add_argument("--level", default="L1"); c.add_argument("--ids")
    c.set_defaults(fn=cmd_context)
    o = sub.add_parser("onboard", parents=[out])
    o.add_argument("--manifest", required=True)
    m = o.add_mutually_exclusive_group()
    m.add_argument("--prepare", action="store_true"); m.add_argument("--dry-run", action="store_true"); m.add_argument("--apply", action="store_true")
    o.set_defaults(fn=cmd_onboard)
    u = sub.add_parser("update", parents=[out])
    u.add_argument("--event", required=True)
    m = u.add_mutually_exclusive_group()
    m.add_argument("--dry-run", action="store_true"); m.add_argument("--apply", action="store_true")
    u.set_defaults(fn=cmd_update)
    ad = sub.add_parser("adopt", parents=[out], help="attach PPE facts/state/checkpoint to an existing project (no human doc edits)")
    ad.add_argument("--project", required=True); ad.add_argument("--source", action="append", default=[])
    ad.add_argument("--profile", default="default")
    m = ad.add_mutually_exclusive_group()
    m.add_argument("--dry-run", action="store_true"); m.add_argument("--apply", action="store_true")
    ad.set_defaults(fn=cmd_adopt)
    v = sub.add_parser("validate", parents=[out])
    vg = v.add_mutually_exclusive_group(required=True)
    vg.add_argument("--project"); vg.add_argument("--all", action="store_true")
    v.set_defaults(fn=cmd_validate)
    i = sub.add_parser("index", parents=[out]); i.add_argument("action", choices=["status", "rebuild", "refresh", "validate"])
    i.set_defaults(fn=cmd_index)
    ca = sub.add_parser("cache", parents=[out]); ca.add_argument("action", choices=["status", "clear"])
    ca.set_defaults(fn=cmd_cache)
    t = sub.add_parser("transaction", parents=[out]); t.add_argument("action", choices=["status", "show", "rollback"])
    t.add_argument("--run-id"); t.add_argument("--limit", type=int, default=10)
    t.set_defaults(fn=cmd_transaction)
    b = sub.add_parser("benchmark", parents=[out]); b.add_argument("--scenario", default="standard")
    b.set_defaults(fn=cmd_benchmark)
    te = sub.add_parser("telemetry", parents=[out], help="measured token usage from Claude Code transcripts")
    te.add_argument("--session"); te.add_argument("--split", help="user-message markers separated by |")
    te.set_defaults(fn=cmd_telemetry)
    from .plan_cmd import register as register_plan
    register_plan(sub, out)
    return ap


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = build_parser().parse_args(argv)
    if getattr(a, "cmd", None) == "index" and a.action in ("refresh", "validate"):
        a.action = "rebuild" if a.action == "refresh" else "status"
    mode = a.mode or "quiet"
    try:
        data, code = a.fn(a)
    except PPEError as exc:
        emit({"result": "ERROR", "error": str(exc)}, mode, f"PPE {a.cmd}")
        return 2
    if data:
        emit(data, mode if mode != "debug" else "verbose", f"PPE {a.cmd.upper()}")
    return code
