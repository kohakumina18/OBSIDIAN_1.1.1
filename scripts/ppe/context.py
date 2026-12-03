"""Compact, progressive context packets for agents (L0-L4).

L0 identity (from index) | L1 + checkpoint | L2 + purpose-relevant facts |
L3 + exact source sections for those facts | L4 = pointers for a full source review.
Every packet states what it excluded and how to retrieve it. Sizes are reported as
character counts and an ESTIMATED token count (chars/4); they are not billed tokens.
"""
from __future__ import annotations

import json
from pathlib import Path

from .core import PROJECTS, ROOT, PPEError
from .facts import load_facts
from .index import query, resolve
from .render import load_state

PURPOSE_TYPES = {
    "onboard": ["functional_requirement", "business_rule", "question", "decision", "risk"],
    "status_update": [],
    "blocker_update": ["risk"],
    "risk_review": ["risk", "decision"],
    "decision_update": ["decision", "question"],
    "requirements_change": ["functional_requirement", "non_functional_requirement", "business_rule", "test_case"],
    "weekly_report": [],
    "executive_summary": [],
    "business_analysis": ["functional_requirement", "non_functional_requirement", "business_rule", "use_case",
                          "question", "decision", "risk"],
    "technical_handoff": ["functional_requirement", "non_functional_requirement", "test_case", "use_case"],
    "validation_debug": [],
}
LEVELS = ["L0", "L1", "L2", "L3", "L4"]


def _source_excerpt(path: str, ref: str, span: int = 6) -> str:
    lines = (ROOT / path).read_text(encoding="utf-8-sig").splitlines()
    n = int(ref.lstrip("L")) - 1
    return "\n".join(lines[max(0, n - 1): n + span])


def build(project: str, purpose: str, level: str, ids: list[str] | None = None) -> str:
    if purpose not in PURPOSE_TYPES:
        raise PPEError(f"purpose must be one of {sorted(PURPOSE_TYPES)}")
    if level not in LEVELS:
        raise PPEError(f"level must be one of {LEVELS}")
    code = resolve(project) or project
    info = query(project=code)
    ws = PROJECTS / (info.get("workspace") or code)
    li = LEVELS.index(level)
    out = [f"# PPE context | {code} | purpose={purpose} | level={level}",
           f"identity: domain={info['domain']}; position={info['stream']} / {info['stage']}; lifecycle={info['lifecycle']}; "
           f"status={info['status']}; priority={info['priority']}; progress={info['progress']}",
           f"workspace: {ws.relative_to(ROOT).as_posix()} | aliases: {', '.join(info['aliases'][:8])}",
           f"facts on file: {info['record_counts'] or 'none (not onboarded through PPE)'}"]
    excluded = []
    if li >= 1:
        cp = ws / ".ppe" / "checkpoint.yaml"
        if cp.exists():
            out += ["", "## checkpoint", cp.read_text(encoding="utf-8").split("\n", 1)[1].strip()]
        else:
            st = load_state(ws)
            out += ["", "## checkpoint (none on file; snapshot fields only)", f"gate: {info['gate']}", f"outcome: {info['outcome']}",
                    f"open items: {[i['item_id'] for i in info['open_items']]}"]
    else:
        excluded.append("checkpoint (L1)")
    facts = load_facts(ws) if li >= 2 else None
    chosen = []
    if li >= 2 and facts:
        types = PURPOSE_TYPES[purpose]
        chosen = [r for r in facts["records"] if (ids and r["record_id"] in ids) or (not ids and r["record_type"] in types)]
        out += ["", f"## relevant facts ({len(chosen)}; types: {', '.join(types) or 'none for this purpose'})"]
        for r in chosen:
            out.append(f"- {r['record_id']} [{r['record_type']}, {r['origin']}, {r['approval_status']}] {r['title'][:160]} "
                       f"({r['source_path']} {r['source_reference']})")
        if facts.get("conflicts"):
            out.append(f"source conflicts: {[c['record_id'] for c in facts['conflicts']]}")
        other = len(facts["records"]) - len(chosen)
        if other:
            excluded.append(f"{other} other records (use --ids or purpose=business_analysis)")
    elif li >= 2:
        out += ["", "## relevant facts: none (project has no .ppe/facts.json)"]
    else:
        excluded.append("facts (L2)")
    if li >= 3 and chosen:
        out += ["", "## source excerpts"]
        for r in chosen[:25]:
            out += [f"### {r['record_id']} - {r['source_path']} {r['source_reference']}", _source_excerpt(r['source_path'], r['source_reference'], 2)]
        if len(chosen) > 25:
            excluded.append(f"{len(chosen) - 25} excerpts beyond the first 25")
    elif li < 3:
        excluded.append("source excerpts (L3)")
    if li >= 4 and facts:
        out += ["", "## full sources (read only the sections you need)"] + \
               [f"- {s['path']} ({s['bytes']} bytes, sha {s['sha256'][:12]})" for s in facts["source_documents"]]
    out += ["", "## not included: " + ("; ".join(excluded) or "nothing"),
            "retrieve more: ppj_engine.py context --project " + code + " --purpose <p> --level <L2|L3|L4> [--ids FR-01,BR-02]"]
    text = "\n".join(out)
    return text + f"\n\n(size: {len(text)} chars, ~{len(text) // 4} tokens ESTIMATED)"
