---
type: "brd"
project: "MER_ShippingOperationsAutomation_v1.0.0"
source_project: "MER_ShippingOperationsAutomation_v1.0.0.md"
source_event: "PPJ-PROJECT-REGISTRATION-MER_ShippingOperationsAutomation_v1.0.0-20261202"
source_document: "Evidence/MER_Shipping_Operations_Automation_v1.0.md"
last_verified: "2026-12-02"
confidence: "Needs Confirmation"
documentation_status: "Current Working Document"
evidence_class: "PROPOSED_SOLUTION unless stated"
---
# Business Requirements Document (BRD)

> Trạng thái: **Business Discovery - Đề xuất**. Tài liệu này tổng hợp yêu cầu ban đầu từ [[../Evidence/MER_Shipping_Operations_Automation_v1.0|nguồn]]. Chưa có xác nhận của đơn vị nghiệp vụ; các mục "đề xuất" chưa phải yêu cầu đã duyệt.

## 1. Bối cảnh nghiệp vụ

Team Merchandise hiện có bốn nhu cầu tự động hóa liên quan đến chứng từ và kế hoạch xuất hàng: (UC01) gửi Packing List thực xuất cho XNK; (UC02) nhắc lịch xuất hàng trước 5-7 ngày; (UC03) cảnh báo NPL chưa đủ trước ngày đồng bộ 7 ngày; (UC04) gửi Shipping Plan hằng tháng cho XNK.

## 2. Vấn đề hiện tại

Các thao tác theo dõi và gửi thông tin đang làm thủ công trên Excel và thư mục chứng từ, dễ quên, chậm hoặc sai (câu hỏi A04). **Khối lượng và thời gian thực tế chưa được đo** (A02, A03); mọi con số ROI chỉ là minh họa.

## 3. Mục tiêu (đề xuất)

Giảm thao tác thủ công; gửi đúng thông tin cho đúng người, đúng thời điểm; phát hiện rủi ro sớm; truy vết được kết quả xử lý.

## 4. Các bên liên quan

| Vai trò | Người / nhóm | Trạng thái |
| --- | --- | --- |
| Business Owner | TBD | Chưa xác nhận |
| Business Analyst | Kohaku | Theo đăng ký portfolio |
| Technical Owner | TBD | Chưa xác nhận |
| Người dùng chính | Merchandiser (MER) | Số lượng chưa đo (giả định minh họa: 10) |
| Người nhận | XNK; PUR, Planning, Warehouse (UC03, chưa xác nhận) | Ma trận người nhận chưa có |
| IT / Infra | Storage, email, triển khai n8n | Chưa xác nhận |

## 5. Phạm vi

**Trong phạm vi MVP (đề xuất):** Excel theo dõi đơn hàng, thư mục chứng từ, n8n, email, validation, cấu hình, audit log, xử lý ngoại lệ.

**Ngoài phạm vi:** xây ERP mới; mặc định tích hợp WFX/DWH; AI Agent toàn diện; OCR phức tạp; triển khai production; gửi email thật trong giai đoạn tài liệu này.

## 6. Quy trình AS-IS / TO-BE

Xem [[../03_Process/AS_IS_Process]] (sơ bộ, chưa xác nhận bởi walkthrough) và [[../03_Process/TO_BE_Process]] (đề xuất).

## 7. Yêu cầu chức năng

Xem [[../05_Requirements/Functional_Requirements]] và [[../05_Requirements/Use_Cases]].

| Use case | Yêu cầu (từ đề nghị ban đầu) | Phần đề xuất |
| --- | --- | --- |
| UC01 | Phát hiện PL mới và gửi PL **thực xuất** cho XNK | Kiểm tra file ổn định, chống trùng, revision, retry |
| UC02 | Nhắc lịch xuất trước 5-7 ngày | Nhắc D-7 và D-5, digest theo MER, catch-up |
| UC03 | Cảnh báo NPL chưa đủ tại D-7 trước ngày đồng bộ | Mức severity, UNKNOWN, escalation |
| UC04 | Gửi Shipping Plan hằng tháng cho XNK | Gửi file có sẵn hoặc tự tạo; phê duyệt |

## 8. Yêu cầu phi chức năng

Auditability 100%, idempotency, bảo mật theo quyền tối thiểu, allowlist người nhận, múi giờ Asia/Ho_Chi_Minh, cấu hình có kiểm soát. Chi tiết: [[../05_Requirements/Functional_Requirements]].

## 9. Quy tắc nghiệp vụ

18 quy tắc BR01-BR18 (5 yêu cầu, 10 đề xuất, 3 cần xác nhận): [[Scope_and_Business_Rules]].

## 10. Yêu cầu dữ liệu

Mô hình logic dùng chung cho UC02-UC04: [[../04_Data/Data_Spec]]. Tên trường là đề xuất, **chưa phải** tiêu đề cột Excel thật.

## 11. Khả năng áp dụng AI

AI **không bắt buộc** cho MVP. Ưu tiên rule và workflow; AI/OCR chỉ khi quy tắc thường không đủ và đã được duyệt bảo mật. Xem ma trận ở [[../06_Solution/Solution_Overview]].

## 12. Kiểm tra bởi con người

Bắt buộc cho: người nhận không xác định, tệp không phân loại được, revision chưa có quy tắc, Shipping Plan nếu yêu cầu phê duyệt, các trạng thái UNCERTAIN.

## 13. Ngoại lệ và phương án dự phòng

File đang copy, đã gửi, hỏng/có mật khẩu, thiếu người nhận, lỗi email, dữ liệu cũ, ngày trống, trạng thái lạ, plan rỗng/sai kỳ. Dự phòng: quy trình thủ công hiện tại. Xem [[../10_Governance/Risks_Issues]].

## 14. Rủi ro và phụ thuộc

18 rủi ro sơ bộ R01-R18: [[../10_Governance/Risks_Issues]]. Phụ thuộc: [[../10_Governance/Dependencies]].

## 15. Tiêu chí thành công (đề xuất)

KPI và ROI: [[../01_Management/KPI_and_ROI_Model]]. Nghiệm thu: 20 kịch bản UAT + kiểm thử kỹ thuật bổ sung: [[../07_Test_UAT/UAT_Cases]]. Chưa thực hiện kiểm thử nào.

## 16. Câu hỏi mở

70 câu hỏi khảo sát: [[Discovery_Questions]]. Câu hỏi then chốt: định nghĩa PL thực xuất, ngày xuất hàng, ngày đồng bộ, "NPL đủ", người nhận, kỳ báo cáo, người phê duyệt, vị trí file.

## 17. Bước tiếp theo

1. BA tổ chức workshop và walkthrough. 2. MER cung cấp file mẫu và định nghĩa. 3. IT xác nhận storage, email, triển khai n8n. 4. BA chốt rule, mapping, đặc tả workflow, UAT. 5. Chạy shadow run trước khi bật gửi tự động.
