---
type: "process_gaps"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Process Gaps and Open Definitions

| Gap | Question | Impact |
| --- | --- | --- |
| Actual-vs-planned PL signal | B04, B07 | Without a trusted signal, UC01 cannot safely auto-send |
| Revision / resend rule | B08, B09 | Duplicate or stale documents |
| Shipment date definition; calendar vs working days | C02, C05 | Reminder timing |
| Partial shipments | C08 | Lot tracking |
| Sync date and "materials ready" definition | D01, D04 | Alert correctness |
| Recipient routing | B11, C10, D14 | Delivery to correct people |
| Shipping Plan period, day, approval, revision | E03, E04, E09, E10 | Report correctness |
| Source file location and structure | A05-A08 | Feasibility and effort |
| Operational ownership | F02 | Error handling |
