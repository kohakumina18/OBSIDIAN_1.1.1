---
type: "acceptance_criteria"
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
# Acceptance Criteria

Gate definitions and current state: [[PUR_AveryOrderAutomation_v1.0.0/01_Management/Milestones|Milestones and Gates]] (single source; all PENDING).

## Tests required per gate

| Gate | Tests that must pass (or criteria) | Business sign-off |
| --- | --- | --- |
| A - Discovery complete | No software test. Evidence: walkthrough, approved quantity / allocation, templates, product rules, matching WFX PO, named owner | Business owner |
| B - WS1 UAT pass | TC-01 to TC-16, TC-20, TC-22, TC-23, TC-24 as applicable to the approved scope | MER / PUR users; AD confirms format for test scope |
| C - WS2 POC pass | TC-17, TC-18, TC-19, TC-21 in an authorized test environment | PPJ IT + AD + WFX |
| D - Production release | Gate B (and Gate C if WS2 goes live), security review, access control, monitoring, SOP, support owner, recovery plan | Business owner, vendor, IT security |

## Proposed UAT thresholds (not achieved KPIs)

- 100% of approved-scope quantity reconciliation.
- 100% of required fields filled or blocked when missing, in the test set.
- 100% required traceability in the approved test scope.
- 0 duplicate commercial orders.
- No identifier loss (DPCI leading zeros, size 00, UPC / TCIN).

## What does not count as acceptance

- Documents in this workspace.
- The read-only spreadsheet reconciliation of 2026-12-02 (source check, not application UAT).
- A demo, a verbal statement, or an HTTP success response.
