"""Adopt an existing project into PPE without editing human-maintained documents.

Writes only PPE-owned files: <ws>/.ppe/facts.json, state.json, checkpoint.yaml and a new
fully generated Evidence/PPE_Source_Index.md. Existing notes stay untouched.
"""
from __future__ import annotations

import json
from pathlib import Path

from . import render as R
from .core import PROJECTS, ROOT, SNAPSHOT_JSON, PPEError, Run, TextFile, rel
from .facts import build_facts, facts_path, load_facts, serialize_facts
from .txn import Transaction


def adopt(project: str, sources: list[str], profile: str, mode: str, run: Run) -> dict:
    snap = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))
    item = next((p for p in snap["projects"] if p["code"] == project), None)
    if not item:
        raise PPEError(f"unknown project {project}")
    ws = PROJECTS / (item.get("workspace") or project)
    prev = load_facts(ws)
    if not sources and prev:
        sources = [s["path"] for s in prev["source_documents"]]
    if not sources:
        raise PPEError("give --source <vault-relative path> at least once")
    srcs = []
    for s in sources:
        p = (ROOT / s) if not Path(s).is_absolute() else Path(s)
        srcs.append({"path": rel(p), "type": "source", "authoritative": len(srcs) == 0, "profile": profile})
    facts, cache = build_facts(project, srcs, run)
    tx = Transaction(run.id, "adopt", project)
    tx.stage(facts_path(ws), serialize_facts(facts, prev))
    state = R.load_state(ws)
    if not (ws / ".ppe" / "state.json").exists():
        tx.stage(ws / ".ppe" / "state.json", R.dump_state(state))
    relp, title = R.TARGETS["source_index"]
    tf = TextFile.read(ws / relp)
    new, outcome = R.upsert_block(tf.text if tf.exists else None, "source_index", R.block_body("source_index", facts, state),
                                  title, project, pristine=False)
    if new is not None:
        tx.stage(ws / relp, tf.encode(new) if tf.exists else new.encode("utf-8"))
    tx.stage(ws / ".ppe" / "checkpoint.yaml", R.checkpoint(item, state, facts, rel(ws)).encode("utf-8"))
    by = {}
    for r in facts["records"]:
        by[r["record_type"]] = by.get(r["record_type"], 0) + 1
    res = {"records_by_type": by, "cache": cache, "files": tx.changed_paths(), "source_index": outcome}
    if mode == "dry-run" or not tx.writes:
        return {"result": "NO_OP" if not tx.writes else "PLANNED", **res}
    out = tx.apply()
    return {"result": "APPLIED", **res, "journal": out["journal"]}
