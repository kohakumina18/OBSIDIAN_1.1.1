---
type: "uat_plan"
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
# Test and UAT Plan

Status: not started. No build exists. Test dates, testers and environment are TBD.

| Level | Scope | Entry criteria | Exit criteria | Tests |
| --- | --- | --- | --- | --- |
| Prototype test (P1) | Parser, normalization, reconciliation on the sample | Prototype scope agreed (P0-14) | TC-01 to TC-05, TC-23 pass on the sample | Dataset tests |
| WS1 system test (P2) | Rules, print fields, template filling, approval, audit | Gate A passed; approved templates | All WS1 P0 tests pass | TC-01 to TC-16, TC-20, TC-22 to TC-24 |
| WS1 UAT (Gate B) | MER / PUR users on approved scope; AD format confirmation | System test passed | Gate B criteria | Same, executed by users with evidence |
| WS2 POC (Gate C) | Authorized test environment only | P3 complete; vendor agreement | Gate C criteria | TC-17 to TC-19, TC-21 |
| Production readiness (Gate D) | Security, monitoring, SOP, support, recovery | Gate B (and C if WS2) | Gate D criteria | TC-20 + reviews |

Rules:

- Test data: anonymize where possible; real purchase orders are not used in POC without approval.
- Each executed test records actual result, evidence link and defect reference in [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/UAT_Cases|UAT Cases]].
- A spreadsheet reconciliation is not application UAT.

Related: [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Acceptance_Criteria|Acceptance Criteria]] · [[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/Defect_Log|Defect Log]]
