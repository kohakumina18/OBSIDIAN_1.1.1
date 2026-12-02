---
type: "data_source_inventory"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Data Source Inventory

| Source | Use | Proposed connector (n8n) | Verification | Access | Notes |
| --- | --- | --- | --- | --- | --- |
| Merchandise Order Tracking Excel | UC02, UC03, UC04 | Depends on storage (see below) | NOT_VERIFIED: no file received | Unknown | One file per MER or shared? (A06) Same structure? (A07) |
| Actual Packing List folder | UC01 | Polling with stability check, or file trigger on self-hosted | NOT_VERIFIED: no path received | Unknown | Proposed layout: `Shipping/Packing_List/{01_DRAFT,02_READY_TO_SEND,03_SENT,04_EXCEPTION}`; `READY_TO_SEND` counts as business confirmation only if Merchandise agrees |
| Existing approved Shipping Plan file | UC04 (option 1) | As the folder | NOT_VERIFIED | Unknown | Preferred if an official template exists |
| Recipient / routing matrix | All | Configuration table | NOT_VERIFIED: not received | n/a | Needed before any send |
| WFX / DWH | Future | n/a | Not in scope | n/a | Not a confirmed source |

## Connectivity options by storage (source section 5.1)

| Storage | Connection | Caution |
| --- | --- | --- |
| Windows local folder | Local file trigger or polling | Self-hosted, machine must run continuously |
| Shared folder / NAS | SMB mount + polling | Service-account rights; file locks |
| OneDrive | OneDrive trigger | Microsoft 365 permissions |
| SharePoint | Schedule + Graph API | Tenant permissions |
| Google Drive | Drive trigger | Permissions and folder |

Docker: the folder must be mounted into the container; a Windows host path does not appear inside it. Verify node availability against the installed n8n version.
