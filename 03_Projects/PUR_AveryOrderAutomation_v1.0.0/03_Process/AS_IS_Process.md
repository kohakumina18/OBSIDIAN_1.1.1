---
type: "as_is_process"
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
# AS-IS Process

Reconstructed from available evidence, pending a business walkthrough (P0-01). Only the inputs are observed; the manual steps, the moment the WFX PO is created, the channel to AD and how orders are tracked have not been demonstrated.

## DGM-01 Current AS-IS workflow

```mermaid
flowchart TD
    A["MER sends PLHT request by email - OBSERVED"] --> C["Order handler checks and orders - role unconfirmed"]
    B["CMS file by PID and size - OBSERVED"] --> C
    C --> D["Prepare AD Excel order form - steps to verify"]
    E["WFX PO and OC Indent - source to verify"] -.-> D
    D -.-> F["Send to AD or enter on portal - channel to verify"]
    F -.-> G["Receive confirmation and track - to survey"]
```

Legend: solid = seen in evidence; dotted = inferred, to be verified.

## What is observed vs inferred

| Step | State | Evidence |
| --- | --- | --- |
| MER emails PLHT request with header, 4 request lines and 2 product instructions | OBSERVED | SRC-01 (via SOW) |
| CMS workbook with two PID blocks, 36 size rows and three quantity versions | OBSERVED | SRC-02 |
| An AD order form exists and is filled for another order (MR865X) | OBSERVED | SRC-03 |
| Handler consolidates email + CMS into an AD form | INFERRED | Email wording "kiểm tra & đặt hàng" |
| WFX PO / OC / Indent used for P.O.# and allocation | INFERRED | Form field B6 holds a PPJ PO-style reference |
| Dispatch channel (portal, email, Excel) | OPEN | Q01, Q15 |
| Acknowledgement and tracking | OPEN | Q17, PUR-09 |

## Walkthrough checklist (Workshop 1)

1. Where does the handler start (WFX, AD portal, Excel)?
2. Which fields are typed by hand, and from which source?
3. How are quantity version and allocation chosen?
4. How is the AD template chosen per product?
5. Who reviews and approves; how is approval recorded?
6. How is the order sent; what comes back; where is it tracked?
7. Time per step (baseline for KPI).

## Related

[[PUR_AveryOrderAutomation_v1.0.0/03_Process/TO_BE_Process|TO-BE]] · [[PUR_AveryOrderAutomation_v1.0.0/03_Process/Process_Gaps|Gaps]]
