---
title: "PPJ | Wash Agent & Wash Costing — Master Project Consolidation"
project: COSTING_AGENTIC_PLATFORM_v1_1
version: "2.0-working-baseline"
as_of: 2026-12-01
latest_demo: 2026-11-27
status: "DEMO / PARTIAL_VERIFIED / RELEASE_GATED"
tags: [PPJ, Wash, IED, WTM, COMIT, AI, Automation, Costing]
---

# PPJ | WASH AGENT & WASH COSTING
## Master Project Consolidation & Solution Direction

> [!summary] Executive summary
> Dự án đã có tiến triển thực tế: Smart Copy Process/Routing và Image-to-Wash Code được trình diễn ngày 27/11/2026. Một số case ảnh trả được code phù hợp và có thể mở process/recipe tham khảo. Tuy nhiên, Smart Copy có dấu hiệu tác động history của process đã khóa và rủi ro phân quyền API; Image Search chưa giải quyết tốt màu, shade và ranking ở cấp process. Ưu tiên P0 là bảo toàn dữ liệu IED, kiểm soát quyền và ổn định thao tác copy. Song song nâng cấp retrieval theo code → color → effect → process, số hóa tri thức chuyên gia và xây dựng dữ liệu kiểm thử cho COMIT. R&D xác nhận quy trình; WTM/Costing phê duyệt giá; không tự báo giá từ ảnh.

**Ngày baseline:** 01/12/2026 · **Demo mới nhất:** 27/11/2026 · **Phạm vi:** R&D Wash, WTM, PPJ AI/Automation, GTAS IED/Costing, COMIT và Merch.

Tài liệu này là bản hợp nhất quản trị dự án, không phải xác nhận go-live hay thay thế quy định nghiệp vụ đã duyệt. Các mốc và KPI đề xuất cần owner xác nhận.

## 1. Nguồn, mức độ tin cậy và nguyên tắc cập nhật

| ID | Nguồn | Cách sử dụng |
|---|---|---|
| S1 | [Wash Costing Book – Version 1](https://documents.ppj-international.com/books/202615mercostingintelligencev11/page/wash-costing-book-version-1), bản Markdown dự án | Baseline mục tiêu, kiến trúc, hai phân hệ R&D/WTM và kết quả demo được báo cáo |
| S2 | PPJ-KTW-QĐ-03 Rev.01 – Mã hóa Code Wet chuẩn / Wash Code Standard, bản Approved, 6 trang | Nguồn quy định cho taxonomy và cấu trúc mã; ngày hiệu lực chưa thể xác định từ bản cung cấp |
| S3 | PPJ_Wash_Image_Analysis_COMIT_Requirement_V1.1_Updated.docx – 30/10/2026 | Baseline requirement CV, data contract và KPI POC đề xuất |
| S4 | Meeting 10/11/2026 và PPJ_Wash_Agent_V2_Meeting_Recap_2026-11-10.docx | Pain points, Routing Clone, phân công CV sơ bộ, Costing handoff |
| S5 | Pasted text(2).txt – transcript [WASH – AUTOMATION DEMO 27.11.2026](https://www.youtube.com/watch?v=nCy0p2HRHqc), 00:00–1:22:27 | Nguồn ưu tiên để cập nhật trạng thái và issue mới |
| S6 | Trao đổi dự án tháng 10–11 trong cuộc hội thoại | Bối cảnh mapping PP/Paint, Recipe Master, Perri Wash Agent, kế hoạch sprint; không coi là test evidence mới |

**Quy ước:** `DEMO_OBSERVED` = được mô tả/trình diễn theo transcript; `REPORTED` = người tham gia báo cáo; `PROPOSED` = hướng giải pháp chưa được phê duyệt; `GAP` = chưa có dữ liệu/chứng cứ xác nhận; `RELEASE_GATED` = không khuyến nghị mở rộng sử dụng trước khi vượt gate. Không dùng từ VERIFIED cho production nếu chưa có log, test độc lập và sign-off.

Transcript tự động có nhiều lỗi nhận dạng thuật ngữ, số liệu và tên người. Không lấy các số confidence riêng lẻ làm accuracy toàn hệ thống; không suy ra exact API/table, công thức hóa chất, nguyên nhân lỗi hoặc danh tính người thao tác từ đoạn nghe không rõ. Chưa xem video trực tiếp, chưa truy cập IED live/logs và chưa có biên bản UAT ký duyệt. Các file cũ không còn truy cập được (nếu có) cần được cung cấp lại để audit bổ sung; bản này dùng các tài liệu hiện truy cập được và lịch sử trao đổi.

## 2. Executive status — hiện trạng toàn dự án

| Workstream | Trước demo 27/11 | Cập nhật mới nhất | Trạng thái | Priority |
|---|---|---|---|---|
| WS1 – Wash Agent Text Retrieval | Tìm process theo mô tả, barcode, IED | Vẫn là nền tảng cho Similar Process; chưa có benchmark mới | Existing capability / partial verified | P1 |
| WS2 – Smart Copy / Routing Automation | Yêu cầu copy đầy đủ routing/operation | Có công cụ đăng nhập/kết nối, tìm style/process, thao tác copy, chỉnh dữ liệu đích; live demo có lỗi | DEMO / RELEASE_GATED | P0 |
| WS3 – Image-to-Wash Code | CV POC được định nghĩa | Đã có prototype search ảnh, Top-N code; một số kết quả được chuyên gia nhận xét phù hợp | DEMO / PARTIAL_VERIFIED | P1 |
| WS4 – Shade & Color Intelligence | Hướng nghiên cứu song song CV | Chưa phân loại/ lọc màu tốt, cùng code có nhiều hue; cần khai thác dữ liệu nhuộm và ảnh mẫu | GAP / R&D | P1 |
| WS5 – COMIT Effect & Detail | Requirement V1.1, cần taxonomy/annotation | Không có xác nhận COMIT đã bàn giao model hay API; chưa được chứng minh là công nghệ của demo 27/11 | POC readiness | P1 |
| WS6 – Wash Knowledge | Nhu cầu Q&A và thuật ngữ nội bộ | Meeting mới làm rõ thêm tri thức về hệ màu, halo, dyeing intensity, sampling vs production | Requirements / data collection | P1 |
| WS7 – WTM Costing | Có năng lực draft costing theo V1; mapping gaps PP/Paint | Chưa có evidence khép kín mapping hoặc UAT costing mới | Existing capability / open gaps | P1 |
| WS8 – GTAS Costing Handoff | Định hướng tích hợp Merch/GTAS | Thảo luận nhận request từ Costing, cung cấp quy trình đã xác nhận; chưa xác nhận API | PROPOSED | P1 |

**Management decision đề xuất:** tiếp tục phát triển và test có kiểm soát; không coi toàn bộ V2 đã production-ready. Không chặn nhánh retrieval read-only vì lỗi của nhánh transaction, nhưng phải cô lập hai nhánh.

## 3. Lịch sử và sự thay đổi định hướng

| Mốc | Nội dung chính | Tác động tới scope hiện nay |
|---|---|---|
| V1 | Wash Agent R&D tìm quy trình tương tự; Wash Costing WTM mapping và áp barem | Duy trì hai phân hệ, human review và bảo mật giá |
| 06–19/10 | Case PROC-20261006-135; nhiều recipe PP không khớp nhóm pricing WTM; Paint gap; dev xác nhận có thể extract Recipe Master nhưng chưa extract tại thời điểm hỏi | Mapping catalogue chuẩn, không bắt R&D nhập remark cho từng recipe một cách đại trà |
| 27–28/10 | Đình Tài đề xuất mở rộng hỏi đáp kiến thức Wash; ví dụ Acid mút vs Acid khăn | Knowledge-first song song retrieval, có nguồn nội bộ |
| 29–30/10 | Hình thành hướng hợp tác COMIT; Requirement V1.1 cập nhật theo Wash Code Standard | CV trả visual attributes, PPJ Agent đề xuất code/process |
| 09/11 | Đề nghị R&D/WTM cung cấp tài liệu shade/effect, nhu cầu và sample | Chuẩn bị dữ liệu và expert validation |
| 10/11 | Demo pain point thiếu routing khi copy; cùng code nhiều biến thể; Acid/PP khó phân biệt bằng ảnh; phân công sơ bộ COMIT details, PPJ shade | Full Routing Clone là quick win; không AI tự phát hành giá |
| 27/11 | Smart Copy và Image Search được demo; một số code đúng nhưng màu/ranking chưa tốt; phát hiện history/permission và retry issue; thảo luận sampling/production, dyeing data và costing input | Chuyển trọng tâm sang transaction safety, color-aware retrieval, dataset lineage và workflow có kiểm soát |
| 01/12 | Baseline hợp nhất | Reprioritize backlog, xác định release gates và yêu cầu xác nhận |

Các số liệu cải thiện tốc độ trong V1 Book (từ nửa ngày xuống vài phút, draft costing giảm hơn 80%) là kết quả được báo cáo trong tài liệu V1, không phải KPI đã tái đo tháng 11. Tương tự, tuyên bố V1 xử lý mapping không chứng minh các exception mới đã được giải quyết.

## 4. Business domain, scope và source of truth

| Entity | Ý nghĩa | Nguồn xác nhận |
|---|---|---|
| Style / Sample / Fabric | Ngữ cảnh hàng, vật liệu và mẫu cụ thể | Metadata nghiệp vụ PPJ/IED; mapping nguồn cần xác nhận |
| Wash/Wet Code | Mã phân loại chuẩn 10 ký tự, không phải recipe duy nhất | WTM-maintained library, PPJ-KTW-QĐ-03 |
| Process Barcode | Định danh quy trình cụ thể đã ghi nhận | GTAS IED |
| Routing | Chuỗi các công đoạn có thứ tự và linkage | GTAS IED |
| Sub-group / Operation | Công đoạn hoặc nhóm kỹ thuật | GTAS IED |
| Recipe | Chi tiết kỹ thuật và tham số xử lý của công đoạn | GTAS IED / R&D |
| Sample result / Image | Kết quả vật lý hoặc bằng chứng hình ảnh | R&D, dữ liệu ảnh liên kết mẫu |
| Costing item | Đơn vị thương mại được định giá | WTM Costing Item Master |
| Barem | Giá/rate có kiểm soát version, điều kiện áp dụng | WTM |
| Approved Cost | Giá đã xác nhận cho yêu cầu cụ thể | Authorized Costing workflow/GTAS Costing |

**In scope:** truy xuất kiến thức, process history; đề xuất code/process từ text hoặc ảnh; copy draft theo quy tắc; chuyên gia chỉnh sửa/xác nhận; mapping và draft costing; chuyển giao kết quả xác nhận.

**Out of scope hiện tại:** suy ra chính xác recipe từ ảnh, tạo mã chuẩn tự do, sửa process đã khóa, bypass quyền IED, tự động duyệt giá, tự báo giá khách hàng, thay thế quyết định chuyên gia hoặc tự tối ưu công thức hóa chất.

### 4.1 Wash/Wet Code Standard

`AAA/BBI/CC` (10 ký tự gồm hai dấu `/`). Ví dụ `DNM/E1L/AC`.

| Thành phần | Danh mục chuẩn S2 | Giải nghĩa và giới hạn |
|---|---|---|
| AAA — Fabric | PFD, DNM, SUL, WVN, KNT | Prepared for Dyeing, Denim, Sulfur, Woven, Knit; ưu tiên metadata |
| BB — Wash | RI, E0, E1 | Rinse; Enzyme; E1 có dry process xen giữa wash. E0 cần theo định nghĩa chi tiết/owner, không chỉ suy từ presence dry effect |
| BB — Dye | AS, RE, RS, NE, OB, AM, ZE | Asudel, Reactive, Reactive SAM, NearWash, OBA, Green Dye/Eflow, Flash Print/Laser theo standard |
| I — intensity/count | B,D,M,L,S,W,1,2… | Basic, Dark, Medium, Light, Super Light/Special, White, hoặc số màu; ngữ nghĩa phụ thuộc wash/dye family |
| CC — Wet effect | AC, EF, WI, SP, 00 | Acid, Eflow, Wiser/Ozone, Special, không có các wet effect nêu trên |

`00` không có nghĩa sản phẩm không có bất kỳ dry effect nào. PP/Whisker/Handsand và dry recipe phải giữ ở tầng operation/detail; không tự gán vào nhóm suffix wet code. Meeting 27/11 37:14–39:12 củng cố ranh giới Wet Code vs Recipe list.

S2 quy định D/M/L/S của Wash liên quan điều kiện xử lý; Dyeing intensity có quy tắc khác (L ≤0,5%; M >0,5% đến 2%; D >2% đến 5%; S >5% đến 8%, theo định nghĩa và cơ sở dosage của tài liệu). Không dùng các câu nói rời rạc về 0,2/2% trong transcript thay thế standard. Cần WTM xác nhận đơn vị, denominator, tổng các thành phần màu nào được tính và cách xử lý nhiều bước nhuộm. Các số này là quy tắc phân loại mã, không phải hướng dẫn tạo recipe.

**Open taxonomy issues:** AM/ZE có cách diễn giải khác nhau giữa bảng tên và định nghĩa chi tiết S2; E0 cũng cần làm rõ; S có nghĩa khác giữa wash và dye. Ví dụ `PFD/RE5/SP` có diễn giải tiếng Anh không nhất quán với số màu trong mã. Giữ mã chuẩn và chuyển WTM xác nhận, không tự sửa master. Transcript có các cách ghi âm DMD/BD/PDF/ASO… không đáng tin cậy để tạo mã mới.

## 5. Findings từ demo 27/11 — evidence register

| ID | Timestamp S5 | Quan sát / báo cáo | Diễn giải và yêu cầu |
|---|---|---|---|
| D01 | 00:00–04:58 | Đăng nhập/kết nối, tìm style/process, copy và chỉnh thông tin; có nhắc dùng admin/live | Prototype có thao tác thật theo transcript; phải xác nhận môi trường và user role |
| D02 | 05:38–12:08 | Trục trặc đăng nhập, password và thao tác copy; thảo luận nhúng trong GTAS | Không xem demo là nghiệm thu; cần luồng auth chính thức, UI tích hợp sau khi transaction ổn |
| D03 | 13:13–18:19 | Search ảnh Top-N; thử mẫu, cần front/back; kết quả được nhận xét gần đúng, có score ~0.929 | Score là điểm hiển thị cho case riêng, không phải accuracy tổng thể |
| D04 | 19:06–23:54 | Kết quả có hue rất khác; cùng code có thể có xanh/đỏ/vàng; model được mô tả mới train tìm code, chưa train tìm ánh màu | Tách code retrieval, hue/shade ranking và effect; không đồng nhất code với màu |
| D05 | 24:28–29:51 | Mở recipe thấy các thành phần màu và tỷ lệ; đề xuất khai thác dữ liệu phối màu, hỏi thêm hệ màu/chemical khác | Nghiên cứu metadata/recipe features, cần dữ liệu thật và validation, không tự sinh công thức |
| D06 | 29:51–33:25 | Chuyên gia giải thích sự khác biệt visual/halo và đặc tính của các hệ màu; một số ảnh test lấy từ dataset | Expert cues là hypothesis cần kiểm chứng; test unseen sample/style |
| D07 | 34:10–40:54 | Thảo luận intensity dựa trên tổng thành phần màu; sampling và production có thể có dosage khác nhưng code giữ nguyên | Dùng sampling làm reference ưu tiên khi phù hợp; giữ stage/version và code lineage; không recode production tự động |
| D08 | 41:53–46:29 | Hệ thống chậm/lỗi, đề xuất chỉnh màu ảnh; mô tả grayscale/vision không rõ | Cần xác minh pipeline thật; capture/correction có kiểm soát; không kết luận nguyên nhân mạng |
| D09 | 47:07–50:33 | Có case được nhận xét đúng process; đề xuất gắn cờ/chọn kết quả; ranking gần nhau, code tốt hơn process, màu chưa tốt | Thêm feedback, color rerank, abstain; benchmark độc lập |
| D10 | 51:26–55:22 | Thảo luận GTAS Costing intake, R&D xác nhận process; phân biệt phát triển mẫu và báo giá tạm tính/thực tế | Hai use case riêng, approval và request lineage |
| D11 | 57:34–1:00:26 | Retry nhiều lần; cần chạy lại đúng bước; phát hiện history của process đã lock bị cập nhật | P0: transaction containment, idempotency, forensic audit; chưa rõ dữ liệu kỹ thuật có bị sửa |
| D12 | 1:00:26–1:13:42 | So sánh bản cũ/mới, role Sampling/Production, nghi vấn gọi API vượt UI restriction; có nhận xét giá trị chưa thấy thay đổi nhưng history có | P0: server authorization, source immutability, verify before/after, không khẳng định đã xảy ra sửa recipe |
| D13 | 1:11:52–1:14:47 | IED copy gốc có nhưng phần cần kế thừa thiếu; Sampling và Production có tab/structure khác | Clone contract theo từng stage; không copy mù hai chiều |
| D14 | 1:16:07–1:22:27 | Trao đổi tiếp về tổng hợp, smart copy, email/link, kết quả và test; transcript đoạn cuối rời rạc | Chưa đủ chứng cứ chức năng release/notification hoàn tất |

## 6. WS2 — Smart Copy Process: release gate P0

### 6.1 AS-IS và TO-BE

AS-IS theo meeting 10/11: copy một process cũ nhưng thiếu routing/linkage, khiến người dùng dựng lại. Demo 27/11 đã có công cụ hỗ trợ tìm nguồn bằng Style/Process, điền thông tin đích và copy. Người dùng kỳ vọng tạo process mới cho mã hàng B từ process mã hàng A, sau đó chỉnh phần khác biệt. Tuy nhiên, lỗi mới chuyển trọng tâm từ feasibility sang an toàn giao dịch.

```mermaid
flowchart TD
    A[Authorized user] --> B[Select source process read-only]
    B --> C[Enter destination style and stage]
    C --> D[Validate role and clone contract]
    D --> E{Valid?}
    E -->|No| F[Reject and explain]
    E -->|Yes| G[Preview draft and differences]
    G --> H[User confirms]
    H --> I[Create new draft through supported IED interface]
    I --> J[Verify new IDs and complete linkage]
    J --> K{Source untouched and target complete?}
    K -->|No| L[Stop and reconcile or rollback target]
    K -->|Yes| M[Edit target draft]
    M --> N[R&D review and approval]
```

### 6.2 Các yêu cầu bắt buộc trước khi rollout

| ID | Requirement / control | Acceptance |
|---|---|---|
| COPY-01 | Read-only source; target ID mới, không dùng chung mutable child/linkage | So sánh snapshot source trước/sau; không có thay đổi business data/history do copy nếu không được IED owner quy định rõ |
| COPY-02 | Clone đủ routing, sequence, operation và recipe linkage theo contract của từng stage | So sánh đầy đủ trường bắt buộc, thứ tự, số node, liên kết; không có orphan/reference sai |
| COPY-03 | Lock và quyền được kiểm tra phía server cho từng request | Role không có quyền bị từ chối kể cả gọi API trực tiếp; không dùng admin dùng chung để né kiểm soát |
| COPY-04 | Sampling/Production có rule riêng về trường nào được kế thừa | Ma trận source-stage → target-stage do owner xác nhận; không tự mở quyền hai chiều |
| COPY-05 | Idempotency và retry an toàn | Timeout ở mỗi bước, retry không sinh trùng process hoặc chạy lại bước đã commit |
| COPY-06 | New draft lifecycle | Reset approval, barcode/version mới, actuals/history không bị clone như dữ liệu hiện hành; edit target không ảnh hưởng nguồn |
| COPY-07 | Log và recovery | Correlation/request ID, actor, source/target, step status, lỗi; rollback/compensation có kiểm soát; không log password/token |
| COPY-08 | Auth integration | User identity/SSO nếu được hỗ trợ, token quản lý an toàn, least privilege; không yêu cầu chia sẻ mật khẩu |
| COPY-09 | Reliability | Đồng thời nhiều user không lẫn session hay target; benchmark timeout và p95 theo môi trường đã chốt |

### 6.3 Incident investigation đề xuất

- Tạm dừng mở rộng write automation hoặc giới hạn vào UAT cho tới khi IED owner/IT Security đánh giá dấu hiệu 57:34–1:13:42.
- Bảo toàn log và snapshot, xác định đúng source/target barcode, stage, account, timestamps, endpoint/request ID và history trước/sau; xác minh thay đổi là audit event hợp lệ, thay đổi metadata hay business data. Không tự xóa history.
- Review quyền của account và API authorization, đặc biệt case UI không cho thao tác nhưng API vẫn có thể gọi. Đây là dấu hiệu rủi ro, chưa phải kết luận lỗ hổng đã được xác minh.
- Reproduce trong sandbox/UAT với role thật; test khóa nguồn, cross-stage, retry, partial failure và concurrency. Chỉ rollout sau khi QA + IED owner + business owner sign-off.

**Không đề xuất AI natural-language editing ngay:** sau khi clone ổn định, UI chỉnh add/remove/modify/reorder và diff là ưu tiên. AI có thể đề xuất delta, không trực tiếp ghi/chỉnh nguồn.

## 7. WS3–5 — Image Intelligence: tách Code, Color và Process

### 7.1 Năng lực hiện có và giới hạn

Demo cho thấy khả năng tìm code từ ảnh ở một số case đã có, kể cả case được R&D nhận xét đúng hoặc gần đúng. Nhưng test có ảnh nằm trong tập dữ liệu, model chưa xử lý hue ổn định, danh sách có màu khác nhau, và điểm Similar Process gần nhau. Chưa có train/test split, confusion matrix, test size, model registry, threshold calibration hay latency report. Không sử dụng 0.929 hoặc 0.95 trong demo làm accuracy 92,9%/95%.

### 7.2 Kiến trúc retrieval mới (đề xuất)

```mermaid
flowchart TD
    A[Images front back detail + user text] --> B[Image quality and garment region]
    B --> C[Code family candidates]
    B --> D[Color hue shade and distribution]
    B --> E[Effect and detail candidates - COMIT POC]
    F[Fabric style buyer stage metadata] --> G[Candidate retrieval]
    C --> G
    G --> H[Historical IED code and process pool]
    H --> I[Color and effect reranking]
    D --> I
    E --> I
    I --> J[Top-N process with images and match evidence]
    J --> K[R&D review or no match]
    K --> L[Confirmed reference or new draft]
    K --> M[Feedback queue]
    M --> N[Expert validated evaluation data]
```

Stage 1 tìm nhóm code có thể phù hợp; Stage 2 lọc/xếp hạng theo màu, ánh màu, effect, position và metadata; Stage 3 mở process/recipe cùng sample/ảnh. Không hard-filter code duy nhất khi uncertainty cao; giữ nhiều ứng viên và cho phép chuyên gia chỉnh filter. Nếu historical process không có ảnh hoặc metadata đáng tin, phải gắn trạng thái thiếu evidence thay vì giả điểm similarity màu.

### 7.3 Hue, Shade, Intensity và Dye System

| Khái niệm | Cần lưu/đo riêng | Cách dùng |
|---|---|---|
| Hue / color family | Indigo, olive, red, yellow, black… (taxonomy đề xuất) | Lọc/rerank màu khác biệt rõ |
| Visual shade | Dark/medium/light/super light/white, vùng nền và vùng fading | Phân loại appearance, không tự suy technical code |
| Contrast / distribution | Local vs overall, uniformity, gradient, halo, marbling | So sánh mẫu có cùng hue nhưng hiệu ứng khác |
| Technical intensity | I trong Wet Code + evidence sampling | Theo code library/rule được duyệt |
| Dye system | AS/RE/RS/NE… và chemistry metadata đã xác nhận | Tìm reference phù hợp, không xác định chắc chỉ từ ảnh |
| Recipe color components | Tên màu, hệ màu, dosage, đơn vị và stage theo dữ liệu IED | Tìm kiếm, nghiên cứu tương quan và đối chiếu chuyên gia |

27/11 24:28–40:54 cho thấy hướng khai thác các thành phần phối màu trong recipe. **Không mặc định tỷ lệ màu → màu ảnh là hàm đơn trị**: nền vải, điều kiện xử lý, hệ màu, stage và các yếu tố khác có thể ảnh hưởng. Không mặc định toàn bộ dòng có chữ Dye hoặc dấu % đều là thành phần phải cộng. Đề nghị WTM/R&D xác nhận quy tắc và link mẫu thực tế. Sampling vs Production phải giữ riêng; production có thể tối ưu dosage mà code vẫn không đổi (theo phát biểu meeting, cần kiểm chứng bằng records).

**Kỹ thuật nghiên cứu đề xuất:** vùng garment/ROI loại background; quality check; color representation CIELAB/HSV, histogram theo vùng và color distance trên ảnh được chuẩn hóa; embedding ảnh cho visual similarity; multi-label detection/segmentation cho effect. Benchmark từng phương pháp trên dữ liệu nội bộ trước khi chọn model. Không khẳng định pipeline hiện đang dùng grayscale hoặc CIELAB vì transcript không rõ. Chức năng user chỉnh màu ảnh chỉ là hỗ trợ đối chiếu; lưu ảnh gốc, bản chỉnh, lý do và provenance, không coi ảnh chỉnh là ground truth. Không thể phục hồi màu thật đáng tin cậy từ ảnh khách hàng thiếu reference chỉ bằng normalization.

### 7.4 COMIT scope — cập nhật so với requirement V1.1

- Baseline 30/10: COMIT CV trích xuất shade/effect/detail/position/intensity/confidence/region; PPJ Agent normalize, search IED và rank code/process.
- Meeting 10/11 thảo luận COMIT tập trung visual details/effect, PPJ nghiên cứu shade/color. Chưa có scope sign-off của partner; cần chốt lại interface và tránh hai team cùng xây một module không cần thiết.
- Sau demo 27/11: tận dụng prototype tìm code của PPJ làm baseline; COMIT ưu tiên bổ sung localized effect/detail, garment region và hard negatives. PPJ sở hữu code/color-aware retrieval, integration và end-to-end evaluation. Không quy demo 27/11 cho COMIT khi chưa có bằng chứng.
- Không yêu cầu CV suy ra hóa chất, công nghệ, exact technical intensity hay E0/E1 chắc chắn. `Acid-like`, `PP-like`, `halo-like` là visual candidates, không phải process truth.

### 7.5 Output contract — đề xuất V1.2 (logical schema, chưa phải API thực tế)

```json
{
  "request_id": "example-only",
  "images": [{"image_id": "IMG-DEMO", "view": "front", "quality_status": "REVIEW_REQUIRED"}],
  "observations": {
    "dominant_color": {"label": "olive", "confidence": null},
    "visual_shade": {"label": "medium", "confidence": null},
    "details": [{"label": "whisker_like", "position": "front_thigh", "intensity": "light", "region": null, "confidence": null}],
    "effect_candidates": [{"label": "acid_like", "confidence": null}]
  },
  "metadata": {"fabric_type": null, "style": null, "source_stage": null},
  "warnings": ["uncontrolled_lighting"],
  "model_version": null,
  "taxonomy_version": null
}
```

Wash Agent output riêng: code candidates, process candidates, source record/stage/version, matched/mismatched fields, similarity score (không gọi là probability nếu chưa calibrate), evidence availability, review status. Null = chưa có dữ liệu; không tạo confidence giả. Schema phải hỗ trợ nhiều ảnh/mặt, nhiều effect, unknown/low quality và không có match.

## 8. Data foundation & Expert Knowledge Capture

### 8.1 Logical data specification

| Dataset / master | Fields nghiệp vụ tối thiểu (đề xuất) | Owner |
|---|---|---|
| Sample Image Register | Image ID, Sample ID, view, capture source/time, original image, lighting/reference, QA status | R&D + AI |
| Sample/Fabric metadata | Sample/Style/Buyer/Fabric reference, material, base color nếu có | R&D/FD + data |
| Visual Annotation | Image ID, label type, hue/shade, detail/effect, position, intensity, bbox/mask, review status, annotator | R&D + COMIT |
| IED Process Master | Process Barcode, Wet Code, stage, version/status, style/fabric, routing, operation/recipe linkage | IED/Data + R&D |
| Dye Component Reference | Process/recipe/stage, component identifier/name, actual recorded quantity/concentration, unit, dye family nếu xác nhận | R&D/WTM + data |
| Wash Code Master | Code, 4 thành phần, description, valid combinations, status/effective version | WTM |
| Recipe Master | Recipe identifier/name, family, relevant operation/process linkage, status | R&D/Data |
| WTM Costing Item/Barem | Commercial item ID, family, rule, rate version, product/weight condition, restricted access | WTM |
| Mapping Master | Recipe→costing item, mapping type, business rule, version, reviewer, exceptions | WTM + BA/Data |
| Search feedback | Request, candidates shown, selected/rejected IDs, reason, expert reviewer, label status | AI + R&D |

Không giả định đây là tên bảng/field thật. Dev cần source inventory, API/DWH mapping, refresh cadence, null/duplicate handling, stage/version lineage và access rights. GTAS IED là nguồn nghiệp vụ; DWH/search index là read model; ghi process phải đi qua interface giao dịch IED được hỗ trợ. Không ghi ngược production từ vector store hoặc DWH.

### 8.2 Dataset & evaluation plan

| Bước | Quy mô đề xuất | Mục tiêu |
|---|---|---|
| Initial reference pack | 20–30 mẫu vật lý có ảnh front/back và code/process liên kết | Chốt taxonomy, hard negatives, chất lượng ảnh |
| POC dataset | 300–500 ảnh được review | Feasibility và annotation consistency |
| Golden independent evaluation | Theo baseline V1.1: 200–500 ảnh mục tiêu khi đủ dữ liệu; có thể nhỏ hơn ở pilot nhưng báo rõ | Held-out đánh giá, không đưa vào training |
| Scale | 1.000 → 3.000–5.000+ ảnh nếu POC đạt gate | Mở coverage lớp hiếm, buyer/fabric, capture variability |

Đây là quy mô đề xuất cũ được giữ làm planning baseline, không phải số ảnh đã có hoặc ngưỡng bắt buộc. Golden test phải tách khỏi train theo physical sample/style/nhóm ảnh liên quan, không split ngẫu nhiên front/back cùng mẫu. Có 2 nhóm evaluation: ảnh chụp kiểm soát và ảnh khách hàng thực tế. Hard negatives: cùng code khác hue; cùng hue khác dye family; Acid vs PP appearance; cùng code nhiều độ loang/contrast; ảnh crop/tối; unseen style/fabric; thiếu ảnh hoặc không có process phù hợp. Đánh giá inter-annotator agreement và xử lý disagreement bằng R&D lead/WTM.

### 8.3 Knowledge Assistant — từ tacit knowledge đến knowledge base

Nhu cầu cũ Acid mút vs Acid khăn và demo mới về AS/RE, halo, shade/dosage, stage, wet/dry là các topic ưu tiên. Thu thập SOP, standard, technical dictionary, sample image và ví dụ IED có link. Mỗi concept: term ID, VN/EN, alias, definition chung, PPJ-specific definition, visual cue, limitation, IED keywords, source/page, owner/approval/version, examples và review date.

Query router: giải thích thuật ngữ → approved knowledge; tìm process → IED retrieval (V1 có `find_processes()` theo trao đổi trước); so sánh → knowledge + example IED; hỏi thông số → chỉ trích nguồn đã duyệt và chuyển expert nếu thiếu. Không coi tên recipe trong IED là định nghĩa chuẩn; không suy diễn chemical formula. Kết quả nên highlight step tương ứng trong sequence và ghi Process Barcode. Feedback sau demo 27/11 cần chuyển thành nhãn có expert review, không tự dùng click chọn kết quả làm ground truth để train lại.

## 9. WS7–8 — Costing & Enterprise Workflow

### 9.1 Tách hai use case theo meeting 27/11 51:26–55:22

| Use case | Input hiện tại | Output | Control |
|---|---|---|---|
| Product development | Hình ảnh/standard vật lý/sketch/mô tả hoặc reference mẫu, fabric nếu có | Process/Recipe phát triển mẫu, được R&D xác nhận | Không bắt buộc có ảnh; lặp sample/version |
| Preliminary costing | Yêu cầu Merch, ảnh/standard/sketch/thông tin fabric; có thể chưa làm mẫu thật | Process dự kiến do R&D xác nhận làm cơ sở WTM draft cost | Đánh dấu preliminary, assumptions và approval; không coi là actual |
| Actual process costing | Mẫu và quy trình thực tế đã phát triển/xác nhận | Cost theo process/version phù hợp | Đối chiếu actual data, barem hiệu lực, phê duyệt |

### 9.2 Target workflow (chưa xác nhận API)

```mermaid
flowchart TD
    A[Merch request: image text sketch reference] --> B[Development or costing request]
    B --> C[R&D Wash Agent: retrieve and reuse]
    C --> D[R&D confirms process and version]
    D --> E{Costing needed?}
    E -->|No| F[Development result]
    E -->|Yes| G[WTM mapping and draft cost]
    G --> H{Mapping complete?}
    H -->|No| I[Exception review]
    I --> G
    H -->|Yes| J[WTM and authorized Costing approval]
    J --> K[GTAS Costing handoff and notification]
    K --> L[Merch receives authorized result]
```

GTAS Costing có thể là nơi nhận request và trigger workflow theo đề xuất trong meeting. Cần xác nhận system of record, request ID, lifecycle, quyền, API, event và cơ chế phản hồi. Không mặc định email bị loại bỏ hoàn toàn; workflow mới là phương án cần thống nhất. Status đề xuất: REQUESTED → PROCESS_SUGGESTED → TECH_REVIEW → PROCESS_CONFIRMED → COST_DRAFT → COST_REVIEW → COST_APPROVED → PUBLISHED. Không tạo workflow chính thức thứ hai khi GTAS đã có authority tương ứng.

### 9.3 Mapping debt từ V1/V2

Case `PROC-20261006-135` từng được báo cáo lỗi pricing; PP có khoảng 296–300 technical recipe codes so với khoảng 8 nhóm costing theo trao đổi tháng 10 (chưa có master mới xác nhận count); Paint thiếu mapping. Ví dụ tên composite PP gồm nhiều vị trí có thể phải phân rã thành nhiều costing items và deduplicate. Không yêu cầu R&D nhập remark thủ công cho tất cả recipe để thay thế mapping catalogue.

Cần xác nhận lại tình trạng extract Recipe Master (dev xác nhận có thể extract trực tiếp IED ngày 19/10 nhưng lúc đó chưa làm), WTM Costing Item Master và Mapping Master. Hỗ trợ exact, normalized alias, N:1, 1:N/composite, rule-based; semantic matching chỉ gợi ý ứng viên. Unmapped/ambiguous phải block official cost và vào exception queue. Kiểm tra barem theo product/weight/effective date, trace tới recipe/operation; WTM review, không lộ rate nội bộ cho user ngoài quyền. Chưa có update 27/11 chứng minh mapping gaps đã đóng.

## 10. Solution architecture — phân quyền giữa hệ thống và AI

```mermaid
flowchart LR
    U[User / Merch / R&D] --> Q[Request UI / Perri or GTAS integration]
    Q --> R[Read-only intelligence]
    R --> K[Approved Wash knowledge]
    R --> V[Image CV and color pipeline]
    R --> X[Search index / DWH]
    I[GTAS IED official records] --> X
    V --> R
    R --> H[Expert chooses reference]
    H --> T[Controlled clone / draft workflow]
    T --> I
    I --> C[WTM Costing mapping and barem]
    C --> A[Authorized approval]
    A --> G[GTAS Costing / Merch handoff]
```

- **Rules/automation:** copy, version, authorization, linkage, idempotency, code validation, mapping và cost arithmetic.
- **AI:** semantic retrieval, knowledge Q&A, CV, color/effect candidate generation, explanation và ranking.
- **Human judgment:** chọn reference, xác nhận process, label, phê duyệt costing, quyết định ngoại lệ.
- **Monitoring:** tách read-only search log và write audit; trace model/data/taxonomy version, code/process candidate, review reason, role và transaction outcome. Baseline V1 Book nêu Text-to-SQL/Vector Search và Langfuse stack; chưa có xác nhận deployment hiện tại cho từng module, không coi là kiến trúc đã triển khai toàn bộ V2.

## 11. Stakeholders và trách nhiệm

| Nhóm | Trách nhiệm đề xuất |
|---|---|
| Merch | Cung cấp yêu cầu, ảnh/standard/sketch/metadata, nhận kết quả đã duyệt |
| R&D Wash / anh Tâm và chuyên gia được chỉ định | Định nghĩa visual cues, validate sample/process, taxonomy, golden cases; xác nhận process |
| WTM | Owner Wet Code Library, costing item, barem, mapping rules và review giá theo thẩm quyền |
| PPJ AI/Automation / Dev (Văn được nhắc trong demo) | Smart Copy, retrieval, color research, API contract, integration, logs; tên owner chính thức cần xác nhận |
| COMIT | POC detail/effect localization, annotation approach, model metrics và limitations theo scope chốt |
| IED/GTAS owner + IT Security | Transaction interfaces, roles, lock, audit, stage policy, incident review |
| BA | Requirements, business rules, UAT, data lineage, scope/release gates, phối hợp và KPI |
| QA/Data | Regression, permissions, test datasets, reconciliation, refresh/version controls |

Đây là phân công đề xuất; không tự gán deadline hoặc cam kết của vendor/SME.

## 12. Acceptance criteria & KPI

| Gate | Metric | Điều kiện đề xuất |
|---|---|---|
| G0 Safety | Source integrity / unauthorized writes / duplicate target | 0 thay đổi trái phép, 0 bypass, 0 duplicate trong test; bất kỳ lỗi P0 chưa đóng → NO-GO write rollout |
| G1 Clone completeness | Routing/operation mandatory fields and links | 100% đúng theo golden cases đã thống nhất; partial failure không để target sai ở trạng thái usable |
| G2 Productivity | Median/p95 touch time; re-entry steps | So sánh AS-IS/TO-BE cùng loại process; chốt target sau baseline đo thật |
| G3 Image code | Top-1 accuracy, Top-5 recall theo held-out samples | Mục tiêu Top-5 ≥90% từng đề xuất ở V1.1; cần calibrate, không phải kết quả hiện có |
| G4 Shade/effect | Shade accuracy, per-class precision/recall/F1, localization metric IoU/mAP tùy task | V1.1 đề xuất shade ≥90%, main effect/detail ≥85%, position ≥85%; review lại theo lớp/ảnh thực tế |
| G5 Process retrieval | Top-K acceptable process recall, ranking nDCG/MRR nếu có nhãn relevance | V1.1 đề xuất Top-5 ≥90%; expert xác định acceptable process set, không chỉ một barcode duy nhất |
| G6 Color | Hue error/confusion, shade disagreement, color distance nếu ảnh chuẩn | Chốt threshold với R&D; đo riêng cùng code khác hue và uncontrolled capture |
| G7 Expert acceptance | Accepted / reviewed; coverage, no-match, low-confidence | V1.1 đề xuất ≥80%; không bỏ case abstain khỏi báo cáo coverage |
| G8 Knowledge | Source traceability và correct/abstain | Mọi technical answer UAT có nguồn hoặc thông báo chưa đủ bằng chứng |
| G9 Costing | Golden price reconcile, mapping coverage, missing/ambiguous silent pricing | Golden arithmetic khớp theo WTM rules; không silently price unmapped, 0 unauthorized publication |

Không quy điểm similarity 0–1 thành xác suất đúng. Báo cáo n, denominator, test split, model/data version, từng nhóm và error cases. Cùng code không nhất thiết cùng process; top-K relevance do expert xác nhận. ROI = (touch time AS-IS − TO-BE) × volume, tách khỏi elapsed/waiting time. Chưa có production volume/cost/time baseline đủ để tính ROI chính thức.

## 13. Risk register & quyết định còn mở

| ID | Rủi ro / gap | Mức | Mitigation / quyết định |
|---|---|---|---|
| R01 | History source locked có dấu hiệu bị ghi; chưa rõ business data | Critical | Forensic comparison, immutable source, gate G0 |
| R02 | Nghi vấn API vượt giới hạn UI/role, dùng admin | Critical | Server-side auth, role matrix, credential hygiene, security review |
| R03 | Retry chạy lại nhiều bước, lỗi/chậm | High | Idempotency, checkpoint, concurrency, logs, reproduce trong UAT |
| R04 | Cùng Wet Code nhiều hue và process | High | Multi-stage retrieval, color reranking, expert relevance |
| R05 | Image color distortion, thiếu front/back | High | Capture guideline, original preservation, quality flag |
| R06 | Train/test leakage, score chưa calibrate | High | Held-out by sample/style, independent evaluation |
| R07 | Sampling vs Production dosage và version | High | Stage-specific lineage, xác minh mapping code, không auto recode |
| R08 | Dye system/halo dễ nhầm, knowledge chưa curated | High | Expert glossary, hard negatives, uncertainty output |
| R09 | COMIT scope và dataset chưa chốt | Medium–High | V1.2 addendum và partner sign-off |
| R10 | PP/Paint costing mapping debt | High | Extract masters, exception queue, golden test |
| R11 | GTAS interface/approval chưa xác nhận | High | API feasibility, workflow owner, authoritative status |
| R12 | Giá hoặc recipe nhạy cảm bị lộ / AI tự chốt | High | RBAC, source-level access, approval gate |

**Open questions:** (1) môi trường/role/endpoint nào thực sự được dùng trong demo; (2) history thay đổi ở record nào và có giá trị nào đổi; (3) exact clone contract theo Sampling/Production; (4) model/pipeline/image preprocessing và dataset hiện tại gồm gì; (5) có bao nhiêu ảnh-linked process và color label; (6) rule tổng dosage/intensity, AM/ZE/E0; (7) COMIT POC deliverables/owner/date; (8) mapping PP/Paint đóng chưa; (9) GTAS Costing request/approval/handoff interface; (10) UAT owner và thẩm quyền rollout.

## 14. Action items — 6 hạng mục ưu tiên

| # | Action | Owner đề xuất | Deliverable | Priority / gate |
|---|---|---|---|---|
| 1 | Incident review Smart Copy: audit locked source history, API permissions, session/credential và môi trường | Dev + IED owner + IT Security + QA | Root cause evidence, permission matrix, source/target diff, containment plan | P0 — trước mở rộng write |
| 2 | Hoàn thiện Full Routing Clone, stage-specific contract, retry và UAT | Dev + R&D/WTM + QA | Safe clone prototype, regression suite, G0/G1 sign-off | P0 — sau/đồng thời #1 trong UAT |
| 3 | Nâng Image Search thành Code → Color → Effect → Process retrieval | PPJ AI/Data + R&D | Held-out baseline, color reranker, Top-N UI, feedback flags | P1 — read-only track |
| 4 | Chốt dataset và COMIT POC: taxonomy, 20–30 reference samples, front/back, hard negatives, output contract | BA + R&D + WTM + COMIT | V1.2 addendum, sample register, annotation guideline, evaluation protocol | P1 |
| 5 | Chuẩn hóa Wash Knowledge và data linkage, Sampling/Production + dye intensity rules | R&D + WTM + BA/Data | Approved glossary, code/recipe/data masters, validation cases | P1 |
| 6 | Khép mapping Costing và thiết kế GTAS handoff cho preliminary/actual costing | BA + WTM + GTAS/Dev | Mapping exception list, golden cost cases, TO-BE request/approval flow | P1 — không auto publish |

## 15. Roadmap triển khai lại (đề xuất, 4 sprint tương đối)

| Sprint | Trọng tâm | Deliverable / gate |
|---|---|---|
| S1 – tuần 1–2 | Containment, audit, data/permission inventory; baseline read-only image search | Incident evidence, clone contract, test matrix, dataset coverage report, COMIT scope draft |
| S2 – tuần 3–4 | Safe clone hardening; color/shade baseline; expert workshops | G0/G1 UAT, color evaluation, glossary và stage rules |
| S3 – tuần 5–6 | Retrieval rerank, COMIT POC, feedback queue, mapping master | Independent CV/retrieval metrics, G3–G8 evidence, mapping exceptions |
| S4 – tuần 7–8 | Pilot end-to-end, approved costing handoff design, rollout decision | Business sign-off, G9 nếu integration sẵn sàng, monitoring và backlog tiếp theo |

Đây không phải lịch đã cam kết. Re-estimate theo incident severity, quyền IED, khả năng dữ liệu và capacity COMIT. Không chờ CV mới xử lý clone; không chờ clone production mới đo retrieval read-only. Chỉ mở write pilot khi G0/G1 đạt. CV có thể kết thúc ở POC/NO-GO nếu chưa đạt; không buộc go-live đúng sprint.

### Product direction

- **V2 – Operational reliability & process productivity:** safe copy, retrieval, knowledge, data quality.
- **V2.1 – Image-assisted development:** code/color/effect-aware search, expert feedback, COMIT localization sau POC.
- **V3 – Expert-guided costing orchestration:** GTAS request/approval/notification và các phân hệ Costing liên phòng ban, không thay thế thẩm quyền chuyên gia.

## 16. Executive conclusion & Change control

Wash Agent đang phát triển từ chatbot truy xuất process thành nền tảng hỗ trợ phát triển và tái sử dụng quy trình. Demo 27/11 chứng minh có hướng triển khai thực tế nhưng chưa chứng minh tính an toàn của thao tác ghi hay chất lượng model trên dữ liệu độc lập. Bước tiến đáng giá tiếp theo không phải thêm nhiều AI model, mà là đảm bảo copy không ảnh hưởng nguồn, phân quyền đúng, và tìm process phù hợp dựa trên code, màu, effect, fabric và dữ liệu lịch sử có lineage.

**Quyết định đề xuất:** `PROCEED WITH CONTROLLED DEVELOPMENT / READ-ONLY POC; HOLD EXPANDED WRITE ROLLOUT UNTIL P0 GATES PASS`.

| Thay đổi baseline | Lý do | Tác động |
|---|---|---|
| Clone feasibility → transaction hardening | Demo có prototype nhưng phát sinh history/permission/retry | P0 release gate mới |
| Image → code → color/effect → process | Demo code gần đúng nhưng hue/rank chưa ổn | Tách metric và model scope |
| Sampling/Production lineage | Meeting nêu dosage production khác nhưng code giữ nguyên | Data model, rule và retrieval filter |
| User flags → reviewed feedback | Expert chọn candidate trong demo | Ground truth được review, tránh feedback bias |
| COMIT full CV requirement → addendum phân vai | Prototype PPJ đã có code search; 10/11 bàn chia details vs shade | Cần partner sign-off, tránh trùng scope |
| Costing intake & handoff | Phân biệt phát triển mẫu, tạm tính và actual | Separate use cases + approval |

**Không tự override** PPJ-KTW-QĐ-03, code library, quyền IED, hoặc quy trình duyệt giá. Baseline này thay thế các đề xuất planning cũ khi mâu thuẫn với diễn biến demo, nhưng mọi thay đổi nghiệp vụ/production vẫn cần owner phê duyệt.
