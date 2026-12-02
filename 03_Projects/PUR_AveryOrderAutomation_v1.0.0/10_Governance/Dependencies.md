---
type: "dependencies"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "OPEN"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Dependencies and Related Projects

## External dependencies and evidence requests

| ID | Dependency | Provider | Needed for | Status | Task |
| --- | --- | --- | --- | --- | --- |
| DEP-001 | Source files: SOW v0.1, CMS workbook, AD form workbook, MER request image | User / MER / PUR | Baseline | SOW and both workbooks located; image SOURCE_MISSING | - |
| DEP-002 | Walkthrough of one real PLHT order | PUR / MER | Gate A | Open | P0-01 |
| DEP-003 | Approved quantity basis and allocation bridge | MER / PUR | FR-04, FR-05 | Open | P0-02 to P0-05 |
| DEP-004 | Templates and completed samples for UT27_06A02, UT27_50A01 | AD CS | FR-09, FR-11 | Open | P0-06, P0-07 |
| DEP-005 | TPP, approved print content | MER / brand | FR-07 | Open | P0-08 |
| DEP-006 | Consumption, allowance, MOQ, UOM, rounding | PUR / AD | FR-06 | Open | P0-09 |
| DEP-007 | Matching WFX PO | PPJ WFX owner | FR-08, FR-15 | Open | P0-10 |
| DEP-008 | Ship-to / bill-to / VMM Factory ID master | PPJ master owner + AD | FR-08 | Open | P0-11 |
| DEP-009 | AD integration documentation and technical contact | AD IT | WS2 | Open | P0-15 |
| DEP-010 | WFX outbound / writeback documentation | WFX | WS2 | Open | P0-16 |
| DEP-011 | Authorized test environment | AD + WFX | Gate C | Open | P0-17 |

## Related projects (relationship evidence only; no scope merge, no hard dependency)

| Project | Relationship class | Evidence | Note |
| --- | --- | --- | --- |
| [[PUR.H&M Label-O Processing\|PUR_HMLabelProcessing_v1.0.0]] | Shared business domain; related workflow | Both are Sourcing / Purchasing label / trim ordering automations (H&M Label-O vs Avery PLHT) | On Hold; possible reuse of template-filling patterns, not confirmed |
| [[PUR.GDI Automation\|PUR_GDIAutomation_v1.0.0]] | Shared integration dependency (WFX) | Snapshot: GDI uses supported WFX APIs | WFX access patterns may inform WS2; no shared component confirmed |
| [[PUR.Material.Allocation.v1.2\|PUR_MaterialAllocation_v1.1.0]] | Shared business domain (allocation) | Purchasing allocation capability | Allocation logic here is OC / Indent / LOT specific; no reuse confirmed |
| [[MER.CHICOS.INVOICE.RECHECK-AUDIT.v1.1\|MER_InvoiceDataRecheck_v1.1.0]] | Shared reporting line | Weekly report canvas groups "MER Invoice Data Recheck; Avery ordering" in one row | Separate scopes; reporting grouping only |
| [[E-commerce Market Intelligence v.2.3\|MER_MarketIntelligence_v1.1.0]] | Prior discovery location | `LABEL.canvas` in its workspace holds earlier Avery B2B discovery notes | Not part of that project's scope; content not moved |
| [[MER.PO-Commit\|MER_POCommit_v1.1.0]] | Potential future dependency (WFX PO data) | Closed project on PO commitment | No confirmed link |
| [[MER_ShippingOperationsAutomation_v1.0.0]] | Related workflow (Merchandise operations automation) | Registered 2026-12-02, also proposes n8n orchestration | No shared data source confirmed |

Unresolved candidate: a sourcing chatbot link (SCP_SourcingChatbot_v2.3.0) was suggested in the request but no evidence connects it; not linked.
