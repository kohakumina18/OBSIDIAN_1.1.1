---
type: "functional_requirements"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Functional and Non-Functional Requirements

Requirement IDs map one-to-one to the business rules in [[../02_Business/Scope_and_Business_Rules#Requirements Traceability Matrix]] (REQ-01..REQ-18). Status for each is PROPOSED unless the matrix says CONFIRMED (stated in the original request) or OPEN.

## Functional

| Area | Requirement | Use case |
| --- | --- | --- |
| Packing List | Detect, validate, deduplicate and send the original actual Packing List; handle revisions by an approved rule | UC01 |
| Reminder | Daily D-7 / D-5 reminders per shipment lot, digest per Merchandiser, no reminder for complete or cancelled | UC02 |
| Material | Daily check at 7 days before the sync date; UNKNOWN is a data-quality alert | UC03 |
| Shipping Plan | Monthly plan to XNK, correct period, approval if required | UC04 |
| Shared | Recipient routing, send log, controlled retry, exception queue, configuration store | all |

## Non-functional (proposed)

| Area | Requirement |
| --- | --- |
| Auditability | 100% of emails have an audit record (execution, key, file hash, recipient, status, message id, retries, error) |
| Idempotency | Atomic claim keyed per workflow (see [[../10_Governance/Risks_Issues]]) |
| Security | Least-privilege service account, recipient allowlist, secrets in the credential store, limited content in logs, retention per IT policy, no external AI on documents without security approval |
| Reliability | Missed-run catch-up (rule to approve); operator alert on failure; manual fallback |
| Configurability | Schedule, thresholds, routing and period in controlled configuration |
| Timezone | Asia/Ho_Chi_Minh |
| Performance | Packing List sent within 5 minutes of readiness is a proposed KPI that polling plus stability checks may break; measure end to end |
