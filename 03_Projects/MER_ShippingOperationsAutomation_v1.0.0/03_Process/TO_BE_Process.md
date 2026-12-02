---
type: "to_be_process"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# TO-BE Process (proposed)

Legend: user action, n8n system action, data retrieval, validation, optional AI, email, human approval, audit log, exception.

## UC01 Packing List distribution

```mermaid
flowchart TD
    U1["User: copy PL into folder"] --> S1["n8n: detect new file"]
    S1 --> S2["n8n: check file is stable"]
    S2 --> V1["Validate format and classify"]
    V1 -.->|"optional, only if approved"| AI1["AI classification"]
    V1 --> D1{"Valid actual PL and not yet sent?"}
    D1 -->|Yes| R1["Resolve recipients"]
    R1 --> E1["Send email with original file"]
    E1 --> L1["Audit log"]
    D1 -->|"Duplicate"| X1["Skip and log"]
    D1 -->|"Unsure or unknown recipient"| H1["Human review"]
    V1 -->|"Corrupt or protected"| X2["Exception"]
```

## UC02 Shipment reminder

```mermaid
flowchart TD
    A["Daily schedule"] --> B["Load order data"]
    B --> C["Validate and normalize"]
    C --> D["Calculate days remaining"]
    D --> E["Filter pending shipments"]
    E --> F["Check alert history"]
    F --> G["Group by Merchandiser"]
    G --> H["Send digest"]
    H --> I["Audit log"]
```

## UC03 Material readiness

```mermaid
flowchart TD
    A["Daily schedule"] --> B["Load order data"]
    B --> C["Validate sync date"]
    C --> D["Check material status"]
    D --> E{"Ready?"}
    E -->|Yes| F["Resolve existing alert"]
    E -->|No| G["Calculate severity (proposed)"]
    E -->|Unknown| H["Data quality warning"]
    G --> I["Group by owner"]
    H --> I
    I --> J["Send alert and log"]
```

## UC04 Monthly Shipping Plan

```mermaid
flowchart TD
    A["Monthly schedule"] --> B["Load latest approved source"]
    B --> C["Validate period and data"]
    C --> D["Filter shipments"]
    D --> E["Generate Shipping Plan or take approved file"]
    E --> F{"Approval required?"}
    F -->|Yes| G["Human approval"]
    F -->|No| H["Send email to XNK"]
    G -->|Approved| H
    G -->|Rejected| J["Notify MER"]
    H --> I["Archive and log"]
```

All steps are proposals pending business confirmation.
