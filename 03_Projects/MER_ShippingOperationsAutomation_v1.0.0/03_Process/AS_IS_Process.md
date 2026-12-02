---
type: "as_is_process"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# AS-IS Process (preliminary)

> **Preliminary interpretation of the initial business request.** Not confirmed by a user walkthrough (question A01). Diagrams show the manual work implied by the request.

## UC01 manual Packing List sending

```mermaid
flowchart TD
    A["Merchandiser saves actual Packing List in folder"] --> B["Merchandiser notices and checks it"]
    B --> C["Merchandiser emails the file to XNK"]
    C --> D["XNK prepares export documents"]
```

## UC02 / UC03 manual tracking

```mermaid
flowchart TD
    A["Merchandiser opens order tracking Excel"] --> B["Reviews shipment dates and material status"]
    B --> C["Remembers or messages owners by hand"]
    C --> D["Missed or late actions possible (A04)"]
```

## UC04 manual Shipping Plan

```mermaid
flowchart TD
    A["Merchandiser compiles monthly plan from tracking file (E01, E02 unknown)"] --> B["Plan sent to XNK"]
```

Known pain points (from the request): manual effort, forgotten or late notices, errors. Volume and effort are unmeasured (A02, A03).
