# PPJ Knowledge Base

Use this guide for PPJ project evidence and for tracing ERP screens, application fields, operational storage, data integrations, warehouse objects, and downstream use. The local SQLite index derives from Obsidian notes and Canvas cards. Open the original source before using a result as evidence.

## Agent routing

1. Run from the PPJ checkout. On this host it is D:/PPJ/syncing. Run the same commands from a canonical vault checkout on a device where it is mounted. The index lives under the checkout at .ppe/kb/ppj_kb.sqlite and stays local to that device.
2. For project questions, resolve the alias using PPE and load its L1 context. For a field or metric, search the exact identifier or bilingual name and run a trace in the applicable direction.
3. Open the original note heading, Canvas card, or Canvas edge. Report each relationship with its evidence state. Read only the passages needed for the question.
4. Name any missing field, schema, source-to-target mapping, or transformation. Preserve conflicting evidence and dates. Treat links inferred from shared names as candidates for review. A diagram showing a proposed integration or an affinity only supports that relationship.

## Query commands

    python scripts/ppj_kb.py --json status
    python scripts/ppj_kb.py --json search "WFX ERP" --kind canvas_text --path "03_Projects/_Canvas/PPJ_Data_Flow.canvas" --limit 5
    python scripts/ppj_kb.py --json trace "Stock Overview As on Today" --direction forward --project FIN_FinanceManagement_v1.2.0
    python scripts/ppj_kb.py --json trace "FIN AI Inventory Health UI" --direction reverse --project FIN_FinanceManagement_v1.2.0
    python scripts/ppj_kb.py --json project "Avery" --limit 3
    python scripts/ppj_kb.py --json ident "AnalysisCompany"
    python scripts/ppj_kb.py --json open "03_Projects/_Canvas/PPJ_Data_Flow.canvas node:src-wfx"
    python scripts/ppj_kb.py --json open "03_Projects/_Canvas/PPJ_Data_Flow.canvas edge:source-data-0"
    python scripts/ppj_kb.py --json links --status ambiguous --limit 5
    python scripts/ppj_kb.py --json backlinks "02_BA_Knowledge/Enterprise_Architecture/PPJ_Enterprise_Application_AI_Automation_Ecosystem.md"

From another workspace on this host, call the same CLI using its absolute path.

    python D:/PPJ/syncing/scripts/ppj_kb.py --json open "03_Projects/_Canvas/PPJ_Data_Flow.canvas node:src-wfx"

The trace tool surfaces relationships extracted from notes and Canvas. Use an exact project code in the trace project filter. When a query matches a reviewed mapping, the trace follows reviewed mappings with matching endpoints within that project. For other searches, check each candidate against its source. Read or write direction requires evidence beyond a drawn Canvas arrow.

## Refresh

    python scripts/ppj_kb.py --json preview
    python scripts/ppj_kb.py --json refresh
    python scripts/ppj_kb.py --json rebuild
    python scripts/ppj_kb.py --json status

Use preview before refreshing a checkout with substantial changes. Refresh rebuilds if the index schema has changed. Run rebuild explicitly when bootstrapping an index on another machine. Status checks source hashes and reports index freshness separately from how recently the underlying notes were verified. Out-of-scope and unresolved link targets are relative to the indexed PPJ corpus.

The corpus includes PPJ project, architecture, process, data, automation, decision, meeting, report, and deliverable notes, plus scoped root references. The index and evidence reader exclude unrelated directories, attachments, raw transcripts, backups, and credential paths. The index processes documentation and documented technical metadata. Live system access and validation follow the applicable project rules.
