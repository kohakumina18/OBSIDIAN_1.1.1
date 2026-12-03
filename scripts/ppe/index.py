"""Rebuildable SQLite discovery index (.ppe/index/ppe_index.sqlite).

Not a source of truth: every row is derived from the snapshot JSON, project workspaces
and PPE facts/state files. `status` reports staleness against the snapshot hash and
facts files; `rebuild` reconstructs it from those files only (no attachments/backups).
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from .core import PROJECTS, RUNTIME, SNAPSHOT_JSON, PPEError, now_iso, rel, sha256_file

DB = RUNTIME / "index" / "ppe_index.sqlite"
SCHEMA = """
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE projects(code TEXT PRIMARY KEY, domain TEXT, stream TEXT, stage TEXT, lifecycle TEXT, status TEXT,
  priority TEXT, progress TEXT, gate TEXT, outcome TEXT, owner TEXT, workspace TEXT, root_file TEXT, candidate INT);
CREATE TABLE aliases(alias TEXT, code TEXT);
CREATE TABLE artifacts(code TEXT, path TEXT, bytes INT, kind TEXT);
CREATE TABLE records(code TEXT, record_id TEXT, record_type TEXT, title TEXT, source_path TEXT, source_reference TEXT, origin TEXT);
CREATE TABLE state_items(code TEXT, kind TEXT, item_id TEXT, description TEXT, status TEXT);
CREATE INDEX ix_alias ON aliases(alias COLLATE NOCASE);
CREATE INDEX ix_rec ON records(code, record_type);
"""


def _conn() -> sqlite3.Connection:
    if not DB.exists():
        raise PPEError("index not built: run `ppj_engine.py index rebuild`")
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def rebuild() -> dict:
    DB.parent.mkdir(parents=True, exist_ok=True)
    tmp = DB.with_suffix(".tmp")
    tmp.unlink(missing_ok=True)
    c = sqlite3.connect(tmp)
    c.executescript(SCHEMA)
    snap = json.loads(SNAPSHOT_JSON.read_text(encoding="utf-8-sig"))
    n_art = n_rec = 0
    facts_hashes = {}
    for p in snap["projects"]:
        code = p["code"]
        c.execute("INSERT INTO projects VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  (code, p.get("domain"), p.get("delivery_stream"), p.get("delivery_stage"), p.get("lifecycle"),
                   p.get("status"), p.get("priority"), p.get("progress"), p.get("gate"), p.get("outcome"), p.get("owner"),
                   p.get("workspace"), p.get("root_file"), int(bool(p.get("candidate")))))
        for a in {code, *p.get("legacy", []), Path(p.get("root_file") or code).stem, p.get("workspace") or code}:
            c.execute("INSERT INTO aliases VALUES (?,?)", (a, code))
        ws = PROJECTS / (p.get("workspace") or "") if p.get("workspace") else None
        if ws and ws.is_dir():
            for f in ws.rglob("*"):
                if f.is_file() and ".ppe" not in f.parts:
                    kind = "task" if "Tasks" in f.parts else ("evidence" if "Evidence" in f.parts else f.suffix.lstrip("."))
                    c.execute("INSERT INTO artifacts VALUES (?,?,?,?)", (code, rel(f), f.stat().st_size, kind))
                    n_art += 1
            fp = ws / ".ppe" / "facts.json"
            if fp.exists():
                facts = json.loads(fp.read_text(encoding="utf-8"))
                facts_hashes[code] = sha256_file(fp)
                for r in facts["records"]:
                    c.execute("INSERT INTO records VALUES (?,?,?,?,?,?,?)", (code, r["record_id"], r["record_type"],
                              r.get("title", "")[:300], r["source_path"], r["source_reference"], r["origin"]))
                    n_rec += 1
            sp = ws / ".ppe" / "state.json"
            if sp.exists():
                st = json.loads(sp.read_text(encoding="utf-8"))
                for kind in ("blockers", "risks", "decisions", "milestones"):
                    for x in st.get(kind, []):
                        c.execute("INSERT INTO state_items VALUES (?,?,?,?,?)", (code, kind[:-1], x.get("id"),
                                  x.get("description") or x.get("decision") or x.get("name"), x.get("status")))
    c.executemany("INSERT INTO meta VALUES (?,?)", [("built_at", now_iso()), ("snapshot_sha", sha256_file(SNAPSHOT_JSON)),
                                                    ("facts", json.dumps(facts_hashes))])
    c.commit(); c.close()
    tmp.replace(DB)
    return {"projects": len(snap["projects"]), "artifacts": n_art, "records": n_rec, "path": rel(DB)}


def status() -> dict:
    if not DB.exists():
        return {"state": "MISSING", "path": rel(DB)}
    c = _conn()
    meta = {r["key"]: r["value"] for r in c.execute("SELECT * FROM meta")}
    stale = []
    if meta.get("snapshot_sha") != sha256_file(SNAPSHOT_JSON):
        stale.append("snapshot changed")
    for code, h in json.loads(meta.get("facts", "{}")).items():
        ws = c.execute("SELECT workspace FROM projects WHERE code=?", (code,)).fetchone()
        if ws and sha256_file(PROJECTS / ws[0] / ".ppe" / "facts.json") != h:
            stale.append(f"facts changed: {code}")
    counts = {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("projects", "aliases", "artifacts", "records")}
    return {"state": "STALE" if stale else "FRESH", "built_at": meta.get("built_at"), "stale_reasons": stale, **counts}


def ensure_fresh() -> None:
    st = status()
    if st["state"] != "FRESH":
        rebuild()


def resolve(term: str) -> str | None:
    ensure_fresh()
    c = _conn()
    r = c.execute("SELECT code FROM aliases WHERE alias = ? COLLATE NOCASE", (term,)).fetchone()
    if r:
        return r[0]
    rows = c.execute("SELECT DISTINCT code FROM aliases WHERE alias LIKE ? COLLATE NOCASE", (f"%{term}%",)).fetchall()
    return rows[0][0] if len(rows) == 1 else None


def query(project: str | None = None, alias: str | None = None, domain: str | None = None, status_: str | None = None,
          stage: str | None = None, artifacts: bool = False, records: str | None = None) -> dict:
    ensure_fresh()
    c = _conn()
    if alias and not project:
        project = resolve(alias)
        if not project:
            hits = [r[0] for r in c.execute("SELECT DISTINCT code FROM aliases WHERE alias LIKE ? COLLATE NOCASE", (f"%{alias}%",))]
            return {"matches": hits, "note": "ambiguous or unknown alias"}
    if project:
        code = resolve(project) or project
        p = c.execute("SELECT * FROM projects WHERE code=?", (code,)).fetchone()
        if not p:
            raise PPEError(f"project not found: {project}")
        out = dict(p)
        out["aliases"] = [r[0] for r in c.execute("SELECT alias FROM aliases WHERE code=? AND alias<>?", (code, code))]
        out["record_counts"] = {r[0]: r[1] for r in c.execute("SELECT record_type, COUNT(*) FROM records WHERE code=? GROUP BY 1", (code,))}
        out["open_items"] = [dict(r) for r in c.execute("SELECT kind,item_id,description,status FROM state_items WHERE code=? AND status NOT IN ('resolved','closed','approved')", (code,))]
        if artifacts:
            out["artifacts"] = [r[0] for r in c.execute("SELECT path FROM artifacts WHERE code=? ORDER BY path", (code,))]
        if records:
            rt = None if records == "all" else records
            sql = "SELECT record_id, record_type, title, source_reference FROM records WHERE code=?" + (" AND record_type=?" if rt else "")
            out["records"] = [dict(r) for r in c.execute(sql, (code, rt) if rt else (code,))]
        return out
    where, args = [], []
    for col, val in (("domain", domain), ("status", status_), ("stage", stage)):
        if val:
            where.append(f"{col} LIKE ? COLLATE NOCASE"); args.append(f"%{val}%")
    sql = "SELECT code, domain, stage, status, priority FROM projects" + (" WHERE " + " AND ".join(where) if where else "") + " ORDER BY code"
    rows = [dict(r) for r in c.execute(sql, args)]
    return {"count": len(rows), "projects": rows}
