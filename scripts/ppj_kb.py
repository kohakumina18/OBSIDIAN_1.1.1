#!/usr/bin/env python
"""PPJ Knowledge Base CLI - shared lookup for Claude Code, Codex and any local agent.

Run from the vault root. Guide: 06_AI_Automation/PPJ_KB/PPJ_KB_AGENT_GUIDE.md

  status                         index freshness, counts, broken/ambiguous links, stale sources
  preview                        what an incremental refresh would change (new / edited / moved / deleted)
  refresh                        incremental update (falls back to rebuild on very large change sets)
  rebuild                        full rebuild into .ppe/kb/ppj_kb.sqlite (atomic swap)
  search "<terms>"               full-text search (Vietnamese/English, accents optional) -> exact refs
  trace "<field|table|metric>"   lineage hops, --direction forward|reverse|both, with gaps and evidence states
  project "<alias>"              resolve through PPE, then list the project's lineage hops and data files
  ident "<identifier>"           every place an exact technical identifier (table/column/view) is written
  open "<path> <locator>"        print the exact evidence: '#Heading > Sub', 'node:<id>', 'edge:<id>', 'L<n>'
  links [--status broken|ambiguous] [--path X]    reference problems
  backlinks "<path>"             what links to a note or canvas
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ppkb import kb  # noqa: E402


def _print(obj, as_json: bool):
    if as_json:
        print(json.dumps(obj, ensure_ascii=False, indent=1))
        return
    if isinstance(obj, dict) and "hits" in obj:
        print(f"{obj['count']} hits for {obj['query']!r}")
        for h in obj["hits"]:
            print(f"- {h['ref']}  [{h['kind']}{', ' + h['project'] if h['project'] else ''}]")
            print(f"    {h['snippet']}")
        return
    if isinstance(obj, dict) and "paths" in obj:
        print(f"TRACE {obj['term']!r} ({obj['direction']})")
        for d, levels in obj["paths"].items():
            for i, lv in enumerate(levels):
                for h in lv:
                    gap = f"  GAPS: {', '.join(h['gaps'])}" if h["gaps"] else ""
                    print(f"  [{d} L{i}] {h['from']} ({h['from_layer']}) --{h['rel_type']}/{h['evidence_state']}--> "
                          f"{h['to']} ({h['to_layer']}){gap}")
                    if h["transform"]:
                        print(f"        rule: {h['transform'][:200]}")
                    for ce in h.get("counter_evidence", []):
                        print(f"        COUNTER-EVIDENCE: {ce['ref']} :: {ce['quote'][:180]}")
                    print(f"        ref: {h['ref']}" + (f" | also: {'; '.join(h['corroboration'])}" if h["corroboration"] else ""))
        for g in obj["gaps"]:
            print(f"  GAP SUMMARY [{g['direction']}]: {json.dumps({k: v for k, v in g.items() if k != 'direction'}, ensure_ascii=False)}")
        for n in obj["notes"]:
            print(f"  NOTE: {n}")
        print(f"  evidence states: {', '.join(obj['evidence_states_present'])}")
        for r in obj.get("related_evidence", []):
            print(f"  RELATED: {r['ref']} [{r['kind']}] {r['snippet'][:160]}")
        return
    print(json.dumps(obj, ensure_ascii=False, indent=1))


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="ppj_kb.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("status", "preview", "refresh", "rebuild"):
        sub.add_parser(name)
    s = sub.add_parser("search"); s.add_argument("q"); s.add_argument("--project"); s.add_argument("--kind")
    s.add_argument("--path"); s.add_argument("--limit", type=int, default=15)
    t = sub.add_parser("trace"); t.add_argument("term"); t.add_argument("--direction", default="both",
                                                                       choices=["forward", "reverse", "both"])
    t.add_argument("--depth", type=int, default=6); t.add_argument("--project")
    t.add_argument("--no-affinity", action="store_true"); t.add_argument("--include-template", action="store_true")
    p = sub.add_parser("project"); p.add_argument("alias"); p.add_argument("--limit", type=int, default=25)
    i = sub.add_parser("ident"); i.add_argument("identifier")
    o = sub.add_parser("open"); o.add_argument("ref"); o.add_argument("--context", type=int, default=0)
    lk = sub.add_parser("links"); lk.add_argument("--status", default="broken", choices=["broken", "ambiguous", "ok"])
    lk.add_argument("--path"); lk.add_argument("--limit", type=int, default=50)
    b = sub.add_parser("backlinks"); b.add_argument("path")
    cf = sub.add_parser("conflicts"); cf.add_argument("--project"); cf.add_argument("--limit", type=int, default=40)
    a = ap.parse_args(argv)
    if a.cmd in ("search", "trace", "project", "ident", "backlinks", "links", "conflicts"):
        if not kb.DB.exists():
            ap.error("PPKB index is missing. Run rebuild explicitly from the PPJ checkout.")
    fn = {
        "status": lambda: kb.status(), "preview": lambda: kb.refresh(dry_run=True), "refresh": lambda: kb.refresh(),
        "rebuild": lambda: kb.rebuild(),
        "search": lambda: kb.search(a.q, a.project, a.kind, a.path, a.limit),
        "trace": lambda: kb.trace(a.term, a.direction, a.depth, a.include_template, not a.no_affinity, a.project),
        "project": lambda: kb.project_view(a.alias, a.limit), "ident": lambda: kb.lookup_identifier(a.identifier),
        "open": lambda: kb.open_ref(a.ref, a.context), "links": lambda: kb.links_report(a.status, a.path, a.limit),
        "backlinks": lambda: kb.backlinks(a.path),
        "conflicts": lambda: kb.conflicts(a.project, a.limit),
    }[a.cmd]
    _print(fn(), a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
