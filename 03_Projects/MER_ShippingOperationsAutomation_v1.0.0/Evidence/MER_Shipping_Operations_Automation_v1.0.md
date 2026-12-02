---
title: MER Shipping Operations Automation
version: 1.0
status: Business Discovery — Proposed
date: 2026-12-02
tags: [PPJ, merchandising, automation, n8n, shipping, business-analysis]
---

# MER_Shipping_Operations_Automation_v1.0

> [!abstract] Executive Summary
> Tự động hóa bốn nghiệp vụ Merchandise: gửi Packing List thực xuất, nhắc lịch xuất hàng, cảnh báo thiếu NPL trước ngày đồng bộ và gửi Shipping Plan hằng tháng cho XNK. Ưu tiên workflow automation, business rules và tích hợp dữ liệu; chỉ dùng AI khi rule thông thường không đủ.

## 1. Tổng quan

| ID | Use Case | Trigger | Mục tiêu |
|---|---|---|---|
| UC01 | Actual Packing List Distribution | PL mới trong folder | Gửi chứng từ thực xuất cho XNK |
| UC02 | Shipment Deadline Reminder | Hằng ngày | Nhắc lịch xuất trước 5–7 ngày |
| UC03 | Material Readiness Alert | Hằng ngày | Cảnh báo NPL chưa đủ trước ngày đồng bộ 7 ngày |
| UC04 | Monthly Shipping Plan Distribution | Hằng tháng | Gửi KH xuất hàng cho XNK |

**Mục tiêu:** giảm thời gian thao tác thủ công, gửi thông tin đúng người và đúng thời điểm, phát hiện rủi ro sớm, truy vết được kết quả xử lý.

**Phạm vi MVP:** Excel, folder chứng từ, n8n, email, validation, cấu hình, audit log và xử lý ngoại lệ. Không xây ERP mới, không mặc định tích hợp WFX/DWH hoặc AI Agent toàn diện.

## 2. Kiến trúc tổng thể

```mermaid
graph TD
 A[Packing List Folder] --> C[Data Ingestion and Validation]
 B[Order Tracking Excel] --> C
 C --> D[n8n Automation Engine]
 D --> W1[WF01 Packing List Distribution]
 D --> W2[WF02 Shipment Reminder]
 D --> W3[WF03 Material Readiness]
 D --> W4[WF04 Monthly Shipping Plan]
 R[Business Rules and Configuration] --> D
 W1 --> E[Email Service]
 W2 --> E
 W3 --> E
 W4 --> E
 D --> L[Automation Log]
 D --> H[Human Review and Exceptions]
```

Người dùng giữ cách làm việc hiện tại với Excel và folder. Sau khi nguồn WFX/DWH được kiểm chứng, có thể thay nguồn dữ liệu mà vẫn giữ business rules. WFX và DWH là hai nguồn/lớp khác nhau, không mặc định đồng nhất.

## 3. Chi tiết Use Case

### UC01 — Tự động gửi Packing List thực xuất

**Actor:** Merchandise, XNK, IT Operations. **Trigger:** PL mới xuất hiện trong folder được cấu hình. **Preconditions:** quyền đọc file, người nhận được duyệt, quy tắc xác nhận PL thực xuất. **Postcondition:** chứng từ được gửi đúng người và ghi log, hoặc được chuyển ngoại lệ.

Các vấn đề cần giải quyết: PL thực xuất hay dự kiến; file đã hoàn tất hay đang copy; đã gửi chưa; bản mới hay điều chỉnh; người nhận nào phù hợp.

```mermaid
graph TD
 A[Copy PL vào folder] --> B[Phát hiện file mới]
 B --> C[Kiểm tra file ổn định]
 C --> D[Validate format and classify]
 D --> E{PL hợp lệ và chưa gửi?}
 E -->|Yes| F[Xác định người nhận]
 F --> G[Gửi email kèm file gốc]
 G --> H[Ghi Send Log]
 E -->|No| I[Skip duplicate or human review]
```

| Phương án | Cách nhận diện | Ưu tiên |
|---|---|---:|
| Folder riêng | File hợp lệ trong folder PL thực xuất được xem là sẵn sàng | 1 |
| Naming convention | PL, Actual, Final hoặc quy tắc tên được duyệt | 2 |
| Rule-based extraction | Kiểm tra tiêu đề, nội dung, cấu trúc | 3 |
| AI classification | Biểu mẫu và tên không đồng nhất | 4 |
| OCR + AI | File scan hoặc hình ảnh | 5 |

```text
Shipping/
├── Packing_List/
│   ├── 01_DRAFT/
│   ├── 02_READY_TO_SEND/
│   ├── 03_SENT/
│   └── 04_EXCEPTION/
└── Shipping_Plan/
```

Folder READY_TO_SEND chỉ được xem là xác nhận nghiệp vụ nếu Merchandise đồng ý. Không mặc định di chuyển file nguồn. AI không thể tự chứng minh chứng từ đã được xác nhận thực xuất nếu không có tín hiệu nghiệp vụ đáng tin cậy.

| Trường hợp | System Response |
|---|---|
| PL mới hợp lệ | Gửi tự động |
| Tài liệu không phải PL | Không gửi |
| File đang copy | Chờ ổn định, kiểm tra lại |
| File đã gửi | Skip và log |
| PL điều chỉnh | Áp dụng revision rule đã duyệt |
| File hỏng, có mật khẩu | Exception |
| Không xác định người nhận | Human Review |
| Email lỗi | Retry có kiểm soát hoặc xử lý ngoại lệ |

**Email template (minh họa):**

```text
To: XNK Team
Cc: Responsible Merchandiser
Subject: [ACTUAL PL] – [Customer] – [Style/PO]

Dear XNK Team,

Please find attached the actual Packing List for the following shipment:
Customer: [Customer]
Style / PO: [Style / PO]
Shipment Date: [Actual Shipment Date]

Please proceed with the relevant export documentation.

Best regards,
Merchandise Automation System
```

Chỉ điền trường động khi có nguồn đáng tin cậy; nếu thiếu thì dùng mẫu email đơn giản. Đính kèm file gốc, không tự sửa chứng từ.

### UC02 — Nhắc ngày xuất hàng trước 5–7 ngày

**Actor:** Merchandise. **Trigger:** daily schedule. **Input:** file KH theo dõi đơn hàng. **Output:** danh sách shipment sắp đến hạn theo người phụ trách.

`DaysRemaining = ShipmentDate - Today`

```mermaid
graph LR
 A[D-7 Nhắc lần 1] --> B[D-5 Nhắc lần 2]
 B --> C[D-1 Escalation đề xuất]
 C --> D[D0 Xuất hàng]
```

| Điều kiện | Hành động đề xuất |
|---|---|
| Còn 7 ngày | Nhắc lần đầu |
| Còn 5 ngày | Nhắc lần hai nếu chưa hoàn tất |
| Còn 1 ngày | Cảnh báo bổ sung nếu được duyệt |
| Quá ngày xuất | Overdue nếu chưa xuất |
| Đã xuất hoàn tất | Ngừng nhắc |
| Đã hủy | Loại khỏi danh sách |
| Thay đổi ngày xuất | Tính lại lịch nhắc |

Ưu tiên email digest theo Merchandiser thay vì một email cho mỗi dòng. Cần cơ chế catch-up khi workflow bỏ lỡ mốc D−7/D−5 hoặc đơn hàng mới được nhập trong cửa sổ cảnh báo; quy tắc cụ thể cần duyệt. Xác nhận ngày lịch hay ngày làm việc.

| Field nghiệp vụ | Mục đích |
|---|---|
| Customer | Khách hàng |
| Style | Mã hàng |
| PO / OC | Đơn hàng |
| Shipment ID / Delivery Lot | Đợt giao |
| Planned Shipment Date | Ngày nhắc |
| Actual Shipment Date | Kiểm tra đã xuất |
| Shipment Status | Loại hoàn tất/hủy |
| Responsible Merchandiser | Routing |
| Order Quantity | Quy mô đơn hàng |
| Shipped Quantity | Xuất từng phần |

Không dùng Style làm khóa duy nhất vì một Style có nhiều PO và nhiều đợt xuất.

### UC03 — Cảnh báo NPL chưa đủ trước ngày đồng bộ 7 ngày

**Actor:** MER, PUR, Planning, Warehouse (routing cần xác nhận). **Trigger:** daily schedule. **Input:** ngày đồng bộ, trạng thái NPL và dữ liệu chi tiết nếu có. **Output:** cảnh báo thiếu NPL hoặc chất lượng dữ liệu.

| Level | Định nghĩa NPL đủ |
|---|---|
| L1 Delivered | Nhà cung cấp đã giao |
| L2 Received | Kho đã nhận |
| L3 Available | Đã nhập kho, đạt QC, khả dụng |
| L4 Allocated | NPL khả dụng phân bổ đúng đơn |

Cần thống nhất định nghĩa chính thức. Không mặc định L4 nếu nghiệp vụ đang dùng L1/L2.

| Tiêu chí | V1 Excel-based | V2 Data-driven |
|---|---|---|
| Nguồn | File KH | WFX/DWH hoặc nguồn xác nhận |
| Logic | Đọc status đủ/chưa đủ | So sánh nhu cầu với lượng khả dụng |
| Chi tiết | Theo đơn hàng | Theo từng NPL |
| Phụ thuộc | User cập nhật Excel | Mapping, allocation, QC, chất lượng dữ liệu |
| Độ phức tạp | Thấp–trung bình | Trung bình–cao |

Khi chỉ có status, không tự tạo số lượng thiếu. Khi dữ liệu chi tiết hợp lệ, tính trên từng NPL với đơn vị đo thống nhất:

`ShortageQty = max(RequiredQty - ReadyQty, 0)`

`DaysToSync = SyncDate - Today`

Cảnh báo nếu còn 0–7 ngày và NPL thiếu. Xử lý quá hạn theo escalation rule.

**Ví dụ giả lập: OC-00125, còn 5 ngày đến đồng bộ.**

| NPL | Ready / Required | Readiness | Thiếu |
|---|---|---:|---|
| Fabric | 950 / 1.000 m | 95% | 50 m |
| Button | 7.000 / 10.000 pcs | 70% | 3.000 pcs |
| Zipper | 1.000 / 1.000 pcs | 100% | 0 |
| Label | 400 / 1.000 pcs | 40% | 600 pcs |

Kết quả: 3/4 loại chưa đủ. Không lấy trung bình phần trăm khác đơn vị để kết luận readiness.

| Điều kiện | Severity | Hành động |
|---|---|---|
| Hơn 7 ngày, thiếu | Monitoring | Theo dõi |
| 4–7 ngày, thiếu | Warning | Nhắc MER/PUR |
| 1–3 ngày, thiếu | High | Yêu cầu ETA |
| Đến/quá ngày đồng bộ, thiếu | Critical | Escalation |
| Đủ NPL | Resolved | Đóng cảnh báo |
| Không đủ dữ liệu | Unknown | Yêu cầu cập nhật |

UNKNOWN không đồng nghĩa READY. Các mức severity và tần suất nhắc là đề xuất.

### UC04 — Shipping Plan hằng tháng

**Actor:** Merchandise, XNK. **Trigger:** monthly schedule. **Input:** Shipping Plan đã xác nhận hoặc file KH theo dõi đơn hàng. **Output:** file báo cáo đúng kỳ và email.

| Phương án | Mô tả |
|---|---|
| File Distribution | Gửi nguyên file đã xác nhận |
| Automated Report Generation | Lọc và tổng hợp từ file KH |

Ưu tiên gửi nguyên file nếu đã có mẫu chính thức; nếu hiện phải tổng hợp thủ công thì xây report generation.

```mermaid
graph TD
 A[Monthly Schedule] --> B[Load latest approved source]
 B --> C[Validate period and data]
 C --> D[Filter shipments]
 D --> E[Generate Shipping Plan Excel]
 E --> F{Approval required?}
 F -->|Yes| G[Human approval]
 F -->|No| H[Send email to XNK]
 G -->|Approved| H
 G -->|Rejected| J[Notify MER]
 H --> I[Archive and log]
```

Ví dụ dữ liệu giả lập (không phải mẫu chính thức):

| Customer | Style | PO | Qty | ETD | Destination | MER |
|---|---|---|---:|---|---|---|
| Customer A | ST001 | PO101 | 5.000 | 05/12 | US | MER01 |
| Customer B | ST002 | PO102 | 8.000 | 12/12 | EU | MER02 |
| Customer C | ST003 | PO103 | 3.500 | 20/12 | JP | MER01 |

Cần xác nhận ngày gửi, tháng báo cáo, cách gửi lại, phê duyệt, nội dung và phạm vi tổng hợp.

## 4. Bộ câu hỏi khảo sát Merchandise — 70 câu

Thời lượng tham khảo: 45–60 phút để walkthrough và chốt câu hỏi ưu tiên; bộ đầy đủ có thể cần thêm buổi hoặc trả lời bằng file. Ghi nhận Actual Answer, Evidence, Owner và Open Question cho từng câu.

### A. Tổng quan quy trình và dữ liệu (10)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| A01 | Chị có thể thao tác lại quy trình theo dõi đơn hàng và gửi chứng từ cho XNK hiện tại không? | AS-IS |
| A02 | Trung bình mỗi ngày chị theo dõi bao nhiêu mã hàng, PO và đợt xuất? | Volume |
| A03 | Mỗi ngày mất bao nhiêu thời gian kiểm tra và gửi thông báo? | ROI baseline |
| A04 | Công việc nào thường bị quên, chậm hoặc sai sót? | Pain points |
| A05 | File kế hoạch lưu trên máy cá nhân, ổ chung, OneDrive hay SharePoint? | Connectivity |
| A06 | Mỗi MER có file riêng hay cả team dùng chung? | Architecture |
| A07 | File của các MER có cùng cấu trúc và tên cột không? | Standardization |
| A08 | File cập nhật khi nào, bởi ai, bao nhiêu lần/ngày? | Freshness |
| A09 | Team sử dụng Outlook, Gmail hay email khác? | Integration |
| A10 | Chị muốn gửi tự động hoàn toàn hay kiểm tra trước? | Approval |

### B. Packing List (14)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| B01 | Chị có thể cung cấp folder đang lưu PL không? | Source path |
| B02 | PL tạo từ WFX, Excel thủ công hay hệ thống khác? | Origin |
| B03 | PL thực xuất là Excel, PDF hay cả hai? | Processing |
| B04 | Làm thế nào phân biệt PL dự kiến với PL thực xuất? | Classification |
| B05 | Tên file có quy tắc chung không? | Naming |
| B06 | Folder có Invoice, Booking, Shipping Instruction hoặc tài liệu khác không? | False positive |
| B07 | Copy PL vào folder có nghĩa chứng từ đã xác nhận hoàn chỉnh chưa? | Trigger |
| B08 | PL thường xuyên được sửa sau khi lưu không? | Version control |
| B09 | PL điều chỉnh sau khi gửi: tự gửi lại hay xác nhận trước? | Resend |
| B10 | Một PL tương ứng một PO, một Style hay nhiều đơn? | Granularity |
| B11 | Người nhận XNK cố định hay theo khách hàng, nhà máy, thị trường? | Routing |
| B12 | Chị có thể cung cấp mẫu email gửi PL hiện tại không? | Template |
| B13 | Sau khi gửi thành công, chị muốn nhận xác nhận thế nào? | Feedback |
| B14 | Trường hợp nào tuyệt đối không được tự gửi PL? | Exception |

Thu thập 5–10 PL thực xuất, PL dự kiến, PL điều chỉnh, ảnh folder và email mẫu.

### C. Nhắc ngày xuất hàng (12)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| C01 | Cột nào trong file KH dùng theo dõi ngày xuất? | Field |
| C02 | Ngày xuất là ETD, Ex-factory Date, ngày giao hay ngày khác? | Definition |
| C03 | Một mã hàng có nhiều ngày xuất không? | Granularity |
| C04 | Nhắc một lần D−7 hay cả D−7 và D−5? | Frequency |
| C05 | Tính ngày lịch hay ngày làm việc? | Date calculation |
| C06 | Nhận thông báo vào khung giờ nào? | Schedule |
| C07 | Thông tin nào xác nhận đơn đã xuất xong? | Completion |
| C08 | Xuất một phần có tiếp tục nhắc phần chưa xuất không? | Partial shipment |
| C09 | Ngày xuất thay đổi có cần báo riêng không? | Change detection |
| C10 | Gửi riêng theo MER hay tổng hợp cả team? | Routing |
| C11 | Quá ngày xuất chưa hoàn thành thì ai nhận cảnh báo? | Escalation |
| C12 | Email cần thông tin gì để chị xử lý ngay? | Output |

### D. Cảnh báo NPL (16)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| D01 | Ngày đồng bộ trong quy trình hiện tại chính xác là ngày nào? | Definition |
| D02 | Ngày đồng bộ lấy từ file KH, Planning hay Production? | Source of truth |
| D03 | Quản lý đồng bộ theo Style, PO, OC hay đợt sản xuất? | Granularity |
| D04 | Thế nào được xem là NPL đã về đủ? | Readiness |
| D05 | Theo dõi tình trạng NPL cấp đơn hay từng mã NPL? | Detail |
| D06 | File có số lượng cần, đã về, còn thiếu không? | Calculation |
| D07 | NPL về kho nhưng chưa đạt QC được tính đủ không? | QC |
| D08 | NPL đã về nhưng dùng cho đơn khác được tính không? | Allocation |
| D09 | NPL thay thế đã duyệt được tính vào đủ không? | Substitution |
| D10 | Loại NPL nào được phép về sau ngày đồng bộ? | Exception |
| D11 | Có dung sai thiếu được chấp nhận không? | Tolerance |
| D12 | Không có dữ liệu cập nhật thì cảnh báo hay bỏ qua? | Missing data |
| D13 | File có ETA từng loại NPL chưa về không? | Risk information |
| D14 | Phát hiện thiếu thì báo MER, PUR hay Planning? | Ownership |
| D15 | Chỉ cảnh báo D−7 hay nhắc tiếp đến khi đủ? | Lifecycle |
| D16 | Điều kiện đóng cảnh báo và xác nhận đã xử lý? | Resolution |

### E. Shipping Plan (10)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| E01 | Chị lập Shipping Plan bằng cách nào? | AS-IS |
| E02 | Plan tổng hợp trực tiếp từ file KH theo dõi đơn hàng không? | Lineage |
| E03 | XNK cần nhận kế hoạch vào ngày nào hằng tháng? | Schedule |
| E04 | Gửi kế hoạch tháng hiện tại hay tháng tiếp theo? | Period |
| E05 | Chị có thể cung cấp mẫu Shipping Plan XNK đang dùng không? | Format |
| E06 | Những cột nào bắt buộc? | Data spec |
| E07 | Tách theo khách hàng, nhà máy hay tổng hợp chung? | Aggregation |
| E08 | Có đưa đơn chưa xác nhận ngày xuất vào không? | Inclusion |
| E09 | Kế hoạch thay đổi sau khi gửi có gửi cập nhật không? | Revision |
| E10 | Ai xác nhận Plan trước khi gửi XNK? | Approval |

### F. Vận hành, ngoại lệ và nghiệm thu (8)

| ID | Câu hỏi | Mục đích BA |
|---|---|---|
| F01 | File KH chưa cập nhật thì có tiếp tục gửi thông báo không? | Stale data |
| F02 | Không đọc được file thì ai chịu trách nhiệm xử lý? | Error owner |
| F03 | Có cần xem lịch sử email tự động đã gửi không? | Audit |
| F04 | Có cần gửi lại email thủ công không? | Recovery |
| F05 | Email chứa thông tin nào không được chia sẻ ngoài nhóm? | Security |
| F06 | Chức năng nào cần triển khai trước nhất? | Priority |
| F07 | Đánh giá thành công dựa vào tiêu chí nào? | Acceptance |
| F08 | Chị có thể phối hợp UAT với dữ liệu thực trong 1–2 tuần không? | Readiness |

## 5. Thiết kế kỹ thuật n8n

### 5.1. Kết nối nguồn file

| Nơi lưu | Cách kết nối | Lưu ý |
|---|---|---|
| Windows Local Folder | Local File Trigger hoặc polling | Self-hosted, máy chạy liên tục |
| Shared Folder / NAS | Mount SMB, polling | Kiểm tra quyền service account, file lock |
| OneDrive | Microsoft OneDrive Trigger | Kiểm tra quyền Microsoft 365 |
| SharePoint | Schedule Trigger + Graph API | Kiểm tra tenant permissions |
| Google Drive | Google Drive Trigger | Kiểm tra quyền và thư mục |

Local File Trigger chỉ phù hợp self-hosted; kiểm tra việc node bị tắt mặc định theo phiên bản n8n. Với SMB/NAS ưu tiên polling và file stability checks. Nếu chạy Docker phải mount folder vào container; đường dẫn Windows host không tự xuất hiện trong container. Cơ chế liệt kê file phải tương thích môi trường triển khai.

### 5.2. Workflow inventory

| ID | Workflow | Trigger |
|---|---|---|
| MER-WF-01 | PL Auto Distribution | File event / Polling |
| MER-WF-02 | Shipment Deadline Reminder | Daily |
| MER-WF-03 | Material Readiness Alert | Daily |
| MER-WF-04 | Monthly Shipping Plan | Monthly |
| MER-SUB-01 | Order Tracking Data Loader | Called by workflow |
| MER-SUB-02 | Data Validation & Normalization | Called by workflow |
| MER-SUB-03 | Email Notification & Audit | Called by workflow |
| MER-SUB-04 | Error Handling & Recovery | Error Trigger |

### 5.3. Node mapping

| WF01 Node / Component | Responsibility |
|---|---|
| Schedule / File Trigger | Phát hiện file mới hoặc polling 5 phút |
| File Retrieval | Đọc file binary / metadata |
| Code + Crypto | File stability, SHA-256 của binary gốc |
| Postgres / Data Table | Lookup trạng thái, chống trùng; ưu tiên DB unique constraint cho atomic claim |
| IF + Extract From File | Kiểm tra format và nội dung |
| Optional AI Classifier | Phân loại khi rule không đủ |
| IF / Switch | Valid / Duplicate / Review / Reject |
| Execute Sub-workflow | Gửi attachment gốc và ghi log |

Lưu binary gốc hoặc tham chiếu an toàn trước khi extraction để attachment không bị mất qua các node. Không gửi dữ liệu chứng từ vào AI bên ngoài nếu chưa có phê duyệt bảo mật. AI chỉ đề xuất phân loại; tín hiệu xác nhận actual/final phải do nghiệp vụ quy định.

```mermaid
graph TD
 A[Schedule Trigger] --> B[Order Data Loader]
 B --> C[Validate and Normalize]
 C --> D[Calculate Days Remaining]
 D --> E[Filter Pending Shipments]
 E --> F[Check Alert History]
 F --> G[Group by Merchandiser]
 G --> H[Generate Email Digest]
 H --> I[Send Email and Log]
```

```mermaid
graph TD
 A[Schedule Trigger] --> B[Order Data Loader]
 B --> C[Validate Sync Date]
 C --> D[Check Material Status]
 D --> E{Material Ready?}
 E -->|Yes| F[Resolve Existing Alert]
 E -->|No| G[Calculate Risk Severity]
 E -->|Unknown| H[Data Quality Warning]
 G --> I[Group by Owner]
 H --> I
 I --> J[Send Alert and Log]
```

WF04 sử dụng flow ở UC04: Schedule → Load → Validate → Filter → Convert to File (XLSX) hoặc gửi file gốc → Approval nếu cần → Email → Log.

Node Extract From File hỗ trợ các dạng dữ liệu như XLS/XLSX/PDF; scan cần OCR riêng. Kiểm tra Excel formulas, merged cells và nhiều sheet bằng file thật. Schedule Trigger dùng timezone `Asia/Ho_Chi_Minh`; publish/activate theo phiên bản triển khai. Email dùng SMTP hoặc Microsoft Outlook/Gmail node tùy hạ tầng đã được duyệt.

## 6. Data Specification

```mermaid
graph TD
 A[MER File A] --> D[Data Adapter and Mapping]
 B[MER File B] --> D
 C[MER File C] --> D
 D --> E[Canonical Order Tracking Dataset]
 E --> F[Shipment Reminder]
 E --> G[Material Alert]
 E --> H[Shipping Plan]
```

### 6.1. Logical model — chưa phải mapping vật lý

| Logical Field | Type | UC02 | UC03 | UC04 |
|---|---|---|---|---|
| Customer | Text | X | X | X |
| Style_Code | Text | X | X | X |
| PO_Number | Text | X | X | X |
| OC_Number | Text | X | X | X |
| Shipment_ID | Text | X | | X |
| Factory | Text | | X | X |
| Order_Qty | Number | X | | X |
| Shipped_Qty | Number | X | | X |
| Planned_Shipment_Date | Date | X | | X |
| Actual_Shipment_Date | Date | X | | X |
| Material_Sync_Date | Date | | X | |
| Material_Status | Enum | | X | |
| Shipment_Status | Enum | X | | X |
| Material_ETA | Date | | X | |
| Merchandiser_ID | Text | X | X | X |
| Source_Updated_At | DateTime | X | X | X |

Giữ lineage: source file, sheet, row/business key, source version, ingestion timestamp. Phân biệt source raw, derived days/shortage, aggregated digest, AI-inferred classification và user-confirmed status. Không coi file modification time là bằng chứng từng dòng đã cập nhật.

### 6.2. Validation

| Vấn đề | Xử lý |
|---|---|
| Ngày trống | Không tính deadline; exception |
| Excel serial date | Chuẩn hóa ISO Date, kiểm tra date system |
| Nhiều format ngày | Dùng format đã xác nhận |
| Trùng PO/Style | Kiểm tra shipment lot/business key |
| Merged cells | Xử lý theo cấu trúc thật |
| Tên cột khác | Mapping configuration |
| Thiếu owner | Exception |
| File cũ | Freshness warning |
| Ngày xuất thay đổi | Tính lại lịch |
| Status lạ | UNKNOWN |
| Công thức chưa tính | Không dùng giá trị chưa xác minh |

MVP có thể dùng database nhỏ lưu snapshot, log, notification state; chưa cần DWH riêng. Mapping vật lý phải có file mẫu và owner xác nhận.

## 7. Business Rules Catalogue

| ID | Rule | Trạng thái |
|---|---|---|
| BR01 | Phát hiện PL mới trong folder | Yêu cầu |
| BR02 | Chỉ gửi PL thực xuất | Yêu cầu |
| BR03 | Không gửi file chưa copy xong | Đề xuất |
| BR04 | Không gửi trùng | Đề xuất |
| BR05 | Nhận diện phiên bản PL điều chỉnh | Cần xác nhận |
| BR06 | Nhắc xuất trước 5–7 ngày | Yêu cầu |
| BR07 | Không nhắc đơn hoàn tất | Đề xuất |
| BR08 | Tính lại khi đổi ngày xuất | Đề xuất |
| BR09 | Cảnh báo thiếu NPL tại D−7 đồng bộ | Yêu cầu |
| BR10 | Ngừng cảnh báo khi đủ NPL | Đề xuất |
| BR11 | Thiếu dữ liệu = UNKNOWN | Đề xuất |
| BR12 | Gửi Shipping Plan mỗi tháng | Yêu cầu |
| BR13 | Cấu hình ngày gửi và kỳ báo cáo | Cần xác nhận |
| BR14 | Routing đúng người nhận | Cần xác nhận |
| BR15 | Ghi lịch sử email | Đề xuất |
| BR16 | Retry có kiểm soát | Đề xuất |
| BR17 | Không gửi báo cáo rỗng/sai kỳ | Đề xuất; xác nhận có cần email nil report |
| BR18 | Không gửi dữ liệu ngoài phạm vi được phép | Đề xuất |

### 7.1. Configuration JSON (minh họa)

```json
{
  "timezone": "Asia/Ho_Chi_Minh",
  "pl_poll_minutes": 5,
  "shipment_reminder_days": [7, 5],
  "material_alert_days": 7,
  "daily_run_time": "08:00",
  "monthly_send_day": 25,
  "reporting_period": "next_month",
  "monthly_approval_required": true
}
```

Giá trị trên là default đề xuất từ prototype, chưa được user nghiệp vụ duyệt. Không hard-code lịch, routing và threshold vào từng node; lưu configuration có kiểm soát thay đổi.

## 8. Audit Trail & Risk Control

| Field | Mục đích |
|---|---|
| Execution_ID | Lần chạy |
| Workflow_ID | Chức năng |
| Business_Key | Đơn/chứng từ |
| Source_File | Nguồn |
| File_Hash | Nội dung file |
| Source_Version | Phiên bản |
| Triggered_At | Thời điểm |
| Recipient | Người nhận |
| Status | Trạng thái |
| Message_ID | Tham chiếu provider nếu có |
| Retry_Count | Số lần thử |
| Error_Message | Nguyên nhân |

### 8.1. Idempotency

| Workflow | Key đề xuất |
|---|---|
| WF01 | Document Business Key + File Hash |
| WF02 | Shipment Key + Shipment Date + Reminder Stage |
| WF03 | Order Key + Sync Date + Alert Stage |
| WF04 | Team + Reporting Month + Report Version |

Tên file không đủ chống trùng. Dùng hash binary và business key; lưu trạng thái atomic để tránh hai execution gửi đồng thời. File hash khác không mặc nhiên là PL mới hợp lệ: cần revision rule. Với digest, liên kết từng alert key tới email batch.

```mermaid
graph TD
 A[DETECTED] --> B[VALIDATED]
 B --> C[SENDING]
 B --> D[REVIEW]
 C --> E[SENT]
 C --> F[FAILED]
 C --> G[UNCERTAIN]
 G --> H[Reconcile with mail provider or manual review]
 H --> E
 H --> F
```

Email timeout có thể xảy ra sau khi provider đã chấp nhận. Không retry mù; đối soát mail log hoặc chuyển human review. SENT nghĩa provider đã chấp nhận theo tín hiệu có được, không chứng minh người nhận đã đọc hoặc inbox đã nhận. Không cam kết exactly-once qua SMTP chỉ bằng database log.

Security: service account quyền tối thiểu; recipient allowlist; secrets trong credential store; không log nội dung nhạy cảm quá mức; retention và phân quyền audit theo IT policy. Có manual fallback nếu workflow ngừng chạy.

## 9. Acceptance Criteria & UAT

| ID | Scenario | Expected result |
|---|---|---|
| TC01 | PL mới hợp lệ | Đúng email và attachment |
| TC02 | Copy PL đã gửi | Không gửi lại |
| TC03 | Đổi tên PL đã gửi | Vẫn nhận diện trùng |
| TC04 | File lớn đang copy | Chờ sẵn sàng |
| TC05 | PL dự kiến/tài liệu khác | Không gửi |
| TC06 | PL điều chỉnh | Theo revision rule |
| TC07 | Shipment còn 7 ngày | Nhắc đúng người |
| TC08 | Shipment hoàn tất | Không nhắc |
| TC09 | PO có hai đợt xuất | Theo dõi riêng |
| TC10 | Ngày xuất đổi | Tính lại lịch |
| TC11 | NPL thiếu D−7 | Cảnh báo |
| TC12 | NPL đủ D−7 | Không báo thiếu |
| TC13 | Thiếu NPL nhưng thiếu dữ liệu chi tiết | Giữ status đã biết, không bịa số lượng |
| TC14 | Thiếu ngày đồng bộ | Data quality exception |
| TC15 | Báo cáo tháng | Lọc đúng kỳ |
| TC16 | Plan chưa duyệt | Không gửi nếu cần approval |
| TC17 | Chạy lại sau lỗi | Không gửi trùng email thành công |
| TC18 | Email server lỗi | Log và notify operator |
| TC19 | File KH quá cũ | Freshness warning |
| TC20 | Hai execution xử lý một file | Một execution được quyền gửi |

UAT cần lưu input, expected, actual, evidence, pass/fail, owner. Shadow run tạo preview/draft nhưng không gửi thật trước khi approval production. Kiểm tra thêm trường hợp missed schedule, timeout không rõ trạng thái, file thiếu quyền truy cập và recipient sai.

## 10. ROI & KPI

Công thức:

`SavedHoursMonthly = Users × MinutesPerDay × Workdays / 60 × AutomationRate`

`GrossTimeValueMonthly = SavedHoursMonthly × HourlyLaborCost`

| Assumption minh họa | Giá trị |
|---|---:|
| Merchandiser | 10 |
| Thời gian hiện tại/người/ngày | 30 phút |
| Ngày làm việc/tháng | 22 |
| Tỷ lệ thời gian tiết kiệm | 80% |
| Chi phí lao động quy đổi/giờ | 100.000 VND |
| Tiết kiệm/tháng | 88 giờ |
| Tiết kiệm/năm | 1.056 giờ |
| Giá trị thời gian/tháng | 8,8 triệu VND |
| Giá trị thời gian/năm | 105,6 triệu VND |

Đây là giá trị năng lực lao động, không đồng nghĩa tiết kiệm tiền mặt. Chưa trừ chi phí triển khai, bảo trì, license, AI/OCR hay review. Đo baseline thực tế trước khi xác nhận ROI.

| KPI | Target MVP đề xuất |
|---|---:|
| PL hợp lệ xử lý thành công | ≥99% |
| Email trùng ngoài chủ đích | 0 |
| Gửi nhầm chứng từ trong UAT | 0 |
| Thời gian gửi sau khi file sẵn sàng | ≤5 phút (cần điều chỉnh polling để đạt SLA) |
| Shipment đủ điều kiện được nhắc | 100% |
| Cảnh báo NPL đúng theo nguồn hợp lệ | ≥99% |
| Shipping Plan gửi đúng lịch khi đủ điều kiện | 100% |
| Email có audit trail | 100% |
| Giảm thời gian thủ công | ≥70% |

Polling 5 phút cộng thời gian xác nhận file ổn định và gửi email có thể vượt SLA 5 phút; phải đo end-to-end và chốt lại cấu hình. Chỉ số chính xác cảnh báo phải đối soát với ground truth nghiệp vụ, không chỉ log workflow.

## 11. Roadmap triển khai

| Work package | W1 | W2 | W3 | W4 | W5 |
|---|:---:|:---:|:---:|:---:|:---:|
| Business Survey & Data Audit | X | | | | |
| Shared Data & Email Foundation | X | X | | | |
| WF01 Packing List | | X | | | |
| WF02 Shipment Reminder | | X | | | |
| WF04 Shipping Plan | | | X | | |
| WF03 Material Readiness | | | X | X | |
| Shadow Run & UAT | | | | X | |
| Production Rollout | | | | | X |

| Priority | Work package | Effort dự kiến | Lý do |
|---|---|---|---|
| P1 | Shipment Reminder | 2–3 ngày công | Rule đơn giản |
| P1 | Packing List Distribution | 3–5 ngày công | Giảm thao tác |
| P2 | Monthly Shipping Plan | 2–4 ngày công | Tái sử dụng dữ liệu |
| P2 | Material Readiness | 4–7 ngày công | Business rules phức tạp |
| P1 | Shared infrastructure/log/security | 3–5 ngày công | Nền tảng |
| P1 | SIT, UAT, rollout | 4–6 ngày công | Vận hành ổn định |

Tổng 18–30 ngày công; roadmap 5 tuần là ước tính tham khảo, phụ thuộc nguồn lực, file mẫu, quyền truy cập và UAT. Chưa bao gồm tích hợp WFX/DWH mới, OCR phức tạp hoặc chuẩn hóa diện rộng.

## 12. Business Discovery Checklist

- [ ] File KH theo dõi đơn hàng thực tế
- [ ] File KH của MER khác để đối chiếu
- [ ] 5–10 mẫu PL thực xuất
- [ ] PL dự kiến và PL điều chỉnh
- [ ] Đường dẫn, cấu trúc folder PL
- [ ] Mẫu email gửi PL cho XNK
- [ ] Mẫu Shipping Plan hằng tháng
- [ ] Danh sách người nhận MER/XNK/PUR
- [ ] Định nghĩa ngày xuất hàng và ngày đồng bộ
- [ ] Định nghĩa NPL về đủ
- [ ] Rule xuất hàng từng phần
- [ ] Thống kê volume và thời gian thao tác

## 13. Executive Recommendation

**File-based Automation First, Data-driven Intelligence Later.**

| Thành phần | MVP V1.0 | Future V2.0 |
|---|---|---|
| Data Source | Excel + Shared Folder | WFX/DWH/API |
| Automation | n8n | n8n + Data Services |
| PL Recognition | Folder + Rules | Intelligent Document Processing |
| Shipment | Deadline Reminder | Shipment Risk Monitoring |
| Material | Status-based Alert | Material Shortage Analytics |
| Reporting | Email/Excel | Management Dashboard |
| AI | Optional | Selective Integration |

Phù hợp nhóm sản phẩm Intelligent Operations & Risk Monitoring tại PPJ. Giá trị thực nằm ở giảm thao tác và quản trị ngoại lệ, không phải gắn nhãn AI.

> [!warning] Open Questions / Blockers
> Chưa có file KH thực tế, mẫu PL, folder path, quyền truy cập, mapping chính thức, định nghĩa actual PL, NPL đủ, ngày đồng bộ, email routing, revision rule và lịch báo cáo được duyệt. Chưa kiểm thử n8n thực tế. Các cấu hình, kiến trúc, KPI, effort và roadmap là đề xuất, không phải quyết định đã phê duyệt.

**Next actions:** BA tổ chức walkthrough; MER cung cấp mẫu và định nghĩa nghiệp vụ; IT/Infra xác nhận storage, email, n8n deployment; BA chốt rules, mapping, workflow specification và UAT; triển khai shadow run trước khi bật gửi tự động.

## 14. Tài liệu kỹ thuật tham khảo

- [n8n Local File Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.localfiletrigger/)
- [n8n Microsoft OneDrive Trigger](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.microsoftonedrivetrigger/)
- [n8n Extract From File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.extractfromfile/)
- [n8n Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/)
- [n8n Error Handling](https://docs.n8n.io/flow-logic/error-handling/)
- [n8n Sub-workflows](https://docs.n8n.io/flow-logic/subworkflows/)

Các đường dẫn là tài liệu tham khảo; cần đối chiếu phiên bản n8n đang cài đặt. Bản Markdown chuyển các sơ đồ tương tác thành Mermaid, configuration thành JSON, ROI thành bảng và công thức, checklist thành Markdown task list. Không chứa workflow JSON có thể import trực tiếp vào n8n.
