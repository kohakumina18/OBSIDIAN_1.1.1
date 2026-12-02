---
type: "data_quality_traceability"
project: "PUR_AveryOrderAutomation_v1.0.0"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
source_project: "PUR_AveryOrderAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-PUR_AveryOrderAutomation_v1.0.0-20261202"
document_version: "0.1"
source_as_of: "2026-12-02"
last_verified: "2026-12-02"
evidence_status: "DERIVED"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
---
# Data Quality, Quantity Reconciliation and Traceability

## 1. Quantity reconciliation (DERIVED)

Summed from detail rows and compared with the stored total rows; re-checked read-only on 2026-12-02. These are garment quantity candidates, not approved PLHT purchase quantities.

| PID | PCMS (T) | CMS (U) | CMS 11.09 (V) | OTB total (Y) | V - U | V - T |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| KLG3MM | 50,105 | 50,166 | 50,177 | 50,177 | +11 | +72 |
| L03XPL | 59,016 | 59,094 | 59,016 | 59,016 | -78 | 0 |
| Total | 109,121 | 109,260 | 109,193 | 109,193 | -67 | +72 |

Column W is T - U: -61 and -78 (total -139); tiny decimals in some cells are floating-point representation. W is never used to adjust order quantity. CMS 11.09 is not authoritative by default.

## 2. LOT allocation - never add two groups

| PID | Allocation group A | Total | Allocation group B | Total |
| --- | --- | ---: | --- | ---: |
| KLG3MM | Z:AF | 50,177 (= V) | Z + AH:AM | 50,166 (= U) |
| L03XPL | Z:AG | 59,016 (= V) | Z:AE + AI:AJ | 59,094 (= U) |

The groups share columns or repeat CPOF / LOT. They are two candidate allocations matching different quantity versions; evidence does not say which is official. Example: KLG3MM size 2 has V = 4,717 and U = 4,752; Z:AF sums to 4,717 and Z + AH:AM to 4,752. Choose one version consistently (P0-02, P0-03).

## 3. RFID test vector (draft-only, SOW 5.5)

Assumes V, all sizes, no OC allocation, no buffer and no trim consumption applied:

| PID | Garment candidate V | Sizes 2, 4, 6, 8, 10, 12, 14, 16 | Other sizes |
| --- | ---: | ---: | ---: |
| KLG3MM | 50,177 | 49,025 | 1,152 |
| L03XPL | 59,016 | 56,046 | 2,970 |
| Total | 109,193 | 105,071 | 4,122 |

This is a test vector. It does not establish approved order quantity, consumption per garment, allowance, buffer, MOQ, pack size or final allocation. Copying CMS column R (28 for every size) to RFID output would be wrong; sizes outside 2-16 still need hangtags / matchbooks under FULL SIZE.

## 4. Data quality rules

| DQ ID | Rule | Linked BR | Severity |
| --- | --- | --- | --- |
| DQ-01 | Block structure recognised (heading, header row, detail rows, total row) | BR-01 | Block |
| DQ-02 | DPCI 9 digits, text; F = G (no hyphens) = B + C + E | BR-02 | Block |
| DQ-03 | Size kept as text; 00 and 0 both present and distinct | BR-03 | Block |
| DQ-04 | UPC / TCIN kept as text; unique per block | BR-03 | Block |
| DQ-05 | Detail sums equal stored total row for T, U, V, Y | BR-01, BR-05 | Block |
| DQ-06 | One allocation group per version; group sum equals the chosen version | BR-06 | Block |
| DQ-07 | Wash Name / Ven Style mismatch flagged (L03XPL `UTPPJSRING27_70`), trailing spaces trimmed with raw kept | BR-04 | Review |
| DQ-08 | Retail print by size; blank stored as intentional_blank | BR-10 | Block |
| DQ-09 | No value from the AD sample (MR865X, C326, TA05_05A1T-9N, 15,955, 17730, 1126365) in a new draft unless selected and approved | BR-19 | Block |
| DQ-10 | Dates kept raw until semantics approved | BR-13 | Block if required |

## 5. DGM-03 Data lineage (MER / CMS / WFX)

```mermaid
flowchart LR
    subgraph OBS["Observed sources"]
        E["MER email - SRC-01"]
        C["CMS workbook - SRC-02"]
        F["AD form 2022.05.26 - SRC-03"]
    end
    subgraph UNV["Unverified sources"]
        W["WFX PO - not verified"]
        T["TPP and approved artwork - missing"]
        M["Master data ship-to bill-to VMM - missing"]
    end
    subgraph PROP["Proposed canonical model"]
        RL["RequestLine"]
        CD["CMSDetail and CMSAllocation"]
        AB["AllocationBridge"]
        PP["ProductProfile"]
        OD["OrderDraft and lines"]
    end
    E --> RL
    C --> CD
    RL --> AB
    CD --> AB
    W -.-> AB
    F -.->|"only if AD confirms fit"| PP
    T -.-> PP
    M -.-> OD
    AB --> OD
    PP --> OD
    OD --> OUT["Approved output package"]
```

## 6. Requirements traceability matrix

Objective -> requirement -> business rule -> data source -> task -> test -> gate. Tests marked * are PROPOSED additions (TC-21 to TC-24) that close gaps; they are not in SOW v0.1.

| Objective | Req | Priority | Business rule | Data source | Task | Test | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OBJ-02 | FR-01 | P0 | BR-01 | SRC-02 | P0-14 | TC-01 | B |
| OBJ-02 | FR-02 | P0 | BR-09, BR-10, BR-11 | SRC-01 | P0-01, P0-05 | TC-06, TC-08, TC-24* | A, B |
| OBJ-02 | FR-03 | P0 | BR-02, BR-03 | SRC-02 | P0-14 | TC-02 | B |
| OBJ-02 | FR-04 | P0 | BR-04, BR-07 | SRC-01, SRC-02 | P0-04, P0-05 | TC-05, TC-23* | A, B |
| OBJ-02 | FR-05 | P0 | BR-05, BR-06 | SRC-02 | P0-02, P0-03, P0-14 | TC-03, TC-04 | A, B |
| OBJ-02 | FR-06 | P0 | BR-12 | Product rules (missing) | P0-09 | TC-07 (vector only) | A, B |
| OBJ-02 | FR-07 | P0 | BR-09, BR-10, BR-11 | SRC-01, TPP (missing) | P0-08 | TC-06, TC-07, TC-08 | B |
| OBJ-02 | FR-08 | P0 | BR-13, BR-15, BR-19 | Master data (missing) | P0-11, P0-12 | TC-10, TC-13, TC-14 | B |
| OBJ-02 | FR-09 | P0 | BR-08, BR-20 | SRC-03, AD templates (missing) | P0-06, P0-07 | TC-09 | A, B |
| OBJ-02 | FR-10 | P0 | BR-17 | All | P0-13 | TC-15 | B |
| OBJ-02 | FR-11 | P0 | BR-14, BR-16 | Approved template (missing) | P0-06, P0-07 | TC-11, TC-12 | B |
| OBJ-04 | FR-12 | P0 | BR-17 | Audit trail | P0-13 | TC-15, TC-20 | B, D |
| OBJ-04 | FR-13 | P0 | BR-17, BR-18 | Audit trail | P0-14 | TC-15, TC-16 | B |
| OBJ-04 | FR-14 | P0 | BR-18 | AD response | P0-01 | TC-22* | B |
| OBJ-03 | FR-15 | P0 WS2 | BR-07 | WFX (not verified) | P0-10, P0-16 | TC-21* | C |
| OBJ-03 | FR-16 | P0 WS2 | BR-18 | AD channel (not verified) | P0-15, P0-17 | TC-17, TC-18 | C |
| OBJ-03 | FR-17 | P0 WS2 | BR-18 | WFX + AD | P0-16, P0-17 | TC-19 | C |
| OBJ-03 | FR-18 | P1 WS2 | - | Status feed (if supported) | none yet (expansion) | none yet | after C |
| OBJ-01 | FR-19 | P1 | - | Exception queue | none yet | none yet | D |

| NFR | Linked test or verification |
| --- | --- |
| NFR-01 Security | TC-20; security review at Gate D |
| NFR-02 Confidentiality | Policy review (no test case); Gate D |
| NFR-03 Auditability | TC-15, TC-20 |
| NFR-04 Integrity | TC-02, TC-11, TC-12 |
| NFR-05 Reliability | TC-16, TC-18 |
| NFR-06 Maintainability | TC-12 (template regression) |
| NFR-07 Performance | Measured on 36-row sample and real workload; SLA after baseline |
| NFR-08 Recovery | Recovery plan at Gate D (no test case yet) |
| NFR-09 Human control | TC-08, TC-15, TC-20 |

Result: every P0 requirement links to at least one rule or control, one task and one test (four via PROPOSED tests). P1 requirements FR-18 and FR-19 have no task or test yet by design (expansion scope).

## Related

[[PUR_AveryOrderAutomation_v1.0.0/07_Test_UAT/UAT_Cases|Test Catalogue]] · [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Functional_Requirements|Requirements]]
