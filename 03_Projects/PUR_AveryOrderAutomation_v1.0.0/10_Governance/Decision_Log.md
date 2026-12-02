---
type: "decision_log"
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
# Decision Log and Open Questions

Append-only. A decision changes status only with an approver and evidence; earlier rows are not rewritten.

## Decisions (SOW 22, IDs preserved)

| ID | Decision / gap | Status | Decision owner | Decision / date | Next action |
| --- | --- | --- | --- | --- | --- |
| D01 | Goal: reduce re-entry between WFX and AD | USER-CONFIRMED OBJECTIVE | User (project requester) | Objective stated before 2026-12-02 | Keep as main scope |
| D02 | Prioritise canonical order + Excel preparation before production API | PROPOSED | PPJ business + IT (TBD) | - | Business / IT confirm sequencing |
| D03 | WFX is PO authority; approved CMS version is garment-quantity authority | PROPOSED | TBD | - | Confirm with owners |
| D04 | Quantity basis T / U / V / Y and allocation group | OPEN P0 | MER / PUR (TBD) | - | Approve per case (P0-02, P0-03) |
| D05 | Mapping D14 / D21, OC ranges, Indent, CPOF / LOT | OPEN P0 | MER / PUR (TBD) | - | Collect real bridge (P0-04, P0-05) |
| D06 | AD templates for the two product codes | OPEN P0 | AD (TBD) | - | AD supplies form / schema (P0-06, P0-07) |
| D07 | Consumption / allowance / MOQ / UOM | OPEN P0 | PUR + AD (TBD) | - | BOM + vendor rule approval (P0-09) |
| D08 | TPP and final printing specs | OPEN P0 | MER / brand (TBD) | - | Confirm (P0-08) |
| D09 | WFX PO data, approved trigger, AD writeback | OPEN P0 | WFX owner (TBD) | - | Technical workshop (P0-10, P0-16) |
| D10 | AD API / EDI, permission, sandbox, cost | OPEN P0 | AD IT (TBD) | - | Technical workshop (P0-15, P0-17) |
| D11 | Dates, master data, product grouping, approval roles | OPEN P0 | PPJ + AD (TBD) | - | Validate with users / vendor (P0-11 to P0-13) |
| D12 | Tool stack, schedule, budget, SLA | OPEN | PPJ IT + business (TBD) | - | Estimate after Gate A |

## Registration decisions taken during the vault update (2026-12-02)

| ID | Decision | Status | Rationale |
| --- | --- | --- | --- |
| REG-01 | Canonical code `PUR_AveryOrderAutomation_v1.0.0`, Primary Domain Sourcing / Purchasing; source ID `PPJ_AVERY_ORDER_AUTOMATION` and proposed folder `MER_AVERY_Order_Automation_v1.0` kept as aliases | PROPOSED - owner to confirm | Domain model: Purchasing covers purchasing transactions; SOW makes PUR accountable for quantity basis, templates and order release; naming standard requires `<DEPT>_<APPLICATION>_v<MAJOR>.<MINOR>.<PATCH>`. If the owner decides MER owns it, rename with `--approve-rename` |
| REG-02 | Delivery position INTERNAL DEVELOPMENT / ANALYSIS, status Active | PROPOSED | Equivalent of "Discovery / Requirements Analysis"; PPJ would build the solution; AD / WFX are counterparties |
| REG-03 | Raw CMS / AD workbooks not copied into the synced vault | APPLIED (reversible) | Not every synced device is confirmed as authorized to hold customer / supplier / PO data |

Portfolio-level record: [[DEC-20261202-REGISTER-PUR-AveryOrderAutomation]].

## Open questions

The full question set (Q01-Q24 and audience questions) lives in [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Discovery_Questionnaires|Discovery Questionnaires]]. P0 questions still unanswered: Q01-Q19, Q21, Q22.
