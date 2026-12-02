---
type: "solution_overview"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Solution Overview - n8n Architecture (proposed)

**Principle: file-based automation first, data-driven intelligence later.** Prefer workflow automation and deterministic rules; use AI only where ordinary rules cannot do the job. Nothing here has been built, deployed or tested in n8n. No credentials exist; no workflow is active; no business email has been sent.

```mermaid
graph TD
    A["Packing List Folder"] --> C["Data Ingestion and Validation"]
    B["Order Tracking Excel"] --> C
    C --> D["n8n Automation Engine"]
    D --> W1["WF01 Packing List Distribution"]
    D --> W2["WF02 Shipment Reminder"]
    D --> W3["WF03 Material Readiness"]
    D --> W4["WF04 Monthly Shipping Plan"]
    R["Business Rules and Configuration"] --> D
    W1 --> E["Email Service"]
    W2 --> E
    W3 --> E
    W4 --> E
    D --> L["Automation Log"]
    D --> H["Human Review and Exceptions"]
```

## Components

| ID | Component | Trigger | Reuse note |
| --- | --- | --- | --- |
| MER-WF-01 | Packing List Auto Distribution | File event / polling (5 min proposed) | New |
| MER-WF-02 | Shipment Deadline Reminder | Daily | New |
| MER-WF-03 | Material Readiness Alert | Daily | New |
| MER-WF-04 | Monthly Shipping Plan | Monthly | New |
| MER-SUB-01 | Order Tracking Data Loader | Called by workflow | Possible reuse of existing PPJ automation services if equivalent (not verified) |
| MER-SUB-02 | Data Validation and Normalization | Called | as above |
| MER-SUB-03 | Email Notification and Audit | Called | as above |
| MER-SUB-04 | Error Handling and Recovery | Error trigger | as above |

Existing PPJ n8n assets were not inspected for reuse in this integration; check HAKU n8n and existing project workflows before building new shared components.

## MVP vs. future

| Element | MVP V1.0 | Future V2.0 |
| --- | --- | --- |
| Data source | Excel + shared folder | WFX / DWH / API (not confirmed) |
| Automation | n8n | n8n + data services |
| PL recognition | Folder + rules | Intelligent document processing |
| Shipment | Deadline reminder | Shipment risk monitoring |
| Material | Status-based alert | Material shortage analytics |
| Reporting | Email / Excel | Management dashboard |
| AI | Optional | Selective |

## AI applicability matrix

| Processing component | Type | AI needed? | Notes |
| --- | --- | --- | --- |
| Detect new file, stability check, hash | Workflow automation | No | Deterministic |
| Identify actual PL by folder / naming | Deterministic rule | No | Preferred |
| Identify PL by title / content structure | Deterministic rule | No | Rule-based extraction |
| Classify PL when forms and names vary | Document classification | Optional | Input: file; output: proposed class only; confidence threshold TBD; always human review below threshold; fallback to rules/review; audit every call; cost unknown. AI cannot prove a document is confirmed as actual shipped. |
| Scanned / image PL | OCR | Optional | Separate OCR step; accuracy and cost not measured |
| Field extraction from unstructured text | LLM extraction | Optional | Not needed for the MVP |
| Date maths, filtering, grouping | Data transformation | No | |
| Deadline and shortage logic | Deterministic rule | No | |
| Approval of Shipping Plan, escalation | Human judgment | n/a | |

Do not send business documents to an external AI service without security approval. No model accuracy, OCR accuracy or operating cost is claimed.
