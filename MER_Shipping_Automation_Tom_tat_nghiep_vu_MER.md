---
title: "Tự động hóa theo dõi đơn hàng và xuất hàng – Merchandise"
project: MER_Shipping_Operations_Automation
version: "1.0"
date: 2026-12-02
status: Đang khảo sát nghiệp vụ
audience: Merchandise, XNK, IT
tags: [PPJ, MER, shipping, automation]
---

# TỰ ĐỘNG HÓA THEO DÕI ĐƠN HÀNG VÀ XUẤT HÀNG

**Đối tượng:** Team Merchandise (MER) và Xuất nhập khẩu (XNK) – PPJ Group  
**Cập nhật:** 02/12/2026  
**Trạng thái:** Đang khảo sát và xác nhận dữ liệu, chưa đưa vào sử dụng.

## 1. Mục đích

Hỗ trợ MER giảm thời gian kiểm tra file kế hoạch, nhắc lịch và gửi email thủ công; giúp XNK nhận chứng từ, kế hoạch xuất hàng đúng thời điểm, đồng thời phát hiện sớm nguy cơ thiếu nguyên phụ liệu (NPL).

Giải pháp dự kiến sử dụng công cụ tự động hóa n8n để đọc file Excel, theo dõi thư mục và gửi email theo các điều kiện đã thống nhất với MER. Team vẫn có thể duy trì cách làm việc hiện tại; chưa cần chuyển sang phần mềm quản lý đơn hàng mới. AI chỉ sử dụng khi cần nhận diện chứng từ khó phân biệt bằng quy tắc thông thường.

## 2. Bốn chức năng dự kiến

| Chức năng | Khi nào thực hiện? | Kết quả MER/XNK nhận được |
|---|---|---|
| 01. Gửi Packing List thực xuất | Khi có PL mới, hoàn chỉnh trong thư mục quy định | XNK nhận email đính kèm PL gốc |
| 02. Nhắc lịch xuất hàng | Trước ngày xuất 5–7 ngày | MER nhận danh sách đơn hàng sắp xuất |
| 03. Cảnh báo NPL chưa đủ | Trước ngày đồng bộ 7 ngày | Người phụ trách nhận thông tin thiếu NPL hoặc yêu cầu xác nhận |
| 04. Gửi kế hoạch xuất hàng | Theo lịch hằng tháng | XNK nhận Shipping Plan đúng kỳ |

### 01 – Tự động gửi Packing List thực xuất

MER lưu PL thực xuất vào thư mục đã thống nhất. Hệ thống phát hiện file mới, kiểm tra file hoàn chỉnh, đúng loại chứng từ và chưa gửi trước đó, sau đó gửi email đính kèm cho XNK.

Đề xuất sử dụng một thư mục riêng dành cho PL đã sẵn sàng gửi để tránh nhầm với PL dự kiến. File điều chỉnh, chứng từ chưa rõ trạng thái hoặc không xác định được người nhận sẽ được xử lý theo quy định MER xác nhận. Hệ thống lưu lịch sử gửi để dễ kiểm tra lại.

**Cần MER cung cấp:** mẫu PL thực xuất, PL dự kiến, PL điều chỉnh, thư mục lưu file, mẫu email và danh sách người nhận.

### 02 – Nhắc ngày xuất hàng trước 5–7 ngày

Hằng ngày, hệ thống đọc file KH theo dõi đơn hàng, kiểm tra các đơn sắp xuất và tổng hợp email nhắc cho từng MER phụ trách. Đề xuất nhắc ở mốc trước 7 ngày và 5 ngày; chỉ theo dõi đơn còn hiệu lực, chưa xuất hoàn tất.

Trong file ZARA hiện có nhiều loại ngày xuất: PPJ Ship Date (cột W), System Ship Date (X), ZARA Ship Date (Y) và Actual Ship Date (Z). Đề xuất dùng ngày PPJ Ship Date để nhắc nội bộ, nhưng cần MER xác nhận.

**Ví dụ:** PO 65401-D, mã hàng 4470/402, có PPJ Ship Date là 05/01/2027. Nếu dùng ngày lịch và nhắc hai lần, hệ thống sẽ nhắc vào 29/12/2026 và 31/12/2026, với điều kiện đơn vẫn cần theo dõi.

### 03 – Cảnh báo NPL chưa về đủ trước ngày đồng bộ 7 ngày

Hệ thống kiểm tra ngày đồng bộ và tình trạng NPL. Nếu sắp đến hạn mà NPL chưa đủ, email cảnh báo sẽ nêu mã hàng, Lot/PO, ngày đồng bộ, NPL còn thiếu và ngày dự kiến về nếu có thông tin.

Cần phân biệt ba tình trạng:

- **Đã đủ:** không cảnh báo thiếu.
- **Chưa đủ:** cảnh báo để MER và bộ phận liên quan xử lý.
- **Chưa có thông tin:** yêu cầu cập nhật hoặc xác nhận; không tự kết luận NPL thiếu hay đủ.

**Ví dụ:** Mã hàng 4470/402 có Material Input Date là 03/12/2026. Nếu đây là ngày đồng bộ, mốc cảnh báo trước 7 ngày là 26/11/2026. Tuy nhiên, file hiện chỉ có thông tin nhu cầu và ngày hàng về kho chưa rõ là dự kiến hay thực tế, nên chưa thể kết luận NPL đã đủ.

### 04 – Gửi Shipping Plan cho XNK hằng tháng

Đề xuất hai cách thực hiện, tùy quy trình MER:

1. MER hoàn tất Shipping Plan như hiện nay, hệ thống tự gửi file đã xác nhận theo lịch.
2. Hệ thống tổng hợp từ file KH theo dõi đơn hàng, tạo Shipping Plan theo mẫu hiện tại để MER kiểm tra trước khi gửi XNK.

Ưu tiên cách 1 nếu MER đã có sẵn file kế hoạch chuẩn. Cách 2 giúp giảm thêm thao tác tổng hợp, nhưng cần thống nhất cách lấy ngày xuất, số lượng, Lot, mã hàng và các thông tin XNK cần nhận. Bản điều chỉnh sau khi gửi sẽ thực hiện theo quy định được xác nhận.

## 3. Dữ liệu MER đã cung cấp và kết quả kiểm tra ban đầu

| File | Mục đích sử dụng |
|---|---|
| `ZARA production schedule - 2025-2026.xlsx` | Theo dõi đơn hàng, ngày xuất và NPL (mục 2–3) |
| `ZARA -SHIPPING PLANNED 2026.xlsx` | Mẫu Shipping Plan gửi XNK (mục 4) |

IT đã có cơ sở để phân tích dữ liệu ZARA, với một số điểm cần MER xác nhận:

- **Ngày xuất:** file theo dõi có 20 dòng PO, đầy đủ các ngày xuất kế hoạch W/X/Y, nhưng cột Actual Ship Date đang trống cả 20 dòng. Chưa thể tự xác định đơn nào đã xuất hoàn tất; dòng ẩn cũng chưa chắc là đơn đã hoàn thành.
- **NPL:** sheet `dat hang` có nhu cầu vải, vải lót, keo và ngày hàng về kho. Chưa có đủ thông tin thực nhận để kết luận NPL của mã hàng hiện tại đã đủ.
- **Shipping Plan:** 14/20 dòng PO trong file theo dõi có mã PO tương ứng ở file Shipping Plan; một số thông tin Lot, số lượng và Style chưa đồng nhất. Hai file có thể khác thời điểm cập nhật hoặc phạm vi đơn hàng; chưa kết luận là lỗi. Form Shipping Plan cũng cần kiểm tra lại phạm vi lọc và tính tổng trước khi tự động tạo báo cáo.
- **Packing List:** chưa có mẫu chứng từ để kiểm tra cách nhận diện PL thực xuất.

Kết quả trên phản ánh hai bản Excel được cung cấp, không phải tình trạng đơn hàng theo thời gian thực. IT chưa sửa file gốc hoặc tính lại công thức Excel.

## 4. Các nội dung cần MER xác nhận

| STT | Nội dung trao đổi | Phản hồi MER |
|---|---|---|
| 1 | PL thực xuất được lưu ở đâu? Làm sao phân biệt với PL dự kiến? | |
| 2 | Ai nhận email PL? PL điều chỉnh có cần xác nhận trước khi gửi lại? | |
| 3 | Ngày dùng để nhắc xuất hàng là cột W, X hay Y? Nhắc một lần hay hai lần, theo ngày lịch hay ngày làm việc? | |
| 4 | Làm sao biết đơn đã xuất hết, xuất một phần hoặc hủy? Các dòng ẩn có ý nghĩa gì? | |
| 5 | Material Input Date (Q) có phải ngày đồng bộ không? Ngày hàng về kho (AO) là dự kiến hay thực tế? | |
| 6 | MER dựa vào đâu để xác nhận NPL đã về đủ? Có file/hệ thống theo dõi NPL thực nhận theo Lot không? | |
| 7 | Khi thiếu NPL, ai cần nhận cảnh báo? Có cần nhắc lại đến khi đủ không? | |
| 8 | Shipping Plan nên gửi nguyên file đã lập hay tự tổng hợp? Lọc theo ngày nào và gửi vào ngày nào hằng tháng? | |
| 9 | Nếu hai file khác Lot, Qty, Style hoặc ngày xuất thì lấy nguồn nào làm chuẩn? Ai xác nhận từng đợt xuất khi trùng PO? | |
| 10 | XNK cần nhận những trường nào, có cần thông tin FOB/giá trị không? Ai duyệt kế hoạch và bản điều chỉnh? | |

## 5. Cách phối hợp và bước tiếp theo

| Bộ phận | Công việc dự kiến |
|---|---|
| MER | Cung cấp file mẫu, cập nhật thông tin đơn hàng/NPL, xác nhận các quy tắc nghiệp vụ và kiểm tra kết quả chạy thử. |
| XNK | Xác nhận người nhận, mẫu thông tin cần thiết và lịch nhận Shipping Plan. |
| IT | Kiểm tra nguồn dữ liệu, cấu hình n8n, chống gửi trùng, tạo thông báo thử và phối hợp xử lý ngoại lệ. |

Trước mắt, đề xuất thử chức năng nhắc lịch xuất hàng với dữ liệu ZARA sau khi thống nhất ngày xuất và trạng thái đơn. Tiếp theo thử gửi hoặc tạo Shipping Plan; chức năng PL và cảnh báo NPL sẽ được hoàn thiện khi có đủ dữ liệu tương ứng. Trong giai đoạn thử nghiệm, chỉ tạo email/báo cáo mẫu hoặc gửi đến địa chỉ thử nghiệm được duyệt; chưa tự gửi chứng từ nghiệp vụ.

**Kết quả mong đợi:** MER giảm thao tác kiểm tra, tổng hợp và gửi email lặp lại; XNK nhận thông tin đúng kỳ; các đơn sắp xuất và nguy cơ thiếu NPL được phát hiện sớm. Khi phát sinh dữ liệu bất thường, hệ thống thông báo để người phụ trách kiểm tra thay vì tự sửa hoặc suy đoán.

---
*Tài liệu tóm tắt nghiệp vụ để MER lưu trữ và trao đổi với IT. Các phương án, mốc nhắc cụ thể và quy tắc gửi email nêu trên là đề xuất, chưa được xác nhận triển khai. Tham chiếu tài liệu dự án `MER_Shipping_Operations_Automation_v1.0.md` và bản phân tích `MER_Shipping_Automation_ZARA_Data_Discovery_20261202.md`.*
