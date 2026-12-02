---
type: "milestones"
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
# Milestones and Acceptance Gates

All gates are PENDING. Creating documentation does not pass a gate.

| Gate | Name | State | Owner | Target |
| --- | --- | --- | --- | --- |
| A | Discovery complete | PENDING | TBD | TBD |
| B | WS1 UAT pass | PENDING | TBD | TBD |
| C | WS2 POC pass | PENDING | TBD | TBD |
| D | Production release | PENDING | TBD | TBD |

## Gate A - Discovery complete

| Criterion | Linked work | State |
| --- | --- | --- |
| Confirmed workflow (real order walkthrough) | P0-01 | PENDING |
| Approved quantity basis | P0-02 | PENDING |
| Approved allocation (LOT / CPOF, D14 / D21, OC / Indent) | P0-03, P0-04, P0-05 | PENDING |
| Correct templates for UT27_06A02 and UT27_50A01 | P0-06, P0-07 | PENDING |
| Confirmed product rules (TPP, content, consumption, MOQ, UOM) | P0-08, P0-09 | PENDING |
| Matching WFX PO sample | P0-10 | PENDING |
| Identified business owner | P0-13 | PENDING |

## Gate B - WS1 UAT pass

| Criterion | State |
| --- | --- |
| Applicable P0 tests passed (TC-01 to TC-16, TC-20 as applicable) | PENDING |
| Valid source reconciliation (100% of approved test scope, proposed threshold) | PENDING |
| Correct product-specific output | PENDING |
| Required field completeness (filled or blocked) | PENDING |
| No identifier loss | PENDING |
| No duplicate order (0, proposed threshold) | PENDING |
| Approved human review | PENDING |
| Vendor format confirmation for test scope | PENDING |

## Gate C - WS2 POC pass

| Criterion | State |
| --- | --- |
| Officially authorized integration | PENDING |
| Confirmed message contract | PENDING |
| Approved test environment | PENDING |
| Successful order acknowledgement (TC-17) | PENDING |
| Rejected-order scenario | PENDING |
| Timeout and retry scenario (TC-18) | PENDING |
| Idempotency controls | PENDING |
| Reconciliation evidence, incl. writeback failure (TC-19) | PENDING |

No real purchase order is used in a POC unless separately approved.

## Gate D - Production release

| Criterion | State |
| --- | --- |
| Business sign-off | PENDING |
| Appropriate vendor sign-off | PENDING |
| IT security review | PENDING |
| Access control (TC-20) | PENDING |
| Monitoring | PENDING |
| SOP | PENDING |
| Support owner | PENDING |
| Recovery plan | PENDING |

A successful demo does not move the project to production.

## Evidence Basis

- SOW v0.1 section 16.2; execution prompt section 25
- Detailed test mapping: [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Acceptance_Criteria|Acceptance Criteria]]
