---
type: "use_cases"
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
# Use Cases (SOW section 12)

| ID | Name | WS | Actor | Requirements |
| --- | --- | --- | --- | --- |
| UC-01 | Import and prepare request | WS1 | MER / PUR operator | FR-01 to FR-04 |
| UC-02 | Review quantity and printing content | WS1 | PUR / MER authorized reviewer | FR-05 to FR-07, FR-10, FR-12 |
| UC-03 | Generate vendor order package | WS1 | PUR | FR-08, FR-09, FR-11, FR-13, FR-14 |
| UC-04 | Submit approved PO via authorized B2B channel | WS2, conditional | Authorized PPJ user / integration service | FR-15 to FR-17 |
| UC-05 | Change, cancel and reconciliation | WS1 + WS2 | PUR / AD CS / authorized IT support | FR-13, FR-17 |

## UC-01 Import and prepare request

- Precondition: access to the request, the CMS file and the case record.
- Trigger: user uploads or selects the file / request from an approved source.
- Main flow: store source revision -> parse blocks -> show PID / size / DPCI and quantity candidates -> capture email metadata and product instructions -> match -> validation report.
- Alternative: CMS missing, several candidate matches, unknown schema -> keep as draft; ask for the missing data or the right mapping.
- Postcondition: normalized draft with source lineage; nothing sent to AD.
- Acceptance: 36 detail rows from the sample; no loss of `00`, leading zeros or raw OC notation.

## UC-02 Review quantity and printing content

- Precondition: normalized draft.
- Main flow: confirm version, allocation, WFX PO reference, product profile -> calculate quantity by approved rule -> check print content -> reconcile totals -> approve or reject.
- Exceptions: missing TPP, unverified retail size, missing factory master, quantity discrepancy, unsuitable template -> approval / release blocked.
- Postcondition: reviewed draft with approval bound to its hash; any edit creates a new revision and invalidates approval.
- Acceptance: same sources + rule version give the same result; user sees raw and derived quantities.

## UC-03 Generate vendor order package (WS1)

- Precondition: correct template confirmed; draft passes validation.
- Main flow: copy approved template -> fill permitted cells -> check formulas, validations, layout -> export file + manifest -> user reviews and approves dispatch.
- Exception: template does not support many rows or the product -> hold; split only under an approved rule. Without the right template, only an internal review report is produced.
- Postcondition: generated file. `DISPATCHED` only with evidence of sending; `ACKNOWLEDGED` only with an AD response.
- Acceptance: no sample contamination; Excel opens without repair warnings; correct cells / schema; totals computed by Excel and reconciled.

## UC-04 Submit approved PO via authorized B2B channel (WS2, conditional)

- Precondition: vendor authorization, sandbox / approved environment, validated payload, WFX-approved PO, approval and duplicate guard.
- Trigger: user release or an approved WFX event.
- Main flow: revalidate revision -> create submission record -> send via approved adapter -> store technical result -> process AD business acknowledgement -> link AD reference -> update WFX if supported.
- Exception: transport timeout / unknown outcome -> query or reconcile; no blind retry. AD rejection -> store error code / message, return to review; payload change needs re-approval.
- Postcondition: accepted / rejected / pending / unknown recorded with evidence; HTTP success is never treated as order acceptance.
- Acceptance: send / retry tests create no duplicates; correlation and data reconciliation pass.

## UC-05 Change, cancel and reconciliation

- MVP scope: detect PO revision after approval, hold any new send, reconcile manually. No automatic change or cancel of AD orders.
- If AD has already accepted: the user works with AD CS under vendor policy; change request and outcome are recorded.
- Change / cancel APIs, if ever added, need their own rules, permissions, lifecycle and scope approval.
