---
type: "process_gaps"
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
# Process Gaps, Fit-Gap and Exception Handling

## Fit-gap (sources vs what an order needs)

| Need | Available today | Gap | Closes via |
| --- | --- | --- | --- |
| Size-level identifiers (DPCI, TCIN, UPC, size) | CMS, OBSERVED | None for the sample; format check vs AD pending | BR-02, BR-03 |
| Approved garment quantity | Three candidate versions | Authority not chosen | P0-02, P0-03 |
| Allocation to R01-R04 | Email lines; CMS Dept 014 only | No bridge LOT / CPOF <-> OC / Indent <-> Dept | P0-04, P0-05 |
| Trim quantity | None | Consumption, allowance, MOQ, UOM, rounding unknown | P0-09 |
| Matchbook print content | Copies 1-4, 6 | Copy 5 TPP missing; "inseam 5" unclear | P0-08 |
| RFID print content | Retail rule by size | Brand confirmation of blank-retail sizes | P0-08, Q09 |
| Vendor template | Care / main / COO label form (2022.05.26) | No form for UT27_06A02 / UT27_50A01 | P0-06, P0-07 |
| PO reference, ship-to, bill-to, VMM Factory ID | Sample values of another order | No approved master; no matching WFX PO | P0-10, P0-11 |
| Dates | Raw "6.1", "06/10/26", "11-Dec" | Meaning and format | P0-12 |
| Approval | None documented | Roles unknown | P0-13 |
| Electronic exchange | None verified | API / EDI / file capability | P0-15 to P0-17 |

## Exception handling (SOW 15)

| Exception | Detection | Action / proposed owner |
| --- | --- | --- |
| Missing / invalid source | Wrong workbook structure, required header absent | Hold import; MER / PUR provide the right version |
| PID / wash conflict | Column K vs O, or email mismatch | MER verifies; keep raw, no silent fix |
| Missing OC / Indent allocation | One PID matches several request lines | PUR / MER confirm bridge and allocated quantity |
| Quantity version conflict | T / U / V / Y or matrix mismatch | PUR / MER confirm basis; block release |
| Invalid identifiers | DPCI length / mismatch, size lost | Source owner fixes; rerun validation |
| Missing TPP / print spec | Copy 5 unresolved or no approved artwork | MER / brand supply |
| Product template unavailable | UT27 code without approved schema | AD CS / IT supply template; internal draft only |
| Row limit exceeded | More rows than the template supports | AD confirms split; parent batch reconciliation |
| Missing master data | VMM ID, ship-to, bill-to not approved | PPJ master owner + AD |
| Duplicate / submission unknown | Same transaction already sent, or timeout | Hold; reconcile with AD before retry |
| AD rejected | Business acknowledgement = rejected | PUR resolves cause; re-approval before resubmit |
| WFX update failed | AD accepted but writeback failed | IT reconciles; never resend the AD order to fix local status |

Diagram of the review loop: DGM-09 in [[PUR_AveryOrderAutomation_v1.0.0/03_Process/TO_BE_Process|TO-BE Process]].
