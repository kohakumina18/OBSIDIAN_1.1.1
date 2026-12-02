---
title: "PPJ × Avery Dennison — PLHT Order Automation & B2B Integration"
project_id: PPJ_AVERY_ORDER_AUTOMATION
document_type: Project Overview
version: "0.1"
source_as_of: 2026-12-02
status: "Draft — Business Discovery / Requirements Validation"
business_owner: TBD
technical_owner: TBD
tags: [PPJ, merchandising, purchasing, commerce, Avery-Dennison, WFX, PLHT, CMS, automation, integration]
---

# PPJ × Avery Dennison — Project Overview

> **Mục tiêu:** Tự động hóa chuẩn bị đơn đặt phụ liệu hoàn tất (PLHT) và tiến tới kết nối WFX với Avery Dennison (AD), giảm thao tác nhập liệu lặp lại và đảm bảo tính chính xác, khả năng truy vết của đơn hàng.
>
> **Document control:** v0.1 | 02/12/2026 | Tài liệu tổng quan lưu trữ, cô đọng từ SOW v0.1. Chưa phải phạm vi được phê duyệt hoặc xác nhận triển khai production.

## Chương 1. Bối cảnh và phát biểu bài toán

PPJ cần đặt PLHT phục vụ sản xuất hàng may mặc cho khách hàng Target. Thông tin đặt hàng hiện phân tán giữa yêu cầu của Merchandise (MER), file CMS, thông tin OC/Indent, PO trên WFX và biểu mẫu của Avery. Nhân viên phải tổng hợp thông tin về sản phẩm, size, số lượng và nội dung in để chuẩn bị đơn gửi nhà cung cấp.

Nhu cầu của dự án là hạn chế việc nhập lại thông tin đặt hàng giữa WFX và AD. Tuy nhiên, việc kết nối hai hệ thống không tự giải quyết được khác biệt về cấu trúc dữ liệu, phiên bản quantity, phân bổ theo OC và yêu cầu in riêng của từng loại PLHT.

**Bài toán:** Làm thế nào để tái sử dụng dữ liệu MER/CMS và WFX, tự động chuẩn bị hồ sơ đặt PLHT đúng quy tắc, chuyển đơn qua kênh được AD hỗ trợ và đối chiếu kết quả với PO của PPJ?

Hiện trạng chi tiết và thời gian thao tác thực tế vẫn cần được xác minh qua walkthrough một đơn hàng hoàn chỉnh. Chưa có bằng chứng xác nhận API/EDI của AD hoặc khả năng đọc/ghi WFX cho phạm vi này.

## Chương 2. Mục tiêu và phạm vi dự án

| Workstream | Phạm vi chính | Kết quả mong muốn |
|---|---|---|
| WS1 — PLHT Order Preparation Automation | Đọc CMS, tiếp nhận yêu cầu MER, kết hợp PO được cung cấp, mapping, tính quantity theo rule đã duyệt, kiểm tra và tạo Excel đúng template AD | Hồ sơ đặt hàng có thể kiểm tra, phê duyệt và phát hành theo quyền |
| WS2 — WFX–AD B2B Integration | Khảo sát API/EDI/file exchange; gửi PO đủ điều kiện, nhận acknowledgement, liên kết AD Order ID và đối chiếu WFX | Giảm nhập liệu hai nơi, có phản hồi và mã tham chiếu giữa hai hệ thống |

WS1 được đề xuất ưu tiên; WS2 có thể khảo sát song song. Hai workstreams sử dụng chung mô hình Order Request và bộ quy tắc nghiệp vụ.

**Ngoài phạm vi hiện tại:** Tự động thanh toán, hạch toán invoice, thay thế WFX/AD, tự tạo artwork/TPP, tự duyệt nội dung in, gọi API không được cấp quyền. Sửa/hủy đơn thực tế, đồng bộ toàn bộ shipment và invoice là phạm vi mở rộng cần phê duyệt riêng.

## Chương 3. Quy trình nghiệp vụ AS-IS và TO-BE

### AS-IS — tái dựng từ mẫu khảo sát

```mermaid
flowchart TD
    A[MER gửi email yêu cầu PLHT] --> C[Người phụ trách kiểm tra và đặt hàng]
    B[CMS theo PID và size] --> C
    C -.-> D[Chuẩn bị Excel order form]
    E[WFX PO và OC Indent] -.-> D
    D -.-> F[Gửi AD hoặc đặt trên portal]
    F -.-> G[Nhận xác nhận và theo dõi]
```

Email yêu cầu, CMS và form mẫu đã được quan sát. Trình tự tạo PO, thao tác điền form, kênh gửi AD và cách nhận phản hồi chưa được demo; các đường nét đứt thể hiện phần cần xác minh.

### TO-BE — quy trình đề xuất

```mermaid
flowchart TD
    A[MER request và CMS] --> C[Chuẩn hóa Order Request]
    B[WFX PO hoặc export được duyệt] --> C
    C --> D[Mapping và kiểm tra business rules]
    D --> E{Dữ liệu đầy đủ và hợp lệ?}
    E -- Không --> F[MER PUR xử lý ngoại lệ]
    F --> D
    E -- Có --> G[Người có quyền review và approve]
    G --> H{Kênh được hỗ trợ}
    H -- WS1 --> I[Excel đúng template và gửi theo quyền]
    H -- WS2 --> J[API EDI hoặc file exchange được cấp phép]
    I --> K[AD acknowledgement]
    J --> K
    K --> L[Đối chiếu AD reference với WFX PO]
```

WFX được đề xuất là nguồn quản lý PO thương mại và phê duyệt của PPJ; AD tiếp nhận, xác nhận hoặc từ chối và thực hiện đơn. Automation hỗ trợ chuẩn bị, kiểm tra và ghi nhận kết quả, không tự quyết định nghĩa vụ mua hàng.

## Chương 4. Dữ liệu và case khảo sát thực tế

### 4.1. Nguồn dữ liệu

| Nguồn | Nội dung | Trạng thái |
|---|---|---|
| SRC-01 — Ảnh email yêu cầu PLHT | Season, Factory, Dept, PID, LOT, Wash, OC, Indent, ngày đồng bộ, nội dung in | Đã quan sát |
| SRC-02 — `KLG3MM & L03XPL - CMS.xlsx` | Size, DPCI, TCIN, UPC, retail, quantity versions và LOT/CPOF/PDC | Đã phân tích trong SOW |
| SRC-03 — `Worksheet 1 in AVERY-PO 2026.xlsx` | Mẫu order form, hướng dẫn, formula và validation | Đã phân tích; chưa xác nhận đúng loại PLHT |
| WFX PO tương ứng | PO header/line, quantity, OC/Indent, approval | Chưa có dữ liệu mẫu được xác minh |
| Product specification/TPP | Nội dung in, định mức, master data | Chưa đầy đủ |

### 4.2. Yêu cầu đặt hàng mẫu

Khách hàng Target; Season C227; Factory PPLA; LOT 2; Program A-Line Short; Set date `6.1`; ngày đồng bộ PLHT `11-Dec` (chưa rõ năm và quy tắc ngày).

| Dept | PID | OC (nguyên văn) | Indent |
|---|---|---|---|
| D14 | KLG3MM | PPJ/TARGET/26/164.2->8 | PPJHQ-192567 |
| D21 | KLG3MM | PPJ/TARGET/26/165.2 | PPJHQ-192573 |
| D14 | L03XPL | PPJ/TARGET/26/166.2->9 | PPJHQ-192574 |
| D21 | L03XPL | PPJ/TARGET/26/167.2 | PPJHQ-192575 |

Wash Name tương ứng: `UTPPJSPRING27_40` và `UTPPJSPRING27_70`. Bốn dòng yêu cầu không đồng nghĩa bốn PO; ký hiệu OC `->8`/`->9` cần xác nhận.

### 4.3. Quantity reconciliation

CMS có 2 block, mỗi PID 18 size, tổng 36 dòng chi tiết. Các tổng dưới đây là garment quantity ứng viên, không phải số lượng đặt PLHT đã duyệt.

| PID | PCMS | CMS | CMS 11.09 |
|---|---:|---:|---:|
| KLG3MM | 50.105 | 50.166 | 50.177 |
| L03XPL | 59.016 | 59.094 | 59.016 |
| **Tổng** | **109.121** | **109.260** | **109.193** |

Nguồn quantity và nhóm allocation LOT/CPOF phải được MER/PUR xác nhận. Không cộng hai nhóm phân bổ thuộc các phiên bản khác nhau hoặc nhân đôi số lượng PID cho D14/D21.

### 4.4. Phụ liệu và template

| Loại PLHT | AD code | Yêu cầu chính |
|---|---|---|
| Matchbook | UT27_06A02 | Full size; 6 nội dung Copy; Copy 4 theo size garment; Copy 5 tham chiếu TPP; inseam 5 |
| RFID Hangtag | UT27_50A01 | Without string; 20% Recycle cotton; full size; size 2–16 in retail $28.00, các size còn lại blank retail |

FRD của cả hai mã: `06/10/26` (chưa xác nhận ý nghĩa và format ngày). Nội dung in gốc phải được bảo toàn. Mẫu Excel AD được cung cấp là TARGET WOVEN / PRINTED / HEAT TRANSFER LABEL ORDER FORM, ghi ngày cập nhật 2022.05.26; chứa ví dụ care label TA05_05A1T-9N của PID MR865X, không phải đơn đang khảo sát. Cần AD xác nhận template phù hợp cho hai mã PLHT trước khi phát hành.

## Chương 5. Giải pháp và kiểm soát nghiệp vụ

Giải pháp đề xuất là một lớp xử lý Order Request dùng chung cho cả Excel và tích hợp hệ thống.

| Thành phần | Chức năng |
|---|---|
| Source ingestion | Đọc CMS đa block; thu thập yêu cầu MER, PO/export và template; quản lý version |
| Canonical Order Model | Chuẩn hóa PID, size, DPCI, OC/Indent, quantity, product code và nguồn tham chiếu |
| Rule & Validation Engine | Chọn basis đã duyệt, phân bổ, áp định mức và nội dung in, đối chiếu và phát hiện dữ liệu thiếu/trùng |
| Review & Approval | Hiển thị nguồn, chênh lệch và ngoại lệ; yêu cầu người có quyền duyệt |
| Template Generator | Tạo Excel đúng loại sản phẩm và version; bảo toàn formula, dropdown và cấu trúc template |
| Integration Adapter | Gửi dữ liệu qua kênh API/EDI/file exchange được hỗ trợ chính thức; nhận phản hồi và đối chiếu |

**Các kiểm soát bắt buộc đề xuất:** Bảo toàn DPCI có zero đầu và phân biệt size `00` với `0`; không mặc định CMS 11.09 là nguồn chính thức; không tự suy diễn OC allocation, định mức, allowance, MOQ hoặc UOM; không sử dụng dữ liệu mẫu của đơn khác; chặn phát hành khi thiếu TPP, template hoặc phê duyệt cần thiết. Blank retail không phải giá 0 và không đồng nghĩa bỏ dòng size.

Logic Excel, quantity và validation nên dùng xử lý deterministic. AI chỉ là lựa chọn hỗ trợ trích xuất email hoặc giải thích ngoại lệ, với nguồn truy vết và người kiểm tra; không tự quyết định quantity hoặc nội dung in. Chưa chốt công nghệ triển khai.

Đối với WS2, phân biệt xuất file, gửi đơn, tiếp nhận và AD chấp thuận; nếu kết quả gửi không rõ, phải đối chiếu trước khi retry. AD acceptance và WFX writeback được quản lý riêng để tránh sinh đơn trùng.

## Chương 6. Các bên liên quan và cơ chế phối hợp

| Bên liên quan | Vai trò đề xuất |
|---|---|
| PPJ Merchandise | Xác nhận CMS, yêu cầu sản phẩm, TPP, nội dung in và ngày cần PLHT |
| PPJ Purchasing | Xác nhận quy trình đặt hàng, quantity/allocation, định mức, PO và điều kiện phát hành |
| PPJ IT / BA / AI & Automation / Dev / QA | Khảo sát, thiết kế mapping/rule, phát triển, kiểm thử và phối hợp tích hợp |
| PPJ WFX owner / WFX technical team | Xác nhận nguồn PO, approval trigger, khả năng đọc dữ liệu và writeback |
| Avery Customer Service / Operations | Cung cấp đúng order form, quy tắc đặt hàng, cách xác nhận hoặc từ chối |
| Avery IT / Integration team | Xác nhận API/EDI/file exchange, quyền truy cập, contract dữ liệu, môi trường test và chi phí |

Đề xuất hai buổi làm việc: (1) Business discovery để walkthrough một đơn thật, chốt quantity, allocation, template và quy tắc; (2) Technical discovery với AD và WFX để đánh giá kênh tích hợp và điều kiện POC. Business owner, technical owner và quyền duyệt chính thức vẫn TBD.

## Chương 7. Lộ trình triển khai và nghiệm thu

| Giai đoạn | Kết quả bàn giao dự kiến |
|---|---|
| P0 — Discovery | AS-IS đã xác nhận, rule/mapping baseline, đúng template và dữ liệu test (Gate A) |
| P1 — Parser & Rule Engine | Canonical dataset, parser và báo cáo reconciliation/validation nội bộ |
| P2 — Excel Preparation | Draft đúng template đã xác nhận, review workflow, SOP và WS1 UAT (Gate B) |
| P3 — Integration Feasibility | Capability matrix, phương thức kết nối được hỗ trợ, message contract và POC plan |
| P4 — Integration POC | Test submit/acknowledgement, xử lý reject/timeout/retry, đối chiếu WFX (Gate C) |
| P5 — Controlled Rollout | Business/vendor sign-off, security, monitoring, đào tạo, hỗ trợ và recovery plan (Gate D) |

Có thể chuẩn bị parser nội bộ trong khi P0 còn các vấn đề về template. P3 có thể chạy song song WS1 nếu vendor sẵn sàng. Không có lịch, ngân sách hay cam kết tiến độ đã được phê duyệt.

**Tiêu chí nghiệm thu đề xuất:** 100% reconciliation và traceability trong phạm vi UAT đã duyệt; không mất định danh; chặn hồ sơ thiếu dữ liệu; 0 đơn thương mại trùng; phản hồi AD và mã tham chiếu có thể đối chiếu. Đây là tiêu chí mục tiêu, không phải kết quả đã đạt.

Đo hiệu quả qua thời gian chuẩn bị đơn, số thao tác nhập lại, tỷ lệ chấp nhận lần đầu, tỷ lệ lỗi/rework, số đơn trùng và thời gian nhận acknowledgement. Baseline, target và ROI chưa được xác lập.

## Chương 8. Tình trạng hiện tại và hành động tiếp theo

**Trạng thái theo SOW ngày 02/12/2026: Discovery / Requirements Validation.** Đã phân tích bộ dữ liệu mẫu và đề xuất hai workstreams. Chưa có xác nhận triển khai phần mềm, UAT, vendor acceptance hoặc production integration.

| Vấn đề ưu tiên | Hành động | Bên phối hợp đề xuất |
|---|---|---|
| Quy trình thực tế chưa được walkthrough | Theo dõi một đơn từ email đến AD acknowledgement | BA + MER/PUR |
| Chưa chốt quantity và allocation | Xác nhận CMS version, LOT/CPOF, D14/D21 và mapping OC/Indent | MER/PUR |
| Template chưa xác nhận đúng loại | Xin template và completed sample cho hai mã AD | PUR + AD CS |
| Thiếu TPP, định mức và master | Chốt printing specs, consumption, allowance, MOQ/UOM, ngày và ship-to/bill-to | MER/PUR + AD |
| Chưa có WFX PO tương ứng | Thu thập PO/export và xác nhận approved trigger | WFX owner |
| Chưa xác minh API/EDI và writeback | Tổ chức technical workshop, xác nhận quyền, schema, sandbox và chi phí | PPJ IT + WFX + AD |
| Cần kiểm chứng khả năng xử lý dữ liệu | Chuẩn bị parser và validation prototype nội bộ, không phát hành đơn | PPJ IT / AI & Automation |

**Định hướng tiếp theo:** Ưu tiên giải quyết khâu chuẩn bị đơn hàng từ CMS và yêu cầu MER, đồng thời khảo sát khả năng tích hợp với AD. Chỉ phát hành Excel đặt hàng khi template và business rules được xác nhận; chỉ thực hiện tích hợp POC khi có quyền và điều kiện thử nghiệm được thống nhất.

**Tài liệu tham chiếu:** `PPJ_AVERY_Order_Automation_Integration_SOW_v0.1.md` — nguồn chi tiết về mapping từng cell, requirements, business rules, use cases, questionnaire, RACI, test cases, risks và decision log. Project Overview này không thay thế SOW; các kiến trúc, vai trò, giai đoạn và tiêu chí nghiệm thu vẫn là đề xuất.
