---
type: "business_context"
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
# Business Context and Request Baseline

## 1. Context

PPJ orders PLHT (finishing trims) from Avery Dennison for garments produced for Target. An order is more than a trim code and a quantity: it must carry the right PID, wash, size, retail identifiers and the printing content the brand specifies. One MER request can cover several OC / Indent references, sizes and trim types.

Core question (SOW 3.1): how can PPJ build an accurate, checkable PLHT order package from information already in MER / CMS and WFX, send it to AD without re-entering everything, and link the order to the PO and to AD's response?

## 2. Pain points to quantify

| Pain point | Possible impact | Evidence state |
| --- | --- | --- |
| Data spread across MER request, CMS, PO and vendor form | Time lost consolidating and copy / pasting | OBSERVED (data spread); time not measured |
| Several quantity versions and LOT allocations | Under / over-ordering; one LOT group counted twice | OBSERVED in CMS |
| Leading-zero identifiers; size 00 differs from 0 | Wrong DPCI, size or print content | OBSERVED |
| One PID across several OC / Dept / Indent | Wrong order assignment; lost lineage | OBSERVED in email |
| Template depends on trim type | Wrong fields or content; AD rejection | OBSERVED (email and form are different trim types) |
| Status after sending unclear | Duplicate or missed orders | Design risk; real process not yet surveyed |
| WFX / AD capability unverified | No API-to-API commitment possible | OPEN |

## 3. Request baseline (SRC-01, MER email image) - OBSERVED

Header (exact values; meaning and year unconfirmed where noted):

| Field | Value | Note |
| --- | --- | --- |
| Customer context | Target | |
| Season | C227 | |
| Factory | PPLA | Not a Target VMM Factory ID |
| Set date | 6.1 | Meaning and format unconfirmed |
| LOT | 2 | |
| Program | A-Line Short | |
| PLHT synchronization date | 11-Dec | Year not shown; meaning unconfirmed |
| Trims requested | MATCHBOOK; RFID HANGTAG | |

The email opens "Chị gửi thông tin đặt PLHT như bên dưới, em kiểm tra & đặt hàng giúp chị nhé." The recipient's role and approval authority are unconfirmed; nobody is assigned as owner from this.

Request lines:

| Ref | Dept | PID | Wash Name | OC (verbatim) | Indent |
| --- | --- | --- | --- | --- | --- |
| R01 | D14 | KLG3MM | UTPPJSPRING27_40 | PPJ/TARGET/26/164.2->8 | PPJHQ-192567 |
| R02 | D21 | KLG3MM | UTPPJSPRING27_40 | PPJ/TARGET/26/165.2 | PPJHQ-192573 |
| R03 | D14 | L03XPL | UTPPJSPRING27_70 | PPJ/TARGET/26/166.2->9 | PPJHQ-192574 |
| R04 | D21 | L03XPL | UTPPJSPRING27_70 | PPJ/TARGET/26/167.2 | PPJHQ-192575 |

Controls on this baseline:

- `->8` and `->9` are not interpreted or expanded until MER / PUR confirm (P0-05, Q05).
- Four request lines are not four POs (and not eight).
- The whole PID quantity is not allocated to both D14 and D21.
- Which header fields (program, sync date, trim content) apply to which row must be confirmed.

## 4. Product profiles (SRC-01) - OBSERVED

### PRODUCT 01 - MATCHBOOK

| Attribute | Value |
| --- | --- |
| AD product code | UT27_06A02 |
| FRD | 06/10/26 (day / month order and meaning unconfirmed) |
| Variant | FULL SIZE |
| Additional | full size: inseam 5 (interpretation and unit unconfirmed) |

Printing instructions, verbatim:

1. Copy 1: A-Line Shorts
2. Copy 2: High rise
3. Copy 3: Slim Hip, Relaxed Leg
4. Copy 4: Numeric Size as per garment
5. Copy 5: refer to TPP
6. Copy 6: Comfort Stretch

TPP data is missing, so Copy 5 is unresolved (B04).

### PRODUCT 02 - RFID HANGTAG

| Attribute | Value |
| --- | --- |
| AD product code | UT27_50A01 |
| FRD | 06/10/26 |
| Instructions | Without string; 20% Recycle cotton; FULL SIZE |
| Retail rule | Size 2 through 16: RETAIL $28.00; other sizes: BLANK RETAIL |

Controls: printing content is kept exactly as written (no spelling correction, "20% Recycle cotton" is not turned into a fibre composition); blank retail is not zero retail; sizes without retail stay in the order.

## 5. Scope of the samples

The CMS file and the email refer to KLG3MM / L03XPL. The AD form is a different order (PID MR865X, season C326, care label TA05_05A1T-9N, quantity 15,955). The three sources are not one reconciled PO set, and MR865X values are never used as defaults.

## Evidence Basis

- SOW v0.1 sections 3-4; source register in [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Source_Inventory|Data Source Inventory]]
- SRC-01 image itself was not available in this vault update (SOURCE_MISSING); values come from the SOW transcription.
