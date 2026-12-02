---
type: "uat_cases"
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
# Test Catalogue

TC-01 to TC-20 are kept from SOW v0.1 section 16.1. TC-21 to TC-24 are PROPOSED additions (2026-12-02) that close traceability gaps; they are not in the SOW. No application exists, so every execution status is NOT RUN. Test vectors in the sources are not passed tests.

| ID | Scenario | WS | Preconditions | Input | Expected result | Req | Rule | Priority | Evidence | Actual | Status | Defect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC-01 | Import the supplied CMS file | WS1 | Parser built | CMS sample | 2 CMS blocks, 36 valid detail rows, 18 / 18 sizes; total rows not counted | FR-01 | BR-01 | P0 | Test log | - | NOT RUN | - |
| TC-02 | Preserve identifiers | WS1 | Parser built | CMS sample | KLG3MM size 00 has DPCI 014196427, UPC 822826475295; size 0 has a different DPCI | FR-03 | BR-02, BR-03 | P0 | Output dump | - | NOT RUN | - |
| TC-03 | Reconcile quantity | WS1 | Parser built | CMS sample | T = 109,121; U = 109,260; V = Y = 109,193 on full 2-block scope | FR-05 | BR-05 | P0 | Reconciliation report | - | NOT RUN | - |
| TC-04 | Compare allocation versions | WS1 | Parser built | CMS sample | KLG3MM A = 50,177 / B = 50,166; L03XPL A = 59,016 / B = 59,094; never summed | FR-05 | BR-06 | P0 | Report | - | NOT RUN | - |
| TC-05 | Duplicate allocation risk | WS1 | Request lines captured | R01 / R02 same PID, no bridge | Blocked; 50,177 not copied to both lines | FR-04 | BR-07 | P0 | Validation result | - | NOT RUN | - |
| TC-06 | Conditional retail print | WS1 | Product profile RFID | CMS sample + RFID rule | Per PID: 8 sizes in 2-16 print $28.00; 10 other sizes blank, rows kept | FR-07 | BR-10 | P0 | Draft output | - | NOT RUN | - |
| TC-07 | V-scenario reconciliation | WS1 | V selected for test only | CMS sample | Retail-bearing 105,071 and blank-retail 4,122; test only, not order qty | FR-06, FR-07 | BR-10, BR-12 | P0 | Report | - | NOT RUN | - |
| TC-08 | Missing TPP | WS1 | Matchbook profile | Request without TPP | Copy 5 unresolved -> release blocked | FR-07 | BR-09 | P0 | Validation result | - | NOT RUN | - |
| TC-09 | Wrong template | WS1 | Template registry | Matchbook / RFID into unconfirmed care-label form | Vendor export blocked | FR-09 | BR-08, BR-20 | P0 | Validation result | - | NOT RUN | - |
| TC-10 | Sample default contamination | WS1 | Template loaded | AD form with MR865X example | MR865X / TA05_05A1T-9N / 15,955 absent from new order unless validly selected and approved | FR-08 | BR-19 | P0 | Output diff | - | NOT RUN | - |
| TC-11 | DPCI template validation | WS1 | Approved form, E25 = Yes | Draft lines | A / C / E lengths correct; G concatenation correct; N47 sum correct | FR-11 | BR-02, BR-14, BR-16 | P0 | Excel check | - | NOT RUN | - |
| TC-12 | Template preservation | WS1 | Approved template | Generated file | Hidden LOV, named range, dropdowns, merged layout, notes / formulas kept; opens without error | FR-11 | BR-14 | P0 | Excel check | - | NOT RUN | - |
| TC-13 | Unknown date semantics | WS1 | Request captured | 11-Dec without year; unclear FRD / Set date | Flagged; not turned into ship date | FR-08 | BR-13 | P0 | Validation result | - | NOT RUN | - |
| TC-14 | Missing factory mapping | WS1 | Master data step | Factory PPLA | PPLA not used as F + 8-digit ID | FR-08 | BR-15 | P0 | Validation result | - | NOT RUN | - |
| TC-15 | Changed revision | WS1 | Approved draft | Edit source / quantity / print after approval | Approval invalid; no dispatch | FR-10, FR-12, FR-13 | BR-17 | P0 | Audit log | - | NOT RUN | - |
| TC-16 | Duplicate import vs order | WS1 | Imported once | Same file imported again | Recognised as revision / duplicate; no extra commercial order | FR-13 | BR-17, BR-18 | P0 | Audit log | - | NOT RUN | - |
| TC-17 | AD accepted / rejected in sandbox | WS2 | Authorized test environment | Approved payload | Correct acknowledgement / reference; acceptance distinct from transport success | FR-16 | BR-18 | P0 WS2 | Vendor response | - | NOT RUN | - |
| TC-18 | Timeout after sending | WS2 | Authorized test environment | Simulated timeout | State UNKNOWN; query / reconcile before retry; no duplicate | FR-16 | BR-18 | P0 WS2 | Log | - | NOT RUN | - |
| TC-19 | AD accepts but WFX writeback fails | WS2 | Writeback supported | Simulated writeback failure | AD acceptance recorded; exception raised; writeback retried separately | FR-17 | BR-18 | P0 WS2 | Log | - | NOT RUN | - |
| TC-20 | Unauthorized access | WS1 + WS2 | Roles configured | User without release right | Cannot send; audit event available | FR-12, NFR-01 | BR-17 | P0 | Audit log | - | NOT RUN | - |
| TC-21 | WFX approved PO retrieval (PROPOSED) | WS2 | Vendor-confirmed WFX access | Matching PO for the test case | Exact PO and lines retrieved; mapped to request lines without inference | FR-15 | BR-07 | P0 WS2 | Retrieval log | - | NOT RUN | - |
| TC-22 | Manual dispatch is not acceptance (PROPOSED) | WS1 | Generated file | Record dispatch without AD response | State DISPATCHED / PENDING_AD, never ACKNOWLEDGED | FR-14 | BR-18 | P0 | State log | - | NOT RUN | - |
| TC-23 | Wash / Ven Style mismatch held (PROPOSED) | WS1 | Parser built | L03XPL Ven Style `UTPPJSRING27_70` vs Wash `UTPPJSPRING27_70` | Flagged for review; raw kept; no fuzzy auto-match | FR-04 | BR-04 | P0 | Validation result | - | NOT RUN | - |
| TC-24 | Print instructions kept verbatim (PROPOSED) | WS1 | Request captured | "without string", "20% Recycle cotton", "inseam 5" | Output text identical to approved instruction; no rewrite | FR-02, FR-07 | BR-11 | P0 | Output diff | - | NOT RUN | - |

## Read-only source reconciliation (recorded separately, not UAT)

On 2026-12-02 the two workbooks were checked read-only with a local script. The source figures behind TC-01 to TC-04, TC-06, TC-07 and TC-10 match the SOW (blocks, 36 rows, size list, DPCI / UPC for size 00, T / U / V / Y totals, retail split, AD sample values). This confirms the test data, not any application. Details: [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Source_Inventory|Data Source Inventory section 4]].
