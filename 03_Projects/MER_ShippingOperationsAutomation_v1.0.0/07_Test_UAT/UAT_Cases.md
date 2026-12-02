---
type: "uat_cases"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# UAT Cases

All results below are **NOT_EXECUTED**. No test input, actual result or evidence exists: Actual Result and Evidence stay blank. Source guidance: UAT stores input, expected, actual, evidence, pass/fail, owner. Run a shadow run (preview or draft, no real send) before approving production sending.

## Part A - Original scope (20 scenarios from source)

| Test ID | Use Case | Scenario | Preconditions | Test Input | Expected Result | Actual Result | Status | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TC01 | UC01 | PL mới hợp lệ | TBD (sample files + approved recipients) | TBD | Đúng email và attachment | | NOT_EXECUTED | |
| TC02 | UC01 | Copy PL đã gửi | TBD (sample files + approved recipients) | TBD | Không gửi lại | | NOT_EXECUTED | |
| TC03 | UC01 | Đổi tên PL đã gửi | TBD (sample files + approved recipients) | TBD | Vẫn nhận diện trùng | | NOT_EXECUTED | |
| TC04 | UC01 | File lớn đang copy | TBD (sample files + approved recipients) | TBD | Chờ sẵn sàng | | NOT_EXECUTED | |
| TC05 | UC01 | PL dự kiến/tài liệu khác | TBD (sample files + approved recipients) | TBD | Không gửi | | NOT_EXECUTED | |
| TC06 | UC01 | PL điều chỉnh | TBD (sample files + approved recipients) | TBD | Theo revision rule | | NOT_EXECUTED | |
| TC07 | UC02 | Shipment còn 7 ngày | TBD (sample files + approved recipients) | TBD | Nhắc đúng người | | NOT_EXECUTED | |
| TC08 | UC02 | Shipment hoàn tất | TBD (sample files + approved recipients) | TBD | Không nhắc | | NOT_EXECUTED | |
| TC09 | UC02 | PO có hai đợt xuất | TBD (sample files + approved recipients) | TBD | Theo dõi riêng | | NOT_EXECUTED | |
| TC10 | UC02 | Ngày xuất đổi | TBD (sample files + approved recipients) | TBD | Tính lại lịch | | NOT_EXECUTED | |
| TC11 | UC03 | NPL thiếu D−7 | TBD (sample files + approved recipients) | TBD | Cảnh báo | | NOT_EXECUTED | |
| TC12 | UC03 | NPL đủ D−7 | TBD (sample files + approved recipients) | TBD | Không báo thiếu | | NOT_EXECUTED | |
| TC13 | UC03 | Thiếu NPL nhưng thiếu dữ liệu chi tiết | TBD (sample files + approved recipients) | TBD | Giữ status đã biết, không bịa số lượng | | NOT_EXECUTED | |
| TC14 | UC03 | Thiếu ngày đồng bộ | TBD (sample files + approved recipients) | TBD | Data quality exception | | NOT_EXECUTED | |
| TC15 | UC04 | Báo cáo tháng | TBD (sample files + approved recipients) | TBD | Lọc đúng kỳ | | NOT_EXECUTED | |
| TC16 | UC04 | Plan chưa duyệt | TBD (sample files + approved recipients) | TBD | Không gửi nếu cần approval | | NOT_EXECUTED | |
| TC17 | UC01-UC04 | Chạy lại sau lỗi | TBD (sample files + approved recipients) | TBD | Không gửi trùng email thành công | | NOT_EXECUTED | |
| TC18 | UC01-UC04 | Email server lỗi | TBD (sample files + approved recipients) | TBD | Log và notify operator | | NOT_EXECUTED | |
| TC19 | UC02-UC04 | File KH quá cũ | TBD (sample files + approved recipients) | TBD | Freshness warning | | NOT_EXECUTED | |
| TC20 | UC01 | Hai execution xử lý một file | TBD (sample files + approved recipients) | TBD | Một execution được quyền gửi | | NOT_EXECUTED | |

## Part B - Additional recommended technical scenarios (proposed by this integration, not in source)

The source adds a prose list (missed schedule, unknown-state timeout, missing file access, wrong recipient). The items below make that list and the requested technical cases explicit.

| Test ID | Use Case | Scenario | Expected Result | Status |
| --- | --- | --- | --- | --- |
| ET01 | UC01-UC04 | n8n / host restart during a run | No loss, no duplicate send after restart | NOT_EXECUTED |
| ET02 | UC02-UC04 | Missed scheduled execution | Catch-up per approved rule, no duplicate | NOT_EXECUTED |
| ET03 | UC01 | File modified while being processed | Hash re-check; wait or review, never send partial | NOT_EXECUTED |
| ET04 | UC01-UC04 | Email provider timeout (state unknown) | State UNCERTAIN; reconcile before any retry | NOT_EXECUTED |
| ET05 | UC01 | Concurrent execution on the same file | One claim wins (see TC20) | NOT_EXECUTED |
| ET06 | UC01 | Same content, different name (hash duplicate) | Detected as duplicate (see TC03) | NOT_EXECUTED |
| ET07 | UC01 | Invalid, corrupt or password-protected attachment | Exception, no send | NOT_EXECUTED |
| ET08 | UC02-UC04 | Stale source data | Freshness warning (see TC19) | NOT_EXECUTED |
| ET09 | UC01-UC04 | Recipient not on allowlist / wrong recipient | Blocked and logged | NOT_EXECUTED |
| ET10 | UC04 | Empty Shipping Plan / wrong period | Not sent (nil-report policy pending) | NOT_EXECUTED |
| ET11 | UC03 | Material status UNKNOWN | Data-quality warning, never treated as ready or as zero shortage | NOT_EXECUTED |
| ET12 | UC02-UC04 | Date and timezone handling (Asia/Ho_Chi_Minh, Excel serial dates, midnight boundary) | Correct DaysRemaining | NOT_EXECUTED |

## Release gates (all PENDING)

| Gate | Criteria | Status |
| --- | --- | --- |
| 1 Business Discovery | Source documents received; business definitions confirmed; ownership confirmed; scope approved | PENDING |
| 2 Data Readiness | Excel mapping verified; keys confirmed; source access verified; data quality assessed | PENDING |
| 3 Engineering Readiness | Workflows implemented; technical tests passed; audit logging and error handling verified | PENDING |
| 4 UAT | Business users verify outcomes; critical defects resolved; approval recorded | PENDING |
| 5 Production Readiness | Production recipients approved; credentials secured; monitoring; recovery process; production activation authorized | PENDING |

Related: [[UAT_Plan]] | [[../02_Business/Scope_and_Business_Rules]] | [[../10_Governance/Risks_Issues]]
