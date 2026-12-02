---
type: "use_cases"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Use Cases

Four use cases from the source. Business-confirmed items are only those stated in the original request; everything else is proposed. See [[../02_Business/Scope_and_Business_Rules]] and [[../04_Data/Data_Spec]].

## UC01 - Actual Packing List Distribution

| Item | Content |
| --- | --- |
| Description | Detect a newly saved actual Packing List in a designated folder and send the original document to the Export-Import team (XNK). |
| Actors | Primary: Merchandise. Secondary: XNK, IT Operations. |
| Trigger | New Packing List file appears in the configured folder. |
| Preconditions | Read access to the folder; approved recipients; business rule that identifies an actual (not planned) Packing List - **none confirmed yet**. |
| Postconditions | Document sent to the right recipients and logged, or routed to exception / human review. |
| Main flow | 1 Detect file. 2 Check file is stable (not still copying). 3 Validate format and classify (folder, naming, rules; AI/OCR only if approved). 4 Compute hash; check business key for duplicates. 5 Resolve recipients. 6 Send original attachment. 7 Write send log. |
| Alternative flow | Revised Packing List: apply the approved revision rule (not defined). Optional AI classification when form or name is inconsistent. |
| Exception flow | File is not a PL: do not send. File still copying: wait and re-check. Already sent: skip and log. Corrupt or password-protected: exception. Recipient unknown: human review. Email error: controlled retry or exception. |
| Required data | File binary and metadata, SHA-256, business key, recipient matrix, optional Customer / Style / PO / Shipment Date for the email. |
| Business rules | BR01-BR05, BR14-BR16, BR18 |
| Human approval | Required for unknown recipient, unclassifiable file, revision handling until a rule exists. Whether PL sends need pre-approval is open (A10). |
| Fallback | Manual sending by Merchandiser as today. |
| Acceptance criteria | TC01-TC06, TC17, TC18, TC20 (see [[../07_Test_UAT/UAT_Cases]]). |
| Open questions | B01-B14, A10, F05 (see [[../02_Business/Discovery_Questions]]) |

## UC02 - Shipment Deadline Reminder

| Item | Content |
| --- | --- |
| Description | Remind responsible Merchandisers of upcoming shipment deadlines about 5-7 days ahead. |
| Actors | Primary: Merchandiser. Secondary: Merchandise lead (escalation, proposed). |
| Trigger | Daily schedule (proposed 08:00, Asia/Ho_Chi_Minh). |
| Preconditions | Order-tracking Excel readable and recent; shipment date field defined; owner per row. |
| Postconditions | Digest per Merchandiser sent once per reminder stage; completed or cancelled lots no longer reminded. |
| Main flow | 1 Load and validate data. 2 DaysRemaining = ShipmentDate - Today. 3 Filter pending shipments. 4 Check alert history. 5 Group by Merchandiser. 6 Send digest. 7 Log. |
| Alternative flow | Proposed D-7 then D-5 stages; optional D-1 escalation (needs approval). Catch-up when a stage was missed or an order enters the window late (rule to be approved). |
| Exception flow | Empty date: exception, no deadline. Date changed: recompute schedule. Past due and not shipped: overdue. Unknown status: UNKNOWN. |
| Required data | Customer, Style, PO / OC, Shipment_ID, Planned and Actual Shipment Date, Shipment_Status, Merchandiser_ID, Order_Qty, Shipped_Qty. |
| Business rules | BR06-BR08, BR14-BR16 |
| Human approval | Escalation recipients unconfirmed (C11). |
| Fallback | Merchandiser checks the tracking file manually. |
| Acceptance criteria | TC07-TC10, TC19. |
| Open questions | C01-C12 (see [[../02_Business/Discovery_Questions]]) |

## UC03 - Material Readiness Alert

| Item | Content |
| --- | --- |
| Description | Alert stakeholders when required materials and accessories are not ready 7 days before the material synchronization date. |
| Actors | MER, PUR, Planning, Warehouse (routing unconfirmed). |
| Trigger | Daily schedule. |
| Preconditions | Sync date and material status in the source; official definition of "ready" (L1 Delivered, L2 Received, L3 Available, L4 Allocated) - **unconfirmed**. |
| Postconditions | Shortage or data-quality alert sent and tracked until resolved. |
| Main flow | 1 Load and validate. 2 Check sync date. 3 Check material status. 4 If ready: resolve any alert. 5 If not ready: compute severity (proposed). 6 If unknown: data-quality warning. 7 Group by owner, send, log. |
| Alternative flow | V1 status-based (MVP). V2 per-material quantities when valid data exists: ShortageQty = max(RequiredQty - ReadyQty, 0), units consistent, no averaging across units. |
| Exception flow | Missing sync date: data-quality exception. UNKNOWN is never READY and never "zero shortage". Overdue: escalation (proposed). |
| Required data | Material_Sync_Date, Material_Status, Material_ETA, Customer, Style, PO / OC, Factory, Merchandiser_ID; per-material quantities only if they exist. |
| Business rules | BR09-BR11, BR14-BR16 |
| Human approval | Escalation and closure confirmation (D16). |
| Fallback | Manual material follow-up. |
| Acceptance criteria | TC11-TC14, TC19. |
| Open questions | D01-D16 (see [[../02_Business/Discovery_Questions]]) |

## UC04 - Monthly Shipping Plan Distribution

| Item | Content |
| --- | --- |
| Description | Send the monthly Shipping Plan to XNK. |
| Actors | Merchandise, XNK. |
| Trigger | Monthly schedule (proposed day 25 - unconfirmed). |
| Preconditions | Either an approved Shipping Plan file or normalized order data; reporting period rule; approval policy. |
| Postconditions | Plan for the correct period sent to XNK, archived and logged. |
| Main flow | 1 Schedule. 2 Load latest approved source. 3 Validate period and data. 4 Filter shipments. 5 Generate XLSX or take the approved file. 6 Approval if required. 7 Email XNK. 8 Archive and log. |
| Alternative flow | Option 1 distribute an existing approved file (preferred if an official template exists). Option 2 generate from normalized data. |
| Exception flow | Rejected: notify MER. Empty or wrong period: do not send (BR17). Unapproved: do not send when approval is required (TC16). |
| Required data | Customer, Style, PO, Qty, ETD, Destination, MER (simulated example in source, not an official template). |
| Business rules | BR12, BR13, BR17, BR14-BR16 |
| Human approval | Approval owner unknown (E10). |
| Fallback | Manual preparation and send. |
| Acceptance criteria | TC15, TC16. |
| Open questions | E01-E10 (see [[../02_Business/Discovery_Questions]]) |

