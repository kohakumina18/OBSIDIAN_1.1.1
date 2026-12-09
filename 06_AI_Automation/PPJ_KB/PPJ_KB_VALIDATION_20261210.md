# PPJ Knowledge Base Validation

10 December 2026, Windows checkout at D:/PPJ/syncing.

The local index is built from this checkout. The canonical USB vault was unavailable on this host, so freshness applies to the local files. The lineage checks use documented evidence. Live ERP screens, WFX operational objects, and warehouse jobs are outside this verification.

The final index passed SQLite integrity checks and reported zero build errors. It covers 1,739 Markdown notes and 82 Canvases. It contains 31,113 searchable passages and 6,748 relationship records, including seven reviewed field and join mappings. The link audit reported 1,206 unresolved targets, 154 ambiguous targets, and 184 targets outside the index scope. The freshness report flagged 927 notes whose recorded verification or update date crosses the configured age threshold.

## Acceptance checks

| Check | Actual result |
|---|---|
| Project identity from PPE | FIN.AI.FINANCE.MANAGEMENT.v1.1 resolved to FIN_FinanceManagement_v1.2.0. Avery resolved to PUR_AveryOrderAutomation_v1.0.0. |
| Vietnamese lookup without accents | The search for “doi chieu doanh thu” returned the WS2 reconciliation draft from the requested file scope. |
| Canvas card, linked note, and supporting relationship | The architecture-reference card in PPJ_Data_Flow.canvas resolved to the enterprise architecture note. The src-wfx card and source-data-0 edge open directly by ID. The edge is indexed as a conceptual pattern. |
| Planned relationship | In the Digital Application Ecosystem Canvas, edge e009-proj-mer-costingag-gtas-ied retains its PLANNED label and the drawn Agentic Costing Platform to GTAS IED endpoints. |
| Forward lineage | Stock Overview As on Today leads to DWH_inventory_Datamart.dbo.StockOverviewAsOnToday, the Stock Guard API stock grn_date, and the FIN AI Inventory Health UI. The handover documents GRNDateDate as the stock date source. |
| Reverse lineage | FIN AI Inventory Health UI traces back through the same stock field and DWH snapshot. The GRN receipt date remains a distinct mapping using DocDate with GlDate fallback. The reverse ledger trace found GDN → ledger with DocNo = VoucherNo and stock movement → GDN with DocNum = TranNum. The source labels both joins SAMPLE_VERIFIED. |
| Partial trace | The WS6 trace reports the missing WFX operational backing column and loader mapping, unspecified intermediate field mappings, and the downstream UI control gap. |
| Incremental refresh | The isolated regression fixture passed preview, additions, a same-size edit with the original modification time, rename, deletion, re-querying, and freshness checks. It also checked credential redaction in note and Canvas results and rejected a path outside the corpus. |
| New agent sessions | Codex and Claude Code each opened the shared guide and ran the local CLI from outside D:/PPJ/syncing. Both returned PPJ_Data_Flow.canvas node src-wfx and the same list of WFX business areas. The Claude check passed after allowing the local shell tool in the test invocation. |

## Sources

- [[03_Projects/_Canvas/PPJ_Data_Flow.canvas|PPJ Data Flow]], nodes src-wfx and architecture-reference, edge source-data-0.
- [[02_BA_Knowledge/Enterprise_Architecture/PPJ_Enterprise_Application_AI_Automation_Ecosystem|PPJ Enterprise Application AI Automation Ecosystem]].
- [[03_Projects/_Canvas/PPJ_Digital_Application_AI_Automation_Ecosystem.canvas|PPJ Digital Application AI Automation Ecosystem]], edge e009-proj-mer-costingag-gtas-ied.
- [[WS6_Inventory_Health_v2_DEV_Handover#4.1 Source of truth|WS6 Inventory Health handover, source of truth]], lines 119, 125, 126, and 128.
- [[WS6_Inventory_Intelligence_Executive_Status_20261204#8.2. Join paths và trạng thái|WS6 Inventory Intelligence, join paths]], lines 282 and 283.
- [[WS2_P0_MER_Forecast_Costing_Actual_Reconciliation_v1.0_DRAFT#6. Quy trình triển khai Data/BA|WS2 P0 reconciliation draft]].

See [[PPJ_KB_AGENT_GUIDE|the agent guide]] for runnable commands.
