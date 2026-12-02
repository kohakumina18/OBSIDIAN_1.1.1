"""Canonical project facts + content-addressed cache.

facts.json (per project, tracked): <workspace>/.ppe/facts.json
cache (machine-local, rebuildable): .ppe/cache/facts/<key>.json
cache key = sha256(source bytes) + parser version + schema version + profile hash.
The cache is never authoritative: a miss simply re-parses the source.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from . import PARSER_VERSION, SCHEMA_VERSION
from .core import RUNTIME, ROOT, PPEError, now_iso, rel, sha256_bytes, sha256_json
from .sow_parser import load_profile, parse_markdown

CACHE = RUNTIME / "cache" / "facts"
CACHE_LIMIT = 200  # entries kept (oldest pruned)


def cache_key(source: Path, profile: str) -> str:
    prof = load_profile(profile)
    return sha256_json({"src": sha256_bytes(source.read_bytes()), "parser": PARSER_VERSION,
                        "schema": SCHEMA_VERSION, "profile": prof["_hash"]})


def parse_cached(source: Path, profile: str = "default", run=None) -> tuple[dict, str]:
    """Return (parse result, CACHE_HIT | CACHE_MISS)."""
    if not source.exists():
        raise PPEError(f"source not found: {rel(source)}")
    key = cache_key(source, profile)
    f = CACHE / f"{key}.json"
    if f.exists():
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            if run: run.count("cache_hits")
            return data, "CACHE_HIT"
        except json.JSONDecodeError:
            f.unlink(missing_ok=True)
    data = parse_markdown(source, profile)
    if run:
        run.count("cache_misses"); run.count("files_read"); run.count("source_bytes_read", data["source"]["bytes"])
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    _prune()
    return data, "CACHE_MISS"


def _prune() -> None:
    files = sorted(CACHE.glob("*.json"), key=lambda p: p.stat().st_mtime)
    for p in files[:-CACHE_LIMIT]:
        p.unlink(missing_ok=True)


def cache_status() -> dict:
    files = list(CACHE.glob("*.json")) if CACHE.exists() else []
    return {"entries": len(files), "bytes": sum(p.stat().st_size for p in files), "limit": CACHE_LIMIT,
            "path": rel(CACHE)}


def cache_clear() -> int:
    n = len(list(CACHE.glob("*.json"))) if CACHE.exists() else 0
    shutil.rmtree(CACHE, ignore_errors=True)
    return n


def build_facts(project_id: str, sources: list[dict], run=None) -> tuple[dict, dict]:
    """Merge parsed sources into canonical facts. Returns (facts, cache_report)."""
    records, srcs, coverage, report = [], [], {}, {}
    ids: dict[str, str] = {}
    conflicts = []
    for s in sources:
        path = ROOT / s["path"]
        data, outcome = parse_cached(path, s.get("profile", "default"), run)
        report[s["path"]] = outcome
        srcs.append({**data["source"], "type": s.get("type"), "authoritative": bool(s.get("authoritative")),
                     "profile": data["profile"], "parser_version": data["parser_version"]})
        coverage[s["path"]] = data["coverage"]
        for r in data["records"]:
            prev = ids.get(r["record_id"])
            if prev:
                # keep the first occurrence (higher-precedence source, or first place in the same source);
                # the duplicate is recorded as a conflict, never silently merged
                conflicts.append({"record_id": r["record_id"], "sources": [prev, data["source"]["path"]],
                                  "kind": "duplicate_in_source" if prev == data["source"]["path"] else "cross_source",
                                  "duplicate_ref": r["source_reference"]})
                continue
            ids[r["record_id"]] = data["source"]["path"]
            records.append(r)
    facts = {"schema_version": SCHEMA_VERSION, "project_id": project_id, "source_documents": srcs,
             "records": records, "coverage": coverage, "conflicts": conflicts,
             "facts_hash": sha256_json({"r": records, "s": [x["sha256"] for x in srcs]}),
             "built_at": now_iso()}
    return facts, report


def records_of(facts: dict, rtype: str) -> list[dict]:
    return [r for r in facts.get("records", []) if r["record_type"] == rtype]


def facts_path(workspace: Path) -> Path:
    return workspace / ".ppe" / "facts.json"


def load_facts(workspace: Path) -> dict | None:
    p = facts_path(workspace)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def serialize_facts(facts: dict, previous: dict | None) -> bytes:
    """Stable bytes: keep previous built_at when content is unchanged (no-op writes stay no-op)."""
    if previous and previous.get("facts_hash") == facts["facts_hash"]:
        facts = {**facts, "built_at": previous.get("built_at", facts["built_at"])}
    return (json.dumps(facts, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
