---
type: "to_be_process"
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
# TO-BE Process (proposed)

All flows below are PROPOSED designs. Nothing is built or deployed.

## DGM-02 Proposed TO-BE workflow

```mermaid
flowchart TD
    A["MER request and CMS file"] --> B["Ingest and version sources"]
    C["WFX PO data or approved export - TBD"] --> B
    D["Approved AD product master and templates - OPEN"] --> E["Mapping and rule engine"]
    B --> E
    E --> F{"Validation passed?"}
    F -- No --> G["Exception queue - MER or PUR completes data"]
    G --> E
    F -- Yes --> H["Preview order package and reconciliation"]
    H --> I{"Authorized user approval?"}
    I -- No --> G
    I -- Yes --> J{"Supported channel"}
    J -- Excel --> K["Generate approved Excel package and send manually"]
    J -- "API or EDI - conditional" --> L["Authorized integration adapter"]
    K --> M["Record dispatch reference"]
    L --> M
    M --> N["Receive or record AD acknowledgement"]
    N --> O["Reconcile WFX PO and AD reference"]
```

## DGM-05 WS1 order preparation workflow

```mermaid
flowchart LR
    S1["Upload CMS and request"] --> S2["Parse blocks - 2 blocks, 36 rows in sample"]
    S2 --> S3["Normalize IDs - keep 00, leading zeros, raw values"]
    S3 --> S4["Match request lines to CMS - review if ambiguous"]
    S4 --> S5["Select approved quantity version and allocation"]
    S5 --> S6["Apply approved product quantity rule"]
    S6 --> S7["Build print fields - retail by size, Matchbook copies, TPP"]
    S7 --> S8["Validate and reconcile totals"]
    S8 --> S9["Human review and approval"]
    S9 --> S10["Fill approved template and export with manifest"]
    S10 --> S11["Record manual dispatch and acknowledgement"]
```

## DGM-09 Human review and exception handling

```mermaid
flowchart TD
    V["Validation result"] --> Q{"Blocking issue?"}
    Q -- "Yes" --> T{"Issue type"}
    T -- "Quantity or allocation" --> P1["PUR and MER confirm basis and bridge"]
    T -- "Missing TPP or print content" --> P2["MER or brand supplies approved content"]
    T -- "Template missing" --> P3["AD CS supplies template - internal report only"]
    T -- "Master data missing" --> P4["Master data owner and AD confirm"]
    T -- "Identifier error" --> P5["Source owner fixes and re-imports"]
    P1 --> R["New draft revision"]
    P2 --> R
    P3 --> R
    P4 --> R
    P5 --> R
    R --> V
    Q -- "No" --> AP{"Reviewer approves exact payload?"}
    AP -- "No, with reason" --> R
    AP -- "Yes" --> OK["APPROVED - change after this needs re-approval"]
```

Human decision points: quantity basis, allocation bridge, print content, release approval. LLMs never decide these.

## Responsibility boundary (SOW 7.3)

| Layer | Role |
| --- | --- |
| MER / CMS | Request, style / size / DPCI, print content, version and quantity basis |
| WFX | Proposed source of truth for the commercial PO and PPJ approval state (to confirm) |
| Automation service | Consolidate, normalize, reconcile, calculate by approved rule, create draft, log; never creates a purchase obligation itself |
| AD platform / CS | Receive, confirm or reject, fulfil; return AD order reference if supported |
| User reviewer | Confirm exception data, print content, release per authorization |

## Related

[[PUR_AveryOrderAutomation_v1.0.0/03_Process/AS_IS_Process|AS-IS]] · [[PUR_AveryOrderAutomation_v1.0.0/05_Requirements/Use_Cases|Use Cases]] · [[PUR_AveryOrderAutomation_v1.0.0/06_Solution/Integration_Spec|State machine and sequence]]
