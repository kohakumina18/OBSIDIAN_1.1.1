---
type: "risks_issues"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "OBSERVED"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Risks and Issues

Probabilities are not estimated (no evidence). Severity follows the SOW priority. Owners are TBD.

## Risk register (SOW 21, IDs added in SOW order)

| ID | Cause | Risk event | Business impact | Severity | Mitigation | Trigger | Owner | Status | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | Supplied form is a care / main / COO label form | Template unsuitable for Matchbook / RFID | Wrong content, vendor rejection | P0 | AD confirms schema and completed sample | Export attempted without approved template | TBD | OPEN | SRC-03 |
| R02 | Three quantity versions | Wrong quantity basis | Over / under-order | P0 | Approved basis, version-specific allocation, reconciliation | Basis not recorded before release | TBD | OPEN | SRC-02 |
| R03 | Same PID on D14 and D21 | Double counting | Over-order | P0 | Allocation bridge; hold ambiguous match | One PID matched to several lines | TBD | OPEN | SRC-01 |
| R04 | TPP and print content missing | Wrong printed product | Rework, reprint | P0 | Mandatory review; no inferred content | Copy 5 empty | TBD | OPEN | SRC-01 |
| R05 | AD API not available for account / product / region | Full integration not reachable | WS2 objective not met | P0 | WS1 independent; evaluate file / EDI | Negative AD answer | TBD | OPEN | SOW |
| R06 | WFX writeback not allowed | Status fragmented across systems | Manual reconciliation remains | Medium | External reference tracking; supported import | Negative WFX answer | TBD | OPEN | SOW |
| R07 | Ambiguous AD responses / duplicates | Duplicate real order | Cost, stock, customer impact | High | Idempotency, status query, manual reconciliation | Timeout / UNKNOWN state | TBD | OPEN | SOW |
| R08 | AD template version changes | Export breaks | Rejections, delays | Medium | Template registry, version pinning, regression tests | New form received | TBD | OPEN | SOW |
| R09 | Confidential data shared beyond authority | Compliance issue | Legal / customer trust | High | Access control, retention, authorized recipients; raw files kept out of synced vault | Raw data in shared location | TBD | OPEN | SOW, NFR-02 |
| R10 | Approval process unclear | Unauthorized order | Financial / commitment risk | High | Role matrix and signed release policy | Release without named approver | TBD | OPEN | SOW |

## Critical blockers (active issues)

| ID | Blocker | Blocks | Linked risk | Task | Workstream |
| --- | --- | --- | --- | --- | --- |
| B01 | Correct Matchbook and RFID templates unavailable | Vendor-ready Excel (FR-09, FR-11) | R01, R08 | P0-06, P0-07 | WS1 |
| B02 | Approved quantity version unknown | FR-05, release | R02 | P0-02, P0-03 | WS1 |
| B03 | OC / Indent / Dept allocation not confirmed | FR-04 | R03 | P0-04, P0-05 | WS1 |
| B04 | TPP and final printing content missing | FR-07 | R04 | P0-08 | WS1 |
| B05 | Consumption, allowance, MOQ and UOM unknown | FR-06 | R02 | P0-09 | WS1 |
| B06 | Matching WFX PO data unavailable | FR-08, FR-15 | R03 | P0-10 | WS1 / WS2 |
| B07 | WFX outbound / writeback capability not verified | FR-15, FR-17 | R06 | P0-16, P0-17 | WS2 |
| B08 | Avery API / EDI capability not verified | FR-16 | R05 | P0-15, P0-17 | WS2 |
| B09 | Factory, ship-to, bill-to and date rules unresolved | FR-08 | R01 | P0-11, P0-12 | WS1 |
| B10 | Approval authority and operational ownership unresolved | FR-10, FR-12, Gate A | R10 | P0-13 | WS1 + WS2 |

## External dependencies and evidence requests

Kept in [[PUR_AveryOrderAutomation_v1.0.0/10_Governance/Dependencies|Dependencies]].

## Issue history

Append-only. 2026-12-02: register created from SOW v0.1; all items OPEN.
