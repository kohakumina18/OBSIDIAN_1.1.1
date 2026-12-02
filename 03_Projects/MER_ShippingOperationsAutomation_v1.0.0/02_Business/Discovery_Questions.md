---
type: "discovery_questions"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Business Discovery Questionnaire (70 questions)

Preserved verbatim from the source (Vietnamese). Working columns are empty on purpose: **no response, evidence or decision has been collected yet.** Every row is `NOT_ASKED`.

| Section | Topic | Questions |
| --- | --- | ---: |
| A | General Process & Data | 10 |
| B | Actual Packing List | 14 |
| C | Shipment Reminder | 12 |
| D | Material Readiness | 16 |
| E | Monthly Shipping Plan | 10 |
| F | Operations & UAT | 8 |
| | **Total** | **70** |

## A. General Process & Data (10)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| A01 | Chị có thể thao tác lại quy trình theo dõi đơn hàng và gửi chứng từ cho XNK hiện tại không? | AS-IS | TBD | TBD | TBD | NOT_ASKED |
| A02 | Trung bình mỗi ngày chị theo dõi bao nhiêu mã hàng, PO và đợt xuất? | Volume | TBD | TBD | TBD | NOT_ASKED |
| A03 | Mỗi ngày mất bao nhiêu thời gian kiểm tra và gửi thông báo? | ROI baseline | TBD | TBD | TBD | NOT_ASKED |
| A04 | Công việc nào thường bị quên, chậm hoặc sai sót? | Pain points | TBD | TBD | TBD | NOT_ASKED |
| A05 | File kế hoạch lưu trên máy cá nhân, ổ chung, OneDrive hay SharePoint? | Connectivity | TBD | TBD | TBD | NOT_ASKED |
| A06 | Mỗi MER có file riêng hay cả team dùng chung? | Architecture | TBD | TBD | TBD | NOT_ASKED |
| A07 | File của các MER có cùng cấu trúc và tên cột không? | Standardization | TBD | TBD | TBD | NOT_ASKED |
| A08 | File cập nhật khi nào, bởi ai, bao nhiêu lần/ngày? | Freshness | TBD | TBD | TBD | NOT_ASKED |
| A09 | Team sử dụng Outlook, Gmail hay email khác? | Integration | TBD | TBD | TBD | NOT_ASKED |
| A10 | Chị muốn gửi tự động hoàn toàn hay kiểm tra trước? | Approval | TBD | TBD | TBD | NOT_ASKED |

## B. Actual Packing List (14)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | Chị có thể cung cấp folder đang lưu PL không? | Source path | TBD | TBD | TBD | NOT_ASKED |
| B02 | PL tạo từ WFX, Excel thủ công hay hệ thống khác? | Origin | TBD | TBD | TBD | NOT_ASKED |
| B03 | PL thực xuất là Excel, PDF hay cả hai? | Processing | TBD | TBD | TBD | NOT_ASKED |
| B04 | Làm thế nào phân biệt PL dự kiến với PL thực xuất? | Classification | TBD | TBD | TBD | NOT_ASKED |
| B05 | Tên file có quy tắc chung không? | Naming | TBD | TBD | TBD | NOT_ASKED |
| B06 | Folder có Invoice, Booking, Shipping Instruction hoặc tài liệu khác không? | False positive | TBD | TBD | TBD | NOT_ASKED |
| B07 | Copy PL vào folder có nghĩa chứng từ đã xác nhận hoàn chỉnh chưa? | Trigger | TBD | TBD | TBD | NOT_ASKED |
| B08 | PL thường xuyên được sửa sau khi lưu không? | Version control | TBD | TBD | TBD | NOT_ASKED |
| B09 | PL điều chỉnh sau khi gửi: tự gửi lại hay xác nhận trước? | Resend | TBD | TBD | TBD | NOT_ASKED |
| B10 | Một PL tương ứng một PO, một Style hay nhiều đơn? | Granularity | TBD | TBD | TBD | NOT_ASKED |
| B11 | Người nhận XNK cố định hay theo khách hàng, nhà máy, thị trường? | Routing | TBD | TBD | TBD | NOT_ASKED |
| B12 | Chị có thể cung cấp mẫu email gửi PL hiện tại không? | Template | TBD | TBD | TBD | NOT_ASKED |
| B13 | Sau khi gửi thành công, chị muốn nhận xác nhận thế nào? | Feedback | TBD | TBD | TBD | NOT_ASKED |
| B14 | Trường hợp nào tuyệt đối không được tự gửi PL? | Exception | TBD | TBD | TBD | NOT_ASKED |

Collect 5-10 actual Packing Lists, planned and revised Packing Lists, a folder screenshot and a sample email.

## C. Shipment Reminder (12)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | Cột nào trong file KH dùng theo dõi ngày xuất? | Field | TBD | TBD | TBD | NOT_ASKED |
| C02 | Ngày xuất là ETD, Ex-factory Date, ngày giao hay ngày khác? | Definition | TBD | TBD | TBD | NOT_ASKED |
| C03 | Một mã hàng có nhiều ngày xuất không? | Granularity | TBD | TBD | TBD | NOT_ASKED |
| C04 | Nhắc một lần D−7 hay cả D−7 và D−5? | Frequency | TBD | TBD | TBD | NOT_ASKED |
| C05 | Tính ngày lịch hay ngày làm việc? | Date calculation | TBD | TBD | TBD | NOT_ASKED |
| C06 | Nhận thông báo vào khung giờ nào? | Schedule | TBD | TBD | TBD | NOT_ASKED |
| C07 | Thông tin nào xác nhận đơn đã xuất xong? | Completion | TBD | TBD | TBD | NOT_ASKED |
| C08 | Xuất một phần có tiếp tục nhắc phần chưa xuất không? | Partial shipment | TBD | TBD | TBD | NOT_ASKED |
| C09 | Ngày xuất thay đổi có cần báo riêng không? | Change detection | TBD | TBD | TBD | NOT_ASKED |
| C10 | Gửi riêng theo MER hay tổng hợp cả team? | Routing | TBD | TBD | TBD | NOT_ASKED |
| C11 | Quá ngày xuất chưa hoàn thành thì ai nhận cảnh báo? | Escalation | TBD | TBD | TBD | NOT_ASKED |
| C12 | Email cần thông tin gì để chị xử lý ngay? | Output | TBD | TBD | TBD | NOT_ASKED |

## D. Material Readiness (16)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| D01 | Ngày đồng bộ trong quy trình hiện tại chính xác là ngày nào? | Definition | TBD | TBD | TBD | NOT_ASKED |
| D02 | Ngày đồng bộ lấy từ file KH, Planning hay Production? | Source of truth | TBD | TBD | TBD | NOT_ASKED |
| D03 | Quản lý đồng bộ theo Style, PO, OC hay đợt sản xuất? | Granularity | TBD | TBD | TBD | NOT_ASKED |
| D04 | Thế nào được xem là NPL đã về đủ? | Readiness | TBD | TBD | TBD | NOT_ASKED |
| D05 | Theo dõi tình trạng NPL cấp đơn hay từng mã NPL? | Detail | TBD | TBD | TBD | NOT_ASKED |
| D06 | File có số lượng cần, đã về, còn thiếu không? | Calculation | TBD | TBD | TBD | NOT_ASKED |
| D07 | NPL về kho nhưng chưa đạt QC được tính đủ không? | QC | TBD | TBD | TBD | NOT_ASKED |
| D08 | NPL đã về nhưng dùng cho đơn khác được tính không? | Allocation | TBD | TBD | TBD | NOT_ASKED |
| D09 | NPL thay thế đã duyệt được tính vào đủ không? | Substitution | TBD | TBD | TBD | NOT_ASKED |
| D10 | Loại NPL nào được phép về sau ngày đồng bộ? | Exception | TBD | TBD | TBD | NOT_ASKED |
| D11 | Có dung sai thiếu được chấp nhận không? | Tolerance | TBD | TBD | TBD | NOT_ASKED |
| D12 | Không có dữ liệu cập nhật thì cảnh báo hay bỏ qua? | Missing data | TBD | TBD | TBD | NOT_ASKED |
| D13 | File có ETA từng loại NPL chưa về không? | Risk information | TBD | TBD | TBD | NOT_ASKED |
| D14 | Phát hiện thiếu thì báo MER, PUR hay Planning? | Ownership | TBD | TBD | TBD | NOT_ASKED |
| D15 | Chỉ cảnh báo D−7 hay nhắc tiếp đến khi đủ? | Lifecycle | TBD | TBD | TBD | NOT_ASKED |
| D16 | Điều kiện đóng cảnh báo và xác nhận đã xử lý? | Resolution | TBD | TBD | TBD | NOT_ASKED |

## E. Monthly Shipping Plan (10)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| E01 | Chị lập Shipping Plan bằng cách nào? | AS-IS | TBD | TBD | TBD | NOT_ASKED |
| E02 | Plan tổng hợp trực tiếp từ file KH theo dõi đơn hàng không? | Lineage | TBD | TBD | TBD | NOT_ASKED |
| E03 | XNK cần nhận kế hoạch vào ngày nào hằng tháng? | Schedule | TBD | TBD | TBD | NOT_ASKED |
| E04 | Gửi kế hoạch tháng hiện tại hay tháng tiếp theo? | Period | TBD | TBD | TBD | NOT_ASKED |
| E05 | Chị có thể cung cấp mẫu Shipping Plan XNK đang dùng không? | Format | TBD | TBD | TBD | NOT_ASKED |
| E06 | Những cột nào bắt buộc? | Data spec | TBD | TBD | TBD | NOT_ASKED |
| E07 | Tách theo khách hàng, nhà máy hay tổng hợp chung? | Aggregation | TBD | TBD | TBD | NOT_ASKED |
| E08 | Có đưa đơn chưa xác nhận ngày xuất vào không? | Inclusion | TBD | TBD | TBD | NOT_ASKED |
| E09 | Kế hoạch thay đổi sau khi gửi có gửi cập nhật không? | Revision | TBD | TBD | TBD | NOT_ASKED |
| E10 | Ai xác nhận Plan trước khi gửi XNK? | Approval | TBD | TBD | TBD | NOT_ASKED |

## F. Operations & UAT (8)

| Question ID | Question | BA Objective | User Response | Evidence | Decision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | File KH chưa cập nhật thì có tiếp tục gửi thông báo không? | Stale data | TBD | TBD | TBD | NOT_ASKED |
| F02 | Không đọc được file thì ai chịu trách nhiệm xử lý? | Error owner | TBD | TBD | TBD | NOT_ASKED |
| F03 | Có cần xem lịch sử email tự động đã gửi không? | Audit | TBD | TBD | TBD | NOT_ASKED |
| F04 | Có cần gửi lại email thủ công không? | Recovery | TBD | TBD | TBD | NOT_ASKED |
| F05 | Email chứa thông tin nào không được chia sẻ ngoài nhóm? | Security | TBD | TBD | TBD | NOT_ASKED |
| F06 | Chức năng nào cần triển khai trước nhất? | Priority | TBD | TBD | TBD | NOT_ASKED |
| F07 | Đánh giá thành công dựa vào tiêu chí nào? | Acceptance | TBD | TBD | TBD | NOT_ASKED |
| F08 | Chị có thể phối hợp UAT với dữ liệu thực trong 1–2 tuần không? | Readiness | TBD | TBD | TBD | NOT_ASKED |

## Priority interview guide (19 questions for the first stakeholder workshop)

The full questionnaire remains above; this is the short list that gates automation feasibility, source data, triggers, date and readiness definitions, recipients, approval, exceptions, ownership and UAT readiness. Source guidance: 45-60 minutes for the walkthrough and priority questions; the full set may need another session or a written response.

| # | Question ID | Question | Why it is a priority |
| ---: | --- | --- | --- |
| 1 | A01 | Chị có thể thao tác lại quy trình theo dõi đơn hàng và gửi chứng từ cho XNK hiện tại không? | AS-IS walkthrough: everything else depends on it |
| 2 | A05 | File kế hoạch lưu trên máy cá nhân, ổ chung, OneDrive hay SharePoint? | Where the files live decides the n8n connector and feasibility |
| 3 | A07 | File của các MER có cùng cấu trúc và tên cột không? | Whether all Merchandiser files share one structure decides mapping effort |
| 4 | A10 | Chị muốn gửi tự động hoàn toàn hay kiểm tra trước? | Fully automatic vs. pre-review decides approval design |
| 5 | B01 | Chị có thể cung cấp folder đang lưu PL không? | Source path / folder access |
| 6 | B04 | Làm thế nào phân biệt PL dự kiến với PL thực xuất? | How actual differs from planned Packing List: no reliable signal means no automation |
| 7 | B07 | Copy PL vào folder có nghĩa chứng từ đã xác nhận hoàn chỉnh chưa? | Whether saving into the folder is the business confirmation trigger |
| 8 | B09 | PL điều chỉnh sau khi gửi: tự gửi lại hay xác nhận trước? | Resend policy for revised Packing Lists |
| 9 | B11 | Người nhận XNK cố định hay theo khách hàng, nhà máy, thị trường? | Recipient routing for XNK (fixed or by customer/factory/market) |
| 10 | C02 | Ngày xuất là ETD, Ex-factory Date, ngày giao hay ngày khác? | Which date is the "shipment date" (ETD, ex-factory, delivery) |
| 11 | C05 | Tính ngày lịch hay ngày làm việc? | Calendar vs. working days for D-7 / D-5 |
| 12 | C08 | Xuất một phần có tiếp tục nhắc phần chưa xuất không? | Partial shipment handling |
| 13 | D01 | Ngày đồng bộ trong quy trình hiện tại chính xác là ngày nào? | What exactly the material synchronization date is |
| 14 | D04 | Thế nào được xem là NPL đã về đủ? | Official definition of "materials ready" (L1-L4) |
| 15 | D06 | File có số lượng cần, đã về, còn thiếu không? | Whether quantities exist; otherwise status-only MVP |
| 16 | E04 | Gửi kế hoạch tháng hiện tại hay tháng tiếp theo? | Current vs. next month reporting period |
| 17 | E10 | Ai xác nhận Plan trước khi gửi XNK? | Who approves the Shipping Plan before XNK receives it |
| 18 | F02 | Không đọc được file thì ai chịu trách nhiệm xử lý? | Operational owner for read/execution failures |
| 19 | F08 | Chị có thể phối hợp UAT với dữ liệu thực trong 1–2 tuần không? | Availability for 1-2 week UAT with real data |

## Evidence collection checklist

- [ ] Actual Order Tracking Excel
- [ ] Additional Merchandiser tracking file for comparison
- [ ] Actual Packing List samples (5-10)
- [ ] Planned Packing List samples
- [ ] Revised Packing List samples
- [ ] Folder structure (path and screenshot)
- [ ] Sample PL distribution email
- [ ] Monthly Shipping Plan template
- [ ] Recipient list and routing matrix (MER / XNK / PUR)
- [ ] Shipment date definition
- [ ] Material synchronization date definition
- [ ] Material readiness definition
- [ ] Partial shipment rules
- [ ] Current operational volume
- [ ] Current manual processing time (ROI baseline)

Related: [[../10_Governance/Decision_Log]] | [[../05_Requirements/Use_Cases]] | [[Business_Context]]
