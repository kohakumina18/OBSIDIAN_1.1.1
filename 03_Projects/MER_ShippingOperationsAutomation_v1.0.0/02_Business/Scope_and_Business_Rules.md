---
type: "business_rules"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Scope and Business Rules

## Scope (MVP V1.0 - proposed)

In scope: Excel order-tracking source, Packing List shared folder, n8n workflows, email, validation, configuration, audit log, exception handling.

Out of scope: a new ERP; default WFX / DWH integration; a comprehensive AI Agent; OCR of scanned documents unless approved; Jira tickets; production activation.

## Evidence classification used

| Source label | Classification | Note |
| --- | --- | --- |
| Yêu cầu | CONFIRMED_REQUIREMENT | Stated in the original business request. Stakeholder sign-off is not recorded. |
| Đề xuất | PROPOSED_BUSINESS_RULE | Proposal; not approved. |
| Cần xác nhận | NOT_CONFIRMED | Open question. |

## Business Rules Catalogue (18, preserved from source)

| Rule ID | Rule Name | Description | Use Case | Source | Approval Status | Owner | Exception | Test Reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR01 | Phát hiện PL mới trong folder | Phát hiện PL mới trong folder | UC01 | Source section 7 | CONFIRMED_REQUIREMENT | TBD | TBD | TC01 |
| BR02 | Chỉ gửi PL thực xuất | Chỉ gửi PL thực xuất | UC01 | Source section 7 | CONFIRMED_REQUIREMENT | TBD | Non-Packing-List document: not sent (source UC01 table) | TC05 |
| BR03 | Không gửi file chưa copy xong | Không gửi file chưa copy xong | UC01 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | File still changing: wait and re-check | TC04 |
| BR04 | Không gửi trùng | Không gửi trùng | UC01 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | Approved revision rule (BR05) overrides | TC02, TC03, TC20 |
| BR05 | Nhận diện phiên bản PL điều chỉnh | Nhận diện phiên bản PL điều chỉnh | UC01 | Source section 7 | NOT_CONFIRMED | TBD | TBD | TC06 |
| BR06 | Nhắc xuất trước 5–7 ngày | Nhắc xuất trước 5–7 ngày | UC02 | Source section 7 | CONFIRMED_REQUIREMENT | TBD | TBD | TC07 |
| BR07 | Không nhắc đơn hoàn tất | Không nhắc đơn hoàn tất | UC02 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | Partial shipment handling unconfirmed (C08) | TC08 |
| BR08 | Tính lại khi đổi ngày xuất | Tính lại khi đổi ngày xuất | UC02 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | TC10 |
| BR09 | Cảnh báo thiếu NPL tại D−7 đồng bộ | Cảnh báo thiếu NPL tại D−7 đồng bộ | UC03 | Source section 7 | CONFIRMED_REQUIREMENT | TBD | TBD | TC11, TC12 |
| BR10 | Ngừng cảnh báo khi đủ NPL | Ngừng cảnh báo khi đủ NPL | UC03 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | TC12 |
| BR11 | Thiếu dữ liệu = UNKNOWN | Thiếu dữ liệu = UNKNOWN | UC03 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | TC13, TC14 |
| BR12 | Gửi Shipping Plan mỗi tháng | Gửi Shipping Plan mỗi tháng | UC04 | Source section 7 | CONFIRMED_REQUIREMENT | TBD | TBD | TC15 |
| BR13 | Cấu hình ngày gửi và kỳ báo cáo | Cấu hình ngày gửi và kỳ báo cáo | UC04 | Source section 7 | NOT_CONFIRMED | TBD | TBD | TC15 (partial) |
| BR14 | Routing đúng người nhận | Routing đúng người nhận | UC01-UC04 | Source section 7 | NOT_CONFIRMED | TBD | TBD | GAP (no source TC; see ET09) |
| BR15 | Ghi lịch sử email | Ghi lịch sử email | UC01-UC04 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | TC17, TC18 |
| BR16 | Retry có kiểm soát | Retry có kiểm soát | UC01-UC04 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | TC17, TC18 |
| BR17 | Không gửi báo cáo rỗng/sai kỳ | Không gửi báo cáo rỗng/sai kỳ (xác nhận có cần email nil report) | UC04 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | Whether a nil-report email is wanted is unconfirmed | TC15 (partial); ET10 |
| BR18 | Không gửi dữ liệu ngoài phạm vi được phép | Không gửi dữ liệu ngoài phạm vi được phép | UC01-UC04 | Source section 7 | PROPOSED_BUSINESS_RULE | TBD | TBD | GAP (no source TC; see ET09) |

Counts: CONFIRMED_REQUIREMENT 5 (BR01, BR02, BR06, BR09, BR12), NOT_CONFIRMED 3 (BR05, BR13, BR14), PROPOSED_BUSINESS_RULE 10. The rule descriptions are the source's one-line statements; no rule has been added or reworded.

## Requirements Traceability Matrix

| Requirement ID | Use Case | Business Rule | Workflow | Data Requirement | UAT Case | Status |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-01 Detect new Packing List | UC01 | BR01 | MER-WF-01 | File metadata, SHA-256 | TC01 | PROPOSED |
| REQ-02 Send only actual Packing List | UC01 | BR02 | MER-WF-01 | Classification signal (undefined) | TC05 | OPEN: actual-PL signal unconfirmed |
| REQ-03 Do not send incomplete files | UC01 | BR03 | MER-WF-01 | File stability | TC04 | PROPOSED |
| REQ-04 Do not send duplicates | UC01 | BR04 | MER-WF-01, SUB-03 | Business key + hash | TC02, TC03, TC20 | PROPOSED |
| REQ-05 Revised Packing List | UC01 | BR05 | MER-WF-01 | Revision rule (undefined) | TC06 | OPEN: revision rule unconfirmed |
| REQ-06 Remind 5-7 days ahead | UC02 | BR06 | MER-WF-02 | Planned_Shipment_Date | TC07, TC09 | CONFIRMED as a request; D-7 / D-5 split proposed |
| REQ-07 No reminder if complete / cancelled | UC02 | BR07 | MER-WF-02 | Shipment_Status | TC08 | PROPOSED |
| REQ-08 Recalculate on date change | UC02 | BR08 | MER-WF-02 | Source_Updated_At | TC10 | PROPOSED |
| REQ-09 Alert on missing materials at D-7 | UC03 | BR09 | MER-WF-03 | Material_Sync_Date, Material_Status | TC11, TC12 | CONFIRMED as a request; definition of "ready" open |
| REQ-10 Stop alert when ready | UC03 | BR10 | MER-WF-03 | Material_Status | TC12 | PROPOSED |
| REQ-11 Missing data is UNKNOWN | UC03 | BR11 | MER-WF-03, SUB-02 | Validation | TC13, TC14 | PROPOSED |
| REQ-12 Send monthly Shipping Plan | UC04 | BR12 | MER-WF-04 | Shipping Plan or order dataset | TC15, TC16 | CONFIRMED as a request |
| REQ-13 Configurable send day and period | UC04 | BR13 | MER-WF-04 | Config store | TC15 (partial) | OPEN: policy unconfirmed |
| REQ-14 Correct recipient routing | UC01-UC04 | BR14 | all | Recipient matrix | none | GAP: no source UAT case; ET09 proposed |
| REQ-15 Keep email history | UC01-UC04 | BR15 | SUB-03 | Audit fields | TC17, TC18 | PROPOSED |
| REQ-16 Controlled retry | UC01-UC04 | BR16 | SUB-03, SUB-04 | Retry_Count, state | TC17, TC18 | PROPOSED |
| REQ-17 No empty / wrong-period report | UC04 | BR17 | MER-WF-04 | Period config | TC15 (partial) | PARTIAL: ET10 proposed |
| REQ-18 No out-of-scope data | UC01-UC04 | BR18 | all | Recipient allowlist | none | GAP: ET09 proposed |

Coverage gaps (BR14, BR18 without a source UAT case; BR13 and BR17 only partly covered) are marked, not filled with invented requirements. REQ-xx identifiers are traceability labels assigned by this integration; they are not in the source.

## Configurable parameters (illustrative proposed defaults)

```json
{
  "timezone": "Asia/Ho_Chi_Minh",
  "pl_poll_interval_minutes": 5,
  "shipment_reminder_days": [7, 5],
  "material_alert_days": 7,
  "daily_run_time": "08:00",
  "monthly_send_day": 25,
  "monthly_reporting_period": "next_month",
  "monthly_approval_required": true,
  "production_email_enabled": false
}
```

These are defaults from the prototype. **They are not approved production configuration.** `production_email_enabled: false` is added by this integration as a safety default (not in the source). Keep schedule, routing and thresholds in controlled configuration, not hard-coded in nodes.

Unresolved policies: calendar vs. working days (C05); material readiness level L1-L4 (D04); shipment date definition (C02); D-1 escalation (proposed only); Shipping Plan send day, period and approval (E03, E04, E10); revision and resend rules (B08, B09, E09); nil-report email (BR17); material alert frequency and closure (D15, D16); severity thresholds for material alerts (proposed only).

Related: [[BRD]] | [[../05_Requirements/Use_Cases]] | [[../07_Test_UAT/UAT_Cases]]
