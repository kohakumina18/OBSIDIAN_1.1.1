---
type: "workflow_specification"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Workflow Specification (proposed)

Design only. **No workflow was created, imported, activated or tested.** The source contains no importable n8n JSON. Verify node availability and behaviour against the installed n8n version before building (Local File Trigger availability, Extract From File formats, Schedule Trigger timezone).

## MER-WF-01 - Packing List Auto Distribution

| Item | Content |
| --- | --- |
| Objective | Detect an actual PL and send the original file to XNK exactly once |
| Trigger / frequency | File event (self-hosted) or polling every 5 min (proposed) |
| Input | File binary + metadata; recipient matrix |
| Output | Email with attachment; send log; exception record |
| Proposed node sequence | Schedule or File Trigger -> File Retrieval -> Code + Crypto (stability, SHA-256 of original binary) -> Postgres / Data Table (state lookup, atomic claim) -> IF + Extract From File (format check) -> optional AI classifier -> IF / Switch (valid / duplicate / review / reject) -> Execute Sub-workflow MER-SUB-03 (send original + log) |
| Business rules | BR01-BR05, BR14-BR16, BR18 |
| Validation and error handling | Binary retained or referenced safely before extraction so the attachment is not lost between nodes; reject non-PL, corrupt, protected files |
| Idempotency | DocumentBusinessKey + FileHash + Revision; DB unique constraint; concurrency limit |
| Credential dependencies | Mail credential, shared-folder access: not created |
| Logging | Execution_ID, Workflow_ID, Business_Key, Source_File, File_Hash, Source_Version, Triggered_At, Recipient, Status, Message_ID, Retry_Count, Error_Message |
| Human review | Per the use case in [[../05_Requirements/Use_Cases]] |
| Security | Least privilege, recipient allowlist, no secrets in nodes |
| Acceptance | TC01-TC06, TC17, TC18, TC20 |
| Deployment prerequisites | Gates 1-2 closed; storage and mail confirmed by IT; production email disabled until Gate 5 |

## MER-WF-02 - Shipment Deadline Reminder

| Item | Content |
| --- | --- |
| Objective | Remind Merchandisers of lots shipping in 7 and 5 days |
| Trigger / frequency | Daily schedule 08:00 (proposed), Asia/Ho_Chi_Minh |
| Input | Normalized order dataset (SUB-01, SUB-02) |
| Output | Digest email per Merchandiser; alert log |
| Proposed node sequence | Schedule -> Order Data Loader -> Validate and Normalize -> Calculate Days Remaining -> Filter Pending Shipments -> Check Alert History -> Group by Merchandiser -> Generate Digest -> Send Email and Log |
| Business rules | BR06-BR08, BR14-BR16 |
| Validation and error handling | Empty date exception; completed / cancelled excluded; changed date recomputes; stale-data warning |
| Idempotency | ShipmentKey + PlannedShipmentDate + ReminderStage |
| Credential dependencies | Mail credential, Excel access: not created |
| Logging | Execution_ID, Workflow_ID, Business_Key, Source_File, File_Hash, Source_Version, Triggered_At, Recipient, Status, Message_ID, Retry_Count, Error_Message |
| Human review | Per the use case in [[../05_Requirements/Use_Cases]] |
| Security | Least privilege, recipient allowlist, no secrets in nodes |
| Acceptance | TC07-TC10, TC19 |
| Deployment prerequisites | Gates 1-2 closed; storage and mail confirmed by IT; production email disabled until Gate 5 |

## MER-WF-03 - Material Readiness Alert

| Item | Content |
| --- | --- |
| Objective | Alert on materials not ready at D-7 before the sync date |
| Trigger / frequency | Daily schedule |
| Input | Normalized order dataset |
| Output | Alert digest per owner; data-quality warnings; alert resolution |
| Proposed node sequence | Schedule -> Order Data Loader -> Validate Sync Date -> Check Material Status -> branch Ready (resolve alert) / Not ready (severity) / Unknown (data-quality warning) -> Group by Owner -> Send Alert and Log |
| Business rules | BR09-BR11, BR14-BR16 |
| Validation and error handling | Unknown is never ready; no invented quantities; severity levels and frequency are proposals |
| Idempotency | OrderKey + MaterialSyncDate + AlertStage |
| Credential dependencies | Mail credential, Excel access: not created |
| Logging | Execution_ID, Workflow_ID, Business_Key, Source_File, File_Hash, Source_Version, Triggered_At, Recipient, Status, Message_ID, Retry_Count, Error_Message |
| Human review | Per the use case in [[../05_Requirements/Use_Cases]] |
| Security | Least privilege, recipient allowlist, no secrets in nodes |
| Acceptance | TC11-TC14, TC19 |
| Deployment prerequisites | Gates 1-2 closed; storage and mail confirmed by IT; production email disabled until Gate 5 |

## MER-WF-04 - Monthly Shipping Plan

| Item | Content |
| --- | --- |
| Objective | Send the Shipping Plan for the correct month to XNK |
| Trigger / frequency | Monthly schedule (day 25 proposed) |
| Input | Approved plan file or normalized dataset |
| Output | XLSX or original file emailed to XNK; archive; log |
| Proposed node sequence | Schedule -> Load -> Validate period/data -> Filter -> Convert to XLSX or take original -> Approval if required -> Email -> Log |
| Business rules | BR12, BR13, BR17, BR14-BR16 |
| Validation and error handling | Empty or wrong period not sent; rejected plan notifies MER |
| Idempotency | Team + ReportingMonth + ReportVersion |
| Credential dependencies | Mail credential: not created |
| Logging | Execution_ID, Workflow_ID, Business_Key, Source_File, File_Hash, Source_Version, Triggered_At, Recipient, Status, Message_ID, Retry_Count, Error_Message |
| Human review | Per the use case in [[../05_Requirements/Use_Cases]] |
| Security | Least privilege, recipient allowlist, no secrets in nodes |
| Acceptance | TC15, TC16 |
| Deployment prerequisites | Gates 1-2 closed; storage and mail confirmed by IT; production email disabled until Gate 5 |

## Shared components

| ID | Responsibility |
| --- | --- |
| MER-SUB-01 Order Tracking Data Loader | Read the Excel, keep lineage (file, sheet, row, version, ingestion time) |
| MER-SUB-02 Validation and Normalization | Dates, enums, mapping configuration, unknown handling |
| MER-SUB-03 Email Notification and Audit | Send, state machine (DETECTED .. SENT / UNCERTAIN), log |
| MER-SUB-04 Error Handling and Recovery | Error trigger, operator alert, reconcile UNCERTAIN before retry |

Email states and idempotency are in [[../10_Governance/Risks_Issues]]. SENT means accepted by the provider only.
