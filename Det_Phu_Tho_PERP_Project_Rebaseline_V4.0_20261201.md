---
title: "ERP Dệt Phú Thọ × PPJ Group — Project Re-baseline V4.0"
date: 2026-12-01
version: "4.0"
status: "Demo — Internal Business Testing"
tags:
  - ppj
  - det-phu-tho
  - perp
  - erp
  - poc
  - project-management
---

# ERP DỆT PHÚ THỌ × PPJ GROUP

## Báo cáo cập nhật dự án và định hướng triển khai V4.0

**Ngày cập nhật:** 01/12/2026  
**Trạng thái:** Đang chạy thử và kiểm tra nghiệp vụ nội bộ  
**Mục đích:** Tài liệu điều hành nội bộ, làm cơ sở cập nhật phạm vi, tổ chức kiểm thử, POC và kế hoạch triển khai.

> **Kết luận điều hành:** PPJ đã có nền tảng PERP trên Web với các chức năng được mô tả có khả năng bao quát phần lớn luồng nghiệp vụ Dệt Phú Thọ mong muốn. Trọng tâm dự án chuyển từ thiết kế và phát triển hệ thống từ đầu sang kiểm chứng, cấu hình, hoàn thiện và triển khai trên nền tảng hiện hữu. Chưa có kết quả nghiệm thu để khẳng định mức độ đáp ứng thực tế.

## 1. Cơ sở cập nhật

- Thông tin ngày 01/12/2026: Mrs. Minh, Hà Lan (team kế toán) và chị Hạnh đang chạy thử, kiểm tra các luồng nghiệp vụ cơ bản trên bản Demo.
- Tài liệu `huong-dan-su-dung.md` (4.986 dòng): hướng dẫn sử dụng PPJ Solution, tên dự án được người dùng xác nhận là PERP – PPJ ERP.
- [Lộ trình các phân hệ ưu tiên — tài liệu nội bộ PPJ](https://documents.ppj-international.com/books/perp-ppj-erp/page/02-lo-trinh-cac-phan-he-uu-tien).
- Bảng 11 phân hệ, ghi chú và transcript cuộc họp trước, Project Master Brief V2.0, định hướng V3.0 và SOW Pro v1.0.
- Billing Plan đã được BOD PPJ phê duyệt, bao gồm chính sách bảo trì năm 2–3.

**Giới hạn xác minh:** Phân tích dựa trên nội dung cập nhật và tài liệu Markdown đã cung cấp; chưa đối chiếu độc lập trang tài liệu nội bộ, chưa đăng nhập bản Demo, chưa kiểm tra code hoặc kết quả test. Tài liệu hướng dẫn chứng minh chức năng được mô tả, không thay thế bằng chứng nghiệm thu. Các phân công và lộ trình mới bên dưới là đề xuất nếu không ghi rõ đã xác nhận.

## 2. Executive Summary

| Nội dung | Tình trạng ngày 01/12/2026 |
|---|---|
| Khảo sát ban đầu và định hướng nghiệp vụ | Đã thực hiện các vòng trao đổi |
| Nền tảng PERP | Đã có bản Demo Web theo cập nhật |
| Hướng dẫn sử dụng | Đã có theo từng phân hệ; danh sách 13 video thao tác, tổng 35 phút 14 giây |
| Kiểm thử nội bộ | Mrs. Minh, Hà Lan và chị Hạnh đang tham gia |
| Fit-Gap với Dệt Phú Thọ | Cần cập nhật trên PERP hiện hữu |
| POC theo dữ liệu nhà máy | Chưa có kết quả được cung cấp |
| Phương án thương mại | BOD đã phê duyệt giá; chưa xác nhận hợp đồng khách hàng |
| Giá trị đầu tư năm đầu | 3.394.000.000 VNĐ sau ưu đãi |
| Tổng giá trị 3 năm | 4.370.500.000 VNĐ theo Billing Plan |
| Go-live | Chưa chốt |

### 2.1. Thay đổi so với V3.0

| Hạng mục | Định hướng trước | Định hướng cập nhật |
|---|---|---|
| Nền tảng | Rosy và các hệ thống bổ trợ; nghiên cứu Web | PERP Web là nền tảng ứng viên ưu tiên để kiểm chứng |
| Planning | Cân nhắc kế thừa hoặc viết mới | Có hướng dẫn kế hoạch sợi chuyên biệt; kiểm thử trước khi phát triển thêm |
| Production | Dự kiến xây mới | Có chức năng lệnh, phiếu ca, sản lượng, hiệu suất theo tài liệu |
| Phối bông | Gtas-Mixbale và tích hợp Rosy | PERP có phân hệ phối bông thí điểm; xác minh quan hệ với Gtas-Mixbale |
| HR & Payroll | Dự kiến xây mới | Có hướng dẫn hồ sơ, chấm công và tính lương; kiểm chứng quy tắc thực tế |
| QR | Cần phát triển hoặc kế thừa Barcode | Có hướng dẫn quản lý QR theo kiện, thùng, cuộn |
| POC | Tạo prototype minh họa | Chạy trên PERP với dữ liệu đại diện, hạn chế làm prototype riêng |
| Đào tạo | Cần xây dựng tài liệu | Tận dụng hướng dẫn, video hiện có và bổ sung theo nghiệp vụ khách hàng |

## 3. Đánh giá 11 phân hệ

Quy ước: **Có nền tảng** = được mô tả trong hướng dẫn; **Cần kiểm chứng** = cần test theo quy trình khách hàng; **Chưa đủ bằng chứng** = chưa xác nhận năng lực. Không quy đổi số phân hệ có tài liệu thành tỷ lệ đáp ứng hoặc tỷ lệ hoàn thành dự án.

| STT | Phân hệ | Năng lực được mô tả trong PERP | Đánh giá / nội dung cần xác minh |
|---|---|---|---|
| 01 | Coding System | Danh mục vật tư, đối tác, kho, tài khoản, article, import Excel | Có nền tảng; chuẩn hóa mã sợi, kiện, lô, máy |
| 02 | HR & Payroll | Hồ sơ, hợp đồng, chấm công, lương thời gian/sản phẩm, bảo hiểm, thuế | Cần kiểm chứng công thức và tham số pháp định |
| 03 | Kinh doanh & đơn hàng | Danh mục hợp đồng, đơn bán, bảng giá, hạn mức công nợ, giao hàng | Xác minh quản lý hợp đồng nhiều mã sợi, OC và phân bổ giao |
| 04 | Kỹ thuật & định mức | Quy trình, hiệu suất, định mức điện, hơi, nước, lao động, giá chuẩn | Đối chiếu định mức từng loại sợi và công đoạn |
| 05 | Phối bông | Kiện bông, HVI, kế hoạch nhiều mẻ, duyệt, soạn kiện, xuất bông | Chức năng thí điểm; so sánh với Gtas-Mixbale |
| 06 | Planning & Production | Cân đối nguyên liệu, kế hoạch máy, năng lực công đoạn, lệnh, phiếu ca | Kiểm chứng MTS, kế hoạch 33 máy theo khảo sát cũ, dữ liệu IoT |
| 07 | QC | Kế hoạch kiểm, giới hạn chỉ tiêu, nhập kết quả, giữ hàng lỗi | Kiểm chứng chỉ tiêu chất lượng sợi và quyền mở giữ |
| 08 | Kho & tồn kho | Nhập xuất, kiện/lô, QR, kiểm kê, điều chuyển, truy xuất | Đối soát tồn vật lý, tồn sổ, số dư đầu kỳ |
| 09 | Giá thành & tài chính | Chứng từ, công nợ, giá vốn, giá thành theo lệnh, phân bổ, khấu hao, kết chuyển | Đang kiểm thử luồng cơ bản; cần chạy cả kỳ kế toán |
| 10 | Báo cáo quản trị | Báo cáo sổ sách, sản xuất, phối bông, kế hoạch và trang chủ vận hành | DWH và Dashboard riêng cho khách hàng chưa được xác minh |
| 11 | SYS_ADMIN | SSO, tài khoản, nhóm quyền, phân quyền đơn vị, license | Kiểm tra phân quyền thực tế, cách ly dữ liệu và nhật ký |

### 3.1. Năng lực bổ sung

- **PPJ Mobile:** thao tác kho, QC, phiếu ca, chấm công tổ trên điện thoại; có hàng đợi offline, gửi lại khi có mạng. Cần kiểm tra mất mạng, gửi trùng và xung đột tồn kho.
- **Bảo trì máy:** kế hoạch bảo trì theo ngày/giờ chạy, báo hỏng, phụ tùng, thời gian dừng máy, MTBF/MTTR.
- **Dữ liệu và tích hợp:** nhập/xuất Excel, API key, webhook, sự kiện nghiệp vụ và cơ chế gửi lại theo hướng dẫn.
- **Quản trị tập trung:** đăng nhập một lần, nhóm quyền, đơn vị và license.

Các khả năng bổ sung là lợi thế khi giới thiệu sản phẩm; không mặc định đều nằm trong giá và phạm vi hợp đồng đã duyệt.

## 4. Kiến trúc giải pháp đề xuất

```mermaid
flowchart TD
    A[PERP - PPJ ERP Web] --> B[Danh mục và phân quyền]
    B --> C[Hợp đồng và mua bán]
    C --> D[Kế hoạch sợi]
    C --> E[Kho bông theo kiện và HVI]
    E --> F[Phối bông]
    D --> F
    F --> G[Production và QC]
    G --> H[Kho thành phẩm và giao hàng]
    H --> I[Kế toán và giá thành]
    J[HR và Payroll] --> I
    G --> I
    I --> K[DWH và Dashboard quản trị]
    G --> K
```

*Sơ đồ logic mục tiêu, không phải xác nhận kiến trúc vật lý hay các tích hợp đã hoàn thành.*

Cần xác minh PERP kế thừa Rosy và Gtas-Mixbale đến mức nào, thành phần nào còn phụ thuộc ứng dụng bên ngoài, quyền sử dụng/thương mại hóa và khả năng đồng bộ. Hướng dẫn ghi nhận một số loại chứng từ/báo cáo cũ vẫn chỉ xem được hoặc chưa chuyển sang Web. Vì vậy không mặc định toàn bộ Rosy đã được thay thế.

## 5. Phân tích các nghiệp vụ trọng tâm

### 5.1. Phối bông và truy xuất nguyên liệu

PERP mô tả luồng nhập kiện bông có HVI, kế hoạch nhiều mẻ, duyệt, soạn kiện bằng QR, xuất bông cho lệnh và truy xuất ngược từ thùng sợi về lô trộn/kiện bông.

| Nghiệp vụ | Nội dung kiểm chứng |
|---|---|
| Nhập bông | Mã kiện duy nhất, lô, kg, HVI, giá trị và chứng từ nhập |
| Tiêu chí phối | Mic, UHML, UI, Str, Elg, Rd, +b, tạp chất; giới hạn theo loại sợi |
| Kế hoạch nhiều mẻ | Phân chia kiện, khối lượng và chỉ số giữa các mẻ; kiểm soát kiện đã giữ |
| Duyệt và soạn kiện | Quyền duyệt, QR, thay thế kiện và kiểm tra lại tiêu chí |
| Xuất bông | Phân biệt dự kiến, đã chọn, đã xuất và thực tế tiêu hao |
| Truy xuất | Thùng sợi → lệnh/lô sợi → lô trộn → kiện bông |

Phân hệ được tài liệu gọi là thí điểm. Chưa kết luận thay thế Gtas-Mixbale. Cần chị Hạnh và nhóm nghiệp vụ đối chiếu tiêu chí phối, cách xử lý ngoại lệ và quyền phê duyệt khi phối không đạt giới hạn.

### 5.2. Planning sợi

Ba nhóm chức năng chính được mô tả:

- **Máy × ngày:** phân bổ lệnh lên máy con/OE, chạy song song nhiều máy; năng suất dựa trên Ne, TPM, tốc độ và số cọc khi có đủ dữ liệu.
- **Năng lực công đoạn:** theo dõi tải bông, chải, ghép, thô, sợi con, đánh ống; nhận diện công đoạn nghẽn, hao hụt và thời gian đổi chi số.
- **Cân đối nguyên liệu:** nhu cầu sợi so với tồn, lệnh đang mở và đơn mua; xác định thiếu sợi và nhu cầu bông.

Đây là nền tảng để kiểm chứng định hướng Make-to-Stock (MTS). Phải kiểm tra gom nhu cầu nhiều hợp đồng, tồn khả dụng (loại hàng đã giữ/đã phân bổ), sản lượng còn lại của lệnh mở, trừ lùi kế hoạch theo thực tế, năng lực máy chải–máy con và các trường hợp đổi chi số.

**Quyết định dữ liệu P0:** Contract, OC, Yarn SKU, Production Order và Finished Goods Lot là những đối tượng khác nhau. Không mặc định mỗi hợp đồng tương ứng một lệnh sản xuất. Cần xác nhận mô hình phân bổ nhiều hợp đồng cho một loại sợi/lệnh và quy tắc giữ hàng, giao hàng.

### 5.3. Production, QR và IoT

| Năng lực | Tình trạng |
|---|---|
| Lệnh sản xuất và phiếu ca theo máy/ngày/ca/lệnh | Có hướng dẫn |
| Sản lượng, phế phẩm, dừng máy, hiệu suất | Có hướng dẫn |
| Đóng gói, nhập kho thùng sợi và truy xuất QR | Có hướng dẫn |
| IoT tự động lấy sản lượng từ 18 máy mới | Chưa đủ bằng chứng |
| 15 máy cũ nhập tay | Định hướng theo khảo sát trước; cần xác nhận thiết bị và quy trình |

IoT sản lượng nằm trong gói ERP 2,58 tỷ đồng đã duyệt. Cần kiểm chứng kỹ thuật riêng: loại máy, giao thức, dữ liệu đầu ra, tần suất, mapping mã máy, đối soát bộ đếm, xử lý reset/mất kết nối và nhập tay dự phòng. Không coi màn hình nhập sản lượng là bằng chứng đã kết nối IoT.

### 5.4. Kế toán và giá thành

Tài liệu mô tả số dư đầu kỳ, thu chi, công nợ, khớp thanh toán, sao kê, tài sản cố định, khấu hao, phân bổ CCDC, giá vốn bình quân, giá thành theo lệnh, kết chuyển và khóa sổ; có báo cáo TT133.

Nhóm kế toán cần xác định chế độ kế toán và phương pháp tính giá thành thực tế của Dệt Phú Thọ. Không mặc định TT133 là chế độ phù hợp với khách hàng. Một số bước cuối kỳ cần xem trước và đối soát trước khi ghi sổ; chứng từ đã duyệt mới lên sổ và báo cáo.

**Mục tiêu test:** chạy cả kỳ từ chứng từ nguồn đến tồn kho, giá thành và báo cáo tài chính. Kiểm tra số dư đầu kỳ, Nợ/Có, chi phí trực tiếp, chi phí phân bổ, dở dang, giá vốn, công nợ và chạy lại không tạo bút toán trùng. So sánh kết quả với bộ số liệu chuẩn do kế toán xác nhận.

### 5.5. HR & Payroll

Có hướng dẫn hồ sơ, hợp đồng, chấm công, lương thời gian/sản phẩm, phụ cấp, bảo hiểm và thuế TNCN; có mô tả nhận dữ liệu chấm công ZKTeco/ADMS và nhập từ Excel. Lương sản phẩm lấy từ phiếu ca và đơn giá theo hướng dẫn.

Cần đối chiếu thiết bị thực tế, cách chia lương sản phẩm, quy tắc phụ cấp, tăng ca, ca đêm, trợ cấp thôi việc và tham số pháp định. Không khẳng định trợ cấp thôi việc hoặc toàn bộ nghiệp vụ pháp định đã đáp ứng chỉ dựa trên tài liệu. Kiểm tra quyền truy cập dữ liệu lương và thông tin cá nhân trước khi dùng dữ liệu thật.

## 6. Định hướng POC mới

Không ưu tiên xây thêm prototype tách rời. Dùng phiên bản PERP hiện hữu trên môi trường kiểm thử, cố định phiên bản và bộ dữ liệu đại diện đã được duyệt. Phân biệt dữ liệu thật, dữ liệu mô phỏng, thao tác tay và tích hợp thật.

```mermaid
flowchart LR
    A[Kiểm thử nội bộ] --> B[Kiểm thử xuyên suốt]
    B --> C[POC theo Dệt Phú Thọ]
    C --> D[Khách hàng xác nhận]
    D --> E[Chốt phạm vi triển khai]
```

### 6.1. Business Test Tracker

| ID | Kịch bản | Tiêu chí đạt đề xuất | Trạng thái |
|---|---|---|---|
| TC-01 | Hợp đồng/đơn CD30 và CD40 | Đúng khách, mã sợi, số lượng, giá, ngày giao | Chưa có kết quả |
| TC-02 | Cân đối nhu cầu | Không tính trùng hợp đồng, tồn và lệnh mở | Chưa có kết quả |
| TC-03 | PO, nhập bông, HVI | Số kiện, kg, lô, giá trị khớp chứng từ | Chưa có kết quả |
| TC-04 | Phối nhiều mẻ | Kiện, tỷ lệ và tiêu chí chất lượng khớp bộ test | Chưa có kết quả |
| TC-05 | Duyệt, soạn, xuất bông | Không chọn trùng kiện; đối soát phiếu xuất | Chưa có kết quả |
| TC-06 | Kế hoạch máy | Khối lượng, tải, thời gian và cảnh báo đúng | Chưa có kết quả |
| TC-07 | Sản lượng ca | Kế hoạch/thực tế/phế phẩm đối soát được | Chưa có kết quả |
| TC-08 | QC và nhập kho sợi | Truy xuất đúng; hàng giữ QC không giao được | Chưa có kết quả |
| TC-09 | Xuất bán và công nợ | Tồn, doanh thu, công nợ và chứng từ khớp | Chưa có kết quả |
| TC-10 | Chấm công, tính lương | Khớp bảng lương chuẩn và quy tắc đã duyệt | Chưa có kết quả |
| TC-11 | Giá thành và giá vốn | Khớp NVL, chế biến, dở dang và giá xuất | Chưa có kết quả |
| TC-12 | Kết chuyển và báo cáo | Sổ cái, tồn kho, kết quả kinh doanh đối soát được | Chưa có kết quả |
| TC-13 | Phân quyền, khóa kỳ | Chặn truy cập và sửa dữ liệu trái quyền | Chưa có kết quả |
| TC-14 | Mobile offline | Không mất, không trùng chứng từ; lỗi có thể xử lý | Chưa có kết quả |
| TC-15 | IoT sản lượng | Dữ liệu máy khớp số liệu đối chứng theo ngưỡng được duyệt | Chưa có kết quả |

**Cách ghi nhận:** phiên bản, người test, dữ liệu đầu vào, thao tác, kết quả kỳ vọng/thực tế, mã chứng từ, bằng chứng, mức độ lỗi, người xử lý và kết quả retest. TC-15 là thử nghiệm kỹ thuật riêng. Không mặc định toàn bộ các bài kiểm thử là phạm vi demo khách hàng.

### 6.2. Điều kiện Go/No-Go đề xuất

- [ ] Chốt kịch bản nghiệp vụ và bộ dữ liệu đại diện.
- [ ] Chốt mô hình hợp đồng – OC – mã sợi – lệnh sản xuất.
- [ ] Đối soát xuyên suốt luồng nhập bông → phối → sản xuất → kho → kế toán.
- [ ] Không còn lỗi nghiêm trọng trong phạm vi sẽ trình diễn; các giới hạn được công bố rõ.
- [ ] Xác nhận phạm vi kiểm chứng IoT, payroll và DWH; phần mô phỏng được đánh dấu.
- [ ] Thống nhất người xác nhận kết quả và danh sách Fit-Gap.

POC đạt không đồng nghĩa đủ điều kiện vận hành thật. Go-live cần kiểm thử dữ liệu thực tế, migration, UAT, phân quyền, bảo mật, backup/restore và kế hoạch hỗ trợ riêng.

## 7. Kiện toàn nhân sự

| Đầu mối | Công việc | Căn cứ/trạng thái |
|---|---|---|
| Mrs. Minh | Chạy thử và kiểm tra luồng kế toán | Đang tham gia theo cập nhật |
| Hà Lan – team kế toán | Kiểm tra các luồng nghiệp vụ cơ bản | Đang tham gia theo cập nhật |
| Chị Hạnh | Chạy thử, phối hợp đánh giá nghiệp vụ | Đang tham gia; đầu mối nghiệp vụ theo chỉ đạo trước |
| Khoa | Tổng hợp Fit-Gap, quy trình, kịch bản POC, tài liệu | Đề xuất tiếp tục vai trò BA trước đây |
| Đội phát triển PERP | Giải đáp chức năng, sửa lỗi, hoàn thiện | Cần xác nhận đầu mối |
| Nhóm Production/IoT | Kiểm chứng dữ liệu máy, sản lượng và fallback | Cần xác nhận phân công |
| Nhóm Data/BI | DWH, dữ liệu và KPI quản trị | Cần xác nhận phân công |
| Đại diện Dệt Phú Thọ | Cung cấp dữ liệu, xác nhận quy trình, POC/UAT | Cần thống nhất |

Rà soát lại nhiệm vụ cũ của Hùng, Trường, Tuấn, Uyên theo tình trạng PERP. Không mặc định các workstream phát triển mới trước đây còn nguyên. Cần chỉ định người chịu trách nhiệm delivery, QA, tích hợp và nghiệm thu. Chưa có thông tin về capacity/ngày công của từng người.

Đề xuất nhóm kiểm chứng nghiệp vụ lấy ba đầu mối đang chạy thử làm hạt nhân; BA quản lý một backlog chung, tách lỗi sản phẩm, thiếu cấu hình/dữ liệu, yêu cầu đặc thù và yêu cầu ngoài phạm vi.

## 8. Lộ trình triển khai cập nhật

| Giai đoạn | Nội dung | Điều kiện hoàn thành |
|---|---|---|
| Hiện tại | Internal Business Testing | Có kết quả kiểm tra và danh sách lỗi/gap |
| Wave 0 | Fit-Gap, POC trên PERP | Xác nhận chức năng phù hợp, cần cấu hình, cần sửa hoặc chưa có |
| Wave 1 | Master Data, kế toán, kho bông, phối bông, HR Foundation | Dữ liệu chuẩn, phân quyền, đối soát và nghiệp vụ được xác nhận |
| Wave 2 | Planning, Production, QC, QR, IoT | Đối soát kế hoạch/thực tế, sản lượng, nguyên liệu, chất lượng |
| Wave 3 | Giá thành tích hợp, DWH, Dashboard | Kết quả tài chính và quản trị nhất quán với dữ liệu nguồn |
| Wave 4 | Nghiệm thu, hỗ trợ, tối ưu | Người dùng thao tác được, có quy trình hỗ trợ và bàn giao |

Đào tạo, kiểm thử, migration và bảo mật phải thực hiện xuyên suốt các wave, không đợi Wave 4. Lộ trình là đề xuất, chưa phải cam kết tiến độ. Các nhóm có thể chạy song song nếu đã đóng phụ thuộc.

## 9. Phương án thương mại đã phê duyệt

Đơn vị: VNĐ. Giữ nguyên giá BOD phê duyệt, không tự điều chỉnh vì đã có PERP.

| Hạng mục | Giá trị |
|---|---:|
| ERP: hợp đồng, mua hàng, bán hàng, nhập xuất tồn kho, kế toán, định mức kỹ thuật, hệ thống code, QR code, Production, IoT sản lượng | 2.580.000.000 |
| Quản lý pha trộn bông | 300.000.000 |
| Nhân sự, tiền lương, BHXH, YT, TCTV, thuế TNCN | 375.000.000 |
| **Tổng chi phí phần mềm** | **3.255.000.000** |
| DWH và Dashboard lãnh đạo | 150.000.000 |
| Triển khai, đào tạo, tư vấn | 640.000.000 |
| **Tổng dịch vụ và dữ liệu** | **790.000.000** |
| Tổng trước ưu đãi | 4.045.000.000 |
| Giảm 20% giá trị phần mềm | -651.000.000 |
| **Tổng giá trị năm 1** | **3.394.000.000** |

| Năm | Phần mềm và triển khai sau ưu đãi | Bảo trì | Tổng |
|---|---:|---:|---:|
| Năm 1 | 3.394.000.000 | Miễn phí | 3.394.000.000 |
| Năm 2 | — | 488.250.000 | 488.250.000 |
| Năm 3 | — | 488.250.000 | 488.250.000 |
| **Tổng 3 năm** | **3.394.000.000** | **976.500.000** | **4.370.500.000** |

Phí bảo trì năm 2–3 = 15% × 3.255.000.000 (giá phần mềm trước chiết khấu). Chưa xác định VAT, hạ tầng, phần cứng, phạm vi bảo trì, phí năm 4 trở đi và điều kiện thanh toán. Tổng 3 năm là tổng theo bảng giá, chưa khẳng định TCO đầy đủ của khách hàng.

### 9.1. Tái lập chi phí nội bộ PPJ

PERP hiện hữu có thể giảm công sức xây mới nhưng không tự động làm giảm giá bán. Cần tái estimate bốn nhóm:

| Nhóm | Phạm vi |
|---|---|
| Product Development | Phát triển, hoàn thiện nền tảng dùng chung |
| Customer Configuration | Cấu hình, mapping, dữ liệu, quy trình riêng Dệt Phú Thọ |
| Integration & Customization | IoT, DWH, tích hợp và chức năng đặc thù |
| Delivery & Support | Khảo sát, migration, đào tạo, nghiệm thu, hỗ trợ |

Baseline 306 ngày công và giá vốn 999,27 triệu của SOW Pro v1.0 chỉ để tham chiếu lịch sử, không dùng suy ra lợi nhuận hợp đồng hiện tại.

## 10. Risk & Decision Register

| ID | Ưu tiên | Vấn đề | Hành động / bằng chứng cần có |
|---|---|---|---|
| R01 | P0 | Chưa có kết quả kiểm thử tổng hợp | Thu thập biên bản và test log từ nhóm đang chạy thử |
| R02 | P0 | Contract – OC – Yarn SKU | Chốt mô hình dữ liệu và phân bổ nhu cầu/lệnh |
| R03 | P0 | Kế toán, giá thành | Đối soát một kỳ kế toán mẫu; xác nhận chế độ kế toán |
| R04 | P0 | Phối bông | Fit-Gap PERP với Gtas-Mixbale và nghiệp vụ nhà máy |
| R05 | P0 | Quyền phần mềm | Xác nhận quyền sử dụng, sửa đổi, thương mại hóa thành phần kế thừa |
| R06 | P0 | IoT sản lượng | Khảo sát máy, giao thức, dữ liệu mẫu, test thiết bị |
| R07 | P1 | HR/Payroll | Kiểm chứng công thức, chấm công, tham số pháp định và bảo mật |
| R08 | P1 | DWH/Dashboard | Chốt KPI, nguồn dữ liệu, mapping và đối soát |
| R09 | P1 | Sẵn sàng vận hành | Test phân quyền, hiệu năng, backup/restore, hỗ trợ |
| R10 | P1 | Phạm vi thương mại | Xác định chức năng chuẩn, tùy chỉnh, ngoài phạm vi; điều kiện nghiệm thu |

## 11. Định hướng phát triển sản phẩm PERP

Đề xuất tổ chức ba lớp, chưa phải cấu trúc sản phẩm được phê duyệt:

- **PERP CORE:** danh mục, chứng từ, kinh doanh, mua hàng, kho, kế toán, phân quyền, tích hợp.
- **PERP SPINNING:** HVI, phối bông, Planning sợi, Production, QC, truy xuất, giá thành sợi.
- **CUSTOMER CONFIGURATION:** cấu hình và mở rộng riêng cho Dệt Phú Thọ theo dữ liệu, máy móc, quy trình, lương và KPI.

Mục tiêu là hạn chế tạo phiên bản riêng biệt cho từng khách hàng, nhưng vẫn đáp ứng nghiệp vụ đặc thù có thể kiểm chứng.

## 12. Danh mục tài liệu cần cập nhật

| Tài liệu | Phiên bản đề xuất | Trọng tâm |
|---|---|---|
| Project Master Brief | V4.0 | Nền tảng PERP và phạm vi cập nhật |
| PERP Functional Catalogue | V1.0 | Chức năng theo hướng dẫn và trạng thái test |
| Dệt Phú Thọ Fit-Gap Matrix | V1.0 | Yêu cầu khách hàng so với chức năng thực tế |
| Internal Business Test Report | V1.0 | Kết quả kiểm thử có bằng chứng |
| POC Execution Pack | V2.0 | Kịch bản trực tiếp trên PERP |
| Organization & Delivery Plan | V4.0 | Nhân sự theo phần việc còn lại |
| Commercial Proposal | V1.3 | Giới thiệu PERP, giữ giá duyệt |
| SOW & Internal Costing | V3.0 | Phạm vi, nguồn lực, chi phí thực tế |

## 13. Executive Action Checklist

- [ ] P0 — Tổng hợp kết quả kiểm thử từ Mrs. Minh, Hà Lan, chị Hạnh.
- [ ] P0 — Xác nhận phiên bản PERP, module đang bật, quan hệ với Rosy/Gtas-Mixbale và quyền phần mềm.
- [ ] P0 — Chốt dữ liệu mẫu và test xuyên suốt từ hợp đồng đến báo cáo.
- [ ] P0 — Khảo sát kết nối máy sản xuất và lập kế hoạch test IoT riêng.
- [ ] P0 — Hoàn thiện Fit-Gap, danh sách lỗi và điều kiện trình diễn cho khách hàng.
- [ ] P1 — Rà soát lại phân công, capacity, người phụ trách QA/delivery và nghiệm thu.
- [ ] P1 — Xác nhận công thức payroll, chế độ kế toán, KPI và DWH.
- [ ] P1 — Cập nhật SOW, kế hoạch nguồn lực và chi phí nội bộ; giữ giá BOD làm baseline thương mại.

## 14. Nội dung cập nhật Ban lãnh đạo

Tiếp nối các buổi trao đổi và khảo sát trước đây, hiện PPJ đã có nền tảng PERP – hệ thống ERP do PPJ xây dựng, với các chức năng có khả năng bao quát phần lớn những luồng nghiệp vụ đã phân tích tại Dệt Phú Thọ.

Hệ thống hỗ trợ quản lý kinh doanh, mua hàng, kho, phối bông, kế hoạch, sản xuất, chất lượng, kế toán, giá thành và nhân sự. Các phân hệ được tổ chức trên nền tảng Web, kết hợp chức năng sử dụng trên điện thoại để hỗ trợ công việc tại kho và xưởng sản xuất.

Hiện tại, Mrs. Minh, Hà Lan – team kế toán và chị Hạnh đang trực tiếp chạy thử, kiểm tra các luồng nghiệp vụ cơ bản trên bản Demo.

Trong giai đoạn tiếp theo, nhóm dự án sẽ tập trung tổng hợp kết quả kiểm thử, đối chiếu với quy trình thực tế của Dệt Phú Thọ và xác định những nội dung cần hoàn thiện. Trên cơ sở đó, PPJ sẽ chuẩn bị một kịch bản POC xuyên suốt, giúp khách hàng hình dung rõ cách hệ thống hỗ trợ hoạt động quản trị và sản xuất tại nhà máy.

Phương án giá đã được BOD PPJ phê duyệt tiếp tục được giữ nguyên làm cơ sở trao đổi thương mại. Phạm vi triển khai chi tiết, nguồn lực và kế hoạch thực hiện sẽ được cập nhật theo kết quả kiểm chứng thực tế.

## 15. Tham chiếu tài liệu nguồn

Các số dòng dưới đây là vị trí trong `huong-dan-su-dung.md` do người dùng cung cấp, không phải kết quả kiểm thử độc lập:

| Chủ đề | Vị trí tham chiếu |
|---|---|
| Tổng quan và danh sách video | Dòng 5–45, 135–168 |
| Quyền, ghi sổ, khóa kỳ | Dòng 98–121 |
| Danh mục, kho QR, mua bán | Dòng 418–530 |
| Kế toán, tích hợp, giá thành | Dòng 534–617, 1706 trở đi |
| Planning sợi | Dòng 1656–1684 |
| QC | Dòng 657–669 |
| HR/Payroll | Dòng 673–697, 3161 trở đi |
| PPJ Mobile | Dòng 701–731 |
| Bảo trì máy | Dòng 744–944 |
| Giới hạn chứng từ/báo cáo trên Web | Dòng 1042–1054, 1198–1213 |
| Phối bông thí điểm | Dòng 4751 trở đi |

**Kết luận:** Ưu tiên chứng minh PERP vận hành chính xác một chu trình nghiệp vụ hoàn chỉnh, có dữ liệu đối soát được, thay vì phát triển thêm chức năng trước khi biết rõ phần còn thiếu. Kết quả kiểm thử và Fit-Gap là cơ sở để chốt phạm vi, triển khai và bảo vệ phương án thương mại đã được phê duyệt.
