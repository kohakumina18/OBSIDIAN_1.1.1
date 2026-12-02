---
type: "data_spec"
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
# Data Specification

Covers: CMS data analysis and dictionary, AD template analysis, data mapping, canonical order model, logical ERD and source-of-truth matrix.

No WFX table or field, no AD API field or endpoint, and no AD schema is verified. WFX and DWH are not interchangeable; DWH is mentioned only as a possible data-access layer pending explicit confirmation, and no DWH integration is in scope.

## 1. Source flow

```text
MER email / request  +  CMS Excel  +  verified WFX PO data  +  approved product specifications  +  approved AD template
        -> Canonical Order Request -> Business rules and validation -> Human review -> Approved output package
        -> Excel / authorized API / EDI -> Avery order acknowledgement -> WFX reconciliation (if supported)
```

## 2. Value states

Every field value carries one state: `raw` (as in source), `normalized` (format-cleaned, raw kept), `derived` (calculated), `user_confirmed`, `approved`, `unresolved`, `ai_extracted` (optional; must carry source evidence, confidence or `unknown_confidence`, and human review). `intentional_blank` (e.g. blank retail) is different from `missing`.

## 3. CMS data analysis (SRC-02)

| Attribute | Block 1 | Block 2 |
| --- | --- | --- |
| Block heading | A9: CMS 20000011922_PID-KLG3MM_AD188 | A42: CMS 20000011924_PID-L03XPL_AD189 |
| CMS ID | 20000011922 | 20000011924 |
| PID | KLG3MM | L03XPL |
| GMS Style | 014-19-35-AD188 | 014-19-35-AD189 |
| Header row / detail rows / total row | 10 / 11-28 / 29 | 43 / 44-61 / 62 |
| Wash Name (O) | UTPPJSPRING27_40 (trailing space in file) | UTPPJSPRING27_70 |
| Colour in CMS / PO; in hangtag | Blue; Light wash | Blue; Medium Wash |
| Factory | PPLA | PPLA |
| DPCI range | 014196427-014196444 | 014196391-014196408 |
| Retail (R) | 28 on every detail row | 28 on every detail row |
| Rows / distinct DPCI / distinct UPC | 18 / 18 / 18 | 18 / 18 / 18 |
| Metadata rows | CPOF 5, LOT 6, PO/SW 7-8, PDC 9 | CPOF 38, LOT 39, PO/SW 40-41, PDC 42 |
| Allocation groups | A = Z:AF (sums to V); B = Z + AH:AM (sums to U) | A = Z:AG (sums to V); B = Z:AE + AI:AJ (sums to U) |

Both blocks have Dept 014, Class 19, Sub 35, while the email has D14 and D21, so CMS Dept is not a key for allocating to the four request lines. L03XPL Ven Style `L03XPL_UTPPJSRING27_70` differs from Wash Name `UTPPJSPRING27_70`: keep raw, flag, use a business-confirmed mapping. PDC (Projected DC Availability, per comments Y9 / Y42) dates run 10/04/2027 to 03/07/2027 and are not PLHT or AD ship dates. PO / SW rows give no complete PO / SW mapping; there is no confirmed LOT / CPOF <-> OC / Indent bridge.

### CMS column dictionary

| Col | Source field | Role / proposed handling |
| --- | --- | --- |
| A | Description | Line description; never replaces identifiers |
| B | Dept | 3-digit string, keep leading zero |
| C | Cl | Class, 2-digit string |
| D | Sub | Subclass; not part of the form DPCI formula |
| E | Item # | 4-digit string |
| F | DPCI | 9-digit code; formula cells with cached values |
| G | DPCI | Hyphenated (e.g. 014-19-6427); cross-check |
| H | TCIN | Target product ID; text |
| I | UPC | Barcode ID; text; format check per AD |
| J | Item Type | EXTI / XOVR in sample; meaning to verify |
| K | Ven Style | Vendor style; do not split on one assumption |
| L | GMS Style | Style reference |
| M | GMS Color in CMS/PO | Colour in CMS / PO |
| N | Color in Hangtag | Colour shown on hangtag |
| O | Wash Name | Wash reference; normalize whitespace for matching |
| P | Factory | PPLA; not the Target VMM Factory ID |
| Q | Presentation Actual | Folded / Ecom or Hanging in sample |
| R | Retail | 28; retail print rule still comes from the approved MER request |
| S | Size | Text enumeration; 00 and 0 are different |
| T | PCMS on PCN/APEX | Quantity candidate; authority TBD |
| U | CMS | Quantity candidate |
| V | CMS 11.09 | Quantity candidate; header name does not prove approval |
| W | +/- PCMS/CMS | T - U in sample; not an order quantity |
| X | Case pack | e.g. 18/18, 18/1; not an AD pack rule |
| Y | OTB wk / Total unit OTB wk | Allocation total, equals V in sample |
| Z onward | LOT / CPOF / PDC allocation | Wide matrix; groups differ by block; parse by block / header |

## 4. AD template analysis (SRC-03)

Workbook sheets: `Note` (instructions for woven / printed / heat-transfer labels, DPCI, factory ID, wash tests, care instructions); `standard label order form` (title TARGET WOVEN / PRINTED / HEAT TRANSFER LABEL ORDER FORM; order header, label types, Part I DPCI / size / qty, Part II variable printing information); `LOV` (hidden; FM PROMPT / NEW DESIGN CARD FIELD NAME dropdown list, named range FIT). Form shows "updated on: 2022.05.26"; this does not confirm AD still uses this version.

Sample contents that must never be reused: PID MR865X, Target Dept D14, care label TA05_05A1T-9N, Total Order Qty 15,955 (L21), E25 = No, no Part I detail, N47 = 0.

P0 blocker (B01): the request needs UT27_06A02 (Matchbook) and UT27_50A01 (RFID Hangtag), but the form is a main / COO / care label form. Matchbook is not mapped to MAIN LABEL, and RFID is not mapped to CARE LABEL, just because cells are empty.

### AD Note rules

| ID | Source rule | Applies to |
| --- | --- | --- |
| AD-N01 | Complete DPCI information: retailer Target, DPCI, Target VMM Factory ID, manufacturing date code; final layout subject to artwork / sample approval | DPCI scope of the form |
| AD-N02 | DPCI = Dept 3 + Class 2 + Item 4 digits, 9 digits, no spaces, keep leading zeros | DPCI quality |
| AD-N03 | VMM Factory ID = F + 8 digits, no spaces, leading zeros if needed | Never substitute PPLA |
| AD-N04 | Children's wear: WASH BEFORE WEAR first care line, except special-occasion dresses / suiting | Only if product class and form apply |
| AD-N05 | Special wash / dry-clean / colourfastness requirements verified by sample / test before order | Related label types |
| AD-N06 | HTL needs AD and factory wash tests passed, application settings and after-bond appearance OK; fabric change needs new sample test | HTL only |
| AD-N07 | Part II variable printing information identical for all sizes of a care label | Care label only |
| AD-N08 | E25 Yes / No; Dept / Class / Item validation needs Yes and the right lengths; G27 checks numeric concatenation | When DPCI is used in the form |
| AD-N09 | E54 / I54 use named range FIT (LOV); keep dropdown | Template preservation |

## 5. Data mapping specification (target = supplied AD form, only if AD confirms it fits the product)

| Target field | Cell / range | Expected source | Transformation | Validation | State |
| --- | --- | --- | --- | --- | --- |
| P.O.# | B6 | WFX PO number / reference per approved rule | none | must exist in verified WFX PO | OPEN - no new PO |
| Target Dept / Class# | I6 | MER / WFX / master; cross-check CMS | format | D14 / D21 vs 014 / 19 resolved | OPEN |
| PID / STYLE | M6 | Email PID; cross-check CMS block | none | PID present in CMS | DIRECT + validate |
| Order Date | B7 | Approved release date | date | rule approved | OPEN rule |
| Ship Date | I7 | Required delivery per AD rule | date | not defaulted to B7+10 | OPEN |
| Ship To | B8, A9:A11, B12:B14 | Approved ship-to master | none | master approved | OPEN |
| Bill To | I8, H9:H11, I12:I14 | Approved bill-to master | none | master approved | OPEN |
| Special Shipping Instruction | C15:N15 | MER / PUR approved instructions | none | - | CONDITIONAL |
| AD wash test report# | I17:J17 | Approved HTL test ref | none | AD to confirm cell | CONDITIONAL |
| Main / COO / Care Label Code | C19, C20, C21 | AD product mapping of the right type | none | product type matches | OPEN |
| Label colour | G19, G20, G21 | Approved label specification | none | - | OPEN |
| Total Order Qty | L19:L21 | Quantity per label | rule engine | equals detail total (BR-16) | DERIVED after rule approval |
| Your order with DPCI? | E25 | AD / business configuration | Yes / No | - | OPEN per product |
| Dept, Class, Item | A27:A46, C27:C46, E27:E46 | CMS B, C, E | keep text | lengths 3 / 2 / 4 | DIRECT if E25 = Yes and scope approved |
| DPCI | G27:G46 | Form formula from Dept + Class + Item | formula kept | equals CMS F / G | DERIVED |
| TCIN (optional) | L27:L46 | CMS H | text | - | DIRECT conditional |
| Size | M27:M46 | CMS S | text, keep 00 | - | DIRECT |
| QTY | N27:N46 | Approved order qty per size | rule engine | - | DERIVED / OPEN rule |
| Total | N47 | SUM(N27:N46) | formula kept | equals L total | DERIVED |
| RN#, VN, Country of Origin | A52, C52, E52 | Approved product / brand master | none | sample 17730 / 1126365 / VIETNAM never defaulted | OPEN |
| FIT NAME | I52 | Approved print specs | none | - | CONDITIONAL |
| Factory ID | A55 | Target VMM Factory master | none | F + 8 digits | OPEN |
| Date of manufacturing | C55 | Approved date code | format per AD | - | OPEN |
| Variable field selection | E54, I54 | LOV dropdown | none | value in FIT | CONDITIONAL |
| Variable field values | E55, I55 | Approved variable data | none | - | CONDITIONAL |
| Care instructions | A57:F61, A62:F67 | Approved care instruction | none | language per type | OPEN |
| Fibre content | G57:N61 | Approved fibre composition | none | - | OPEN |

The form has 20 detail rows (27-46) and total row 47. One block of 18 sizes fits if one row per size; two blocks (36 rows) do not. No row insertion, merging or file split without an approved rule (BR-14). Product applicability: every row above applies to the care / main / COO label form only; Matchbook and RFID applicability is UNKNOWN until AD supplies their template.

## 6. Field specification (canonical inputs)

| Field | Source system / file / sheet / cell | Definition | Raw type | Normalized type | Transformation | Validation | Null | Duplicate | Conflict | Target | Authority | Evidence | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| request_line_ref | MER email / image / R01-R04 | Request line | text | text | none | unique per request | reject | reject | review | AllocationBridge | MER | OBSERVED | TBD |
| dept_raw | MER email / Dept | Target Dept on request | text (D14) | text | none | in {D14, D21} for sample | review | n/a | vs CMS 014: review | I6 (if confirmed) | MER / WFX | OBSERVED | TBD |
| pid | Email + CMS A9 / A42 | Product ID | text | text upper | trim | exists in CMS | block | n/a | review | M6 | MER / CMS | OBSERVED | TBD |
| wash_name | CMS col O; email | Wash reference | text (trailing space) | text trimmed | trim whitespace, keep raw | match email | review | n/a | K vs O: review | - | MER | OBSERVED | TBD |
| oc_raw | Email OC | OC reference verbatim | text | text (unchanged) | none, no expansion of `->` | - | review | n/a | review | - | MER / WFX | OBSERVED | TBD |
| indent | Email Indent | Indent reference | text | text | none | pattern PPJHQ-nnnnnn | review | reject | review | - | PUR / WFX | OBSERVED | TBD |
| dept / class / item | CMS B / C / E rows 11-28, 44-61 | DPCI parts | text | text | none | 3 / 2 / 4 digits | block | n/a | block | A / C / E 27-46 | CMS approved version | OBSERVED | TBD |
| dpci | CMS F (formula) and G | 9-digit item ID | text | text | strip hyphens from G | F = G = B+C+E | block | unique per block | block | G27:G46 | CMS | OBSERVED | TBD |
| tcin / upc | CMS H / I | Target ID / barcode | text | text | none | digits only | review | unique per block | block | L27:L46 / - | CMS | OBSERVED | TBD |
| size | CMS S | Garment size | text | text enum | none (00 kept) | in 18-size list | block | unique per PID | block | M27:M46 | CMS | OBSERVED | TBD |
| qty_pcms / qty_cms / qty_cms_1109 / qty_otb | CMS T / U / V / Y | Garment quantity candidates | number | integer | round display only | totals equal total rows | review | n/a | version choice | - | approved CMS version (OPEN) | OBSERVED | TBD |
| allocation_qty | CMS Z onward | Quantity by LOT / CPOF / PDC | number | integer | per group | group sum = version | review | never sum groups | review | AllocationBridge | PUR / MER (OPEN) | DERIVED | TBD |
| retail_print | Email rule + size | Retail text on RFID | text | `$28.00` or intentional_blank | by size rule | sizes 2-16 only | intentional_blank | n/a | CMS R ignored for print | RFID template (OPEN) | MER request | OBSERVED | TBD |
| matchbook_copy_1..6 | Email | Print lines | text | text verbatim | Copy 4 by size; Copy 5 from TPP | complete | block (Copy 5) | n/a | review | Matchbook template (OPEN) | MER / brand | OBSERVED / OPEN | TBD |
| product_code | Email | AD product | text | text | none | known profile | block | n/a | review | template selection | AD / MER | OBSERVED | TBD |
| wfx_po_reference | WFX (not verified) | Commercial PO | - | text | - | exists and approved | block release | n/a | review | B6 | WFX (OPEN) | OPEN | TBD |
| ad_order_reference | AD response | AD order ID | - | text | - | - | pending | unique | reconcile | WFX writeback (OPEN) | AD | OPEN | TBD |

## 7. Canonical order model (logical, from SOW 11)

These are logical entities for the proposed automation, not WFX or AD tables.

| Entity | Concept | Grain / logical key | Main attributes |
| --- | --- | --- | --- |
| SourceArtifact | Source artifact | artifact_id + revision / hash | filename, received_at, source_type, sheet, template_version, owner |
| RequestHeader | MER request | request_id + revision | season, factory, set_date_raw, lot_raw, program, sync_due_raw, requester |
| RequestLine | MER request line | request_line_id | dept_raw, PID, wash, OC_raw, indent, product scope |
| CMSBlock | CMS block | artifact_id + block_ref | CMS ID, PID, GMS style, header / total row |
| CMSDetail | CMS detail | block_id + row_ref | identifiers, size, colour, presentation, quantity candidates, raw cells |
| CMSAllocation | Quantity version / allocation | detail_id + matrix_group + col_ref | CPOF, LOT, PDC, quantity, version basis |
| AllocationBridge | Demand allocation | bridge_id | request_line_id, CMSDetail / allocation_id, OC / Indent, PO ref, allocated qty, approval |
| ProductProfile | Product profile + template version | product_code + profile_version | variant, required fields, consumption, UOM, template, print rules |
| OrderDraft | Order draft | draft_id + revision | WFX PO reference, group key, header master, approval state, payload hash |
| OrderDraftLine | Order draft line | draft_line_id | AD product, size / DPCI, approved garment qty, calculated order qty, print fields, lineage |
| Submission | Dispatch / external acknowledgement | submission_id / idempotency key | draft revision, channel, attempt, sent_at, response, AD reference |
| AuditEvent | Approval and audit | event_id | actor, time, previous / new value, reason, source, state |

Approval is held on OrderDraft (state + payload hash) and recorded as AuditEvent; the SOW does not define a separate Approval entity. Template version is an attribute of ProductProfile.

Canonical line grain (proposed): one demand allocation of one size / DPCI, for one AD product variant, one order scope and one quantity version. One PO is not assumed to equal one AD order; one PID is not assumed to equal one PO.

The model must support: one request with several lines; one PID across several departments; many size-level demand records; several alternative quantity versions; product-specific print rules; several output files where AD grouping requires; revisions; source lineage; WFX PO correlation; AD acknowledgement; duplicate prevention.

### DGM-08 Logical ERD

```mermaid
erDiagram
    SourceArtifact ||--o{ CMSBlock : contains
    SourceArtifact ||--o{ RequestHeader : provides
    RequestHeader ||--|{ RequestLine : has
    CMSBlock ||--|{ CMSDetail : has
    CMSDetail ||--o{ CMSAllocation : "allocated as"
    RequestLine }o--o{ AllocationBridge : "linked via (cardinality OPEN)"
    CMSAllocation }o--o{ AllocationBridge : "linked via (cardinality OPEN)"
    ProductProfile ||--o{ OrderDraftLine : governs
    OrderDraft ||--|{ OrderDraftLine : has
    AllocationBridge ||--o{ OrderDraftLine : feeds
    OrderDraft ||--o{ Submission : "sent as"
    OrderDraft ||--o{ AuditEvent : logs
```

All relationships are PROPOSED. Cardinalities between RequestLine, AllocationBridge, WFX PO line and AD order are OPEN until P0-04, P0-10 and Q11 are answered.

## 8. Source-of-truth matrix (proposed, validate with owners)

| Data domain | Candidate authority | Control |
| --- | --- | --- |
| PO number / approval / commercial terms | WFX approved PO | WFX access and ownership unconfirmed |
| Product identifiers and garment quantities | Approved CMS version | User selects verified scope and quantity basis |
| PLHT specifications / deadline | MER request + approved TPP / brand artwork | Missing TPP / content becomes an exception |
| AD product / variable fields / MOQ / UOM | AD-approved product profile / documentation | No inferred API field or rule |
| Ship-to / bill-to / factory ID | PPJ master + AD confirmation | Never copy the example as authority |
| Calculated trim qty and export status | Automation service | Derived, reproducible from inputs + rule version |
| AD acknowledgement / fulfilment status | AD official response or verified CS evidence | Manual entry with evidence when no API |

## 9. Example normalized record (draft only, SOW 11.2)

```yaml
source: "KLG3MM & L03XPL - CMS.xlsx"
sheet: Sheet1
source_row: 13
cms_id: "20000011922"
pid: KLG3MM
wash_name: UTPPJSPRING27_40
department: "014"
class: "19"
item: "6429"
dpci: "014196429"
tcin: "1011703895"
upc: "822826475448"
size: "2"
quantity_candidates:
  pcms: 4746
  cms: 4752
  cms_11_09: 4717
  otb_total: 4717
approved_basis: null
approved_garment_qty: null
request_candidates: [R01, R02]
selected_request_line: null
product_candidate: UT27_50A01
retail_print_candidate: "$28.00"
order_qty: null
wfx_po_reference: null
ad_order_reference: null
state: NEEDS_REVIEW
```

Not assigned to R01 or R02, not released as a real order. For sizes 00 / 0 the retail candidate is `intentional_blank`, distinct from `missing`.

## Related

[[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Source_Inventory|Data Source Inventory]] · [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Quality_and_Traceability|Data Quality and Traceability]] · [[PUR_AveryOrderAutomation_v1.0.0/02_Business/Scope_and_Business_Rules|Business Rules]]
