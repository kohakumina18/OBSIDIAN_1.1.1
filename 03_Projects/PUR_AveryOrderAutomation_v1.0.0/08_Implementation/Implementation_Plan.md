---
type: "implementation_plan"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "PROPOSED"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Implementation Plan and Product Backlog

No implementation has started. No story points, estimates or dates are assigned. Phases and parallelism: [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Project_Plan|Project Plan]].

Task notes in `Tasks/` are the single source for task status (vault task framework, status values backlog / this_week / in_progress / blocked / review / done). The table below is the backlog index.

## Status mapping

| Backlog category (prompt) | Vault task status |
| --- | --- |
| Ready for discovery | backlog |
| Ready for implementation | this_week / in_progress |
| Blocked | blocked |
| Awaiting approval | review |
| Awaiting external vendor | blocked (blocker names the vendor) |
| Completed with evidence | done (only with evidence linked) |

## Epics

| Epic | Name | WS | Phase | Backlog items |
| --- | --- | --- | --- | --- |
| EPIC-01 | Business Discovery and Governance | WS1 + WS2 | P0 | P0-01, P0-05, P0-12 |
| EPIC-02 | CMS Parsing and Data Normalization | WS1 | P1 | P0-14 |
| EPIC-03 | Quantity and Allocation Rules | WS1 | P0-P1 | P0-02, P0-03, P0-04, P0-09 |
| EPIC-04 | Product-Specific Printing Rules | WS1 | P0-P1 | P0-08 |
| EPIC-05 | Excel Order Preparation | WS1 | P2 | P0-06, P0-07, P0-11 |
| EPIC-06 | Validation, Review and Approval | WS1 | P2 | P0-13 |
| EPIC-07 | WFX Integration Discovery | WS2 (P0-10 also WS1) | P3 | P0-10, P0-16 |
| EPIC-08 | Avery Integration Discovery | WS2 | P3 | P0-15 |
| EPIC-09 | Integration POC and Reconciliation | WS2 | P4 | P0-17 |
| EPIC-10 | UAT and Operational Readiness | WS1 + WS2 | P5 | none yet (after Gate A) |

## P0 backlog

| ID | Task note | WS | Epic | Deliverable | Status | Proposed owner | Depends on | Blocker | Reqs | Rules | Tests | Evidence needed | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0-01 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-001_P0-01-Walk-through-one-complete-PLHT-ordering-case\|TASK-001]] | WS1 | EPIC-01 | Walkthrough record | backlog | BA + PUR / MER | - | - | FR-01, FR-02, FR-14 | BR-01 | TC-01, TC-22 | Recording / signed notes | TBD |
| P0-02 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-002_P0-02-Confirm-approved-CMS-quantity-version\|TASK-002]] | WS1 | EPIC-03 | Approved quantity basis | backlog | MER / PUR | P0-01 | B02 | FR-05 | BR-05 | TC-03 | Signed confirmation | TBD |
| P0-03 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-003_P0-03-Confirm-LOT-CPOF-allocation-version\|TASK-003]] | WS1 | EPIC-03 | Allocation version | backlog | MER / PUR | P0-02 | B02 | FR-05 | BR-06 | TC-04 | Allocation worksheet | TBD |
| P0-04 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-004_P0-04-Confirm-D14-D21-and-OC-Indent-allocation\|TASK-004]] | WS1 | EPIC-03 | Allocation bridge | backlog | MER / PUR | P0-03, P0-05 | B03 | FR-04 | BR-07 | TC-05 | Approved bridge | TBD |
| P0-05 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-005_P0-05-Clarify-OC-range-notation\|TASK-005]] | WS1 | EPIC-01 | OC notation rule | backlog | MER / PUR | - | B03 | FR-02, FR-04 | BR-07 | TC-05 | Answer to Q05 | TBD |
| P0-06 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-006_P0-06-Obtain-approved-Matchbook-order-template\|TASK-006]] | WS1 | EPIC-05 | Matchbook template | backlog | PUR + AD CS | - | B01 | FR-09, FR-11 | BR-08, BR-14 | TC-09, TC-12 | Template + sample | TBD |
| P0-07 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-007_P0-07-Obtain-approved-RFID-Hangtag-order-template\|TASK-007]] | WS1 | EPIC-05 | RFID template | backlog | PUR + AD CS | - | B01 | FR-09, FR-11 | BR-08, BR-14 | TC-09, TC-12 | Template + sample | TBD |
| P0-08 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-008_P0-08-Obtain-TPP-and-final-printing-content\|TASK-008]] | WS1 | EPIC-04 | Approved print content | backlog | MER (+ brand) | - | B04 | FR-07 | BR-09, BR-10, BR-11 | TC-06, TC-08, TC-24 | TPP / artwork | TBD |
| P0-09 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-009_P0-09-Confirm-consumption-allowance-MOQ-UOM-and-rounding\|TASK-009]] | WS1 | EPIC-03 | Product quantity rules | backlog | PUR + AD | P0-06, P0-07 | B05 | FR-06 | BR-12 | TC-07 | Approved rules | TBD |
| P0-10 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-010_P0-10-Obtain-matching-WFX-PO-sample\|TASK-010]] | WS1 | EPIC-07 | Matching WFX PO | backlog | PPJ WFX owner | - | B06 | FR-15 | BR-07 | TC-05, TC-21 | PO export | TBD |
| P0-11 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-011_P0-11-Confirm-ship-to-bill-to-and-factory-master\|TASK-011]] | WS1 | EPIC-05 | Master data | backlog | PUR + master owner + AD | - | B09 | FR-08 | BR-15, BR-19 | TC-10, TC-14 | Master record | TBD |
| P0-12 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-012_P0-12-Confirm-date-semantics-and-delivery-rules\|TASK-012]] | WS1 | EPIC-01 | Date rules | backlog | MER / PUR / AD | - | B09 | FR-08 | BR-13 | TC-13 | Written rules | TBD |
| P0-13 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-013_P0-13-Confirm-approval-and-release-responsibilities\|TASK-013]] | WS1 | EPIC-06 | Role matrix | backlog | PPJ management | - | B10 | FR-10, FR-12 | BR-17 | TC-15, TC-20 | Approved RACI | TBD |
| P0-14 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-014_P0-14-Define-CMS-parsing-and-reconciliation-prototype\|TASK-014]] | WS1 | EPIC-02 | Prototype scope | backlog | PPJ IT / AI & Automation | - | none | FR-01, FR-03, FR-05, FR-13 | BR-01, BR-02, BR-03, BR-06 | TC-01 to TC-04, TC-23 | Agreed scope note | TBD |
| P0-15 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-015_P0-15-Confirm-official-Avery-integration-options\|TASK-015]] | WS2 | EPIC-08 | AD capability statement | backlog | PPJ IT / BA + AD IT | - | B08 | FR-16 | BR-18 | TC-17 | Written docs | TBD |
| P0-16 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-016_P0-16-Confirm-WFX-outbound-and-writeback-capabilities\|TASK-016]] | WS2 | EPIC-07 | WFX capability statement | backlog | PPJ IT + WFX | - | B07 | FR-15, FR-17 | BR-18 | TC-19, TC-21 | Written docs | TBD |
| P0-17 | [[PUR_AveryOrderAutomation_v1.0.0-TASK-017_P0-17-Obtain-authorized-integration-test-conditions\|TASK-017]] | WS2 | EPIC-09 | Test agreement | backlog | PPJ IT + AD + WFX | P0-15, P0-16 | B07, B08 | FR-16, FR-17 | BR-18 | TC-17, TC-18 | Signed terms | TBD |

All owners are proposed roles, not named people. No item is marked complete.

## Implementation preconditions (before P2 build)

- Gate A passed.
- Stack decision taken (D12) with criteria in [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Solution_Overview|Solution Overview]].
- Data access, hosting and support ownership confirmed.
- No Jira issues are created unless separately authorized.
