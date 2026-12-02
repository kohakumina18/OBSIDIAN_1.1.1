---
type: "functional_requirements"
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
# Functional and Non-functional Requirements

IDs FR-01 to FR-19 and NFR-01 to NFR-09 are kept from SOW v0.1 sections 9 and 14. P0 is mandatory within its workstream; P1 is expansion. All are PROPOSED, not vendor commitments. Source reference for every row: SOW v0.1. Traceability to tasks and tests: [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Quality_and_Traceability|RTM]].

## Functional requirements

| ID | WS | Requirement | Business rationale | Priority | Evidence | Dependencies | Acceptance criteria | Rules | Tests | Tasks | Open questions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | WS1 | Import CMS and detect multiple blocks / header / total | CMS is block-structured, not flat | P0 | PROPOSED on OBSERVED structure | CMS sample | Reads 2 blocks / 36 detail rows; total rows not counted | BR-01 | TC-01 | P0-14 | - |
| FR-02 | WS1 | Capture MER request lines and product instructions | Request is the only source of print rules and OC / Indent | P0 | PROPOSED | Request format (MER-01) | Keeps 4 lines, 2 product codes, copy / retail rules, source trace | BR-09, BR-10, BR-11 | TC-06, TC-08, TC-24 (proposed) | P0-01, P0-05 | Q05, Q08, Q09 |
| FR-03 | WS1 | Normalize code / size / whitespace without losing raw | Leading zeros and size 00 drive DPCI and content | P0 | PROPOSED | - | 00 differs from 0; DPCI full 9 digits | BR-02, BR-03 | TC-02 | P0-14 | - |
| FR-04 | WS1 | Controlled PID / wash / OC / Indent matching | One PID spans several Dept / OC / Indent | P0 | PROPOSED | Allocation bridge | No allocation on ambiguous match; no D14 / D21 duplication | BR-04, BR-07 | TC-05, TC-23 (proposed) | P0-04, P0-05 | Q03, Q04, Q05 |
| FR-05 | WS1 | Select approved quantity version and allocation | Three versions and two allocation groups exist | P0 | PROPOSED | Owner decision D04 | One basis per scope; reconciliation pass | BR-05, BR-06 | TC-03, TC-04 | P0-02, P0-03, P0-14 | Q02, Q03 |
| FR-06 | WS1 | Apply product-specific quantity rule | Trim qty is not garment qty | P0 | PROPOSED | D07 | Rule / version / UOM / MOQ / allowance / rounding approved | BR-12 | TC-07 (vector only) | P0-09 | Q06, Q07 |
| FR-07 | WS1 | Build product-specific printing fields | Retail and copy lines vary by size and product | P0 | PROPOSED | TPP, D08 | RFID blank retail on the right sizes; Matchbook copies and TPP complete | BR-09, BR-10, BR-11 | TC-06, TC-07, TC-08 | P0-08 | Q08, Q09, MER-06 |
| FR-08 | WS1 | Resolve ship-to / bill-to / brand / factory master | Sample defaults belong to another order | P0 | PROPOSED | Master data | No unapproved sample defaults | BR-13, BR-15, BR-19 | TC-10, TC-13, TC-14 | P0-11, P0-12 | Q12, Q13 |
| FR-09 | WS1 | Select the right AD template by product | Matchbook and RFID need their own template | P0 | PROPOSED | D06 | Unknown product-template mapping blocks release | BR-08, BR-20 | TC-09 | P0-06, P0-07 | Q10, Q11 |
| FR-10 | WS1 | Preview and review before export / release | Human control before commitment | P0 | PROPOSED | Roles (D11) | Shows source, diff, warnings, blocking issues | BR-17 | TC-15 | P0-13 | Q14 |
| FR-11 | WS1 | Generate Excel draft preserving required layout | Vendor form must open and validate | P0 | PROPOSED | Approved template | Formulas, merged cells, validations, hidden LOV, fixed / variable fields kept | BR-14, BR-16 | TC-11, TC-12 | P0-06, P0-07 | - |
| FR-12 | WS1 | Version drafts, approval and audit trail | Traceability and accountability | P0 | PROPOSED | - | Hash, timestamp, actor, template / rule version, source row trace | BR-17 | TC-15, TC-20 | P0-13 | - |
| FR-13 | WS1 | Detect duplicate request / order and change after approval | Avoid double orders and stale approvals | P0 | PROPOSED | - | Duplicate held; changed data invalidates approval | BR-17, BR-18 | TC-15, TC-16 | P0-14 | - |
| FR-14 | WS1 | Record manual dispatch and AD confirmation | Exported file is not an accepted order | P0 | PROPOSED | AD response format (Q17) | Never marked accepted only because a file was exported | BR-18 | TC-22 (proposed) | P0-01 | Q17 |
| FR-15 | WS2 | Retrieve approved WFX PO / export | PO is the commercial authority | P0 WS2 | PROPOSED | WFX capability (D09) | Vendor-confirmed access; exact PO mapping | BR-07 | TC-21 (proposed) | P0-10, P0-16 | Q18 |
| FR-16 | WS2 | Send approved payload to AD and record response | Electronic exchange goal | P0 WS2 | PROPOSED | AD capability (D10) | Accepted / rejected / pending / unknown kept distinct | BR-18 | TC-17, TC-18 | P0-15, P0-17 | Q16, Q17, Q21 |
| FR-17 | WS2 | Store AD reference and reconcile with WFX | Close the loop PO <-> AD order | P0 WS2 | PROPOSED | WFX writeback (D09) | Links right PO, line refs, quantity, status | BR-18 | TC-19 | P0-16, P0-17 | Q18 |
| FR-18 | WS2 | Update order progress | Visibility after order | P1 WS2 | PROPOSED | Supported status feed | Only if AD / WFX provide a supported feed | - | none yet | none (expansion) | ADIT-04 |
| FR-19 | WS1 | Exception dashboard / metrics | Manage pending, rejected, duplicate, overdue | P1 | PROPOSED | Exception data | Pending review, rejected, duplicate, overdue visible | - | none yet | none yet | - |

## Non-functional requirements

| ID | Requirement | Proposed acceptance | Verification |
| --- | --- | --- | --- |
| NFR-01 | Security and least privilege | Upload / review / release / admin roles separated per PPJ policy; credentials stored securely; tokens never logged | TC-20; Gate D security review |
| NFR-02 | Data confidentiality | Scoped data / file access; approved retention and vendor transfer policy; anonymized samples where suitable; no external AI processing without approval | Policy review; Gate D |
| NFR-03 | Auditability | Every output field traced to source / rule / user; actor, version, time, approval, error logged | TC-15, TC-20 |
| NFR-04 | Data integrity | Text IDs, formulas, required layout preserved; deterministic reconciliation | TC-02, TC-11, TC-12 |
| NFR-05 | Reliability | Restart / retry never creates duplicates; ambiguous orders quarantined | TC-16, TC-18 |
| NFR-06 | Maintainability | Product profiles / templates / rules versioned; regression on form change | TC-12 |
| NFR-07 | Performance | Measure processing time on the 36-row sample and real workload; SLA after baseline | Measurement |
| NFR-08 | Recovery | Backup of source / draft / log; rollback of rule / template version; commercial orders never "rolled back" by deleting local state | Gate D recovery plan |
| NFR-09 | Human control | Release blocked when mandatory fields missing or approval invalid; draft edits require a reason | TC-08, TC-15, TC-20 |

No additional FR or NFR was created during this vault update.
