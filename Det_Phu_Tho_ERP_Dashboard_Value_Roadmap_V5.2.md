---
title: "Dệt Phú Thọ — ERP 24 tháng và lộ trình Dashboard tạo giá trị sớm"
aliases:
  - "Dệt Phú Thọ ERP Investment Roadmap V5.2"
  - "Phương án đầu tư ERP 24 tháng"
version: "5.2"
date: 2026-12-03
status: "Đề xuất nội bộ — chờ phê duyệt phân kỳ và điều khoản bảo trì"
project: "ERP Dệt Phú Thọ"
tags:
  - erp
  - det-phu-tho
  - commercial-strategy
  - implementation-roadmap
  - poc
  - dwh
  - management-dashboard
  - management-decision
  - dashboard-rollout
  - data-governance
  - value-delivery
---

# Dệt Phú Thọ — Phương án đầu tư ERP và Dashboard quản trị trong 2 năm | V5.2

> **Mục đích:** Thống nhất phương án tư vấn cho bác Hà và Ban lãnh đạo Dệt Phú Thọ; cân đối giá trị sử dụng, ngân sách hai năm và khả năng bàn giao của đội dự án.
>
> **Trạng thái:** Tổng giá trị phần mềm và triển khai 3.394.000.000 VNĐ đã được BOD PPJ phê duyệt trong phương án ban đầu. Phân kỳ, tiến độ, điều khoản thanh toán và chính sách bảo trì theo giai đoạn trong tài liệu này là đề xuất mới, chưa được phê duyệt. Không dùng tài liệu nội bộ này như báo giá ràng buộc.

## 1. Tóm tắt điều hành

**Nền tảng thay đổi V5.1 (03/12/2026):** DWH và Dashboard là luồng công việc xuyên suốt 24 tháng, triển khai cùng từng phân hệ. Dashboard bộ phận được bàn giao cuốn chiếu, sau đó tích hợp dần thành Dashboard điều hành toàn doanh nghiệp. Phân bổ lại 150 triệu đồng ngân sách DWH/BI theo đề xuất 60/50/40 triệu; tổng giá và cơ sở bảo trì đã duyệt không thay đổi. Phân bổ mới cần BOD phê duyệt.


**Bổ sung V5.2 (03/12/2026):** Chuyển phương án DWH/BI xuyên suốt thành kế hoạch tạo giá trị có thể theo dõi: mốc 30–60–90 ngày, rollout theo bộ phận, danh mục KPI và quy tắc dữ liệu, Executive Dashboard V0–V3, kịch bản demo, nghiệm thu, backlog và cơ chế review giá trị. Giữ nguyên giá trị thương mại và các giả định V5.1; chưa có phê duyệt mới.

> [!summary] Lãnh đạo sẽ nhận được gì trong hai năm?
> - **30 ngày đầu:** thống nhất câu hỏi quản trị và xem demo dữ liệu có thể truy vết; số liệu demo được gắn nhãn.
> - **60–90 ngày:** mục tiêu bàn giao góc nhìn đầu tiên về đơn hàng, tồn kho và công nợ nếu dữ liệu đã đủ điều kiện.
> - **Cuối năm 1:** Dashboard bộ phận và tổng quan nền tảng; bổ sung góc nhìn kế hoạch/sản xuất pilot khi sẵn sàng.
> - **Cuối năm 2:** hệ thống Dashboard tổng thể kết nối kinh doanh, kho, sản xuất, chất lượng, tài chính, nhân sự và dữ liệu máy đã nghiệm thu.
> - **Xuyên suốt:** mỗi chỉ tiêu có nguồn, định nghĩa, người xác nhận, kỳ dữ liệu và khả năng truy xuất theo quyền. Không đợi hoàn tất toàn bộ ERP mới tạo giá trị quản trị.

**Cách đọc tài liệu:** Mục 1–8 phục vụ quyết định đầu tư và phân kỳ; mục 9–9B mô tả ma trận phân hệ, kế hoạch chi tiết Dashboard và DWH; mục 10–15 phục vụ POC, quản trị hiệu quả, quyết định và triển khai.

Dệt Phú Thọ đã xem xét báo giá và chủ động đề nghị chia đầu tư thành ba giai đoạn trong hai năm. Bác Hà mong muốn đội triển khai tư vấn phần việc nào nên làm trước, phần nào nên làm sau, dựa trên kinh nghiệm thực tế.

Đề xuất giữ nguyên tổng giá trị phần mềm và triển khai sau ưu đãi là **3,394 tỷ đồng**, nhưng bàn giao theo từng nhóm nghiệp vụ có giá trị sử dụng độc lập tương đối. Không chủ động giảm giá thêm khi khách hàng chưa yêu cầu. Ưu tiên tạo giá trị sớm, tránh kéo dài 24 tháng chỉ để chờ nghiệm thu toàn bộ.

| Giai đoạn | Thời gian dự kiến | Trọng tâm | Đầu tư sau ưu đãi (VNĐ) |
|---|---|---|---:|
| 1 | Tháng 1–6 | Nền tảng quản trị, nguyên liệu, nhân sự và Dashboard bộ phận | 1.510.000.000 |
| 2 | Tháng 7–15 | Kế hoạch, sản xuất, chất lượng, giá thành và Dashboard liên bộ phận | 1.320.000.000 |
| 3 | Tháng 16–24 | IoT, hoàn thiện DWH và Dashboard điều hành tổng thể | 564.000.000 |
| **Tổng** | **24 tháng** | **Một nền tảng, bàn giao từng phần** | **3.394.000.000** |

Phương án cơ sở: năm 1 thanh toán 1,906 tỷ đồng; năm 2 thanh toán 1,488 tỷ đồng (chưa gồm bảo trì). Nếu BOD duyệt bảo trì theo phạm vi nghiệm thu và tính theo kỳ thực tế, năm 2 dự kiến phát sinh 114,375 triệu đồng bảo trì, đưa tổng thanh toán hai năm lên 3,508375 tỷ đồng. Nếu thu trước cả năm bảo trì thì dòng tiền khác (xem mục 8).

## 2. Phân tích yêu cầu của bác Hà

### 2.1. Nội dung đã xác nhận

| Dữ kiện từ trao đổi | Ý nghĩa |
|---|---|
| Khách hàng đã xem kỹ chi phí | Báo giá đã được xem xét, chưa đồng nghĩa chấp nhận giá |
| Đề nghị chia 3 giai đoạn | Muốn có phương án đầu tư theo từng phần |
| Xác nhận hướng 2 năm | Khung thời gian lập kế hoạch, chưa phải tiến độ hợp đồng |
| Mong đội triển khai tư vấn thứ tự | Khách hàng cần phương án nghiệp vụ rõ ràng, không chỉ bảng chia tiền |
| Không có yêu cầu giảm giá trong trao đổi | Không tự suy diễn rằng khách hàng từ chối mức giá hay không đủ ngân sách |

### 2.2. Nhu cầu có thể suy ra — cần xác nhận

| Giả thuyết | Cách đáp ứng | Cách kiểm chứng |
|---|---|---|
| Muốn giảm áp lực ngân sách đầu kỳ | Phân bổ theo năm và milestone | Hỏi trần ngân sách năm 1/năm 2 |
| Muốn hạn chế rủi ro triển khai | POC, nghiệm thu từng nhóm nghiệp vụ | Thống nhất tiêu chí nghiệm thu và người xác nhận |
| Muốn thấy hiệu quả trước khi mở rộng | Bàn giao sớm các nghiệp vụ đã đủ điều kiện | Chọn nhóm người dùng và chỉ tiêu đo hiệu quả |
| Muốn giảm áp lực thay đổi cho nhân viên | Đào tạo theo vai trò và từng đợt | Xác nhận thời gian, nhân sự và kế hoạch chuyển đổi |

Không có bằng chứng rằng khách hàng đang gặp khó khăn tài chính, so sánh nhà cung cấp khác, hoặc đã cam kết mua. Không xây chiến lược thương mại dựa trên các suy đoán này.

### 2.3. Điều cần tránh

- Chia đều giá thành ba phần nhưng mỗi phần không vận hành độc lập được.
- Tách các phân hệ phụ thuộc đến mức phải nhập trùng dữ liệu hoặc xây lại khi mở rộng.
- Đưa toàn bộ phần mềm vào sử dụng năm đầu nhưng thu tiền dàn trải hai năm mà chưa kiểm tra dòng tiền cung cấp dịch vụ.
- Tính phí bảo trì toàn bộ phạm vi chưa bàn giao mà không giải thích chính sách.
- Đánh đồng chức năng có trong hướng dẫn với chức năng đã nghiệm thu tại nhà máy.

## 3. Nền tảng hiện hữu và nguyên tắc triển khai

Theo cập nhật 01/12/2026, PPJ đã có bản Demo PERP trên Web và tài liệu hướng dẫn. Mrs. Minh, Hà Lan (team kế toán) và chị Hạnh đang chạy thử, kiểm tra các luồng nghiệp vụ cơ bản. Chưa có báo cáo nghiệm thu chính thức được cung cấp.

Hướng dẫn PERP mô tả chức năng lập kế hoạch sợi, quản lý kiện bông/HVI, phối nhiều mẻ, sản lượng ca, QR, kho, kế toán và nhân sự. Đây là căn cứ để ưu tiên kiểm chứng và cấu hình thay vì mặc định viết mới. Quan hệ kỹ thuật giữa PERP, Rosy và Gtas-Mixbale, quyền thương mại hóa, mức độ tích hợp, khả năng IoT và sự phù hợp kế toán/tiền lương vẫn cần xác nhận.

Trong tài liệu gửi khách hàng, dùng tên trung tính **Giải pháp ERP quản trị doanh nghiệp và sản xuất sợi** cho tới khi thương hiệu thương mại được chốt; không tự đặt tên có PPJ. PPJ vẫn là đơn vị tư vấn/cung cấp nếu pháp nhân ký kết được xác nhận.

```mermaid
flowchart LR
    A[Hợp đồng và nhu cầu sợi] --> B[Kế hoạch sản xuất]
    C[Mua hàng và kho bông] --> D[Phối bông]
    D --> E[Cấp phát nguyên liệu]
    B --> F[Production]
    E --> F
    F --> G[QC và QR]
    G --> H[Kho thành phẩm]
    H --> I[Bán hàng và công nợ]
    F --> J[Giá thành và kế toán]
    K[HR và tiền lương] --> J
    I --> J
    A --> L[DWH xuyên suốt]
    C --> L
    D --> L
    F --> L
    G --> L
    H --> L
    I --> L
    J --> L
    K --> L
    L --> N[Dashboard bộ phận]
    N --> O[Dashboard điều hành mở rộng dần]
    M[IoT sản lượng] --> F
```

Sơ đồ là luồng mục tiêu, không khẳng định tích hợp đã hoàn thành. Định mức và danh mục dùng chung được chuẩn bị từ giai đoạn 1; không đợi tới giai đoạn 2 mới bắt đầu xây dữ liệu.

## 5. Giai đoạn 1 — Nền tảng quản trị (tháng 1–6)

**Mức đầu tư đề xuất: 1.510.000.000 VNĐ.**

### 5.1. Phạm vi và giá trị sử dụng

| Nhóm nghiệp vụ       | Nội dung triển khai                                                                             | Giá trị đối với nhà máy                          |
| -------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| Hệ thống mã          | Khách hàng, NCC, mã sợi, loại bông, kiện/lô, kho, máy, bộ phận                                  | Dữ liệu thống nhất, tránh mã trùng               |
| Hợp đồng, mua và bán | Hợp đồng, dòng sản phẩm, PO mua, giao nhận, công nợ                                             | Theo dõi cam kết và giao dịch trên cùng hệ thống |
| Kho                  | Nhập, xuất, tồn theo kiện/lô; kho thành phẩm và ghi nhận thủ công khi cần                       | Biết số lượng, nguồn gốc và biến động tồn kho    |
| Phối bông            | HVI, công thức, chọn kiện, duyệt/soạn, cấp phát; xác nhận cách sử dụng Gtas-Mixbale/PERP        | Kiểm soát nguyên liệu thực tế trước sản xuất     |
| Kế toán              | Số dư, chứng từ, thu chi, công nợ, chi phí, đối soát và báo cáo cơ bản                          | Có dữ liệu tài chính phục vụ điều hành           |
| HR & Payroll         | Hồ sơ, import, chấm công, lương, BHXH, BHYT, trợ cấp thôi việc, thuế TNCN theo quy tắc xác nhận | Quản lý lao động và dữ liệu chi phí nhân công    |
| Quản trị hệ thống    | Tài khoản, phân quyền, hướng dẫn và sao lưu theo phương án được duyệt                           | Sử dụng có kiểm soát                             |
| Định mức nền         | Chuẩn hóa mã sợi, thông số kỹ thuật, quy tắc phối/hao hụt cần thiết                             | Chuẩn bị dữ liệu cho kế hoạch và giá thành       |

HR Foundation và nghiệp vụ kho/kế toán có thể nghiệm thu độc lập theo điều kiện thực tế. Payroll phải chạy đối chiếu với bảng lương chuẩn trước khi sử dụng chính thức. Không dùng số liệu lương chưa kiểm chứng để chi trả.

### 5.2. DWH và Dashboard giai đoạn 1

Xây nền tảng DWH dùng chung, định danh các đối tượng nghiệp vụ, thiết lập luồng lấy dữ liệu, lưu lịch sử cần thiết và bộ định nghĩa KPI. Triển khai báo cáo theo từng phân hệ đủ điều kiện, không chờ đủ tất cả module. Ban lãnh đạo có Dashboard tổng quan bước đầu, giới hạn ở các chỉ tiêu đã được kiểm chứng.

| Dashboard | Chỉ tiêu đề xuất | Quyết định hỗ trợ |
|---|---|---|
| Kinh doanh | Hợp đồng, đơn hàng, doanh thu, tiến độ giao | Theo dõi cam kết giao hàng |
| Mua hàng | PO, hàng chưa nhận, giá mua | Điều phối nguồn cung |
| Kho | Nhập xuất tồn, giá trị, tuổi tồn, kiện/lô | Kiểm soát vốn và tồn kho |
| Phối bông | Kế hoạch phối, kiện khả dụng, HVI, khối lượng cấp phát | Theo dõi nguyên liệu đầu vào |
| Kế toán | AR/AP, thu chi, chi phí đã ghi nhận | Theo dõi công nợ và tài chính |
| HR | Nhân sự, chấm công, quỹ lương đã xác nhận | Quản trị lao động |

Các KPI là đề xuất, chỉ công bố sau khi có nguồn và quy tắc đối soát. Số liệu payroll cá nhân được hạn chế theo quyền. Dashboard tổng quan V1 không hiển thị các KPI chưa có dữ liệu dưới dạng số 0.

### 5.3. Điều kiện bàn giao

- Danh mục chính được xác nhận, import kiểm tra trùng, khóa liên kết và số dư đầu kỳ được đối soát.
- Thực hiện được mẫu hợp đồng nhiều mã sợi, mua hàng, nhập kho, phối bông, xuất kho và bán hàng.
- Không dùng trùng kiện bông; phiếu xuất liên kết được lô/kiện và dữ liệu phối.
- Kế toán xác nhận giao dịch, công nợ và ít nhất một chu kỳ đối soát phù hợp; chế độ kế toán khách hàng phải được làm rõ.
- HR kiểm tra dữ liệu chấm công và chạy song song bảng lương mẫu; ghi nhận ngoại lệ và phê duyệt nghiệp vụ.
- Có tài khoản đúng quyền, hướng dẫn sử dụng, hỗ trợ và phương án xử lý lỗi; người dùng thực hiện được thao tác thiết yếu.

Trong khi chưa có Production tích hợp, sản lượng và nhập kho thành phẩm có thể nhập tay hoặc import có kiểm soát; quy định rõ nguồn dữ liệu và đối soát để không tạo giao dịch trùng khi kết nối tự động sau này.

## 6. Giai đoạn 2 — Quản trị sản xuất tích hợp (tháng 7–15)

**Mức đầu tư đề xuất: 1.320.000.000 VNĐ.**

| Nhóm nghiệp vụ | Nội dung | Giá trị |
|---|---|---|
| Định mức kỹ thuật | Quy trình, tiêu hao bông, điện, nước, nhân công, hao hụt | Cơ sở lập kế hoạch và phân tích chênh lệch |
| Planning | Cân đối nhu cầu, tồn, lệnh đang mở, năng lực máy và công đoạn | Chủ động lịch sản xuất và nhu cầu bông |
| Production | Lệnh sợi, sản lượng ngày/ca/máy, phế, thời gian dừng | Theo dõi thực tế và tiến độ |
| QC | Chỉ tiêu kiểm, kết quả, quy tắc giữ/giải phóng hàng | Kiểm soát chất lượng |
| QR Code | Định danh kiện, lô, thùng; truy xuất theo dữ liệu hợp lệ | Truy nguồn và giảm nhầm lẫn |
| Kho thành phẩm | Đóng gói, nhập kho, xuất bán liên kết với sản lượng | Đối soát kho với sản xuất |
| Giá thành | Tập hợp nguyên liệu, nhân công, điện, khấu hao và chi phí khác | Hiểu chi phí và chênh lệch theo đối tượng phù hợp |

Planning và QC đã được mô tả trong PERP nhưng không được tách tên riêng trong bảng giá ERP đã duyệt; cần xác nhận phạm vi bao gồm trước khi ký. Không tự cộng thêm phí hay cam kết toàn bộ tính năng.

### 6.1. Mốc sử dụng trong năm đầu

Từ tháng 7–12, ưu tiên kiểm thử và triển khai giới hạn luồng Planning, sản lượng nhập tay, QC và kho thành phẩm cho một tuyến/nhóm máy đại diện nếu đủ điều kiện. Không cần chờ nghiệm thu toàn bộ giai đoạn 2 mới thử nghiệm tại xưởng. Đây là mục tiêu bàn giao cuốn chiếu, không phải cam kết go-live toàn nhà máy trong năm 1.

Từ tháng 13–15, mở rộng, xử lý ngoại lệ và nghiệm thu giai đoạn 2 sau khi đối soát được nguyên liệu, sản lượng, QC, kho và giá thành theo quy tắc đã duyệt.

### 6.2. DWH và Dashboard giai đoạn 2

Mở rộng DWH nền tảng sang định mức, kế hoạch, lệnh sản xuất, phiếu ca, QC, tồn kho thành phẩm và giá thành. Sử dụng chung mã sợi, lệnh, máy, ca và kỳ dữ liệu; kiểm tra quan hệ hợp đồng/lệnh để tránh đếm trùng khi tổng hợp.

| Dashboard | Chỉ tiêu đề xuất | Quyết định hỗ trợ |
|---|---|---|
| Planning | Nhu cầu, tải máy, tiến độ, thiếu nguyên liệu | Điều chỉnh lịch sản xuất |
| Production | Kg theo máy/ca, kế hoạch so với thực tế, thời gian dừng | Phát hiện điểm nghẽn |
| Tiêu hao | Bông xuất, định mức, thu hồi, hao hụt/phế | Kiểm tra chênh lệch nguyên liệu |
| QC | Kết quả kiểm, tỷ lệ đạt, lô giữ hàng | Xử lý lô không phù hợp |
| Giá thành | NVL, chế biến, dở dang, dự toán/thực tế | Kiểm soát chi phí theo đối tượng đã duyệt |
| Hiệu quả đơn hàng | Tiến độ, sản lượng và chi phí có thể phân bổ | Điều hành liên phòng ban |

Dashboard tổng quan V2 bổ sung sản xuất, chất lượng và giá thành theo mức độ nghiệm thu. Từ tháng 7–12, có thể bàn giao báo cáo pilot theo nhóm máy đại diện, gắn nhãn dữ liệu nhập tay, mô phỏng hoặc chưa khóa kỳ; không suy rộng sang toàn nhà máy.

### 6.3. Điều kiện bàn giao

- Một hợp đồng nhiều mã sợi, nhiều hợp đồng cùng mã sợi; không gom nhầm hoặc đếm trùng nhu cầu.
- Kế hoạch có thể trừ tồn và lệnh mở; cập nhật thực tế theo quy tắc nhất quán.
- Sản lượng theo máy/ca đối soát được; có cơ chế sửa, duyệt và nhật ký.
- Lô thành phẩm truy xuất về lệnh, lô trộn và kiện bông khi đủ dữ liệu; hàng chưa đạt QC được xử lý theo quy tắc thống nhất.
- Đối chiếu giá thành với bộ dữ liệu chuẩn kế toán, gồm chi phí, dở dang, phế phẩm và quy tắc phân bổ.
- Kiểm chứng kỹ thuật IoT trên máy đại diện trước khi chốt triển khai giai đoạn 3.

## 7. Giai đoạn 3 — Tự động hóa và quản trị thông minh (tháng 16–24)

**Mức đầu tư đề xuất: 564.000.000 VNĐ.**

| Nhóm nghiệp vụ | Nội dung | Giá trị |
|---|---|---|
| IoT sản lượng | Kết nối máy có khả năng cung cấp dữ liệu; mapping mã máy, ca, lệnh | Giảm nhập tay khi dữ liệu tự động đạt chuẩn |
| Tích hợp | Đối soát, cảnh báo mất kết nối, xử lý trùng, fallback nhập tay | Giữ độ tin cậy dữ liệu |
| DWH | Mở rộng dữ liệu máy, hoàn thiện mô hình liên phân hệ, lịch sử và đối soát | Nguồn phân tích quản trị có truy vết, kế thừa GĐ1–2 |
| Dashboard | Hoàn thiện Dashboard điều hành tổng thể V3, kết nối các Dashboard bộ phận; drill-down theo quyền | Lãnh đạo theo dõi toàn doanh nghiệp và truy xuất nguyên nhân |
| Hoàn thiện vận hành | Đào tạo bổ sung, tài liệu bàn giao, hỗ trợ và tối ưu theo phạm vi | Đội nhà máy chủ động sử dụng hệ thống |

Khảo sát cũ ghi nhận 18 máy mới có định hướng tự động và 15 máy cũ nhập tay. Cần xác minh lại số lượng, giao thức, trường dữ liệu, thiết bị bổ sung, quyền kết nối và độ tin cậy. IoT nằm trong bảng giá ERP; không mặc định loại bỏ hạng mục này, nhưng cũng không cam kết kết nối tất cả máy khi chưa khảo sát.

### 7.1. DWH và Dashboard giai đoạn 3

Tích hợp nguồn IoT đã kiểm chứng vào DWH; phân biệt dữ liệu tự động và nhập tay, ngăn trùng lặp khi chuyển nguồn. Hoàn thiện mô hình dữ liệu hợp nhất, chỉ tiêu liên phòng ban, lịch sử và đối soát. Dashboard điều hành V3 tổng hợp kinh doanh, tài chính, sản xuất, tồn kho, chất lượng, giá thành, nhân lực và tình trạng máy theo quyền và nguồn sẵn sàng. Các Dashboard bộ phận tiếp tục được sử dụng và nâng cấp, không bị thay thế bởi một trang tổng hợp duy nhất.

### 7.2. Điều kiện bàn giao

- Dữ liệu tự động đối soát với nguồn máy trong kỳ kiểm thử đã thống nhất; có cơ chế xử lý mất kết nối và chống ghi nhận trùng.
- Dashboard đối soát với số liệu nghiệp vụ và tài chính, mỗi chỉ tiêu có định nghĩa, kỳ dữ liệu, nguồn và quyền truy cập rõ ràng.
- Có biên bản nghiệm thu, hướng dẫn vận hành, quy trình hỗ trợ và danh mục tồn đọng được thống nhất.

## 8A. Lộ trình 24 tháng và giá trị theo từng năm

Tháng 1 là thời điểm dự án chính thức khởi động, không phải một ngày lịch đã thống nhất. Khảo sát/POC là bước đầu của giai đoạn 1; không mặc định phát sinh thêm giá nếu chưa có quyết định thương mại.

```mermaid
gantt
    title Lộ trình minh họa 24 tháng kể từ ngày khởi động
    dateFormat YYYY-MM-DD
    axisFormat %m/%Y
    section Giai đoạn 1
    Khảo sát và POC             :a1, 2027-01-01, 2027-02-01
    Nền tảng ERP và dữ liệu     :a2, 2027-01-01, 2027-07-01
    Kho bông và phối bông       :a3, 2027-02-01, 2027-07-01
    HR và kế toán               :a4, 2027-02-01, 2027-07-01
    section Giai đoạn 2
    Planning và sản lượng tay  :b1, 2027-07-01, 2028-01-01
    QC QR kho và giá thành      :b2, 2027-07-01, 2028-04-01
    Thử nghiệm IoT đại diện     :b3, 2027-10-01, 2028-04-01
    section Giai đoạn 3
    Mở rộng IoT                 :c1, 2028-04-01, 2028-11-01
    Hoàn thiện vận hành         :c2, 2028-04-01, 2029-01-01
    section DWH và Dashboard xuyên suốt
    DWH nền và KPI bộ phận      :d1, 2027-01-01, 2027-07-01
    DWH SX và Dashboard liên phòng :d2, 2027-07-01, 2028-04-01
    DWH IoT và Dashboard tổng thể :d3, 2028-04-01, 2029-01-01
```

Ngày 01/01/2027 trong sơ đồ chỉ là mốc giả định để hiển thị Gantt, không phải ngày khởi công đã xác nhận.

| Khoảng tháng | Việc trọng tâm | Kết quả kỳ vọng |
|---|---|---|
| 1–3 | POC, Fit-Gap, dữ liệu, kế toán/kho và HR cơ bản; DWH nền và KPI | Xác nhận nghiệp vụ; Dashboard mẫu đầu tiên khi đủ dữ liệu |
| 4–6 | Kho bông, phối bông, kế toán, tiền lương đối chiếu | Nghiệm thu GĐ1; Dashboard bộ phận và tổng quan V1 |
| 7–9 | Kế hoạch, định mức, sản lượng tay; mở rộng DWH | Chạy thử tuyến sản xuất và Dashboard pilot |
| 10–12 | QC, QR, kho thành phẩm, thử nghiệm IoT | Có luồng sản xuất mẫu và báo cáo pilot đã đối soát |
| 13–15 | Mở rộng Production, hoàn thiện giá thành | Nghiệm thu GĐ2 và Dashboard tổng quan V2 |
| 16–18 | Mở rộng kết nối máy, bổ sung nguồn IoT vào DWH | Dữ liệu máy và nghiệp vụ nhất quán hơn |
| 19–21 | Hợp nhất KPI và mở rộng Dashboard lãnh đạo | Báo cáo liên phòng ban có thể truy xuất |
| 22–24 | Hoàn thiện, đào tạo, nghiệm thu | Bàn giao GĐ3 và Dashboard tổng thể V3 |

### Năm thứ nhất — Tạo nền tảng và giá trị sớm

Mục tiêu là giảm các điểm rời rạc trong quản trị kinh doanh, kho, bông, kế toán và nhân sự; bắt đầu đưa công tác kế hoạch/sản xuất lên ERP khi sẵn sàng. Dữ liệu lịch sử bắt đầu được tích lũy, phục vụ đối chiếu trong năm 2. Lãnh đạo có thể sử dụng Dashboard bộ phận và Dashboard tổng quan V1 từ giai đoạn đầu; đến cuối năm 1 bổ sung các chỉ tiêu sản xuất pilot đã kiểm chứng. DWH được phát triển ngay từ tháng 1, không chờ năm 2.

### Năm thứ hai — Hoàn thiện và khai thác dữ liệu

Mục tiêu là hoàn chỉnh vòng sản xuất – kho – giá thành, giảm thao tác ghi nhận thủ công thông qua kết nối máy có khả năng tích hợp, và mở rộng Dashboard điều hành đã hình thành từ năm 1 thành bức tranh toàn doanh nghiệp dựa trên dữ liệu đã được kiểm chứng. Không chuyển sang IoT diện rộng hoặc Dashboard chính thức khi đầu vào chưa đạt yêu cầu.

## 8B. Phương án thương mại và dòng tiền

### 8.1. Baseline BOD phê duyệt

Đơn vị: triệu VNĐ.

| Hạng mục | Giá trị trước chiết khấu |
|---|---:|
| ERP: hợp đồng, mua, bán, nhập xuất tồn, kế toán, định mức kỹ thuật, hệ thống code, QR Code, Production, IoT sản lượng | 2.580 |
| Quản lý pha trộn bông | 300 |
| HR, tính lương, BHXH, YT, TCTV, thuế TNCN | 375 |
| **Tổng phần mềm** | **3.255** |
| DWH, Dashboard lãnh đạo | 150 |
| Triển khai, đào tạo, tư vấn | 640 |
| **Tổng trước ưu đãi** | **4.045** |
| Chiết khấu 20% phần mềm | -651 |
| **Tổng sau ưu đãi** | **3.394** |

Bảo trì miễn phí năm 1; năm 2 và 3 mỗi năm 488,25 triệu (15% × 3.255 triệu trước chiết khấu). Tổng ba năm theo báo giá ban đầu là 4.370,5 triệu. VAT, hạ tầng, thiết bị, phạm vi dịch vụ bảo trì, pháp nhân và các điều khoản còn thiếu chưa được xác định. Tổng trên không được xem là TCO đầy đủ nếu phát sinh các khoản này.

### 8.2. Phân bổ giá theo giai đoạn — đề xuất

Đơn vị: triệu VNĐ.

| Hạng mục | GĐ1 | GĐ2 | GĐ3 | Tổng |
|---|---:|---:|---:|---:|
| ERP | 850 | 1.250 | 480 | 2.580 |
| Phối bông | 300 | 0 | 0 | 300 |
| HR & Payroll | 375 | 0 | 0 | 375 |
| **Phần mềm trước ưu đãi** | **1.525** | **1.250** | **480** | **3.255** |
| DWH & Dashboard | 60 | 50 | 40 | 150 |
| Triển khai, đào tạo, tư vấn | 230 | 270 | 140 | 640 |
| Tổng trước ưu đãi | 1.815 | 1.570 | 660 | 4.045 |
| Chiết khấu 20% phần mềm | -305 | -250 | -96 | -651 |
| **Giá sau ưu đãi** | **1.510** | **1.320** | **564** | **3.394** |

Phân bổ DWH 60/50/40 triệu (40%/33,3%/26,7%) là đề xuất ngân sách thương mại theo đầu ra từng giai đoạn, không phải estimate công sức hay giá vốn. GĐ1 xây nền và Dashboard bộ phận, GĐ2 mở rộng sản xuất, GĐ3 hợp nhất và tích hợp IoT. Không thu thêm 150 triệu ở giai đoạn cuối; cơ sở chiết khấu và bảo trì không đổi. Cần xác nhận số lượng KPI, màn hình, nguồn dữ liệu, hạ tầng và mức dịch vụ để kiểm chứng ngân sách đủ đáp ứng.

Các con số chia nội bộ ERP và dịch vụ không phải giá bán riêng từng module, không phải ước tính giá vốn và chưa chứng minh biên lợi nhuận. Cần Delivery và Finance đánh giá chi phí, nguồn lực và cash flow từng giai đoạn trước khi duyệt.

### 8.3. Phân bổ thanh toán hai năm

Đơn vị: triệu VNĐ; chưa bao gồm bảo trì.

| Phương án | Năm 1 | Năm 2 | Tổng | Nhận xét |
|---|---:|---:|---:|---|
| A — Nhẹ năm đầu (20% GĐ2) | 1.774 | 1.620 | 3.394 | Gần cân bằng, cần kiểm tra PPJ có đủ vốn triển khai GĐ2 hay không |
| **B — Khuyến nghị (30% GĐ2)** | **1.906** | **1.488** | **3.394** | Cân đối tương đối giữa hai năm, có khoản khởi động GĐ2 |
| C — Thu theo tiến độ sớm hơn (50% GĐ2) | 2.170 | 1.224 | 3.394 | Giảm rủi ro dòng tiền PPJ, áp lực ngân sách năm đầu cao hơn |

So với phương án ban đầu thanh toán 3.394 triệu năm 1, phương án B giảm chi đầu tư năm đầu 1.488 triệu, tương đương 43,84%. Không phải giảm giá; phần chi này được chuyển sang năm 2. Chưa tính phí bảo trì, VAT và các khoản chưa xác định.

### 8.4. Mốc thanh toán minh họa — phương án B

| Mốc | Điều kiện đề xuất | Số tiền (triệu VNĐ) |
|---|---|---:|
| Tháng 1 | Khởi động GĐ1, phạm vi và kế hoạch được ký | 604 |
| Tháng 3–4 | Bàn giao nhóm chức năng nền tảng và Dashboard đã đủ điều kiện theo milestone | 453 |
| Tháng 6 | Nghiệm thu GĐ1 và Dashboard bộ phận/V1 | 453 |
| Tháng 7 | Khởi động GĐ2, chốt phạm vi và nguồn lực | 396 |
| **Tổng năm 1** | | **1.906** |
| Tháng 13–14 | Nghiệm thu milestone GĐ2 | 528 |
| Tháng 15 | Nghiệm thu GĐ2 và Dashboard V2 | 396 |
| Tháng 16 | Khởi động GĐ3, chốt tích hợp | 225,6 |
| Tháng 20–22 | Bàn giao milestone IoT và mở rộng Dashboard điều hành | 169,2 |
| Tháng 24 | Nghiệm thu GĐ3 và Dashboard tổng thể V3 | 169,2 |
| **Tổng năm 2 (không bảo trì)** | | **1.488** |

Giả định tỷ lệ GĐ1 40/30/30; GĐ2 30/40/30; GĐ3 40/30/30. Tháng thanh toán chỉ mang tính minh họa, điều kiện thực tế gắn với biên bản bàn giao. Nếu đội dự án phải chi nhiều trong tháng 7–12, cần dịch milestone thanh toán sớm hơn hoặc giảm phạm vi pilot cho phù hợp. Không đưa chi phí nội bộ chưa đo thành lợi nhuận dự kiến.

### 8.5. Bảo trì — chính sách cần trình BOD

**Phương án giữ nguyên:** Năm 1 miễn phí; năm 2 và 3 mỗi năm 488,25 triệu. Nếu phân kỳ 24 tháng, khách hàng có thể trả phí trên cả phần chưa bàn giao. Ưu điểm là giữ điều khoản đã duyệt; nhược điểm là giảm sức thuyết phục của phương án chia đầu tư.

**Phương án khuyến nghị:** Miễn phí 12 tháng tính từ nghiệm thu từng giai đoạn; sau đó tính 15%/năm trên phần mềm trước chiết khấu của giai đoạn đó. Đề xuất thu theo kỳ thực tế, ví dụ nửa năm hoặc quý, và quy định rõ thời điểm bắt đầu/kết thúc, hỗ trợ lỗi, SLA, nâng cấp và yêu cầu thay đổi. Không mặc định DWH và dịch vụ triển khai nằm trong cơ sở tính 15%.

| Giai đoạn | Giá phần mềm gốc (triệu) | Bảo trì/năm (triệu) | Nghiệm thu giả định | Miễn phí | Bắt đầu tính |
|---|---:|---:|---|---|---|
| 1 | 1.525 | 228,75 | Cuối tháng 6 | Tháng 7–18 | Tháng 19 |
| 2 | 1.250 | 187,50 | Cuối tháng 15 | Tháng 16–27 | Tháng 28 |
| 3 | 480 | 72,00 | Cuối tháng 24 | Tháng 25–36 | Tháng 37 |
| **Tổng** | **3.255** | **488,25** | | | |

### 8.6. Tổng chi phí hai năm và đối chiếu năm 3

Đơn vị: triệu VNĐ; giả định phương án B thanh toán và nghiệm thu đúng cuối tháng 6, 15, 24. Bảo trì phân kỳ tính theo số tháng cung cấp dịch vụ, đồng thời giả định thu đúng các kỳ này (không thu trước cả năm).

| Hạng mục | Năm 1 | Năm 2 | Năm 3 | Tổng 3 năm |
|---|---:|---:|---:|---:|
| Phần mềm và triển khai | 1.906 | 1.488 | 0 | 3.394 |
| Bảo trì theo phạm vi nghiệm thu | 0 | 114,375 | 369,375 | 483,750 |
| **Tổng phương án khuyến nghị** | **1.906** | **1.602,375** | **369,375** | **3.877,750** |
| Tổng nếu giữ bảo trì cũ | 1.906 | 1.976,250 | 488,250 | 4.370,500 |

- Tổng thanh toán hai năm theo đề xuất bảo trì phân kỳ: **3.508.375.000 VNĐ**.
- Tổng thanh toán hai năm nếu giữ bảo trì cũ: **3.882.250.000 VNĐ**.
- Năm 2: 228,75 × 6/12 = 114,375 triệu.
- Năm 3: 228,75 + 187,5 × 9/12 = 369,375 triệu.
- Từ tháng 37, nếu tiếp tục cùng cơ chế và không đổi giá, cả ba phạm vi có mức bảo trì đủ năm là 488,25 triệu/năm. Đây là ngoại suy, không phải giá năm 4 đã duyệt.
- Nếu thu trước 12 tháng bảo trì ngay khi đến hạn: năm 2 thu 228,75 triệu (tổng năm 2 = 1.716,75 triệu); năm 3 thu 416,25 triệu (GĐ1 gia hạn và GĐ2 bắt đầu); tổng tiền thu 3 năm = 4.039 triệu, khác với chi phí dịch vụ phân bổ 3.877,75 triệu vì một phần dịch vụ trả trước thuộc năm sau.

So với cơ chế cũ, phương án bảo trì phân kỳ giảm chi phí dịch vụ tính trong 36 tháng đầu 492,75 triệu. Đây là thay đổi thời điểm tính phí, không phải giảm đơn giá bảo trì; PPJ cần xem lại chi phí hỗ trợ và tác động dòng tiền trước khi phê duyệt.

### 8.7. Bảo vệ lợi ích hai bên

Đề xuất một hợp đồng khung 24 tháng với ba phụ lục phạm vi, giá và nghiệm thu; không mặc định khách hàng đã cam kết toàn bộ. Nếu khách hàng muốn quyền dừng sau từng giai đoạn, cần thống nhất điều kiện giữ giá, quyền sử dụng, phạm vi dữ liệu, thanh toán phần đã bàn giao, xử lý công việc đang thực hiện và điều kiện áp dụng ưu đãi tổng thể. Không tự áp phí phạt hoặc thu hồi chiết khấu khi chưa thỏa thuận.

Mỗi giai đoạn có SOW, tiêu chí nghiệm thu và cơ chế quản lý thay đổi. Hạ tầng, phần cứng IoT, giấy phép bên thứ ba, VAT, bảo mật, hỗ trợ và bảo trì phải làm rõ trước khi phát hành báo giá chính thức.

## 9. Ma trận phân hệ theo giai đoạn

| Phân hệ | GĐ1 | GĐ2 | GĐ3 |
|---|---|---|---|
| Coding System | Chuẩn hóa | Mở rộng | Tối ưu |
| Hợp đồng/mua/bán | Triển khai | Liên kết SX | Tối ưu |
| Kho | Kiện/lô, nhập xuất tồn | Kho thành phẩm tích hợp | Tối ưu |
| Kế toán | Ghi nhận và đối soát | Giá thành tích hợp | Báo cáo điều hành |
| HR & Payroll | Triển khai theo mức sẵn sàng | Liên kết chi phí | Tối ưu |
| Phối bông | Triển khai | Liên kết lệnh SX | Tối ưu |
| Định mức | Dữ liệu nền | Định mức chi tiết | Hoàn thiện |
| Planning | Fit-Gap | Triển khai | Tối ưu |
| Production | Khảo sát, dữ liệu tay tạm thời | Triển khai | Tự động hóa |
| QC/QR | Chuẩn bị định danh và quy tắc | Triển khai | Mở rộng |
| IoT | Khảo sát | Thử nghiệm | Triển khai có điều kiện |
| DWH | Xây nền, tích hợp nguồn GĐ1 | Mở rộng nguồn SX/QC/giá thành | Hoàn thiện, bổ sung IoT |
| Dashboard | Bộ phận + tổng quan V1 | Liên phòng ban + tổng quan V2 | Điều hành tổng thể V3 |
| Đào tạo/tư vấn | Theo phạm vi | Theo phạm vi | Theo phạm vi |

## 9A. Luồng DWH và Dashboard xuyên suốt — yêu cầu bàn giao

```mermaid
flowchart TD
    A[ERP: từng phân hệ nghiệp vụ] --> B[Kiểm tra dữ liệu nguồn và đồng bộ]
    B --> C[DWH: lưu lịch sử và chuẩn hóa]
    C --> D[Kho dữ liệu theo nhóm nghiệp vụ]
    D --> E[Định nghĩa KPI dùng chung]
    E --> F[Dashboard từng bộ phận]
    E --> G[Dashboard lãnh đạo mở rộng dần]
    G --> F
    F --> H[Truy xuất giao dịch nguồn theo quyền]
```

**Nguyên tắc:** không dùng DWH làm nơi sửa chứng từ ERP. Mỗi chỉ tiêu được định nghĩa một lần, dùng nhất quán ở Dashboard bộ phận và tổng hợp; giữ nguyên lịch sử cần thiết, không cộng trùng dữ liệu giữa các module. Các lớp dữ liệu là kiến trúc đề xuất, chưa xác nhận công nghệ/API/table cụ thể.

| Bước | Đầu ra bắt buộc theo từng module |
|---|---|
| Khảo sát | Câu hỏi quản trị, danh sách KPI ưu tiên, người xác nhận nghiệp vụ |
| Thiết kế | Nguồn có thẩm quyền, mức chi tiết, khóa liên kết, công thức, kỳ dữ liệu, quyền |
| Xây dựng | Luồng lấy dữ liệu, xử lý thiếu/trùng, nhật ký lỗi, lịch sử và Dashboard mẫu |
| Kiểm thử | Đối chiếu với chứng từ/sổ nguồn theo kỳ; ghi rõ chênh lệch và xử lý |
| Bàn giao | Dashboard bộ phận, hướng dẫn, quyền, thời điểm cập nhật, người hỗ trợ |
| Mở rộng | Đưa KPI đã duyệt vào Dashboard tổng quan; duy trì báo cáo bộ phận |

Tiêu chí nghiệm thu DWH/BI mỗi giai đoạn: (1) chỉ tiêu có định nghĩa, nguồn và chủ sở hữu nghiệp vụ; (2) dữ liệu khớp bộ mẫu theo sai số được hai bên thống nhất; (3) thời gian cập nhật và tình trạng dữ liệu được hiển thị; (4) thiếu dữ liệu không được thể hiện như giá trị 0; (5) kiểm thử phân quyền, truy xuất và đối soát; (6) lỗi tải có nhật ký và cơ chế xử lý lại không tạo trùng; (7) người dùng xác nhận kết quả. Báo cáo dùng số liệu tạm, pilot hoặc kỳ chưa khóa phải có nhãn. Tần suất cập nhật, mức lịch sử và khả năng drill-down cần chốt qua Fit-Gap, không mặc định realtime.

Đầu mối đề xuất: BA/Hạnh phối hợp các chủ nghiệp vụ để chốt câu hỏi quản trị, KPI và mức ưu tiên; Data/BI chịu trách nhiệm kỹ thuật DWH và Dashboard; Finance xác nhận chỉ tiêu tài chính; đội PERP xác nhận nguồn; lãnh đạo Dệt Phú Thọ xác nhận giá trị sử dụng và quyền truy cập. Chưa có phân công Data/BI chính thức, cần chỉ định người chịu trách nhiệm xuyên suốt 24 tháng.

## 9B. Chương trình tạo giá trị sớm bằng dữ liệu — Dashboard Value Delivery

> [!important] Nguyên tắc điều hành
> Không chờ hoàn tất 24 tháng mới báo cáo. Từ lúc khảo sát một phân hệ, phải xác định câu hỏi quản trị, dữ liệu cần ghi nhận, người xác nhận và cách đo kết quả. Mỗi lần bàn giao nghiệp vụ là một cơ hội bổ sung thông tin cho lãnh đạo. Các báo cáo chỉ được đưa vào sử dụng chính thức khi đã đối soát và được phân quyền phù hợp.

### 9B.1. Lãnh đạo cần nhìn thấy điều gì?

| Câu hỏi quản trị | Dashboard trả lời | Hành động của người quản lý | Đầu ra sớm nhất đề xuất |
|---|---|---|---|
| Đơn hàng nào sắp đến hạn hoặc có nguy cơ giao trễ? | Kinh doanh, sau đó liên kết Planning | Điều phối đơn hàng, yêu cầu kế hoạch xử lý | Tháng 2–3, trong phạm vi dữ liệu đơn hàng |
| Vốn đang nằm ở những kho, mã hàng, lô bông nào? | Kho và công nợ | Rà soát hàng chậm luân chuyển, điều chỉnh kế hoạch mua | Tháng 2–3 |
| Bông nào đã về, còn thiếu hoặc chưa đủ điều kiện phối? | Mua hàng, kho bông, phối bông | Điều chỉnh kế hoạch nhận bông và chuẩn bị mẻ | Tháng 3–5 |
| Mẻ phối có đáp ứng tiêu chí HVI đã duyệt không? | Phối bông | Kiểm tra mẻ ngoại lệ và quyết định xử lý | Tháng 4–6 |
| Khoản phải thu, phải trả nào đến hạn? | Kế toán | Ưu tiên thu hồi công nợ, bố trí nguồn thanh toán | Tháng 2–4 |
| Số lượng lao động và chi phí lương biến động ra sao? | HR & Payroll | Điều chỉnh bố trí nhân sự, kiểm tra kỳ lương | Tháng 4–6, khi có kỳ lương đối soát |
| Máy nào hoặc công đoạn nào đang quá tải? | Planning | Cân đối máy, lịch sản xuất, nguyên liệu | Tháng 7–9, có thể demo/pilot sớm hơn |
| Vì sao sản lượng hoặc tiến độ không đạt kế hoạch? | Production & QC | Kiểm tra máy, ca, lý do dừng, lô không đạt | Tháng 7–12, theo phạm vi pilot |
| Chi phí nào khiến giá thành tăng? | Giá thành | Kiểm tra tiêu hao, chi phí chế biến, phân bổ | Tháng 10–15, khi số liệu đủ điều kiện |
| Doanh nghiệp đang hoạt động hiệu quả ở đâu, gặp vấn đề ở đâu? | Executive Dashboard | Quyết định ưu tiên, phân bổ nguồn lực, theo dõi xử lý | V1 tháng 3–6, V2 tháng 12–15, V3 tháng 24 |

Đây là thứ tự ưu tiên theo giá trị quản trị và độ sẵn sàng dự kiến. Cần xác nhận thứ tự với bác Hà và các chủ nghiệp vụ. Không mặc định các chỉ tiêu có thể tự động tính trên hệ thống hiện tại.

### 9B.2. Ba tầng báo cáo dùng chung một nền dữ liệu

```mermaid
flowchart TD
    subgraph SRC["Nguồn nghiệp vụ"]
        S1["Kinh doanh - mua hàng - kho"]
        S2["Phối bông - Planning - Production - QC"]
        S3["Kế toán - HR - IoT"]
    end
    SRC --> E["Kiểm tra nguồn, đồng bộ, nhật ký lỗi"]
    E --> R["DWH: lưu dữ liệu nguồn và lịch sử cần thiết"]
    R --> C["Chuẩn hóa mã, khóa liên kết, đơn vị, kỳ dữ liệu"]
    C --> M["Kho dữ liệu theo nghiệp vụ và bộ định nghĩa KPI"]
    M --> D1["Tầng 1: Dashboard nghiệp vụ"]
    M --> D2["Tầng 2: Dashboard liên phòng ban"]
    M --> D3["Tầng 3: Executive Dashboard"]
    D3 --> D2
    D2 --> D1
    D1 --> T["Chứng từ, lệnh, kiện hoặc lô nguồn theo quyền"]
    D3 --> A["Họp điều hành - phân công xử lý - theo dõi kết quả"]
```

| Tầng | Đối tượng sử dụng | Nội dung | Cách mở rộng |
|---|---|---|---|
| 1. Nghiệp vụ | Trưởng bộ phận, nhân viên được phân quyền | Giao dịch, tiến độ, danh sách ngoại lệ, chi tiết đối tượng | Bàn giao theo phân hệ |
| 2. Liên phòng ban | Quản lý sản xuất, kế hoạch, tài chính | Liên hệ giữa đơn hàng, bông, tồn kho, lệnh, chi phí | Bổ sung khi mapping và quy tắc đối soát đã xác nhận |
| 3. Điều hành | Ban lãnh đạo | KPI cô đọng, xu hướng, vấn đề cần quyết định, truy xuất | V0 mẫu → V1 nền tảng → V2 liên kết → V3 tổng thể |

Các tầng dùng chung định nghĩa KPI; không tạo công thức riêng cho từng màn hình dẫn đến hai số khác nhau cho cùng một chỉ tiêu. Báo cáo vận hành cần cập nhật tức thời có thể sử dụng trực tiếp chức năng ERP đã kiểm chứng; DWH phục vụ phân tích và lịch sử, không thay ERP làm nơi xử lý giao dịch.

### 9B.3. Kế hoạch tạo giá trị trong 30–60–90 ngày đầu

Mốc tương đối tính từ ngày khởi động được hai bên xác nhận. Đây là mục tiêu bàn giao cuốn chiếu, không phải cam kết tiến độ; phụ thuộc nguồn dữ liệu, nhân sự, Fit-Gap và quyền triển khai.

| Mốc | Công việc nghiệp vụ & dữ liệu | Sản phẩm trình lãnh đạo | Bằng chứng / điều kiện chuyển bước |
|---|---|---|---|
| Tuần 1–2 | Chọn 5–8 câu hỏi quản trị quan trọng; kiểm tra dữ liệu kho, đơn hàng, kế toán; xác nhận chủ dữ liệu | Bản đồ KPI và wireframe Executive V0 | Danh sách nguồn, mẫu dữ liệu được phép, phạm vi pilot |
| Tuần 3–4 | POC với dữ liệu mẫu hoặc bản trích xuất đã đối soát; dựng luồng nạp tối thiểu | Demo kinh doanh/kho/công nợ theo nguồn sẵn có | Có số liệu tham chiếu; phân biệt mô phỏng và thật; không tuyên bố go-live |
| Ngày 31–60 | Cấu hình ERP nền, chuẩn hóa mã, số dư đầu kỳ, giao dịch mẫu; DWH nguồn ưu tiên | Dashboard kinh doanh và kho phiên bản pilot; công nợ nếu số liệu đạt | Bộ mẫu đối chiếu nguồn, quyền truy cập, nhật ký tải, thời điểm cập nhật |
| Ngày 61–90 | Mở rộng mua hàng, đối soát kế toán; hoàn thiện phản hồi người dùng | Dashboard bộ phận đầu tiên đủ điều kiện sử dụng; Executive V1 giới hạn phạm vi | Chủ nghiệp vụ ký xác nhận KPI, lãnh đạo thử dùng trong cuộc họp, lỗi trọng yếu được xử lý |
| Tháng 4–6 | Mở rộng kho bông, phối bông, HR/lương theo điều kiện; hoàn thiện báo cáo nền | Dashboard bộ phận GĐ1 và Executive V1 mở rộng | Nghiệm thu theo nghiệp vụ, báo cáo đối soát, đào tạo và hỗ trợ |

> [!note] Quick win không có nghĩa là dựng số liệu đẹp
> Nếu dữ liệu nguồn chưa đầy đủ ở ngày 30/60/90, ưu tiên bàn giao một lát cắt nhỏ đã đối soát, hoặc trình bày demo có nhãn mô phỏng. Không dùng số liệu mẫu để báo cáo tình hình thực tế của nhà máy. Nếu dữ liệu trễ hoặc thiếu, hiển thị thời điểm cập nhật, phạm vi và cảnh báo tương ứng.

### 9B.4. Kế hoạch rollout 24 tháng — từng mốc có đầu ra quản trị

| Mốc | Nghiệp vụ trọng tâm | DWH / dữ liệu | Dashboard phát hành dự kiến | Giá trị lãnh đạo nhìn thấy |
|---|---|---|---|---|
| M1 | Khảo sát, POC, xác nhận mã | Data inventory, KPI catalogue, bộ dữ liệu mẫu | Executive V0 demo | Hiểu cách truy xuất từ KPI xuống dữ liệu |
| M2 | Hợp đồng, đơn mua/bán, kho mẫu | Mã đối tác, mã sợi, kho, giao dịch | Kinh doanh/kho pilot | Đơn hàng, tồn kho theo lát cắt có dữ liệu |
| M3 | Giao dịch nền và công nợ | Đối soát chứng từ, kỳ, số dư | Executive V1 giới hạn | Bắt đầu sử dụng chỉ tiêu đã nghiệm thu |
| M4 | Kho bông, HVI, PO | Kiện/lô, trạng thái, nhập hàng | Mua hàng, kho bông | Biết bông khả dụng và hàng chưa nhận |
| M5 | Gtas-Mixbale/PERP phối bông | Mẻ, tỷ lệ, HVI, cấp phát | Phối bông | Theo dõi chất lượng và tiến độ cấp phát |
| M6 | Kế toán, HR/lương theo mức sẵn sàng | Dữ liệu tài chính, nhân sự, kỳ lương | Executive V1 mở rộng | Báo cáo nền tảng GĐ1 được đối soát |
| M7–9 | Định mức, Planning, phiếu ca pilot | Mã máy/ca/lệnh, năng lực, kế hoạch | Planning và Production pilot | Nhận diện tải máy và chênh lệch sản lượng |
| M10–12 | QC, QR, kho sợi, thử IoT đại diện | Lô sợi, kết quả QC, nguồn máy | QC, tiêu hao, Executive V2 pilot | Biết tiến độ và nguyên liệu có liên quan ra sao |
| M13–15 | Mở rộng sản xuất, giá thành | Chi phí theo lệnh/kỳ, WIP, phân bổ | Giá thành và Executive V2 | Có chu trình quản trị sản xuất–tài chính đã đối soát |
| M16–18 | Mở rộng kết nối IoT có điều kiện | Dữ liệu máy, trạng thái, chống trùng | IoT & hiệu suất máy | Phân biệt dữ liệu tự động và nhập tay |
| M19–21 | Tích hợp liên phòng ban | Chuẩn hóa KPI liên hệ, lịch sử | Executive V3 pilot | Theo dõi kinh doanh, sản xuất, kho, tài chính trên một nền |
| M22–24 | Hoàn thiện và bàn giao | Kiểm thử, bảo mật, vận hành, tài liệu | Executive V3 nghiệm thu | Quản trị tổng thể, drill-down và cơ chế cải tiến |

Các đợt M2–M5 có thể hoán đổi hoặc làm song song theo độ sẵn sàng. Không trì hoãn một dashboard đã đủ điều kiện chỉ vì chưa đến mốc lịch. Ngược lại không phát hành chính thức nếu chưa qua kiểm soát dữ liệu.

```mermaid
flowchart LR
    A["M1: V0 Demo"] --> B["M3: V1 giới hạn"]
    B --> C["M6: V1 mở rộng"]
    C --> D["M12: V2 pilot"]
    D --> E["M15: V2 nghiệm thu"]
    E --> F["M21: V3 pilot"]
    F --> G["M24: V3 tổng thể"]
```

### 9B.5. Danh mục Dashboard và phạm vi đề xuất theo bộ phận

| ID | Nhóm Dashboard | Người dùng chính | Các góc nhìn ưu tiên | Mốc đề xuất |
|---|---|---|---|---|
| DB-01 | Kinh doanh & giao hàng | Lãnh đạo, kinh doanh | Hợp đồng, đơn bán, doanh thu, lượng còn giao, quá hạn | M2–3 |
| DB-02 | Mua hàng & cung ứng | Mua hàng, kế toán | PO chưa nhận, tiến độ nhận, giá mua, NCC | M3–4 |
| DB-03 | Kho & tồn kho | Kho, kế toán, lãnh đạo | Giá trị, khối lượng, tuổi tồn, nhập xuất, kiện/lô | M2–4 |
| DB-04 | Kho bông & phối bông | Kỹ thuật, kho, sản xuất | Bông khả dụng, HVI, mẻ, giữ kiện, cấp phát, ngoại lệ | M4–6 |
| DB-05 | Tài chính & công nợ | Kế toán, lãnh đạo | AR/AP, tuổi nợ, thu chi, chi phí, số liệu khóa kỳ | M3–6 |
| DB-06 | Nhân sự & tiền lương | HR, lãnh đạo được quyền | Nhân sự, chấm công, quỹ lương tổng hợp | M4–6 |
| DB-07 | Kế hoạch sản xuất | Planning, sản xuất | Nhu cầu, cung khả dụng, tải máy, lịch, đơn có nguy cơ trễ | M7–9 |
| DB-08 | Production & hiệu suất | Quản đốc, kế hoạch | Kg theo ca/máy/lệnh, thực tế so kế hoạch, dừng máy | M7–15 |
| DB-09 | QC & truy xuất | QC, kho, quản đốc | Tỷ lệ đạt, giữ hàng, lô sợi, truy xuất kiện bông | M10–15 |
| DB-10 | Tiêu hao & giá thành | Kế toán, kỹ thuật, sản xuất | Bông xuất, thu hồi, hao hụt, WIP, giá thành, chênh lệch | M10–15 |
| DB-11 | IoT & chất lượng dữ liệu máy | Sản xuất, IT | Trạng thái kết nối, độ đầy đủ, sản lượng tự động, ngoại lệ | M16–22 |
| DB-12 | Executive Dashboard | Ban lãnh đạo | KPI chọn lọc, xu hướng, ngoại lệ và drill-down | V0–V3 xuyên suốt |

Đây là 12 nhóm góc nhìn đề xuất, không phải cam kết xây 12 ứng dụng hoặc 12 dashboard độc lập. Có thể tổ chức thành các tab, bộ lọc và màn hình dùng chung để tiết kiệm chi phí. Hạng mục báo cáo đã có trong PERP nên được tận dụng, sau đó bổ sung dữ liệu phân tích khi cần. Phạm vi Planning/QC và khả năng IoT vẫn cần xác nhận theo báo giá và Fit-Gap.

### 9B.6. KPI Catalogue — bộ chỉ tiêu quản trị ưu tiên

**Quy ước:** Tất cả KPI dưới đây là đề xuất nghiệp vụ, chưa phải field/API hay công thức đã ký duyệt. Tần suất là mục tiêu thiết kế: ngày = sau khi dữ liệu nguồn khả dụng và đối soát; ca = sau chốt ca; kỳ = sau khóa/đối chiếu kỳ. Mẫu số bằng 0 hoặc dữ liệu thiếu phải trả về N/A, không tự thay bằng 0. Đơn vị kg/tấn, VNĐ và kỳ được thống nhất trước khi tổng hợp. Các cột nguồn là đối tượng nghiệp vụ, không phải tên bảng cơ sở dữ liệu đã xác nhận.

#### A. Kinh doanh, mua hàng, kho — GĐ1

| ID | KPI | Cách tính / ý nghĩa | Nguồn và mức chi tiết | Kỳ / người xác nhận đề xuất |
|---|---|---|---|---|
| SAL-01 | Giá trị đơn bán xác nhận | Tổng số lượng × đơn giá theo dòng, xử lý chiết khấu/thuế/hủy theo quy tắc | Đơn bán, dòng sản phẩm | Ngày / Kinh doanh |
| SAL-02 | Lượng còn phải giao (kg) | Kg cam kết còn hiệu lực − kg giao được ghi nhận và phân bổ | Dòng đơn bán + giao hàng | Ngày / Kinh doanh |
| SAL-03 | Lượng quá hạn chưa giao (kg) | Lượng còn giao có hạn giao trước ngày báo cáo | Dòng đơn, lịch giao | Ngày / Kinh doanh |
| SAL-04 | Tỷ lệ giao đúng hạn | Số dòng đến hạn được giao đủ đúng hạn / số dòng đến hạn đủ điều kiện × 100% | Dòng cam kết, lịch giao | Tuần / Kinh doanh |
| SAL-05 | Doanh thu thuần | Doanh thu ghi nhận − các khoản giảm trừ theo chế độ đã xác nhận | Chứng từ/sổ kế toán | Kỳ / Kế toán |
| PUR-01 | Lượng PO chưa nhận | Kg đặt còn hiệu lực − kg đã nhận được phân bổ | Dòng PO, phiếu nhập | Ngày / Mua hàng |
| PUR-02 | PO trễ hạn | Số dòng PO quá hạn còn chưa nhận đủ | Dòng PO, lịch nhận | Ngày / Mua hàng |
| PUR-03 | Giá mua bình quân | Giá trị nhập mua đủ điều kiện / kg nhập mua; cùng cơ sở giá | Phiếu nhập, hóa đơn đã đối chiếu | Kỳ / Mua hàng + Kế toán |
| INV-01 | Tồn kho hiện tại | Tồn đầu + nhập − xuất ± điều chỉnh đã ghi nhận | Kho × SKU × lô/kiện, thời điểm | Ngày / Kho |
| INV-02 | Giá trị tồn kho | Giá trị theo sổ kho và phương pháp giá vốn đã duyệt | Kho × SKU × lô/kỳ | Kỳ / Kế toán |
| INV-03 | Tuổi tồn | Ngày báo cáo − ngày gốc được duyệt của lô/tồn còn lại | Lô và lịch sử nhập/xuất | Ngày / Kho |
| INV-04 | Sai lệch kiểm kê | Tồn thực đếm − tồn sổ tại cùng thời điểm | Biên bản kiểm kê × mã/lô | Đợt kiểm kê / Kho + Kế toán |
| INV-05 | Tỷ trọng tồn theo nhóm tuổi | Giá trị tồn trong nhóm tuổi / giá trị tồn cùng phạm vi × 100% | Tồn kho, giá vốn | Kỳ / Kế toán |

#### B. Bông và phối bông — GĐ1, liên kết GĐ2

| ID | KPI | Cách tính / ý nghĩa | Nguồn và mức chi tiết | Kỳ / người xác nhận đề xuất |
|---|---|---|---|---|
| MIX-01 | Bông khả dụng | Kg kiện trong kho đủ điều kiện cấp phát, loại kiện đã giữ/khóa theo quy tắc | Kiện, lô, trạng thái kho/phối | Ngày / Kho + kỹ thuật |
| MIX-02 | Tiến độ soạn kiện | Số kiện đã soạn hợp lệ / số kiện được duyệt cần soạn × 100% | Kế hoạch phối × mẻ × kiện | Ca/ngày / Phối bông |
| MIX-03 | Tỷ lệ mẻ đạt tiêu chí | Mẻ đạt toàn bộ tiêu chí được duyệt / mẻ đã kiểm đủ tiêu chí × 100% | Mẻ phối, tiêu chí, kết quả | Ngày / Kỹ thuật |
| MIX-04 | HVI bình quân theo kg | Tổng (chỉ số từng kiện × kg kiện) / tổng kg kiện có chỉ số hợp lệ | Kiện × lô/mẻ, từng chỉ số HVI | Mẻ / Kỹ thuật |
| MIX-05 | Bông đã cấp phát | Tổng kg phiếu xuất đã duyệt, trừ trả lại theo phạm vi | Phiếu xuất, kiện/lệnh | Ngày / Kho |
| MIX-06 | Mẻ ngoại lệ | Số mẻ không đạt, thay kiện hoặc có xác nhận ngoại lệ; tách nhóm lý do | Mẻ, lịch sử duyệt | Ngày / Kỹ thuật |

Không dùng HVI bình quân để che khuất kiện vượt giới hạn. Tách kiện bị loại, mẻ chưa kiểm, mẻ đạt và mẻ ngoại lệ được phê duyệt. Hướng dẫn PERP có mô tả HVI, giữ kiện, lập nhiều mẻ, báo cáo bông xuất theo lệnh; mức đáp ứng thực tế và quan hệ với Gtas-Mixbale cần kiểm chứng.

#### C. Tài chính và nhân sự — GĐ1, mở rộng GĐ2

| ID | KPI | Cách tính / ý nghĩa | Nguồn và mức chi tiết | Kỳ / người xác nhận đề xuất |
|---|---|---|---|---|
| FIN-01 | Công nợ phải thu | Số dư AR theo chứng từ, đối tượng và kỳ; đối soát sổ chi tiết/sổ cái | Hóa đơn, thanh toán, sổ AR | Ngày/kỳ / Kế toán |
| FIN-02 | Công nợ quá hạn | Số dư còn phải thu có hạn thanh toán trước ngày báo cáo | AR, hạn thanh toán | Ngày / Kế toán |
| FIN-03 | Công nợ phải trả | Số dư AP theo đối tượng, chứng từ và kỳ | Hóa đơn mua, thanh toán, sổ AP | Ngày/kỳ / Kế toán |
| FIN-04 | Thu chi tiền | Tổng thu, tổng chi và chênh lệch trong kỳ; không đồng nhất lợi nhuận | Phiếu thu/chi, ngân hàng, sổ tiền | Ngày/kỳ / Kế toán |
| FIN-05 | Chi phí đã ghi nhận | Chi phí theo tài khoản, bộ phận, yếu tố, kỳ đã đối chiếu | Sổ cái/chứng từ chi phí | Kỳ / Kế toán |
| FIN-06 | Kết quả kinh doanh | Doanh thu thuần và chi phí theo báo cáo đã duyệt; phân biệt kỳ tạm/chốt | Báo cáo tài chính/kế toán | Kỳ / Kế toán |
| HR-01 | Nhân sự đang làm việc | Số mã nhân viên duy nhất có trạng thái hiệu lực tại ngày báo cáo | Hồ sơ nhân viên | Ngày / HR |
| HR-02 | Tỷ lệ chuyên cần | Giờ công thực tế hợp lệ / giờ công kế hoạch đủ điều kiện × 100% | Ca, chấm công, nghỉ phép | Kỳ / HR |
| HR-03 | Quỹ lương | Tổng lương theo định nghĩa gross/net hoặc chi phí nhân công được duyệt; tách riêng các khái niệm | Bảng lương đã đối soát | Kỳ / HR + Kế toán |
| HR-04 | Chi phí nhân công theo bộ phận | Lương và các khoản doanh nghiệp chịu theo quy tắc phân bổ đã duyệt | Payroll, kế toán, bộ phận | Kỳ / Kế toán |

#### D. Kế hoạch, sản xuất và chất lượng — GĐ2

| ID | KPI | Cách tính / ý nghĩa | Nguồn và mức chi tiết | Kỳ / người xác nhận đề xuất |
|---|---|---|---|---|
| PLN-01 | Nhu cầu sợi thiếu | max(0, nhu cầu còn lại − tồn khả dụng − nguồn cung lệnh mở/PO còn lại hợp lệ) | SKU × nhà máy × kỳ; nguồn được phân bổ không trùng | Ngày / Planning |
| PLN-02 | Tải công đoạn | Giờ máy cần / giờ năng lực khả dụng cùng kỳ × 100% | Công đoạn × tuần, lịch máy | Tuần / Planning |
| PLN-03 | Lệnh có nguy cơ trễ | Số lệnh dự kiến hoàn thành sau mốc yêu cầu; chưa phải đơn hàng trễ thực tế | Lệnh, lịch kế hoạch, hạn | Ngày / Planning |
| PRD-01 | Sản lượng thực tế | Kg ghi nhận hợp lệ theo công đoạn, máy, ca, lệnh | Phiếu ca/IoT đã đối soát | Ca / Sản xuất |
| PRD-02 | Hoàn thành kế hoạch | Kg thực tế tại điểm đo đã chọn / kg kế hoạch cùng điểm đo và kỳ × 100% | Kế hoạch, sản lượng | Ca/ngày / Sản xuất + Planning |
| PRD-03 | Hiệu suất máy | Kg thực tế / kg lý thuyết cả ca × 100% theo cách tính hướng dẫn PERP, cần xác nhận định mức | Máy × ca × article | Ca / Sản xuất |
| PRD-04 | Tỷ lệ thời gian chạy | (Phút ca − phút dừng hợp lệ) / phút ca × 100% | Phiếu ca, sự kiện dừng | Ca / Sản xuất |
| PRD-05 | Thời gian dừng máy | Tổng phút dừng không đếm chồng, theo lý do | Máy × sự kiện dừng | Ca / Sản xuất |
| PRD-06 | Khối lượng sợi nhập kho | Kg thành phẩm có phiếu nhập đã ghi nhận, trừ trả/hủy | Lệnh × lô thành phẩm × phiếu | Ngày / Kho |
| QC-01 | Tỷ lệ lô đạt QC | Số lô đạt / số lô có kết luận QC hợp lệ × 100%; tách lô chưa kiểm | Lô × lần kiểm cuối được duyệt | Ngày / QC |
| QC-02 | Hàng đang giữ QC | Kg/lô đang ở trạng thái chờ xử lý hoặc bị giữ theo quy tắc | Lô, QC, kho | Ngày / QC + Kho |
| QC-03 | Tỷ lệ truy xuất đầy đủ | Số lô/thùng trong mẫu truy được lệnh, lô trộn, kiện / số lô/thùng đủ điều kiện kiểm × 100% | Chuỗi liên kết lô/thùng, lệnh, kiện | Tuần / QC |

Không cộng kg của các công đoạn nối tiếp để ra tổng kg thành phẩm. Sản lượng nhập kho và sản lượng phiếu ca có mục đích khác nhau; đối soát theo lệnh và trạng thái thay vì cộng chung.

#### E. Tiêu hao, giá thành và IoT — GĐ2–3

| ID | KPI | Cách tính / ý nghĩa | Nguồn và mức chi tiết | Kỳ / người xác nhận đề xuất |
|---|---|---|---|---|
| CST-01 | Tỷ lệ thu hồi theo lệnh | Kg sợi nhập kho / kg bông đã xuất × 100% theo hướng dẫn PERP; phân biệt lệnh mở và lệnh đóng | Lệnh × phiếu kho | Ngày/kỳ / Sản xuất + Kho |
| CST-02 | Chênh lệch tiêu hao | Kg tiêu hao thực tế − kg định mức tương ứng sản lượng/đối tượng được duyệt | Định mức, cấp phát, trả lại, WIP | Kỳ / Kỹ thuật + Kế toán |
| CST-03 | Giá thành thực tế/kg | Chi phí được phân bổ cho lượng thành phẩm hoàn thành / kg thành phẩm tương ứng; xử lý WIP theo quy tắc | Giá thành theo lệnh/kỳ | Kỳ / Kế toán |
| CST-04 | Chênh lệch giá thành | Giá thành thực tế/kg − giá thành chuẩn/kg cùng phạm vi | Giá thành, định mức, đơn giá | Kỳ / Kế toán |
| CST-05 | Chi phí theo yếu tố | NVL, nhân công, điện, nước, khấu hao, chi phí khác theo quy tắc kế toán | Chi phí × yếu tố × lệnh/bộ phận | Kỳ / Kế toán |
| IOT-01 | Phạm vi máy tự động | Số máy đã kết nối và nghiệm thu / số máy thuộc phạm vi kết nối đã duyệt × 100% | Danh mục máy, biên bản kiểm thử | Tuần / IT + Sản xuất |
| IOT-02 | Độ đầy đủ dữ liệu máy | Số bản ghi hoặc khoảng thời gian nhận được hợp lệ / số dự kiến theo giao thức đã xác nhận × 100% | Nhật ký nguồn, máy, thời gian | Ngày / IT |
| IOT-03 | Tỷ lệ ghi nhận tự động | Kg hợp lệ từ IoT / kg ghi nhận hợp lệ trên nhóm máy và kỳ tương ứng × 100% | Phiếu ca, IoT, nguồn ghi nhận | Ca/ngày / Sản xuất |
| IOT-04 | Sai lệch dữ liệu IoT | Kg tự động − kg tham chiếu đã xác nhận; đo cùng máy, ca, lệnh | IoT, số liệu đối chứng | Ca / IT + Sản xuất |

Các chỉ tiêu tài chính phải xác nhận giá trị tạm tính và giá trị sau khóa kỳ. Tỷ lệ thu hồi của lệnh đang mở không được dùng để kết luận hao hụt cuối cùng, vì còn sản phẩm dở dang hoặc nguyên liệu chưa sử dụng. Không tự gọi hiệu suất máy là OEE nếu chưa có đầy đủ định nghĩa Availability, Performance và Quality.

### 9B.7. Dashboard lãnh đạo — wireframe có thể trình bày ngay trên Obsidian

> [!example] Executive V1 — cuối GĐ1 (khung minh họa, chưa có số liệu nhà máy)
> **Bộ lọc:** kỳ báo cáo | nhà máy | khách hàng | mã sợi | kho | trạng thái dữ liệu.
>
> | Kinh doanh | Kho & nguyên liệu | Tài chính | Nhân sự |
> |---|---|---|---|
> | Doanh thu đã xác nhận | Giá trị tồn kho | AR quá hạn | Lao động đang làm |
> | Kg còn phải giao | Bông khả dụng | AP đến hạn | Quỹ lương đã chốt |
> | Đơn giao trễ | Mẻ ngoại lệ | Thu/chi trong kỳ | Chấm công |
>
> **Xu hướng:** doanh thu theo kỳ, tồn kho theo nhóm, công nợ theo tuổi nợ.
>
> **Danh sách cần xử lý:** đơn giao trễ, PO trễ, kiện/lô thiếu thông tin, công nợ quá hạn. Mỗi dòng có đối tượng, nguồn, thời điểm, người xử lý được phân công và trạng thái xử lý nếu đã thiết lập quy trình.
>
> **Chưa đủ dữ liệu:** Planning, Production, QC, giá thành và IoT được ghi là chưa triển khai/đang thử nghiệm nếu đúng thực tế; không hiển thị số 0 thay thế.

> [!example] Executive V2 — cuối GĐ2
> Kế thừa Executive V1, bổ sung tải công đoạn, kg kế hoạch/thực tế, thời gian dừng, QC, thu hồi và giá thành đã đối soát. Có góc nhìn đơn hàng → nhu cầu sợi → lệnh → kho thành phẩm nếu quan hệ phân bổ đã xác nhận. Kỳ giá thành chưa khóa phải ghi rõ tạm tính.

> [!example] Executive V3 — cuối GĐ3
> Mở rộng V2 với dữ liệu IoT đã nghiệm thu, độ đầy đủ dữ liệu máy, góc nhìn tài chính–sản xuất–kinh doanh hợp nhất. Người dùng được phân quyền có thể truy từ chỉ tiêu tổng hợp về Dashboard bộ phận và chứng từ/lệnh/lô nguồn. Giữ lịch sử phiên bản KPI và thời điểm cập nhật.

```mermaid
flowchart TB
    X["Executive Dashboard: cảnh báo và xu hướng"] --> Y1["Kinh doanh: đơn giao trễ"]
    X --> Y2["Kho: tồn và kiện bông"]
    X --> Y3["Sản xuất: thiếu kế hoạch hoặc sản lượng"]
    X --> Y4["Tài chính: công nợ và giá thành"]
    Y1 --> Z1["Dòng đơn bán và phiếu giao"]
    Y2 --> Z2["Lô, kiện, phiếu nhập xuất"]
    Y3 --> Z3["Máy, ca, lệnh, QC"]
    Y4 --> Z4["Chứng từ, sổ chi tiết, kỳ giá thành"]
```

### 9B.8. Kịch bản demo giá trị — một vấn đề, nhiều góc nhìn

> [!warning] Toàn bộ số liệu bên dưới là dữ liệu giả lập để minh họa cách tính và luồng quản trị, không phải dữ liệu của Dệt Phú Thọ. Không dùng để đánh giá hiệu quả thực tế, lập báo cáo tài chính hoặc báo giá.

**Kịch bản 1 — Từ nhu cầu kinh doanh đến kế hoạch sản xuất**

| Đơn bán giả lập | Mã sợi | Kg còn phải giao |
|---|---|---:|
| HD-001, dòng 1 | CD40 | 50.000 |
| HD-001, dòng 2 | CD30 | 20.000 |
| HD-002, dòng 1 | CD40 | 30.000 |
| Tổng | Hai mã sợi | 100.000 |

| Cân đối CD40 | Kg |
|---|---:|
| Nhu cầu còn phải giao | 80.000 |
| Tồn khả dụng (không giữ cho nhu cầu khác) | 25.000 |
| Sản lượng còn lại của lệnh mở khả dụng | 35.000 |
| Đơn mua sợi còn nhận | 0 |
| **Thiếu cần bổ sung** | **20.000** |

Dashboard kinh doanh hiển thị nhu cầu 80 tấn CD40; Dashboard Planning cho biết thiếu 20 tấn trong phạm vi và kỳ giả lập. Người quản lý có thể xem hai dòng đơn hàng, tồn khả dụng và lệnh mở cấu thành số liệu. Chỉ sau khi lịch máy, nguồn bông và hạn giao được xác nhận mới quyết định bổ sung lệnh. Không khẳng định nguyên nhân trễ chỉ dựa vào cảnh báo thiếu.

**Kịch bản 2 — Theo dõi bông, sản lượng và giá thành**

| Chỉ tiêu giả lập cho một lệnh đang mở | Giá trị |
|---|---:|
| Bông đã xuất ròng | 10.000 kg |
| Sợi đã nhập kho | 8.800 kg |
| Phế ghi nhận (giả sử đã đối soát, không trùng) | 700 kg |
| WIP/nguyên liệu còn lại (giả sử xác minh riêng) | 500 kg |
| Thu hồi tạm tính = 8.800 / 10.000 | 88% |
| Chênh lệch cân đối khối lượng trong ví dụ | 0 kg |

Lãnh đạo có thể xem lượng bông đã xuất, sợi nhập kho và phần còn lại theo lệnh. Không kết luận 12% là hao hụt cuối kỳ vì 500 kg còn dở dang. Giá thành chỉ hiển thị là tạm tính hoặc chưa có khi kế toán chưa xác nhận chi phí, WIP, phân bổ và kỳ tính giá. Truy xuất một thùng sợi về lệnh, mẻ phối và kiện bông nếu mapping đã có thật.

**Kịch bản 3 — Dashboard phát hiện số liệu chưa đủ tin cậy**

| Nguồn giả lập | Vấn đề | Cách Dashboard xử lý |
|---|---|---|
| Phiếu ca máy M-01 | Chưa chốt ca | Gắn nhãn tạm; không đưa vào KPI chốt kỳ |
| Kết quả IoT máy M-02 | Mất dữ liệu một khoảng | Hiển thị cảnh báo độ đầy đủ; đối chiếu nguồn nhập tay |
| Giá thành kỳ hiện tại | Chưa khóa kỳ | Hiển thị tạm tính hoặc N/A, không thay bằng tháng trước mà không ghi chú |
| Kiện bông B-01 | Thiếu HVI | Tách vào danh sách thiếu dữ liệu; không coi là đạt |

### 9B.9. Kiến trúc dữ liệu và nguyên tắc vận hành DWH

| Lớp logic đề xuất | Vai trò | Yêu cầu kiểm soát |
|---|---|---|
| Nguồn nghiệp vụ | ERP/PERP, Gtas-Mixbale nếu sử dụng riêng, thiết bị, nguồn nhập được duyệt | Xác định source of truth, quyền đọc, phiên bản nguồn |
| Tiếp nhận | Lấy dữ liệu qua phương thức đã xác nhận, có thể import tạm | Nhật ký tải, thời điểm, lỗi, khóa chống trùng, không ghi ngược ERP trái quyền |
| Dữ liệu chuẩn hóa | Chuẩn hóa danh mục, đơn vị, trạng thái, kỳ, khóa liên kết | Quy tắc mapping, xử lý thiếu/trùng, dữ liệu đến muộn, chỉnh sửa lịch sử |
| Dữ liệu theo nghiệp vụ | Tồn kho, đơn hàng, phối bông, sản lượng, chi phí | Mức chi tiết rõ, quan hệ đối tượng, đối soát số lượng/giá trị |
| Lớp KPI | Một định nghĩa dùng chung, có phiên bản | Công thức, bộ lọc, đơn vị, kỳ, owner và bộ mẫu kiểm thử |
| Dashboard | Góc nhìn theo vai trò và vấn đề cần xử lý | Quyền, dấu thời gian, trạng thái dữ liệu, drill-down và khả năng xuất theo quyền |

| Đối tượng dữ liệu | Nguồn chủ đề xuất | Khóa/độ chi tiết logic | Rủi ro cần kiểm soát |
|---|---|---|---|
| Hợp đồng / OC / đơn bán | ERP kinh doanh | Hợp đồng + dòng đơn + mã sợi | Không dùng mã sợi làm mã hợp đồng; tránh nhân đôi khi phân bổ nhiều lệnh |
| Mã sợi / quy cách | Danh mục ERP | SKU, quy cách, đơn vị, hiệu lực | Cùng chi số có thể khác quy cách; xác định khóa thực tế |
| PO và phiếu nhập | ERP mua hàng/kho | Dòng PO + dòng phiếu nhập | Nhận nhiều đợt, hủy, trả lại |
| Kiện/lô bông | ERP kho hoặc nguồn được duyệt | Kiện duy nhất, lô, kho, trạng thái | Giữ kiện, đã xuất, trùng mã, HVI thiếu |
| Mẻ phối | Gtas-Mixbale hoặc PERP theo Fit-Gap | Mẻ + liên kết kiện, phiên bản tiêu chí | Không mặc định hai hệ thống cùng source of truth |
| Kế hoạch/lệnh | PERP Planning/Production | Lệnh, SKU, máy, lịch, phiên bản | Nhiều hợp đồng một lệnh, điều chỉnh lịch, WIP |
| Phiếu ca / IoT | Production, thiết bị qua tích hợp | Máy + ca + lệnh + bản ghi/sự kiện | Chống trùng giữa nhập tay và IoT; reset bộ đếm; sai múi giờ |
| QC / lô thành phẩm | Production/QC/kho | Lô, lần kiểm, thùng, phiếu nhập | Kiểm lại, giữ hàng, trả hàng |
| Kế toán / giá thành | Kế toán ERP | Chứng từ, dòng hạch toán, đối tượng, kỳ | Số dư mở, kỳ tạm/chốt, giá vốn và phân bổ |
| HR / lương | HR/Payroll | Nhân viên, ca, kỳ lương | Hạn chế dữ liệu cá nhân, quyền truy cập, kỳ hiệu lực |

Cần chốt mapping thực tế với đội PERP, không tự tạo tên API/database. Đề xuất sử dụng bảng ánh xạ phân bổ hợp đồng–lệnh–giao hàng khi quan hệ nhiều-nhiều được xác nhận, kèm số lượng phân bổ và quy tắc chống vượt lượng. Không lấy dữ liệu tài chính từ dashboard làm nguồn sửa sổ kế toán.

**Tần suất và trạng thái dữ liệu (đề xuất):** kho/kinh doanh/công nợ: cập nhật theo ngày hoặc thường xuyên hơn nếu nguồn hỗ trợ; sản lượng: sau ca; kế toán/giá thành/lương: theo kỳ đối soát; IoT: theo giao thức và SLA đã kiểm chứng. Mỗi lần tải có thời điểm phát sinh, thời điểm nạp, phiên bản/lần chỉnh sửa nếu cần. Nếu chưa đủ dữ liệu thì dùng nhãn `DEMO`, `PILOT`, `TẠM TÍNH`, `ĐÃ ĐỐI SOÁT`, `ĐÃ KHÓA KỲ`, `TRỄ DỮ LIỆU`, hoặc `CHƯA CÓ DỮ LIỆU` theo từng chỉ tiêu. Không hứa realtime.

### 9B.10. Nghiệm thu dashboard theo từng lần bàn giao

| Mã | Kiểm tra | Bằng chứng cần có |
|---|---|---|
| BI-AT01 | Định nghĩa KPI và phạm vi | Catalogue được chủ nghiệp vụ xác nhận; công thức và bộ lọc rõ |
| BI-AT02 | Đối chiếu dữ liệu gốc | Bộ mẫu có số đối chứng; sai lệch trong dung sai thống nhất hoặc giải trình đã duyệt |
| BI-AT03 | Chống đếm trùng | Test nhiều hợp đồng/lệnh, nhiều phiếu nhập/xuất, chạy tải lại |
| BI-AT04 | Dữ liệu thiếu hoặc trễ | Thiếu không ra 0; có dấu thời gian, nhãn, nhật ký và hướng xử lý |
| BI-AT05 | Truy xuất | Từ tổng về dòng chi tiết/nguồn theo phạm vi quyền và mức tích hợp |
| BI-AT06 | Phân quyền | Test lãnh đạo, trưởng bộ phận, HR/kế toán; không lộ lương cá nhân trái quyền |
| BI-AT07 | Thay đổi dữ liệu | Test sửa/hủy chứng từ, trả hàng, kỳ mở lại, dữ liệu đến muộn; kết quả có thể đối soát |
| BI-AT08 | Hiệu năng và hỗ trợ | Thời gian tải/cập nhật theo ngưỡng đã thỏa thuận, hướng dẫn sử dụng, người hỗ trợ |
| BI-AT09 | Giá trị sử dụng | Lãnh đạo/chủ nghiệp vụ thực hiện được câu hỏi quản trị thực tế; biên bản phản hồi và hành động |

**Cơ chế nghiệm thu đề xuất:** nghiệm thu module và Dashboard theo phạm vi phụ thuộc của từng milestone, không bắt module đã đủ điều kiện phải chờ chỉ tiêu liên phòng ban chưa đến đợt. Tuy nhiên, không đánh dấu Dashboard chính thức nếu dữ liệu chưa kiểm chứng. Các chỉ tiêu chưa đạt chuyển backlog, có owner, kế hoạch khắc phục và trạng thái rõ.

### 9B.11. Quản trị giá trị sau mỗi lần rollout

```mermaid
flowchart LR
    A["Dashboard phát hiện vấn đề"] --> B["Chủ nghiệp vụ đối chiếu nguồn"]
    B --> C["Lãnh đạo hoặc quản lý quyết định"]
    C --> D["Phân công xử lý và thời hạn"]
    D --> E["Theo dõi kết quả kỳ sau"]
    E --> F["Điều chỉnh KPI hoặc quy trình nếu cần"]
    F --> A
```

| Chỉ tiêu đo hiệu quả dự án | Baseline cần thu thập | Cách đánh giá sau bàn giao |
|---|---|---|
| Thời gian tổng hợp báo cáo | Số phút/giờ cho cùng báo cáo trước ERP | So với kỳ sau cùng phạm vi; ghi thời gian thực tế |
| Độ tin cậy KPI | Số chỉ tiêu có số đối chứng và số sai lệch | Số KPI đạt đối soát / số KPI trong phạm vi đã duyệt |
| Mức sử dụng | Số người dùng có quyền và nhu cầu thực tế | Người dùng hoạt động và số kỳ họp dùng dashboard; nếu chưa có log, ghi biên bản |
| Tốc độ phát hiện vấn đề | Thời điểm sự kiện và thời điểm nhận biết trước triển khai | Chênh lệch thời gian từ sự kiện đến phát hiện, cùng định nghĩa |
| Tốc độ xử lý ngoại lệ | Thời gian từ phát hiện đến đóng việc trước triển khai | Theo dõi nhật ký xử lý, tỷ lệ đóng việc và tuổi vấn đề |
| Chất lượng tồn kho, sản lượng, công nợ | Sai lệch, tồn quá tuổi, công nợ quá hạn, tiến độ theo kỳ | Đo xu hướng, kiểm soát yếu tố mùa vụ/khối lượng; không quy toàn bộ thay đổi cho ERP |

Đề xuất mỗi tháng có một phiên review giá trị với đại diện lãnh đạo Dệt Phú Thọ, các chủ nghiệp vụ và BA. Mỗi phiên xem tối đa một nhóm KPI ưu tiên phù hợp, ghi nhận vấn đề, hành động, owner, thời hạn và bằng chứng; không mặc định xây thêm module quản lý ticket nếu công cụ hiện tại đã đủ.

Mẫu nhật ký (để trống, có thể copy trong Obsidian):

| Ngày / kỳ | KPI | Vấn đề phát hiện | Chứng từ / nguồn | Hành động | Owner | Hạn | Kết quả / trạng thái |
|---|---|---|---|---|---|---|---|
| Chờ điền | | | | | | | |

### 9B.12. Kế hoạch nhân sự và backlog triển khai dữ liệu

| Vai trò | Trách nhiệm | Tình trạng |
|---|---|---|
| Ban lãnh đạo Dệt Phú Thọ | Chốt câu hỏi điều hành, ưu tiên, quyền và xác nhận khả năng sử dụng | Đầu mối cần xác nhận; bác Hà đã đề nghị tư vấn phân kỳ |
| Hạnh + Khoa | Điều phối nghiệp vụ, khảo sát, KPI catalogue, Fit-Gap, phản hồi khách hàng | Vai trò BA/điều phối đã ghi nhận; phân công KPI chi tiết là đề xuất |
| Mrs. Minh, Hà Lan, nhóm kế toán | Kiểm thử/đối soát tài chính; xác nhận công thức với chủ nghiệp vụ phù hợp | Đang chạy thử PERP theo cập nhật 01/12; chưa có nghiệm thu |
| Chủ nghiệp vụ kinh doanh/kho/phối bông/HR/Planning/SX/QC | Xác nhận nguồn, quy tắc, số đối chứng và hành động quản trị | Cần chỉ định phía nhà máy |
| Đội PERP | Xác nhận chức năng, nguồn, quyền truy cập, xử lý lỗi hệ thống | Cần xác nhận đầu mối hiện hành |
| Data/BI Lead | Chịu trách nhiệm thiết kế DWH, roadmap dashboard, chất lượng và bàn giao | Cần chỉ định; không tự gán tên |
| Data Engineer / BI Developer / QA | Mapping, nạp dữ liệu, KPI, giao diện, kiểm thử | Nguồn lực/kiêm nhiệm cần estimate |
| IT/IoT | Khảo sát máy, kiểm chứng giao thức, đối soát tự động/nhập tay | Cần xác nhận phân công hiện tại |
| Delivery Lead + Finance | Kiểm soát tiến độ, phạm vi, chi phí và dòng tiền | Cần xác nhận người phụ trách |

| Work ID | Mốc | Đầu việc | Đầu ra | Điều kiện hoàn thành |
|---|---|---|---|---|
| BI-01 | M1 | Workshop câu hỏi điều hành | Danh sách KPI ưu tiên và chủ nghiệp vụ | Lãnh đạo xác nhận nhu cầu |
| BI-02 | M1 | Kiểm kê nguồn dữ liệu, quyền truy cập | Source inventory + gap | Đội PERP và chủ dữ liệu xác nhận |
| BI-03 | M1 | Chọn bộ dữ liệu mẫu, thiết kế V0 | Demo + expected result | Nhãn demo/pilot rõ |
| BI-04 | M1–2 | DWH nền, khóa liên kết, lịch sử, nhật ký | Luồng nạp thử và mapping | Kiểm thử tải lại, thiếu/trùng |
| BI-05 | M2–3 | Kinh doanh, mua, kho ưu tiên | Dashboard pilot + kiểm thử | Đối soát nguồn và quyền |
| BI-06 | M3–4 | Công nợ và báo cáo quản trị nền | Executive V1 giới hạn | Kế toán xác nhận số liệu đủ điều kiện |
| BI-07 | M4–6 | Kho bông, phối bông và HR | View/module đã duyệt + V1 mở rộng | HVI, trạng thái kiện, kỳ lương đúng |
| BI-08 | M7–9 | Mở rộng Planning/Production | Dữ liệu máy/lệnh/ca + pilot | Không đếm trùng nhu cầu/sản lượng |
| BI-09 | M10–12 | QC, tiêu hao, truy xuất | View sản xuất + V2 pilot | Đối chiếu lô/lệnh/kiện |
| BI-10 | M13–15 | Giá thành và liên phòng ban | Executive V2 | Kế toán duyệt chi phí, WIP, kỳ |
| BI-11 | M16–18 | Nguồn IoT đã kiểm chứng | View máy và chất lượng dữ liệu | Đối soát nguồn, không ghi trùng |
| BI-12 | M19–21 | Hợp nhất KPI điều hành | Executive V3 pilot | Kiểm thử drill-down và quyền |
| BI-13 | M22–24 | Nghiệm thu, đào tạo, bàn giao | Executive V3 + tài liệu vận hành | Đạt BI-AT01–09 trong phạm vi ký duyệt |

### 9B.13. Kiểm soát phạm vi 150 triệu đồng — không biến thành dự án BI không giới hạn

| Khoản phân bổ đề xuất | GĐ1 (triệu) | GĐ2 (triệu) | GĐ3 (triệu) | Tổng (triệu) |
|---|---:|---:|---:|---:|
| DWH & Dashboard theo Billing V5.1 | 60 | 50 | 40 | 150 |
| Tỷ trọng | 40% | 33,33% | 26,67% | 100% |

Đây là giá trị phân bổ thương mại, không phải chi phí thực hiện đã thẩm định. Không tách giá riêng từng KPI, không tính thêm giá cho mỗi màn hình trong bảng catalogue nếu chưa có quyết định. Hướng kiểm soát đề xuất:

- **Must-have:** nguồn và KPI thiết yếu cho từng giai đoạn; tận dụng báo cáo PERP, mô hình dữ liệu dùng chung, giao diện mẫu tái sử dụng, phân quyền và đối soát.
- **Should-have:** xu hướng lịch sử sâu hơn, bộ lọc, drill-down liên phòng ban khi mapping đủ điều kiện.
- **Later / Change request:** báo cáo đặc thù ngoài danh mục đã chốt, cảnh báo tự động phức tạp, nguồn bên ngoài mới, dự báo AI, hạ tầng/giấy phép BI chưa xác định.

Chốt số lượng view và KPI, nguồn, lịch sử, tần suất, quyền, môi trường, license/hạ tầng, thời gian hỗ trợ và tiêu chí nghiệm thu trước khi giao giá cố định. Nếu estimate vượt ngân sách 150 triệu, ưu tiên thu hẹp phạm vi từng release hoặc trình BOD phương án bổ sung; không âm thầm bỏ kiểm thử, đối soát hoặc bảo mật. Chi phí hạ tầng, vận hành DWH và hỗ trợ sau nghiệm thu cần làm rõ; không mặc định thuộc cơ sở bảo trì 15% phần mềm.

### 9B.14. Executive Action Matrix — những việc cần chốt ngay

| Ưu tiên | Quyết định / hành động | Người chịu trách nhiệm đề xuất | Đầu ra |
|---|---|---|---|
| P0 | Chọn câu hỏi quản trị và 5–8 KPI đầu tiên | Đại diện lãnh đạo Dệt Phú Thọ + Hạnh/Khoa | KPI shortlist, câu hỏi ưu tiên |
| P0 | Xác định nguồn có thể truy cập và đã đối soát | Đội PERP + chủ nghiệp vụ + Data/BI | Source inventory, test data, mapping gap |
| P0 | Chỉ định Data/BI Lead xuyên suốt 24 tháng | Delivery / Ban lãnh đạo PPJ | Đầu mối, kế hoạch nguồn lực |
| P0 | Chốt POC có dashboard thật hoặc mô phỏng được dán nhãn | BA + Data/BI + SME | Demo runbook, evidence pack |
| P0 | Xác nhận đầu ra DWH/BI từng giai đoạn và giá 60/50/40 | Finance + Delivery + BOD | Phê duyệt phân kỳ, scope và chi phí |
| P1 | Thống nhất cơ chế nghiệm thu KPI và phân quyền | Chủ nghiệp vụ + Data/BI + QA | KPI catalogue, test cases, biên bản |
| P1 | Thiết lập lịch review giá trị và xử lý ngoại lệ | Hai bên | Nhật ký hành động, đo baseline và kết quả |


## 10. POC và các điều kiện trước khi khởi động

Không xây prototype tách rời nếu PERP hiện hữu đủ khả năng trình diễn. Sử dụng dữ liệu mẫu được phép, phân biệt chức năng chạy thật, nhập tay và mô phỏng. POC không phải nghiệm thu ERP.

| Kịch bản | Bằng chứng mong muốn |
|---|---|
| Hợp đồng CD30/CD40 và nhiều hợp đồng cùng mã sợi | Quan hệ hợp đồng/mã sợi/OC/lệnh rõ, không đếm trùng |
| Nhập bông, HVI, phối và xuất kiện | Phiếu kho, lô trộn và kiểm tra trùng |
| Planning và sản lượng theo ca | Kế hoạch, phiếu ca và số liệu đối chiếu |
| QC, QR, nhập kho | Truy xuất lô và quy tắc giữ/giải phóng hàng |
| Kế toán, giá thành | Bộ dữ liệu đối chiếu và quy tắc phân bổ |
| HR | Hồ sơ, chấm công và bảng lương mẫu đối chiếu |
| IoT | Thử nghiệm máy đại diện; nếu chưa có, ghi rõ chưa kiểm chứng |
| DWH/Dashboard | Một bộ KPI mẫu từ dữ liệu giao dịch, đối soát nguồn và truy xuất; ghi rõ kết nối thật hay mô phỏng |

Điều kiện chuyển bước: khách hàng xác nhận quy trình và dữ liệu; đội triển khai xác nhận Fit-Gap; Finance xác nhận giá/nguồn lực; các điểm chặn pháp lý, bảo mật và tích hợp được xử lý phù hợp. Các chức năng chưa đạt không được ghi nhận là đã nghiệm thu.

## 11. Đo hiệu quả thực tế — không hứa tỷ lệ tiết kiệm khi chưa đo

| Chỉ tiêu đề xuất | Năm 1 | Năm 2 | Cách đo |
|---|---|---|---|
| Thời gian lập báo cáo tồn kho/kế toán | Lấy baseline và đo sau bàn giao | Theo dõi xu hướng | Thời gian làm báo cáo cùng phạm vi |
| Sai lệch tồn kho | Đối soát kiện/lô | Liên kết sản xuất | Chênh lệch kiểm kê so với sổ |
| Tiến độ sản xuất | Thu thập dữ liệu pilot | Theo dõi kế hoạch – thực tế | Kg thực tế/kế hoạch cùng kỳ |
| Tiêu hao bông | Chuẩn hóa cấp phát | Đối chiếu định mức và thực tế | Kg cấp phát/thu hồi/hao hụt theo lệnh |
| Giá thành | Xác nhận nguồn chi phí | Đối soát giá thành | Chênh lệch với bộ số liệu chuẩn |
| Nhập liệu tay | Xác định thao tác hiện tại | Đo sau IoT | Số phiếu/dữ liệu phải nhập thủ công |
| Giá trị báo cáo quản trị | Dashboard bộ phận, đo thời gian tổng hợp | Dashboard liên phòng ban và tổng thể | Số KPI được duyệt, tỷ lệ khớp nguồn, thời gian cập nhật, mức sử dụng thực tế |

Không đặt tỷ lệ giảm chi phí hoặc tăng năng suất nếu chưa có dữ liệu nền. Nếu khách hàng cần bài toán hoàn vốn, sử dụng lợi ích tiền tệ đã kiểm chứng, chi phí thực tế và lịch phát sinh theo từng năm; tránh tính trùng lợi ích.

## 12. Rủi ro và những quyết định cần phê duyệt

| Vấn đề | Hệ quả | Hướng xử lý |
|---|---|---|
| Phân kỳ giá chưa được BOD duyệt | Không thể phát hành báo giá mới chính thức | Finance/Delivery thẩm định từng phạm vi |
| Dòng tiền GĐ2 | PPJ có thể làm nhiều trước khi thu tiền | Estimate theo tháng và kiểm tra milestone |
| Bảo trì phân kỳ | Thu phí chậm hơn, hỗ trợ sớm hơn | Duyệt mức dịch vụ, chu kỳ thu, cost-to-serve |
| Quyền phần mềm/tích hợp | Rủi ro thương mại và kỹ thuật | Xác nhận quyền, giao diện, trách nhiệm |
| Contract/OC/Yarn SKU | Sai kế hoạch và giá thành | Kiểm thử mô hình dữ liệu trước khi triển khai |
| IoT | Không đọc được dữ liệu máy hoặc phát sinh thiết bị | Khảo sát sớm, thử máy đại diện, fallback |
| HR và kế toán | Sai nghiệp vụ hoặc số liệu | Chạy song song và nghiệm thu theo chuẩn |
| Planning/QC chưa liệt kê riêng trong giá | Tranh chấp phạm vi | Xác nhận có/không và mức chức năng |
| Ngân sách khách hàng chưa rõ | Lịch thanh toán không phù hợp | Xác nhận trần năm 1/năm 2 và thời điểm chi |
| DWH/BI triển khai muộn hoặc KPI không thống nhất | Lãnh đạo không thấy giá trị sớm; báo cáo sai hoặc phải làm lại | Bàn giao cùng module; KPI catalogue, đối soát và kiểm soát phạm vi 150 triệu |
| Phạm vi mở rộng kéo dài | Vượt nguồn lực, trễ tiến độ | Quản lý thay đổi và gate từng giai đoạn |

### Các quyết định cần BOD thông qua

- [ ] Duy trì tổng giá 3.394 triệu và ưu đãi 20% phần mềm cho phương án phân kỳ.
- [ ] Duyệt phân bổ 1.510 / 1.320 / 564 triệu, sau khi có kiểm tra chi phí thực hiện.
- [ ] Duyệt DWH/BI xuyên suốt, phân bổ 60/50/40 triệu, đầu mối và đầu ra mỗi giai đoạn.
- [ ] Duyệt lịch thanh toán, điều kiện giữ giá và chuyển giai đoạn.
- [ ] Duyệt chính sách bảo trì theo nghiệm thu, phương thức thu và phạm vi dịch vụ; nếu không duyệt, giữ baseline cũ.
- [ ] Xác nhận phạm vi Planning, QC, IoT, DWH, phần cứng, hạ tầng, VAT và quyền phần mềm.

## 13. Cách trao đổi với bác Hà — tài liệu hướng khách hàng

> **Phần dưới là nội dung dự thảo sau khi xác nhận phạm vi và được duyệt phương án thương mại.** Không đưa các phân tích biên lợi nhuận, nguồn lực nội bộ, điểm chặn nội bộ hoặc số tiền chưa duyệt thành cam kết.

Kính gửi anh Hà và Ban lãnh đạo Dệt Phú Thọ,

Tiếp nối các trao đổi vừa qua, bên em đề xuất chia quá trình đầu tư và triển khai hệ thống ERP thành ba giai đoạn trong hai năm, để nhà máy có thể chủ động bố trí ngân sách, từng bước làm quen với hệ thống và khai thác các chức năng phù hợp với hoạt động thực tế.

Trong năm đầu tiên, bên em ưu tiên các nghiệp vụ quản trị nền tảng như hợp đồng, mua bán, kho, kế toán, phối bông và nhân sự – tiền lương. Khi các dữ liệu đã được chuẩn hóa, mình có thể bắt đầu mở rộng sang lập kế hoạch và ghi nhận sản lượng tại xưởng, từng bước kết nối hoạt động sản xuất với công tác quản trị.

Ngay từ giai đoạn đầu, bên em sẽ xây dựng nền tảng dữ liệu và từng bước đưa các Dashboard của từng bộ phận vào sử dụng, để Ban lãnh đạo có thể theo dõi tình hình ngay khi các nghiệp vụ được triển khai. Sang năm thứ hai, bên em tập trung hoàn thiện sản xuất, chất lượng, giá thành, kết nối máy móc và mở rộng các Dashboard hiện có thành hệ thống điều hành tổng thể doanh nghiệp. Các chức năng được bàn giao theo từng giai đoạn khi đáp ứng yêu cầu sử dụng, thay vì đợi hoàn thiện toàn bộ hệ thống mới đưa vào vận hành.

Với hướng triển khai này, mục tiêu là giữ được phạm vi giải pháp tổng thể nhưng phân bổ mức đầu tư hợp lý hơn giữa hai năm, đồng thời giúp các bộ phận có thời gian tiếp nhận, làm quen và từng bước hoàn thiện quy trình.

Bên em mong muốn đồng hành cùng nhà máy từ khâu khảo sát, cấu hình, đào tạo đến vận hành; phương án chi tiết sẽ được hai bên cùng thống nhất dựa trên nhu cầu ưu tiên, điều kiện dữ liệu và kế hoạch đầu tư của Dệt Phú Thọ.

### Tin nhắn ngắn có thể gửi trước khi duyệt giá phân kỳ

Dạ anh, bên em đề xuất mình chia thành ba giai đoạn trong hai năm. Năm đầu ưu tiên các nghiệp vụ quản trị, kế toán, kho, phối bông và nhân sự để nhà máy có thể sử dụng sớm; đồng thời bắt đầu triển khai kế hoạch và ghi nhận sản xuất khi dữ liệu đã sẵn sàng. Ngay từ năm đầu, bên em sẽ triển khai các Dashboard theo từng bộ phận để anh và Ban lãnh đạo có thể theo dõi kết quả thực tế. Năm thứ hai mình hoàn thiện quản lý sản xuất, giá thành, kết nối máy móc và từng bước hợp nhất các báo cáo thành Dashboard tổng thể của công ty.

Cách này sẽ giúp công ty mình chủ động hơn về ngân sách, các anh chị cũng có thời gian làm quen với hệ thống và nhìn thấy hiệu quả từng bước. Bên em đang cân đối lại phần chi phí, thời điểm bàn giao và bảo trì tương ứng để thống nhất một phương án phù hợp cho cả hai bên ạ.

## 14. Action plan nội bộ

| Ưu tiên | Việc cần làm | Đầu mối đề xuất | Đầu ra |
|---|---|---|---|
| P0 | Xác nhận ngân sách từng năm và thứ tự ưu tiên với bác Hà | Hạnh + Khoa theo vai trò BA đã ghi nhận | Nhu cầu và giới hạn ngân sách |
| P0 | Tổng hợp kết quả thử nghiệm PERP | Nhóm kế toán, chị Hạnh và đội PERP; phân công chi tiết cần xác nhận | Fit-Gap và readiness |
| P0 | Kiểm tra effort, chi phí, khả năng bàn giao theo GĐ | Delivery Lead/Finance (cần xác nhận người phụ trách) | Chi phí và cash flow nội bộ |
| P0 | Trình phê duyệt giá phân kỳ và bảo trì | Ban lãnh đạo/Finance | Quyết định thương mại |
| P0 | Chốt luồng DWH/BI, KPI và Dashboard bàn giao từng đợt | BA + Data/BI + chủ nghiệp vụ; đầu mối cần xác nhận | KPI catalogue, kế hoạch dữ liệu, phạm vi 60/50/40 triệu |
| P1 | Chuẩn bị POC trên nền tảng hiện hữu | BA + đội PERP + SME | Demo flow, test cases, kết quả đối chiếu |
| P1 | Soạn phương án gửi khách hàng | BA + Commercial | Roadmap, báo giá theo năm, điều kiện |
| P1 | Hoàn thiện hợp đồng khung và SOW từng giai đoạn | Commercial/Legal/Delivery | Phạm vi, nghiệm thu và thanh toán |

## 15. Nguồn và giới hạn

- Tài liệu nền được đọc trực tiếp: `Det_Phu_Tho_ERP_Phuong_An_Dau_Tu_2_Nam_V5.1.md`; V5.2 kế thừa nội dung, mở rộng chương 9B và tóm tắt điều hành.
- Hướng dẫn `huong-dan-su-dung.md` được đối chiếu trực tiếp ở các mục Kế hoạch sợi (12), Phối bông (10), Báo cáo phối bông (10.3c), Sản lượng ca và hiệu suất máy (10.4), Đóng gói và nhập kho sợi (10.5), Truy xuất (10.6). Các KPI bổ sung là đề xuất BA, không tuyên bố tất cả đã có trong PERP.
- Yêu cầu V5.2: chi tiết hóa kế hoạch để lãnh đạo thấy giá trị sớm từ Dashboard bộ phận và tổng hợp. Các mốc 30–60–90 ngày, catalogue, wireframe, test và số liệu giả lập là đề xuất mới; chưa có dữ liệu vận hành thực tế hoặc xác nhận phạm vi chi tiết.

- Trao đổi của bác Hà trong hai ảnh người dùng cung cấp ngày 03/12/2026: chia ba giai đoạn, chọn hai năm, mong được tư vấn thứ tự.
- Chỉ đạo cập nhật V5.1 ngày 03/12/2026: DWH và Dashboard đi xuyên suốt từng module, từng giai đoạn; ưu tiên Dashboard bộ phận rồi hợp nhất thành Dashboard doanh nghiệp.
- Bảng Billing Plan BOD do người dùng cung cấp: giá ERP, phối bông, HR, DWH, dịch vụ, chiết khấu, phí bảo trì năm 2–3.
- Phân tích phương án 24 tháng và Project Re-baseline V4.0 trong hội thoại; cập nhật Demo PERP ngày 01/12/2026. Tài liệu nội bộ được dẫn: https://documents.ppj-international.com/books/perp-ppj-erp/page/02-lo-trinh-cac-phan-he-uu-tien — không xác minh lại trang trong lượt này.
- Không có báo cáo kết quả kiểm thử mới, dữ liệu chi phí thực hiện, ngân sách khách hàng, hợp đồng đã ký hoặc quyết định BOD về phân kỳ/bảo trì mới. Không tái sử dụng 306 ngày công SOW cũ để suy ra lợi nhuận.
- Mọi mốc, phân bổ giá theo giai đoạn, chính sách bảo trì thay thế và tiêu chí kiểm thử trong tài liệu là đề xuất, trừ những giá trị baseline hoặc nội dung trao đổi được xác nhận rõ.

**Kết luận:** Khách hàng không chỉ cần chia nhỏ khoản thanh toán mà cần thấy được từng bước đầu tư sẽ mang lại năng lực quản trị gì. Phương án 24 tháng nên giữ giá trị giải pháp tổng thể, đưa chức năng đủ điều kiện vào sử dụng sớm, bàn giao DWH/Dashboard cùng nghiệp vụ và bảo đảm phí bảo trì tương ứng với phạm vi bàn giao. Chốt lại ngân sách, nguồn lực, giá phân kỳ và bảo trì trước khi cam kết chính thức.
