"""Deterministic, project-scoped validation. Zero LLM calls; compact output; real exit codes."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

from .core import CANVAS_DIR, PROJECTS, REGISTRY, ROOT, SNAPSHOT_JSON, SNAPSHOT_MD, frontmatter, rel, sha256_file, \
    split_table_row, write_detail
from .render import BEGIN
from .core import sha256_bytes

SKIP_DIRS = {".git", ".obsidian", ".ppe", "99_Attachments", ".smart-env", ".trash", "node_modules", ".venv", "__pycache__"}
_FILE_INDEX: tuple[set[str], set[str]] | None = None


def file_index() -> tuple[set[str], set[str]]:
    """(lower-case vault-relative paths, lower-case basenames) for link resolution."""
    global _FILE_INDEX
    if _FILE_INDEX is None:
        paths, names = set(), set()
        for dp, dn, fn in os.walk(ROOT):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                r = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/").lower()
                paths.add(r)
                names.add(f.lower())
        _FILE_INDEX = (paths, names)
    return _FILE_INDEX


def link_ok(target: str, src: Path) -> bool:
    t = target.strip().split("#")[0].split("^")[0].strip()
    if not t:
        return True
    paths, names = file_index()
    tl = t.lower()
    for c in (tl, tl + ".md"):
        if c in paths:
            return True
        if "/" not in c and c in names:
            return True
        if "/" in c and any(p.endswith("/" + c) for p in paths):
            return True
        relc = os.path.normpath(os.path.join(os.path.dirname(rel(src)), c)).replace(os.sep, "/").lower()
        if relc in paths:
            return True
    return False


def _table_counts(path: Path, code: str) -> list[int]:
    """Rows whose first cell is `code`, counted per table (a table = consecutive '|' lines)."""
    if not path.exists():
        return []
    counts, cur, in_table = [], 0, False
    for line in path.read_text(encoding="utf-8-sig").splitlines() + [""]:
        if line.startswith("|"):
            in_table = True
            if split_table_row(line)[0].strip("` ") == code:
                cur += 1
        elif in_table:
            counts.append(cur); cur = 0; in_table = False
    return [c for c in counts if c]


def _canvas_check(path: Path) -> tuple[str, str]:
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return "FAIL", f"{path.name}: invalid JSON ({exc})"
    ids = [n["id"] for n in d.get("nodes", [])] + [e["id"] for e in d.get("edges", [])]
    nodes = {n["id"] for n in d.get("nodes", [])}
    orphan = [e["id"] for e in d.get("edges", []) if e.get("fromNode") not in nodes or e.get("toNode") not in nodes]
    if len(ids) != len(set(ids)) or orphan:
        return "FAIL", f"{path.name}: duplicate ids {len(ids) - len(set(ids))}, orphan edges {len(orphan)}"
    return "PASS", f"{path.name}: {len(nodes)} nodes"


def validate_project(code: str, quiet: bool = False) -> dict:
    checks: dict[str, tuple[str, str]] = {}
    detail: dict[str, list] = {}
    snap = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))
    entries = [p for p in snap["projects"] if p["code"] == code]
    checks["snapshot_entry"] = ("PASS" if len(entries) == 1 else "FAIL", f"{len(entries)} entr(y/ies)")
    if not entries:
        return _finish(code, checks, detail, quiet)
    item = entries[0]
    ws = PROJECTS / (item.get("workspace") or code)
    root = PROJECTS / (item.get("root_file") or f"{code}.md")
    checks["workspace"] = ("PASS" if ws.is_dir() and root.exists() else "FAIL", rel(ws))
    # registry uniqueness (0 rows allowed for legacy projects; >expected = duplicate)
    tables = [REGISTRY / "PPJ_PROJECT_ALIAS_MAP.md", REGISTRY / "PPJ_PROJECT_CANONICAL_NAMING_DICTIONARY.md",
              REGISTRY / "PPJ_PROJECT_DOMAIN_ASSIGNMENT_MATRIX.md", SNAPSHOT_MD, REGISTRY / "PPJ_PROJECT_REGISTRY.md"]
    counts = {p: _table_counts(p, code) for p in tables}
    dup = {rel(p): c for p, c in counts.items() if any(n > 1 for n in c)}
    missing = [rel(p) for p, c in counts.items() if not c]
    checks["registry_rows"] = ("FAIL" if dup else ("WARN" if missing else "PASS"),
                               f"duplicates {dup or 0}; missing in {len(missing)} table(s)")
    detail["registry_missing"] = missing
    # executive board card
    import ppj_canvas_state_lib as L
    exec_c = json.loads((CANVAS_DIR / "PPJ_Executive_Board_v2.canvas").read_text(encoding="utf-8"))
    cards = [n for n in exec_c["nodes"] if f"PPJ_PROJECT_CARD:{code} " in n.get("text", "")]
    if item.get("candidate"):
        checks["executive_card"] = ("PASS", "candidate: no card expected")
    elif len(cards) != 1:
        checks["executive_card"] = ("FAIL", f"{len(cards)} cards")
    else:
        cfg = L.load_config()
        stream = next((s for s in cfg["streams"] if s["name"] == item.get("delivery_stream")), None)
        gid = stream["group_ids"].get(item.get("delivery_stage")) if stream else None
        g = next((n for n in exec_c["nodes"] if n["id"] == gid), None)
        ok = g is not None and L.center_in(cards[0], g)
        checks["executive_card"] = ("PASS" if ok else "FAIL", "1 card, lane matches stage" if ok else
                                    "card is outside the lane of its recorded stage (move the card or record the stage)")
    for name in ("PPJ_Portfolio.canvas", "PPJ_Domain_Encapsulation.canvas"):
        t = (CANVAS_DIR / name).read_text(encoding="utf-8")
        n = t.count(f"PPJ_PORTFOLIO_VIEW_CARD:{code} ")
        checks[f"view_{name.split('_')[1].split('.')[0].lower()}"] = ("FAIL" if n > 1 else ("WARN" if n == 0 else "PASS"), f"{n} card(s)")
    canv = [CANVAS_DIR / f for f in ("PPJ_Executive_Board_v2.canvas", "PPJ_Portfolio.canvas", "PPJ_Domain_Encapsulation.canvas",
                                     "PPJ_Roadmap_2026.canvas")] + sorted(ws.glob("*.canvas"))
    res = [_canvas_check(p) for p in canv if p.exists()]
    checks["canvas_integrity"] = ("FAIL" if any(s == "FAIL" for s, _ in res) else "PASS", f"{len(res)} canvas file(s)")
    detail["canvas"] = [m for _, m in res]
    # workspace notes: YAML + links + managed blocks
    notes = [p for p in ws.rglob("*.md") if ".ppe" not in p.parts] + [root]
    yaml_bad, broken, conflicts = [], [], []
    for n in notes:
        text = n.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
        if text.startswith("---\n"):
            try:
                fm, _ = frontmatter(text)
                if fm is None:
                    yaml_bad.append(rel(n))
            except Exception:  # noqa: BLE001
                yaml_bad.append(rel(n))
        body = re.sub(r"```.*?```", "", text, flags=re.S)
        for mm in re.finditer(r"!?\[\[([^\]]+)\]\]", body):
            target = mm.group(1).replace("\\|", "|").split("|")[0]
            if not link_ok(target, n):
                broken.append(f"{rel(n)} -> {target}")
        for b in BEGIN.finditer(text):
            if sha256_bytes(b.group("body").encode())[:12] != b.group("sha"):
                conflicts.append(f"{rel(n)}#{b.group('name')}")
    checks["yaml"] = ("FAIL" if yaml_bad else "PASS", f"{len(notes)} notes, {len(yaml_bad)} invalid")
    checks["wikilinks"] = ("FAIL" if broken else "PASS", f"{len(broken)} broken")
    checks["managed_blocks"] = ("WARN" if conflicts else "PASS", f"{len(conflicts)} manually edited block(s)")
    detail.update(yaml_invalid=yaml_bad, broken_links=broken, managed_conflicts=conflicts)
    # tasks
    tids, titles = [], []
    for t in (ws / "Tasks").glob("*.md") if (ws / "Tasks").exists() else []:
        fm, _ = frontmatter(t.read_text(encoding="utf-8-sig").replace("\r\n", "\n"))
        if fm:
            tids.append(fm.get("task_id")); titles.append(str(fm.get("title", "")).casefold())
    dupt = len(tids) - len(set(tids)) + len(titles) - len(set(titles))
    checks["tasks"] = ("FAIL" if dupt else "PASS", f"{len(tids)} task(s), {dupt} duplicate(s)")
    # facts + checkpoint freshness
    fp = ws / ".ppe" / "facts.json"
    if fp.exists():
        facts = json.loads(fp.read_text(encoding="utf-8"))
        stale = [s["path"] for s in facts["source_documents"] if sha256_file(ROOT / s["path"]) != s["sha256"]]
        ids = [r["record_id"] for r in facts["records"]]
        nconf = len(facts.get("conflicts", []))
        checks["facts"] = ("FAIL" if len(ids) != len(set(ids)) else ("WARN" if stale or nconf else "PASS"),
                           f"{len(ids)} records; stale sources {len(stale)}; source conflicts/duplicates {nconf}")
        detail["stale_sources"] = stale
        checks["checkpoint"] = ("PASS" if (ws / ".ppe" / "checkpoint.yaml").exists() else "WARN", "present" if (ws / ".ppe" / "checkpoint.yaml").exists() else "missing")
    else:
        checks["facts"] = ("WARN", "no PPE facts (project not onboarded through PPE)")
    return _finish(code, checks, detail, quiet)


def _finish(code: str, checks: dict, detail: dict, quiet: bool) -> dict:
    status = "FAIL" if any(s == "FAIL" for s, _ in checks.values()) else ("WARN" if any(s == "WARN" for s, _ in checks.values()) else "PASS")
    out = {"project": code, "status": "PASS" if status == "WARN" else status, "warnings_present": status == "WARN",
           "checks": {k: f"{s} - {m}" for k, (s, m) in checks.items()}}
    out["detail_report"] = rel(write_detail(f"validate_{code}", {**out, "detail": detail}))
    return out


def validate_portfolio() -> dict:
    """Explicit full check: every registered project, compact summary."""
    snap = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))
    res = {p["code"]: validate_project(p["code"], quiet=True) for p in snap["projects"] if not p.get("candidate")}
    fails = {k: [c for c, v in r["checks"].items() if v.startswith("FAIL")] for k, r in res.items() if r["status"] == "FAIL"}
    return {"projects": len(res), "pass": len(res) - len(fails), "fail": len(fails), "failures": fails}
