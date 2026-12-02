"""Markdown-aware source parser: tables + ID headings -> canonical records with source references.

Deterministic. Nothing is discarded silently: every table and every heading section that
yields no record is listed in the coverage report as unresolved, so an agent can be asked
about that one section only (hybrid extraction) instead of re-reading the whole source.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

from . import PARSER_VERSION, SCHEMA_VERSION
from .core import CONFIG_DIR, PPEError, rel, sha256_bytes, split_table_row

SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def load_profile(name: str = "default") -> dict:
    data = yaml.safe_load((CONFIG_DIR / "parser_profiles.yaml").read_text(encoding="utf-8"))
    if name not in data:
        raise PPEError(f"unknown parser profile '{name}' (available: {', '.join(data)})")
    prof = data[name]
    prof["_hash"] = sha256_bytes(yaml.safe_dump(prof, sort_keys=True).encode())
    prof["_compiled"] = [(r["type"], re.compile(r["pattern"]), re.compile(r["context"]) if r.get("context") else None)
                         for r in prof["record_types"]]
    prof["_heading"] = [re.compile(p) for p in prof.get("heading_records", [])]
    return prof


def classify(rid: str, context: str, prof: dict) -> str | None:
    """Context-specific patterns first (their context regex must match), then generic ones."""
    for rtype, rx, ctx in prof["_compiled"]:
        if ctx is not None and rx.match(rid) and ctx.search(context):
            return rtype
    for rtype, rx, ctx in prof["_compiled"]:
        if ctx is None and rx.match(rid):
            return rtype
    return None


def _clean(s: str) -> str:
    return re.sub(r"\*\*|`", "", s).strip()


def _field_map(headers: list[str], prof: dict) -> dict[int, str]:
    out = {}
    aliases = {k: [a.lower() for a in v] for k, v in prof.get("columns", {}).items()}
    for i, h in enumerate(headers):
        hl = _clean(h).lower()
        for field, names in aliases.items():
            if hl in names and field not in out.values():
                out[i] = field
                break
    return out


def parse_markdown(path: Path, profile: str = "default", source_id: str | None = None) -> dict[str, Any]:
    raw = path.read_bytes()
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    prof = load_profile(profile)
    lines = text.split("\n")
    src_hash = sha256_bytes(raw)
    heading_stack: list[tuple[int, str]] = []
    records: list[dict] = []
    tables: list[dict] = []
    sections: dict[str, dict] = {}
    in_code = False
    i = 0

    def section_path() -> str:
        return " > ".join(h for _, h in heading_stack) or "(document)"

    def make(rec_id, rtype, title, line_no, extra, origin="SOURCE_EXTRACTED"):
        return {"record_id": rec_id, "record_type": rtype, "title": title, "fields": extra,
                "source_path": rel(path), "source_section": section_path(), "source_reference": f"L{line_no}",
                "source_hash": src_hash, "origin": origin, "verification_status": "UNVERIFIED",
                "approval_status": "NOT_APPROVED"}

    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level, title = len(m.group(1)), _clean(m.group(2))
            while heading_stack and heading_stack[-1][0] >= level:
                heading_stack.pop()
            heading_stack.append((level, title))
            sections.setdefault(section_path(), {"line": i + 1, "records": 0, "tables": 0})
            for hp in prof["_heading"]:
                hm = hp.match(title)
                if hm:
                    rid = hm.group(1).upper()
                    rtype = classify(rid, section_path(), prof) or "unknown"
                    records.append(make(rid, rtype, hm.group(2).strip(), i + 1, {}))
                    sections[section_path()]["records"] += 1
            i += 1
            continue
        # table: header row followed by separator row
        if line.strip().startswith("|") and i + 1 < len(lines) and SEP_RE.match(lines[i + 1]):
            headers = [_clean(h) for h in split_table_row(line)]
            start = i
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append((i + 1, split_table_row(lines[i])))
                i += 1
            sec = sections.setdefault(section_path(), {"line": start + 1, "records": 0, "tables": 0})
            sec["tables"] += 1
            fmap = _field_map(headers, prof)
            got = 0
            for line_no, cells in rows:
                first = _clean(cells[0]) if cells else ""
                rtype = classify(first.upper(), section_path() + " " + " ".join(headers), prof)
                if not rtype:
                    continue
                extra = {headers[k] if k < len(headers) else f"col{k}": c for k, c in enumerate(cells[1:], 1)}
                title_idx = next((k for k, f in fmap.items() if f == "title"), 1)
                title = cells[title_idx] if title_idx < len(cells) else ""
                rec = make(first.upper(), rtype, title, line_no, extra)
                for k, f in fmap.items():
                    if f != "title" and k < len(cells):
                        rec[f] = cells[k]
                records.append(rec)
                got += 1
            if not got:  # unnumbered table: synthesize IDs only for configured headings
                rule = next((u for u in prof.get("unnumbered_tables", [])
                             if re.search(u["heading"], heading_stack[-1][1] if heading_stack else "")), None)
                if rule and rows:
                    for n, (line_no, cells) in enumerate(rows, 1):
                        extra = {headers[k] if k < len(headers) else f"col{k}": c for k, c in enumerate(cells)}
                        records.append(make(f"{rule['prefix']}{n:02d}", rule["type"], cells[0], line_no, extra,
                                            origin="DERIVED"))
                    got = len(rows)
            sec["records"] += got
            tables.append({"section": section_path(), "line": start + 1, "headers": headers, "rows": len(rows),
                           "records": got})
            continue
        i += 1

    # duplicates
    seen: dict[str, int] = {}
    dups = []
    for r in records:
        key = r["record_id"]
        seen[key] = seen.get(key, 0) + 1
        if seen[key] == 2:
            dups.append(key)
    # coverage
    by_type: dict[str, int] = {}
    for r in records:
        by_type[r["record_type"]] = by_type.get(r["record_type"], 0) + 1
    unresolved_tables = [t for t in tables if t["records"] == 0]
    unresolved_sections = [{"section": s, "line": v["line"]} for s, v in sections.items()
                           if v["records"] == 0 and v["tables"] == 0]
    return {
        "schema_version": SCHEMA_VERSION, "parser_version": PARSER_VERSION, "profile": profile,
        "profile_hash": prof["_hash"], "source": {"id": source_id, "path": rel(path), "sha256": src_hash,
                                                   "bytes": len(raw), "lines": len(lines)},
        "records": records,
        "coverage": {"records_by_type": dict(sorted(by_type.items())), "tables": len(tables),
                     "tables_with_records": len(tables) - len(unresolved_tables),
                     "unresolved_tables": unresolved_tables, "sections_without_records": unresolved_sections,
                     "duplicate_ids": dups},
    }
