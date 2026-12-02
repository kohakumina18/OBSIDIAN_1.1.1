---
type: "data_source_inventory"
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
# Data Source Inventory and Evidence Register

This note is the single source for source files, their location, hashes and evidence level.

## 1. Source register (SOW section 2)

| ID | Source | Content used | Verification level |
| --- | --- | --- | --- |
| SRC-01 | Email image of the PLHT request (`image.webp`) | Season, factory, Dept, PID, LOT, wash, OC, Indent, program, sync date, Matchbook, RFID Hangtag and print content | OBSERVED in SOW (read from the image); not verified with the sender. Image not located in this update: SOURCE_MISSING |
| SRC-02 | `KLG3MM & L03XPL - CMS.xlsx`, Sheet1 | Two CMS blocks, size-level product data, DPCI, TCIN, UPC, quantities, LOT / CPOF / PDC allocation | OBSERVED; re-checked read-only 2026-12-02 |
| SRC-03 | `Worksheet 1 in AVERY-PO 2026.xlsx` | Note, standard label order form, hidden LOV; example filled order, formulas, validations | OBSERVED; re-checked read-only 2026-12-02; not confirmed as current or product-appropriate |
| SRC-04 | Earlier PPJ-AD project discussions | Goal to link WFX and AD ordering, reduce re-entry, survey API / EDI | USER-CONFIRMED OBJECTIVE; not a technical confirmation |

## 2. Source manifest

Raw workbooks are customer / supplier / PO data. They are not copied into the synced vault, because not every synced device is confirmed as authorized to hold them. They stay in the local staging folder and are registered by path and SHA-256.

| File | Location (this device) | SHA-256 | Size | Status |
| --- | --- | --- | --- | --- |
| PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md | Vault: [[PUR_AveryOrderAutomation_v1.0.0/Evidence/PPJ_AVERY_Order_Automation_Integration_SOW_v0.1\|Evidence copy]]; also vault root and `C:\Users\<user>\Downloads` | 68fa38df3a3244f00face3011a07de925065385dee5751516e470aada7a3647b | 66,279 bytes | PRIMARY SOURCE; copy byte-identical to the original |
| KLG3MM & L03XPL - CMS.xlsx | `D:\PPJ_LOAD\PUR_\PO-AD\` (outside vault) | e42a4e4791bb6e675f23e9cc5366ff973b063db60cc7644942266ffb700c3292 | 26.2 KB | Located; unchanged; not copied |
| Worksheet 1 in AVERY-PO 2026.xlsx | `D:\PPJ_LOAD\PUR_\PO-AD\` (outside vault) | 26896339cfd33591e67c897c0e6e12683c191304026ae69a65333567411e6e8b | 149.8 KB | Located; unchanged; not copied |
| image.webp | Not found in vault, Downloads or PPJ_LOAD | - | - | SOURCE_MISSING |

## 3. Discovered but not analysed (candidates)

Found while searching with exact names and keywords. Not used as evidence and not converted into a primary source.

| Item | Location | Why it may matter | Status |
| --- | --- | --- | --- |
| `RE_ PPJ_TARGET---THÔNG TIN ĐẶT PLHT---C227---16 NOV.msg` | `D:\PPJ_LOAD\PUR_\PO-AD\` | Subject suggests the original MER PLHT email thread for season C227 (possible origin of SRC-01) | CANDIDATE - not opened; owner to confirm |
| `RE_ PPJ_TARGET-C326-THÔNG TIN ĐẶT NHÃN CARE.msg` | same folder | Likely relates to the C326 care-label example in SRC-03 | CANDIDATE - not opened |
| `PPJ-ACC-26-41456 (TAR-C227-MAPN-717LZ2-RFID-H).xlsx` | same folder | Name suggests a C227 RFID hangtag order for another PID | CANDIDATE - not opened |
| `AVERY-PO 2026.xlsx` (28.3 MB) | same folder | Parent workbook of SRC-03 | CANDIDATE - not opened |
| `PPJ_Avery_Dennison_PhanTichNhuCau_v1.0.docx` (2026-11-12) | Downloads | Earlier Avery needs analysis | CANDIDATE - not opened |
| `PPJ_AVERY_Project_Overview_v0.1.md` (vault root, appeared 2026-12-02 12:25 during this update; SHA-256 a1b3a3ca68601d1c7a5f7c32b76ee770ce82bbd172483fcf2ebe3b2f9a2579da) | Vault root, untracked | Draft project overview with the same project ID; a summary, not a primary source | SUMMARY - header read only; not reconciled, not moved |
| `LABEL.canvas` in the MER_MarketIntelligence workspace (`03_Projects/E-commerce Market Intelligence v.2.3/`) | Vault | Earlier "PPJ x Avery Dennison B2B Ordering Integration - Discovery & Questionnaire v0.1" notes | PRIOR DISCOVERY - not part of that project's registered scope; left unchanged |
| `01_Daily_Notes/DATA/WEEKLY REPORT/2026.canvas` | Vault | Weekly report row "MER Invoice Data Recheck; Avery ordering" (Avery interface evidence pending) | PRIOR STATUS MENTION - left unchanged |

## 4. Read-only verification run (2026-12-02)

Local Python + openpyxl (installed only into a temporary session folder, not globally). Workbooks opened read-only, not recalculated, not saved. Results are source reconciliation, not application testing.

| Check | Expected (SOW) | Observed | Result |
| --- | --- | --- | --- |
| CMS sheets | 1 sheet `Sheet1` | Sheet1, visible, 62 rows x 46 cols | PASS |
| Hidden sheets (CMS) | none | none | PASS |
| Merged ranges / data validations / named ranges (CMS) | - | 2 / 0 / 0 | Recorded |
| Block headings | A9 `CMS 20000011922_PID-KLG3MM_AD188`, A42 `CMS 20000011924_PID-L03XPL_AD189` | identical | PASS |
| Detail rows | 18 + 18 = 36 (rows 11-28, 44-61) | 18 + 18 | PASS |
| Sizes | 00, 0, 2 ... 30 (18) | identical, stored as text; 00 distinct from 0 | PASS |
| DPCI | 18 distinct per block; F is formula | 18 / 18 distinct; 18 formula cells per block (cached values read) | PASS |
| KLG3MM size 00 | DPCI 014196427, UPC 822826475295 | identical | PASS |
| Totals T / U / V / Y KLG3MM | 50,105 / 50,166 / 50,177 / 50,177 | identical, equals total row 29 | PASS |
| Totals T / U / V / Y L03XPL | 59,016 / 59,094 / 59,016 / 59,016 | identical, equals total row 62 | PASS |
| V split retail sizes 2-16 / other | 49,025 / 1,152 and 56,046 / 2,970; total 105,071 / 4,122 | identical | PASS |
| AD workbook sheets | Note; standard label order form; LOV (hidden) | identical; LOV hidden | PASS |
| AD form title / date | A1 TARGET WOVEN / PRINTED / HEAT TRANSFER LABEL ORDER FORM; "updated on: 2022.05.26" (M3) | identical | PASS |
| AD sample contamination values | B6 PO for MR865X C326 CARE; M6 MR865X; L21 =15955; E25 No; I7 =B7+10; N47 =SUM(N27:N46) | identical | PASS |
| AD named ranges / validations / merged | FIT (LOV) present | `_Fill`, `FIT`; 5 validations; 159 merged ranges | Recorded |

Raw outputs are kept in the session scratchpad only; no source rows were copied into the vault beyond identifiers already in the SOW.

## Related

[[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Spec|Data Specification]] · [[PUR_AveryOrderAutomation_v1.0.0/04_Data/Data_Quality_and_Traceability|Data Quality and Traceability]] · [[PUR_AveryOrderAutomation_v1.0.0/Evidence/00_Evidence_Index|Evidence Index]]
