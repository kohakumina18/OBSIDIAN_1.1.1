---
title: "PPJ × Avery Dennison — PLHT Order Automation & B2B Integration"
project_id: "PPJ_AVERY_ORDER_AUTOMATION"
version: "0.1"
date: 2026-12-02
status: "DRAFT — Business Discovery / Requirements Validation"
owner: "PPJ IT / AI & Automation (proposed)"
tags: [PPJ, commerce, Avery-Dennison, WFX, PLHT, CMS, SOW, automation, integration]
---

# STATEMENT OF WORK (SOW)
## PPJ × Avery Dennison — PLHT Order Automation & B2B Integration

> **Mục tiêu:** Chuẩn hóa dữ liệu yêu cầu đặt phụ liệu hoàn tất (PLHT), tự động chuẩn bị hồ sơ đặt hàng gửi Avery Dennison (AD), tiến tới kết nối hai chiều WFX ↔ AD để hạn chế thao tác nhập lại và kiểm soát xuyên suốt vòng đời đơn hàng.
>
> **Trạng thái:** Khảo sát / xác nhận nghiệp vụ. Chưa xác nhận quyền truy cập API, phương thức đặt hàng chính thức, quy tắc tính số lượng PLHT hoặc template dành riêng cho Matchbook/RFID Hangtag. SOW này là đề xuất phạm vi, không phải cam kết triển khai, báo giá hoặc nghiệm thu.

## 1. Executive Summary

Dự án xuất phát từ nhu cầu giảm việc nhân viên PPJ nhập cùng một bộ thông tin đặt hàng nhiều lần giữa WFX, Excel/email và hệ thống Avery. Qua mẫu thực tế, bài toán không chỉ là chuyển PO giữa hai hệ thống: dữ liệu phục vụ đặt PLHT hiện nằm rải rác trong yêu cầu MER, CMS theo PID/size/DPCI, thông tin OC/Indent, nội dung in theo loại phụ liệu và mẫu order form của AD.

Trước khi tích hợp API, cần chuẩn hóa đối tượng **Order Request**: kết hợp các nguồn, xác định dòng đặt hàng và quantity hợp lệ, bổ sung nội dung in, đối chiếu PO với OC/Indent, kiểm tra tính đầy đủ và tạo đúng hồ sơ gửi nhà cung cấp. Đây là lớp xử lý nghiệp vụ có thể dùng chung cho Excel, EDI hoặc API về sau.

Đề xuất hai phạm vi chính:

| Workstream | Mục tiêu | Điều kiện triển khai | Trạng thái |
|---|---|---|---|
| WS1 — Order Preparation Automation | CMS + yêu cầu MER + PO/metadata đã xác nhận → draft order package đúng template | Xác nhận quantity, allocation, product-specific template và quy tắc đặt hàng | Có dữ liệu khảo sát; chưa đủ để tạo đơn chính thức |
| WS2 — WFX–AD B2B Integration | Chuyển PO đủ điều kiện sang AD, nhận acknowledgement và mã tham chiếu | WFX và AD xác nhận phương thức tích hợp, quyền, schema, môi trường test | Discovery; chưa xác nhận API/EDI |

Không cần đợi tích hợp API để bắt đầu xây parser, validation, mapping và review workflow. Tuy nhiên không tự động phát hành PO thật khi chưa có phê duyệt và quy tắc chính thức.

## 2. Evidence Register & giới hạn dữ liệu

| ID | Nguồn | Nội dung sử dụng | Mức độ xác minh |
|---|---|---|---|
| SRC-01 | Ảnh email yêu cầu đặt PLHT người dùng cung cấp | Season, Factory, Dept, PID, LOT, Wash Name, OC, Indent, Program, ngày đồng bộ, Matchbook, RFID Hangtag và nội dung in | OBSERVED — đọc từ ảnh; chưa xác minh với người gửi |
| SRC-02 | `KLG3MM & L03XPL - CMS.xlsx`, `Sheet1` | Hai block CMS, dữ liệu sản phẩm theo size, DPCI, TCIN, UPC, quantity và phân bổ LOT/CPOF/PDC | OBSERVED — kiểm tra cell, giá trị và công thức lưu trong file; đối chiếu số học |
| SRC-03 | `Worksheet 1 in AVERY-PO 2026.xlsx` | `Note`, `standard label order form`, `LOV` (ẩn); form AD, ví dụ đã điền, formula và validation | OBSERVED — kiểm tra cấu trúc Excel; chưa xác nhận form mới nhất/đúng sản phẩm |
| SRC-04 | Trao đổi dự án PPJ–AD trước đó | Mong muốn liên kết đặt hàng WFX ↔ AD, giảm nhập lại, khảo sát API/EDI | USER-CONFIRMED OBJECTIVE — không phải xác nhận kỹ thuật |

**Quy ước:** OBSERVED = nhìn thấy trong nguồn; DERIVED = tính toán từ nguồn; PROPOSED = thiết kế/giải pháp đề xuất; OPEN = cần xác nhận; APPROVED = chỉ dùng khi business/vendor phê duyệt. Không có API endpoint, WFX table, WFX field hoặc AD credential nào được xác minh trong bộ hồ sơ này.

**Cảnh báo phạm vi nguồn:** File CMS và email cùng đề cập KLG3MM/L03XPL, nhưng file form AD là ví dụ PO khác (MR865X, C326, CARE). Không coi ba nguồn là một bộ PO hoàn chỉnh đã đối chiếu. Không dùng dữ liệu của MR865X làm mặc định cho hai PID mới.

## 3. Business Context & problem statement

### 3.1 Nhu cầu nghiệp vụ

PPJ cần đặt các loại PLHT phục vụ sản xuất hàng may mặc cho khách hàng Target. Yêu cầu đặt hàng không chỉ có mã phụ liệu và số lượng; còn phải đảm bảo đúng PID, wash, size, thông tin nhận diện bán lẻ và nội dung in mà brand quy định. Một yêu cầu MER có thể liên quan nhiều OC/Indent, nhiều size và nhiều loại phụ liệu.

Câu hỏi cốt lõi:

> Làm thế nào để từ thông tin đã có ở MER/CMS và WFX, PPJ tạo được hồ sơ đặt PLHT chính xác, có thể kiểm tra và gửi AD mà không phải nhập lại toàn bộ dữ liệu; đồng thời liên kết được đơn đã gửi với PO và phản hồi của AD?

### 3.2 Pain points cần khảo sát định lượng

| Pain point | Tác động có thể xảy ra | Evidence / trạng thái |
|---|---|---|
| Dữ liệu phân tán giữa yêu cầu MER, CMS, PO và form vendor | Mất thời gian tổng hợp và copy/paste | Nguồn mẫu thể hiện dữ liệu phân tán; thời gian thao tác chưa đo |
| Nhiều quantity version và LOT allocation | Đặt thiếu/thừa, tính hai lần một nhóm LOT | Quan sát trực tiếp trong CMS |
| Mã định danh có zero đầu, size 00 khác 0 | Sai DPCI, size, nội dung in | Quan sát trực tiếp |
| Một PID có nhiều OC/Dept/Indent | Gán nhầm order, mất lineage | Quan sát trực tiếp từ email |
| Template phụ thuộc loại PLHT | Đưa sai trường, sai nội dung in hoặc AD từ chối | Email và form mẫu khác loại |
| Không rõ trạng thái sau khi chuyển đơn | Nguy cơ đặt lặp hoặc bỏ sót | Rủi ro thiết kế; quy trình thực tế cần khảo sát |
| Dữ liệu WFX/AD chưa được xác minh | Không thể cam kết API-to-API | OPEN |

### 3.3 Business outcomes

- Nhập dữ liệu một lần ở nguồn được phân quyền; tái sử dụng qua các bước đặt hàng.
- Tạo bộ order draft chuẩn từ nhiều nguồn; hiển thị rõ giá trị nào lấy trực tiếp, tính toán, nhập tay hay chưa có.
- Kiểm soát quantity, label content, mapping, deadline và order duplication trước khi phát hành.
- Truy vết Request → CMS version → OC/Indent → WFX PO → AD Order/reference.
- Giảm lead time xử lý hành chính và lỗi đặt phụ liệu; không tuyên bố ROI khi chưa đo baseline.

## 4. Phân tích yêu cầu đặt PLHT (SRC-01)

### 4.1 Thông tin chung quan sát từ email

Email mở đầu: “Chị gửi thông tin đặt PLHT như bên dưới, em kiểm tra & đặt hàng giúp chị nhé.” Người nhận được gọi là Hạnh. Chưa xác định vai trò chính thức hoặc quyền duyệt của người này.

| Field | Giá trị |
|---|---|
| Season | C227 |
| Factory | PPLA |
| Set date | 6.1 (giữ nguyên; ý nghĩa và định dạng ngày chưa xác nhận) |
| LOT | 2 |
| Program | A-Line Short |
| Ngày đồng bộ PLHT | 11-Dec (không thể hiện năm trong ảnh) |
| Loại PLHT yêu cầu | MATCHBOOK; RFID HANGTAG |

### 4.2 Order request lines

| Ref | Dept | PID | Wash Name | OC (nguyên văn) | Indent |
|---|---|---|---|---|---|
| R01 | D14 | KLG3MM | UTPPJSPRING27_40 | PPJ/TARGET/26/164.2->8 | PPJHQ-192567 |
| R02 | D21 | KLG3MM | UTPPJSPRING27_40 | PPJ/TARGET/26/165.2 | PPJHQ-192573 |
| R03 | D14 | L03XPL | UTPPJSPRING27_70 | PPJ/TARGET/26/166.2->9 | PPJHQ-192574 |
| R04 | D21 | L03XPL | UTPPJSPRING27_70 | PPJ/TARGET/26/167.2 | PPJHQ-192575 |

**OPEN:** Ký hiệu `->8`, `->9` chưa được giải nghĩa; không tự mở rộng thành danh sách OC. Các ô Program/ngày đồng bộ/nội dung phụ liệu được hiển thị chung trong ảnh; phạm vi kế thừa cho từng row phải được xác nhận. Bốn dòng request không đồng nghĩa bốn PO hoặc tám PO. Cũng không được sao chép toàn bộ quantity một PID sang cả D14 và D21.

### 4.3 Product-specific instructions

| Thuộc tính | MATCHBOOK | RFID HANGTAG |
|---|---|---|
| AD product code | UT27_06A02 | UT27_50A01 |
| FRD | 06/10/26 | 06/10/26 |
| Product variant | FULL SIZE | without string; FULL SIZE |
| Nội dung bổ sung | full size: inseam 5 | 20% Recycle cotton |
| Size/retail | Numeric Size as per garment | SIZE 2->16: RETAIL $28.00; các size còn lại: BLANK RETAIL |

MATCHBOOK copy (giữ nguyên nội dung trong email):

1. Copy 1: A-Line Shorts
2. Copy 2: High rise
3. Copy 3: Slim Hip, Relaxed Leg
4. Copy 4: Numeric Size as per garment
5. Copy 5: refer to TPP
6. Copy 6: Comfort Stretch

**Business interpretation cần duyệt:** Copy 4 phụ thuộc size; Copy 5 yêu cầu TPP nhưng chưa có tài liệu/giá trị. `inseam 5` chưa xác nhận đơn vị hoặc format AD. `20% Recycle cotton` phải giữ nguyên tới khi MER/brand duyệt nội dung in; không tự sửa chính tả hoặc suy diễn thành fiber composition. FRD chưa xác nhận ngày/tháng, ý nghĩa hoặc tương quan với order/ship date. Chỉ blank retail trên size không thuộc nhóm có retail; không bỏ dòng size hoặc đặt retail = 0.

## 5. Phân tích CMS input (SRC-02)

### 5.1 Workbook inventory

File có một sheet `Sheet1`, hai block dữ liệu; không phải bảng flat liên tục. Có hàng tiêu đề, metadata LOT/CPOF/PDC, tổng và khoảng trống. Parser phải nhận diện block và không đọc nhầm header/tổng/tham số ở phía trên thành dòng hàng.

| Attribute | Block 1 | Block 2 |
|---|---|---|
| Block heading | A9: CMS 20000011922_PID-KLG3MM_AD188 | A42: CMS 20000011924_PID-L03XPL_AD189 |
| CMS ID | 20000011922 | 20000011924 |
| PID | KLG3MM | L03XPL |
| GMS Style | 014-19-35-AD188 | 014-19-35-AD189 |
| Header row | 10 | 43 |
| Detail rows | 11–28 | 44–61 |
| Total row | 29 | 62 |
| Wash Name (O) | UTPPJSPRING27_40 (có khoảng trắng cuối ở file) | UTPPJSPRING27_70 |
| Color in CMS/PO | Blue | Blue |
| Color in Hangtag | Light wash | Medium Wash |
| Factory | PPLA | PPLA |
| DPCI | 014196427–014196444 | 014196391–014196408 |
| Size list | 00, 0, 2, 4, 6, 8, 10, 12, 14, 16, 17, 18, 20, 22, 24, 26, 28, 30 | Cùng 18 size |
| Retail (R) | 28 ở toàn bộ detail rows | 28 ở toàn bộ detail rows |
| Detail rows / distinct DPCI / distinct UPC | 18 / 18 / 18 | 18 / 18 / 18 |

Tổng cộng 36 dòng chi tiết. Cả hai block có Dept `014`, Class `19`, Sub `35`; email lại có D14 và D21. Vì vậy không dùng Dept từ CMS làm khóa duy nhất để phân bổ quantity cho bốn dòng email. `Ven Style` của L03XPL chứa chuỗi `L03XPL_UTPPJSRING27_70` trong khi cột Wash Name là `UTPPJSPRING27_70`: giữ raw value, flag khác biệt; dùng mapping được business xác nhận, không sửa nguồn silently.

### 5.2 Data dictionary — source columns

| Column | Field nguyên bản | Vai trò / xử lý đề xuất |
|---|---|---|
| A | Description | Mô tả dòng sản phẩm; không thay thế mã định danh |
| B | Dept | Chuỗi 3 chữ số, bảo toàn 0 đầu |
| C | Cl | Class, chuỗi 2 chữ số |
| D | Sub | Subclass; không đưa vào công thức DPCI của form |
| E | Item # | Chuỗi 4 chữ số |
| F | DPCI | Mã 9 chữ số, có ô công thức và ô giá trị |
| G | DPCI | Dạng có dấu gạch, ví dụ 014-19-6427; dùng để cross-check |
| H | TCIN | Định danh sản phẩm Target; lưu text |
| I | UPC | Barcode identifier; lưu text, kiểm tra format theo AD |
| J | Item Type | EXTI / XOVR trong mẫu; ý nghĩa cần xác minh |
| K | Ven Style | Vendor style; không tách chuỗi theo giả định duy nhất |
| L | GMS Style | Style reference |
| M | GMS Color in CMS/PO | Màu trong CMS/PO |
| N | Color in Hangtag | Màu hiển thị theo hangtag |
| O | Wash Name | Wash reference, normalize whitespace để matching |
| P | Factory | PPLA; không phải Target VMM Factory ID |
| Q | Presentation Actual | Folded/Ecom hoặc Hanging trong mẫu |
| R | Retail | Giá trị 28; retail print rule vẫn lấy từ yêu cầu MER đã duyệt |
| S | Size | Text/enumeration; 00 và 0 là hai size khác nhau |
| T | PCMS on PCN/APEX | Quantity candidate; cần xác định authority |
| U | CMS | Quantity candidate |
| V | CMS 11.09 | Quantity candidate; tên header không chứng minh phiên bản được duyệt |
| W | +/- PCMS/CMS | Trong mẫu đối chiếu T−U; không phải số lượng đặt |
| X | Case pack | Ví dụ 18/18, 18/1; không mặc định là pack AD |
| Y | OTB wk/ Total unit OTB wk | Tổng allocation tương ứng với V trong mẫu |
| Z trở đi | LOT/CPOF/PDC & allocation | Wide matrix, các cột nhóm khác nhau giữa hai block; parse theo block/header |

### 5.3 Quantity reconciliation (DERIVED)

Số liệu dưới đây được cộng lại từ các dòng detail và so sánh với total row lưu trong workbook; không phải số lượng đặt PLHT được phê duyệt.

| PID | PCMS (T) | CMS (U) | CMS 11.09 (V) | OTB total (Y) | V − U | V − T |
|---|---:|---:|---:|---:|---:|---:|
| KLG3MM | 50,105 | 50,166 | 50,177 | 50,177 | +11 | +72 |
| L03XPL | 59,016 | 59,094 | 59,016 | 59,016 | −78 | 0 |
| **Total** | **109,121** | **109,260** | **109,193** | **109,193** | **−67** | **+72** |

Và W là T−U: −61 và −78 tương ứng (tổng −139; số thập phân rất nhỏ trong một số ô là floating-point representation). Không dùng W để tự động điều chỉnh quantity đặt hàng.

### 5.4 LOT allocation — tránh cộng hai nhóm

| PID | Nhóm allocation A quan sát | Tổng | Nhóm allocation B quan sát | Tổng |
|---|---|---:|---|---:|
| KLG3MM | Z:AF | 50,177 (= V) | Z + AH:AM | 50,166 (= U) |
| L03XPL | Z:AG | 59,016 (= V) | Z:AE + AI:AJ | 59,094 (= U) |

Cả hai nhóm có cột dùng chung hoặc CPOF/LOT lặp lại. Đây là **hai cách phân bổ ứng viên khớp các quantity version khác nhau**, không đủ bằng chứng để khẳng định nhóm nào là lịch chính thức. Không cộng cả hai nhóm; không gộp chỉ theo CPOF hoặc LOT. Ví dụ KLG3MM size 2 có V=4,717 và U=4,752; phân bổ Z:AF cộng ra 4,717, nhóm Z+AH:AM cộng ra 4,752. Cần chọn version một cách nhất quán.

Metadata:

- Block 1: CPOF row 5, LOT row 6, PDC row 9, nhóm detail Z:AF và AH:AM (Z dùng chung trong phép đối chiếu).
- Block 2: CPOF row 38, LOT row 39, PDC row 42, nhóm detail Z:AG và AI:AJ (Z:AE dùng chung trong phép đối chiếu).
- Comment Y9/Y42 giải thích PDC = Projected DC Availability. Các ngày PDC lưu trong Excel trải từ 10/04/2027 tới 03/07/2027 (theo date serial). Không phải mặc định ngày giao PLHT hoặc ship date của AD.
- Hai hàng PO/SW (7–8 và 40–41, từ Y sang phần LOT matrix) không cung cấp mapping PO/SW đầy đủ trong mẫu. Không có bridge LOT/CPOF ↔ OC/Indent đã xác nhận.

### 5.5 Size/retail test vector

Giả sử chỉ để kiểm thử draft rằng dùng V, toàn bộ size, không phân bổ OC, không buffer và chưa nhân định mức PLHT:

| PID | Qty garment candidate V | Size 2,4,6,8,10,12,14,16 | Các size còn lại |
|---|---:|---:|---:|
| KLG3MM | 50,177 | 49,025 | 1,152 |
| L03XPL | 59,016 | 56,046 | 2,970 |
| Total | 109,193 | 105,071 | 4,122 |

Đây là **test vector**, không phải order quantity. Retail print $28.00 áp dụng cho nhóm size được xác nhận thuộc 2–16; blank cho nhóm còn lại. File CMS ghi retail 28 cho mọi size, nên copy nguyên cột R vào output sẽ sai với yêu cầu RFID. Các size ngoài 2–16 vẫn có thể cần hangtag/matchbook theo FULL SIZE. Không nhân 109,193 với số loại phụ liệu để tạo PO khi chưa xác nhận định mức, scope và allocation.

## 6. Phân tích AD order form (SRC-03)

### 6.1 Workbook inventory & template gap

Workbook gồm:

- `Note`: hướng dẫn đặt Woven/Printed/Heat Transfer Label, DPCI, factory ID, các điều kiện wash test và care instruction.
- `standard label order form`: tiêu đề `TARGET WOVEN / PRINTED / HEAT TRANSFER LABEL ORDER FORM`; có header order, loại label, Part I DPCI/size/qty, Part II variable printing information.
- `LOV` (hidden): danh mục FM PROMPT / NEW DESIGN CARD FIELD NAME dùng cho dropdown.

Mẫu có dòng `updated on: 2022.05.26`. Đây là ngày ghi trên form, không xác nhận AD vẫn sử dụng đúng phiên bản này. Form có ví dụ khác: PID MR865X, Target Dept D14, care label TA05_05A1T-9N, Total Order Qty 15,955 ở L21, E25 = No, Part I chưa có detail và N47 = 0. Không sử dụng giá trị có sẵn đó cho request KLG3MM/L03XPL.

**Blocker P0:** Email yêu cầu UT27_06A02 (Matchbook) và UT27_50A01 (RFID Hangtag), nhưng workbook cung cấp chỉ thể hiện main/COO/care label form. Cần AD xác nhận đúng template hoặc input schema cho hai mã này, và có chấp nhận cùng form/một file/một order nhiều loại không. Không map Matchbook sang MAIN LABEL hoặc RFID sang CARE LABEL chỉ vì có ô trống.

### 6.2 Target field inventory (form đã cung cấp)

Các tọa độ là cell/range quan sát trong `standard label order form`; chỉ áp dụng khi vendor xác nhận template này phù hợp với loại đơn đang xử lý.

| Field | Cell/range | Nguồn dự kiến | Trạng thái |
|---|---|---|---|
| P.O.# | B6 | WFX PO number / reference theo quy tắc duyệt | OPEN — chưa có PO mới |
| Target Dept /Class# | I6 | MER / WFX / master; đối chiếu CMS | OPEN — D14/D21 vs 014/19 |
| PID/STYLE | M6 | Email PID; đối chiếu CMS block | DIRECT + validate |
| Order Date | B7 | Ngày phát hành được duyệt | OPEN rule |
| Ship Date | I7 | Ngày yêu cầu giao theo quy tắc AD | OPEN; mẫu có công thức B7+10, không mặc định SLA |
| Ship To | B8, A9:A11, B12:B14 | Approved ship-to master | OPEN |
| Bill To | I8, H9:H11, I12:I14 | Approved bill-to master | OPEN |
| Special Shipping Instruction | C15:N15 | MER/PUR approved instructions | CONDITIONAL |
| AD wash test report# | I17:J17 (vùng trống cạnh hướng dẫn) | Approved HTL test ref; vị trí cần AD kiểm tra | CONDITIONAL |
| Main/COO/Care Label Code | C19, C20, C21 | AD product mapping đúng loại | OPEN |
| Label color | G19, G20, G21 | Approved label specification | OPEN |
| Total Order Qty | L19:L21 | Quantity calculation theo từng label | DERIVED sau khi rule approved |
| Your order with DPCI? | E25 | AD/business configuration Yes/No | OPEN per product |
| Dept, Class, Item | A27:A46, C27:C46, E27:E46 | CMS B,C,E | DIRECT nếu E25=Yes và scope được duyệt |
| DPCI | G27:G46 | Công thức từ Dept+Class+Item; cross-check CMS F/G | DERIVED |
| TCIN (optional) | L27:L46 | CMS H | DIRECT conditional |
| Size | M27:M46 | CMS S | DIRECT text |
| QTY | N27:N46 | Approved order qty theo size | DERIVED / OPEN rule |
| Total | N47 | SUM(N27:N46) | DERIVED |
| RN# (fixed), VN, Country of Origin | A52,C52,E52 | Approved product/brand master | OPEN — mẫu có 17730,1126365,VIETNAM |
| FIT NAME | I52 | Approved printing specs | CONDITIONAL |
| Factory ID | A55 | Target VMM Factory master | OPEN |
| Date of manufacturing | C55 | Approved date code | OPEN — format theo AD/product |
| Variable field selection | E54, I54 | LOV dropdown | CONDITIONAL |
| Variable field values | E55, I55 | Approved variable data | CONDITIONAL |
| Care instructions | A57:F61, A62:F67 | Approved care instruction, ngôn ngữ theo loại | OPEN |
| Fiber content | G57:N61 | Approved fiber composition | OPEN |

Form có 20 dòng detail (27–46) và total row 47. Một block CMS có 18 size, vừa vùng detail nếu đúng một dòng/size, nhưng hai block có 36 dòng; không tự chèn dòng, gộp hoặc tách file khi chưa xác nhận quy tắc. Part II ghi thông tin phải giống nhau cho mọi size của care label. Không áp dụng quy tắc này cho RFID/Matchbook khi chưa có xác nhận.

### 6.3 Rules đọc từ `Note` và validation trong form

| ID | Rule nguồn | Áp dụng |
|---|---|---|
| AD-N01 | Complete DPCI information gồm Retailer Target, DPCI, Target VMM Factory ID, Manufacturing Date Code; final layout subject to artwork/sample approval | Theo phạm vi DPCI của form |
| AD-N02 | DPCI = Dept 3 digits + Class 2 digits + Item 4 digits; 9 digits, không có khoảng trắng; giữ zero đầu | DPCI data quality |
| AD-N03 | VMM Factory ID = F + 8 digits, không khoảng trắng, có zero đầu nếu cần | Không lấy PPLA thay thế |
| AD-N04 | Children's wear cần WASH BEFORE WEAR là dòng đầu care instruction, trừ special occasion dresses/suiting | Chỉ khi đúng phân loại hàng và form áp dụng |
| AD-N05 | Yêu cầu wash/dry cleaning/colorfastness đặc biệt cần xác minh sample/test trước khi order | Label types liên quan |
| AD-N06 | HTL cần AD wash test & factory own wash test đạt, application settings và after-bond appearance đạt; thay đổi fabric cần gửi sample test trước order | HTL only |
| AD-N07 | Part II variable printing information phải giống nhau mọi size của care label | Care label only |
| AD-N08 | E25 có Yes/No; validation Dept/Class/Item yêu cầu Yes và độ dài tương ứng; công thức G27 kiểm tra numeric concatenation | Khi dùng DPCI trong form |
| AD-N09 | E54/I54 dùng named range FIT (LOV); giữ dropdown | Template preservation |

Không tự sao chép care instructions, fiber content song ngữ, địa chỉ, người liên hệ hay ngày trong ví dụ sang đơn mới. Thông tin liên hệ ở form có thể đã cũ; xác nhận kênh nhận đơn trước khi gửi.

## 7. AS-IS / TO-BE

### 7.1 AS-IS — observed vs inferred

```mermaid
flowchart TD
    A[MER gửi yêu cầu PLHT qua email] --> C[Người phụ trách kiểm tra và đặt hàng]
    B[CMS theo PID và size] --> C
    C --> D[Chuẩn bị Excel order form - cần xác minh thao tác thực tế]
    E[WFX PO và OC Indent - cần xác minh nguồn] -.-> D
    D -.-> F[Gửi AD hoặc đặt trên portal - kênh cần xác minh]
    F -.-> G[Nhận xác nhận và theo dõi - cần khảo sát]
```

Email giao việc, file CMS và form là bằng chứng quan sát; bước xử lý thủ công chi tiết, thời điểm tạo WFX PO, kênh gửi AD và cách theo dõi chưa được demo. Cần walk-through một order thật từ đầu tới cuối để xác nhận.

### 7.2 TO-BE — proposed target flow

```mermaid
flowchart TD
    A[MER request và CMS file] --> B[Ingest and version sources]
    C[WFX PO data hoặc approved export] --> B
    D[Approved AD product master và templates] --> E[Mapping and rule engine]
    B --> E
    E --> F{Validation passed?}
    F -- No --> G[Exception queue / MER-PUR bổ sung]
    G --> E
    F -- Yes --> H[Preview order package and reconciliation]
    H --> I{Authorized user approval?}
    I -- No --> G
    I -- Yes --> J{Supported channel}
    J -- Excel --> K[Generate approved Excel package / send manually]
    J -- API or EDI --> L[Authorized integration adapter]
    K --> M[Record dispatch reference]
    L --> M
    M --> N[Receive or record AD acknowledgement]
    N --> O[Reconcile WFX PO and AD reference]
```

### 7.3 Responsibility boundary

| Layer | Vai trò |
|---|---|
| MER / CMS | Cung cấp yêu cầu, style/size/DPCI, nội dung in, version và quantity basis |
| WFX | Đề xuất source of truth của PO thương mại và trạng thái duyệt của PPJ; cần business/WFX xác nhận |
| Automation service | Tập hợp, chuẩn hóa, đối chiếu, tính toán theo rule approved, tạo draft, ghi log; không tự tạo nghĩa vụ mua hàng |
| AD platform / CS | Tiếp nhận, xác nhận hoặc từ chối, thực hiện đơn; cung cấp AD order reference nếu hỗ trợ |
| User reviewer | Xác nhận dữ liệu ngoại lệ, nội dung in và phát hành theo phân quyền |

## 8. Scope of Work

### WS1 — Document & Order Preparation Automation (ưu tiên)

**In scope**

- Nhận CMS `.xlsx`, metadata từ email/structured input, PO/export được PPJ cung cấp và approved product template.
- Parser đa block, versioning file, trích xuất metadata LOT/CPOF/PDC và size-level detail, loại header/total row.
- Match PID/wash và tham chiếu OC/Indent; mapping nhiều-nhiều có allocation rõ ràng.
- Chuẩn hóa DPCI, UPC/TCIN, size, color, retail rules và variable content.
- Rule engine chọn quantity basis, phân bổ order, áp định mức/hao hụt/MOQ/rounding nếu đã duyệt; đối chiếu nguồn và kết quả.
- Màn hình hoặc review sheet kiểm tra thông tin, hiển thị cảnh báo, unresolved fields và approval.
- Template registry theo AD product code/version; tạo Excel draft theo đúng template xác nhận; giữ formula, dropdown, merged ranges và sheet phụ thuộc.
- Export file + manifest/validation report; người dùng phát hành theo quyền; ghi nhận dispatch/acknowledgement thủ công nếu chưa có integration.

**Deliverables:** source schema, mapping catalogue, business rules register, parser + validation prototype, template configuration, draft output, review workflow, test report, SOP.

### WS2 — B2B Integration Discovery & POC (conditional)

**In scope khi có xác nhận vendor**

- Khảo sát WFX outbound PO/PO revision và inbound AD acknowledgement; AD inbound order và outbound confirmation/status.
- Xác nhận API, EDI, file exchange hoặc partner service; quyền, điều khoản, phí và hỗ trợ môi trường PPJ.
- Thiết kế message contract và correlation key, idempotency, validation, retry, reconciliation, access controls.
- POC tối thiểu: gửi một order được duyệt từ canonical payload, nhận accepted/rejected và AD reference, gắn kết quả vào WFX nếu khả dụng.
- Đánh giá status update/shipment sau POC, chỉ mở scope khi phê duyệt riêng.

**Out of scope bản SOW hiện tại:** tự động thanh toán, invoice posting/accounting, vendor substitution, sourcing marketplace, thay thế WFX/AD, tự động tạo artwork/TPP, tự động xác nhận nội dung nhãn chưa duyệt, gọi internal/private endpoint không được cấp phép, hoàn tất API production khi chưa có vendor sign-off. Sửa/hủy order thực tế, full shipment/invoice sync là expansion scope.

## 9. Functional Requirements

| ID | Requirement | Priority | Acceptance intent |
|---|---|---|---|
| FR-01 | Import CMS và nhận diện nhiều block/header/total | P0 | Đọc 2 block/36 detail; không tính total row |
| FR-02 | Capture MER request lines và product instructions | P0 | Giữ 4 dòng, 2 product code và copy/retail rules, nguồn truy vết |
| FR-03 | Normalize code/size/whitespace không mất raw | P0 | 00 ≠ 0; DPCI đủ 9 digits |
| FR-04 | Match PID/wash/OC/Indent có kiểm soát | P0 | Không phân bổ theo match mơ hồ hoặc nhân đôi D14/D21 |
| FR-05 | Select approved quantity version & allocation | P0 | Một basis cho mỗi scope, reconciliation pass |
| FR-06 | Apply product-specific quantity rule | P0 | Rule/version/UOM/MOQ/allowance/rounding có phê duyệt |
| FR-07 | Build product-specific printing fields | P0 | RFID blank retail đúng size; Matchbook copy và TPP completeness |
| FR-08 | Resolve ship-to/bill-to/brand/factory master | P0 | Không dùng sample defaults chưa duyệt |
| FR-09 | Select correct AD template by product | P0 | Unknown product-template mapping → block release |
| FR-10 | Preview & review before export/release | P0 | Hiển thị source, diff, warnings, blocking issues |
| FR-11 | Generate Excel draft preserving required layout | P0 | Formula, merged cells, validations, hidden LOV và fixed/variable fields được giữ |
| FR-12 | Version draft, approval & audit trail | P0 | Hash, timestamp, actor, template/rule version, source row trace |
| FR-13 | Detect duplicate request/order & change after approval | P0 | Duplicate held; changed data invalidates approval |
| FR-14 | Record manual dispatch and AD confirmation | P0 | Không đánh dấu accepted chỉ vì xuất file |
| FR-15 | Retrieve approved WFX PO / export | P0 WS2 | Vendor-confirmed access, exact PO mapping |
| FR-16 | Send approved payload to AD and record response | P0 WS2 | Accepted/rejected/pending/unknown phân biệt rõ |
| FR-17 | Store AD reference and reconcile with WFX | P0 WS2 | Link đúng PO, line refs, quantity, status |
| FR-18 | Update order progress | P1 WS2 | Chỉ nếu AD/WFX có supported status feed |
| FR-19 | Exception dashboard / metrics | P1 | Pending review, rejected, duplicate, overdue visible |

Priority P0 là bắt buộc trong workstream tương ứng; P1 là mở rộng. Các requirements là PROPOSED, không phải vendor commitments.

## 10. Business Rules Catalogue

| ID | Rule | Evidence / status | Vi phạm xử lý |
|---|---|---|---|
| BR-01 | Parse theo CMS block; detail có key hợp lệ; bỏ header, total, dòng trống | OBSERVED / proposed control | Quarantine dòng không nhận diện |
| BR-02 | DPCI giữ dạng text 9 digits; B+C+E phải bằng F và G khi bỏ dấu gạch | SRC-02/03 | Block nếu không khớp |
| BR-03 | Size 00 không được convert sang 0; UPC/TCIN giữ string | SRC-02 | Block nếu mất identifier |
| BR-04 | PID/wash matching dùng raw + normalized; mismatch/ambiguous cần review | PROPOSED | Không auto-match fuzzy |
| BR-05 | Chỉ dùng quantity basis đã được owner phê duyệt; không mặc định V | OPEN policy | Block release nếu chưa chọn |
| BR-06 | LOT allocation phải thuộc đúng version; không cộng hai nhóm | DERIVED / proposed control | Block nếu vượt scope quantity |
| BR-07 | Phân bổ theo OC/Indent/Dept phải có bridge được xác nhận; tổng allocated không vượt scope approved | OPEN mapping | Block nếu thiếu hoặc duplicate |
| BR-08 | Product code xác định product profile, required fields và template | PROPOSED; OPEN templates | Block nếu chưa mapping |
| BR-09 | Matchbook Copy 4 theo garment size; Copy 5 cần TPP; Copy 1–3/6 theo approved content | SRC-01 / OPEN TPP | Giữ draft, yêu cầu bổ sung |
| BR-10 | RFID size 2–16 có retail $28.00, các size còn lại blank retail; FULL SIZE không đồng nghĩa all retail | SRC-01 | Block mismatch trong output |
| BR-11 | RFID without string, recycle cotton và Matchbook inseam giữ đúng approved instructions | SRC-01 | Không tự suy diễn |
| BR-12 | Qty PLHT phụ thuộc garment quantity, consumption, allowance, pack, MOQ và UOM được duyệt | OPEN | Không tự áp buffer/rounding |
| BR-13 | Date semantics tách Set date, FRD, PDC, ngày đồng bộ, order date, ship date, manufacturing date code | SRC-01/02/03 | Block khi trường bắt buộc chưa có; không tự suy ngày |
| BR-14 | E25/Part I/Part II và validation theo template phù hợp; 20 dòng detail trong form mẫu | SRC-03 | Block overflow hoặc yêu cầu split approved |
| BR-15 | Factory code PPLA khác Target VMM Factory ID; VMM phải đúng pattern F+8 digits nếu yêu cầu | SRC-03 | Block nếu dùng sai master |
| BR-16 | Tổng theo detail phải khớp tổng label qty trong scope tương ứng nếu form yêu cầu detail | PROPOSED conditional | Block reconciliation failure |
| BR-17 | Mỗi lần phát hành cần approval gắn đúng payload/template/version; thay đổi phải duyệt lại | PROPOSED | Invalidate approval |
| BR-18 | Không gửi lại một business transaction chưa rõ trạng thái; đối chiếu trước retry | PROPOSED | Hold / manual reconcile |
| BR-19 | Không lấy giá trị ví dụ từ template khác PO làm default | PROPOSED | Block nếu phát hiện sample contamination |
| BR-20 | Các rule HTL/care label chỉ dùng cho đúng loại sản phẩm và scope AD đã xác nhận | SRC-03 | Block nếu rule bắt buộc chưa đáp ứng |

### 10.1 Quantity calculation framework (chưa phê duyệt)

```text
approved_garment_qty = quantity_basis(scope, PID, size, version, allocation)
base_trim_qty        = approved_garment_qty × approved_consumption_per_garment
adjusted_trim_qty    = apply_approved_allowance(base_trim_qty, rule_version)
order_qty            = apply_approved_MOQ_pack_rounding(adjusted_trim_qty, UOM)
```

Không có dữ liệu xác nhận `consumption_per_garment = 1`, phần trăm buffer, MOQ, cách làm tròn, loại đơn vị hay quy tắc trừ tồn trong nguồn. Công thức chỉ là thiết kế đề xuất; nếu không áp dụng một tham số, business phải xác nhận rõ `not applicable`. Không dùng case pack CMS của garment làm pack rule của PLHT. Không tự tạo một tổng đặt hàng cho cả hai loại phụ liệu từ 109,193 garment candidate.

### 10.2 Grouping & allocation

Đề xuất canonical line grain: **một demand allocation của một size/DPCI, một AD product variant, một order scope, một quantity version**. WFX PO line key và AD-required grouping cần xác nhận; đây không phải schema AD.

- Giữ bảng nối Request line ↔ CMS detail ↔ allocation ↔ OC/Indent ↔ PO line. Nhiều-nhiều phải có allocated quantity và basis.
- Không tự gộp các PID khác nhau, Dept khác nhau, destination khác nhau hoặc nội dung in khác nhau.
- Tách nhóm nếu AD quy định mỗi file chỉ có một PID/product/Dept hoặc printing configuration. Lưu parent batch để đối chiếu tổng sau split.
- Nếu cùng DPCI có nhiều LOT, dedup theo lineage và allocation context; không dedup chỉ theo DPCI, không cộng cột version thay thế.
- Nếu chỉ đặt một phần nhu cầu, giữ remaining scope; không ép tổng đã allocate bằng toàn bộ CMS khi không phải full-scope order.

## 11. Logical Data Model & Source of Truth

Các object/field sau là thiết kế logical của automation, không khẳng định tồn tại trong WFX hoặc AD.

| Object | Grain / logical key | Thuộc tính chính |
|---|---|---|
| SourceArtifact | artifact_id + revision/hash | filename, received_at, source_type, sheet, template_version, owner |
| RequestHeader | request_id + revision | season, factory, set_date_raw, lot_raw, program, sync_due_raw, requester |
| RequestLine | request_line_id | dept_raw, PID, wash, OC_raw, indent, product scope |
| CMSBlock | artifact_id + block_ref | CMS ID, PID, GMS style, header/total row |
| CMSDetail | block_id + row_ref | identifiers, size, color, presentation, quantity candidates, raw cells |
| CMSAllocation | detail_id + matrix_group + col_ref | CPOF, LOT, PDC, quantity, version basis |
| AllocationBridge | bridge_id | request_line_id, CMSDetail/allocation_id, OC/Indent, PO ref, allocated qty, approval |
| ProductProfile | product_code + profile_version | product variant, required fields, consumption, UOM, template, print rules |
| OrderDraft | draft_id + revision | WFX PO reference, group key, header master, approval state, payload hash |
| OrderDraftLine | draft_line_id | AD product, size/DPCI, approved garment qty, calculated order qty, print fields, lineage |
| Submission | submission_id / idempotency key | draft revision, channel, attempt, sent_at, response, AD reference |
| AuditEvent | event_id | actor, time, previous/new value, reason, source, state |

### 11.1 Source authority matrix (proposed, validate with owners)

| Data domain | Candidate authority | Control |
|---|---|---|
| PO number/approval/commercial terms | WFX approved PO | WFX access and ownership unconfirmed |
| Product identifiers & garment quantities | Approved CMS version | User selects verified scope and quantity basis |
| PLHT specifications/deadline | MER request + approved TPP/brand artwork | Missing TPP/content becomes exception |
| AD product/variable fields/MOQ/UOM | AD approved product profile/documentation | No inferred API field or rule |
| Ship-to/bill-to/factory ID | PPJ master + AD confirmation | Never copy example as authority |
| Calculated trim qty & export status | Automation service | Derived, reproducible from inputs + rule version |
| AD acknowledgement / fulfilment status | AD official response or verified CS evidence | Manual entry with evidence when no API |

### 11.2 Example normalized record (draft only)

```yaml
source: "KLG3MM & L03XPL - CMS.xlsx"
sheet: Sheet1
source_row: 13
cms_id: "20000011922"
pid: KLG3MM
wash_name: UTPPJSPRING27_40
department: "014"
class: "19"
item: "6429"
dpci: "014196429"
tcin: "1011703895"
upc: "822826475448"
size: "2"
quantity_candidates:
  pcms: 4746
  cms: 4752
  cms_11_09: 4717
  otb_total: 4717
approved_basis: null
approved_garment_qty: null
request_candidates: [R01, R02]
selected_request_line: null
product_candidate: UT27_50A01
retail_print_candidate: "$28.00"
order_qty: null
wfx_po_reference: null
ad_order_reference: null
state: NEEDS_REVIEW
```

Retail candidate derives from SRC-01; không gán R01 hoặc R02, không phát hành draft như đơn thật. Với size 00 hoặc 0, retail candidate là blank theo email (khác null do thiếu dữ liệu): cần giữ distinction `intentional_blank` vs `missing`.

## 12. User Journey & Use Cases

### UC-01 — Import and prepare request

- Actor: MER/PUR operator; precondition: có quyền truy cập hồ sơ, CMS file và request.
- Trigger: user upload hoặc chọn file/request từ nguồn được phê duyệt.
- Main flow: hệ thống lưu source revision → parse block → hiển thị PID/size/DPCI và candidate quantity → capture email metadata/product instructions → match → validation report.
- Alternative: thiếu CMS, nhiều candidate match, source schema lạ → giữ draft, yêu cầu bổ sung/chọn đúng mapping.
- Postcondition: normalized draft có source lineage; chưa gửi AD.
- AC: 36 detail từ file mẫu; không mất `00`, zero đầu hoặc raw OC notation.

### UC-02 — Review quantity and printing content

- Actor: PUR/MER authorized reviewer; precondition: normalized draft.
- Main flow: xác nhận version, allocation, WFX PO reference, product profile → tính quantity theo rule → kiểm tra nội dung in → đối chiếu total → approve/reject.
- Exceptions: thiếu TPP, chưa xác minh retail size, missing factory master, quantity discrepancy, template không phù hợp → block approval/release.
- Postcondition: reviewed draft, approval gắn hash; sửa dữ liệu sẽ tạo revision mới và invalidate approval.
- AC: cùng nguồn + rule version cho kết quả deterministic; user nhìn được raw và derived quantities.

### UC-03 — Generate vendor order package (WS1)

- Actor: PUR; precondition: template chính xác đã xác nhận, draft pass validation.
- Main flow: clone approved template → populate permitted cells → kiểm tra công thức/validation/layout → export file + manifest → user review/approve dispatch.
- Exception: template không hỗ trợ nhiều dòng hoặc product → hold; dùng split rule chỉ khi approved. Nếu không có đúng template, chỉ xuất internal review report.
- Postcondition: draft/generated file; trạng thái `DISPATCHED` chỉ ghi khi có evidence gửi; `ACKNOWLEDGED` cần AD response.
- AC: không có sample contamination; mở Excel không repair warning; đúng cell/schema, totals được Excel tính đúng và được đối chiếu.

### UC-04 — Submit approved PO via authorized B2B channel (WS2 conditional)

- Actor: authorized PPJ user / integration service; precondition: vendor authorization, sandbox/approved environment, validated payload, WFX approved PO, approval and duplicate guard.
- Trigger: user release hoặc WFX event đã được phê duyệt.
- Main flow: revalidate revision → create submission record → send via approved adapter → save technical result → process AD business acknowledgement → link AD reference → sync WFX nếu supported.
- Exception: transport timeout/unknown outcome → check status/reconcile; không blind retry. AD reject → ghi error code/message, đưa về review; thay đổi payload phải duyệt lại.
- Postcondition: accepted/rejected/pending/unknown có evidence rõ; không mặc định HTTP success = order accepted.
- AC: send/retry test không tạo duplicate; correlation và data reconciliation pass.

### UC-05 — Change, cancel & reconciliation

- Actor: PUR / AD CS / authorized IT support.
- Scope MVP: phát hiện PO revision sau approval, hold lần gửi mới, đối chiếu manual. Không tự động sửa/hủy đơn AD.
- Nếu AD đã accept: user phối hợp CS theo chính sách vendor; lưu change request và outcome.
- Nếu bổ sung API sửa/hủy: cần rule, permission, lifecycle riêng và phê duyệt scope.

## 13. Integration Architecture & control boundaries

```mermaid
flowchart LR
    MER[MER request / approved specs] --> ING[Ingestion]
    CMS[CMS Excel] --> ING
    WFX[WFX] -->|Approved PO export or API - TBD| ING
    ING --> STORE[(Canonical order store)]
    MASTER[Approved templates and rules] --> ENG[Rules and reconciliation]
    STORE --> ENG
    ENG --> REVIEW[Review and approval]
    REVIEW -->|Approved draft| FILE[Excel generator]
    FILE -->|Authorized manual dispatch| AD[Avery Dennison]
    REVIEW -.->|WS2 conditional| API[Authorized API / EDI adapter]
    API -.-> AD
    AD -.->|Acknowledgement / status if supported| REC[Reconciliation]
    REC -.->|Supported writeback - TBD| WFX
    REC --> STORE
```

| Option | Fit | Decision condition |
|---|---|---|
| Excel template + human dispatch | WS1 baseline | Correct template, quantity rules, approved review workflow |
| Official bulk upload/file exchange | Potential transitional route | AD confirms import format, required fields, acknowledgement |
| API-to-API | Target option | AD & WFX endpoints/contracts and access are officially confirmed |
| EDI/B2B partner service | Alternative target | Vendor supports applicable account/product/region; agreement on format, costs and ops |
| UI automation/RPA | Not baseline | Only if expressly approved by vendor/PPJ and justified; never bypass authorization |

Workflow orchestrator (ví dụ n8n hoặc service hiện hữu) có thể quản lý ingestion, approval notifications, export và retry orchestration. Chưa chốt công nghệ. Parser/validation và template export cần deterministic logic, regression tests và kiểm soát revision; không phụ thuộc LLM tạo Excel tự do. Không có bằng chứng cần AI cho bài toán spreadsheet chuẩn; AI chỉ có thể hỗ trợ trích email tự do, với field-level evidence và human review. Không gửi dữ liệu barcode/PO/vendor/customer ra dịch vụ AI bên ngoài nếu chưa được phép.

### 13.1 Integration contract checklist (TBD, không phải API spec)

| Capability | WFX | AD | Required evidence |
|---|---|---|---|
| Outbound approved PO | OPEN | N/A | Event/export/API docs + sample payload |
| Inbound order creation | N/A | OPEN | Supported product types + validation rules |
| PO line reference & external key | OPEN | OPEN | Stable correlation key, cardinality |
| Product master/variable data | OPEN | OPEN | Approved field dictionary + code lists |
| Acknowledgement/AD order ID | OPEN writeback | OPEN response | Sample accepted/rejected + semantics |
| Revision/change/cancel | OPEN | OPEN | Allowed states and authorization |
| Auth, sandbox, rate limits | OPEN | OPEN | Vendor-issued credentials and test terms |
| Error/status handling | OPEN | OPEN | Error codes, retry rules, query/status feed |

### 13.2 Proposed state machine

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> NEEDS_REVIEW
    NEEDS_REVIEW --> VALIDATED: All blocking checks pass
    VALIDATED --> APPROVED: Authorized reviewer
    APPROVED --> NEEDS_REVIEW: Source or payload changed
    APPROVED --> GENERATED: Excel package
    GENERATED --> DISPATCHED: Verified dispatch
    APPROVED --> SUBMITTING: Authorized integration
    SUBMITTING --> DISPATCHED: Transport success
    SUBMITTING --> UNKNOWN: Timeout or ambiguous outcome
    DISPATCHED --> PENDING_AD: Await business acknowledgement
    PENDING_AD --> ACKNOWLEDGED: AD accepted + evidence
    PENDING_AD --> REJECTED: AD business rejection
    UNKNOWN --> PENDING_AD: Verified receipt
    UNKNOWN --> NEEDS_REVIEW: Confirmed not received / manual review
    UNKNOWN --> ACKNOWLEDGED: AD confirmation obtained
    UNKNOWN --> REJECTED: AD rejection obtained
    REJECTED --> NEEDS_REVIEW: New revision
```

Trạng thái là của automation service đề xuất, không phải WFX/AD native status. `GENERATED` khác `DISPATCHED`; `DISPATCHED` khác `ACKNOWLEDGED`. Kết quả kỹ thuật và business acknowledgement được lưu riêng. Idempotency key đề xuất dựa trên business transaction reference + group/line scope + authorized revision; hash file chỉ dùng nhận biết duplicate artifact, không phải khóa duy nhất của commercial order.

## 14. Non-functional Requirements & Risk Controls

| ID | Requirement | Proposed acceptance |
|---|---|---|
| NFR-01 | Security & least privilege | Role upload/review/release/admin tách quyền theo chính sách PPJ; credentials stored securely; không log token |
| NFR-02 | Data confidentiality | Data/file access scoped; retention & vendor transfer policy approved; sample testing anonymized khi phù hợp |
| NFR-03 | Auditability | Trace mỗi output field về nguồn/rule/user, log actor/version/time/approval/error |
| NFR-04 | Data integrity | Preserve text IDs, formulas, required layout; reconciliation deterministic |
| NFR-05 | Reliability | Restart/retry không tạo duplicate; ambiguous order quarantined |
| NFR-06 | Maintainability | Product profiles/templates/rules versioned; regression khi thay đổi form |
| NFR-07 | Performance | Đo thời gian xử lý mẫu 36 dòng và workload thực tế; SLA chốt sau baseline |
| NFR-08 | Recovery | Backup source/draft/log; rollback rule/template version; không rollback commercial order bằng xóa local state |
| NFR-09 | Human control | Block release khi missing mandatory fields hoặc approval invalid; user có thể chỉnh draft với reason |

## 15. Exception Handling

| Exception | Detection | Action / owner đề xuất |
|---|---|---|
| Missing/invalid source | Wrong workbook structure, required header absent | Hold import; MER/PUR cung cấp đúng version |
| PID/wash conflict | K vs O hoặc email mismatch | MER xác minh; giữ raw, không tự sửa |
| Missing OC/Indent allocation | Một PID match nhiều request line | PUR/MER xác nhận bridge và allocated qty |
| Quantity version conflict | T/U/V/Y hoặc matrix mismatch | PUR/MER xác nhận basis; block release |
| Invalid identifiers | DPCI length/mismatch, size lost | Source owner sửa; rerun validation |
| Missing TPP/print spec | Copy 5 unresolved hoặc thiếu approved artwork | MER/brand bổ sung |
| Product template unavailable | UT27 code không có approved schema | AD CS/IT cung cấp template; chỉ internal draft |
| Row limit exceeded | > supported detail rows | AD xác nhận split; parent batch reconciliation |
| Missing master data | VMM ID, ship-to, bill-to chưa duyệt | PPJ master owner + AD |
| Duplicate/submission unknown | Same transaction already sent or timeout | Hold; reconcile AD before retry |
| AD rejected | Business acknowledgement rejected | PUR xử lý nguyên nhân; reapproval before resubmit |
| WFX update failed | AD accepted nhưng writeback lỗi | IT reconcile; không gửi lại AD order để sửa local status |

## 16. Test Plan & Acceptance Criteria

### 16.1 Dataset-based tests

| TC | Scenario | Expected result |
|---|---|---|
| TC-01 | Import CMS file đã cung cấp | 2 CMS blocks, 36 valid detail rows, 18/18 sizes; không tính total rows |
| TC-02 | Preserve identifiers | KLG3MM size 00 có DPCI 014196427, UPC 822826475295; size 0 có DPCI khác |
| TC-03 | Reconcile quantity | T=109,121; U=109,260; V=Y=109,193 trên full 2-block scope |
| TC-04 | Compare allocation versions | KLG3MM A=50,177 / B=50,166; L03XPL A=59,016 / B=59,094; không sum cả hai |
| TC-05 | Duplicate allocation risk | R01/R02 cùng PID nhưng chưa có bridge → block; không copy nguyên 50,177 sang cả hai |
| TC-06 | Retail print conditional | 8 size thuộc nhóm 2–16 trên mỗi PID có $28.00; 10 size còn lại blank, vẫn giữ dòng |
| TC-07 | V scenario reconciliation | Retail-bearing garment candidate 105,071 và blank-retail candidate 4,122; chỉ test, không order qty |
| TC-08 | Missing TPP | Matchbook Copy 5 unresolved → block release |
| TC-09 | Wrong template | Matchbook/RFID đưa vào standard care-label form chưa xác nhận → block vendor export |
| TC-10 | Sample defaults contamination | MR865X/TA05_05A1T-9N/15,955 không xuất hiện trong order mới nếu không được chọn/duyệt hợp lệ |
| TC-11 | DPCI template validation | Với form được duyệt và E25=Yes, A/C/E đúng độ dài; G concat đúng; N47 sum đúng |
| TC-12 | Template preservation | Hidden LOV, named range, dropdown, merged layout và note/formula giữ đúng theo approved template; mở không lỗi |
| TC-13 | Unknown date semantics | 11-Dec chưa năm, FRD/Set date chưa rõ format → flag, không tự quy thành ship date |
| TC-14 | Missing factory mapping | PPLA không được tự dùng như F+8 digits |
| TC-15 | Changed revision | Sửa source/quantity/print sau approve → approval invalid, no dispatch |
| TC-16 | Duplicate import vs order | Import file 2 lần nhận diện revision; không tạo thêm commercial order |
| TC-17 | AD accepted/rejected sandbox | Nhận correct acknowledgement/reference; accepted khác transport success |
| TC-18 | Timeout after sending (WS2) | State UNKNOWN, query/reconcile trước retry; không duplicate |
| TC-19 | AD accept but WFX writeback failure (WS2) | Record AD acceptance, raise exception; retry writeback riêng |
| TC-20 | Unauthorized access | User không có quyền release không thể gửi; audit event available |

### 16.2 Acceptance gates

**Gate A — Discovery complete:** Có walkthrough đơn thật, approved source/quantity/allocation rules, đúng templates cho hai product codes, sample completed AD order/confirmation, owner và dữ liệu test.

**Gate B — WS1 UAT pass:** Tất cả P0 test áp dụng pass; 100% required fields của bộ test được điền hoặc blocked khi thiếu; 100% approved quantity reconciliation; không mất định danh; 0 duplicate commercial order; user MER/PUR và AD xác nhận format cho test scope. Mốc 100%/0 là tiêu chí đề xuất của UAT, không phải KPI đã đạt.

**Gate C — WS2 technical POC pass:** Authorized test environment, supported contract, một end-to-end order test được AD xác nhận, reject/timeout/retry/writeback scenarios pass, correlation/reconciliation evidence. Không dùng đơn mua thật trừ khi có phê duyệt riêng.

**Gate D — Production release:** Business sign-off, vendor sign-off theo phạm vi, IT security, access, monitoring, SOP, support owner, rollback/recovery plan. Không chuyển production chỉ vì demo thành công.

## 17. Stakeholder & RACI (proposed)

| Work item | Accountable (A) | Responsible (R) | Consulted (C) |
|---|---|---|---|
| Xác nhận request, TPP, retail/content | MER business owner | MER | PUR, brand/AD CS |
| Quantity basis và allocation OC/Indent | PUR business owner (cần xác nhận) | PUR + MER | Planning, WFX owner |
| Product templates / AD rules | AD designated owner | AD CS / digital team | PUR, PPJ IT |
| WFX PO/access/writeback | PPJ WFX system owner | WFX technical team | PUR, PPJ IT |
| Automation & validation design | PPJ IT project owner | BA / AI & Automation / Dev | MER, PUR, QA |
| UAT & business release | PPJ business owner | PUR/MER users + QA | AD CS, PPJ IT |
| API/EDI POC | PPJ IT project owner | PPJ IT + AD/WFX technical teams | Business owners, security |

Người nhận email là Hạnh theo nguồn; không tự gán chị Hạnh làm owner hoặc approver. Tên, phân quyền và accountability chính thức cần xác nhận.

## 18. Discovery questionnaire — câu hỏi ngắn, dễ trả lời

Cho phép chọn nhiều đáp án hoặc `Khác / Chưa rõ`. Mọi câu trả lời cần kèm evidence nếu có; ghi rõ `Demo / Verbal / Document / Pending`.

| # | Câu hỏi | Multiple choices | Owner | Priority |
|---|---|---|---|---|
| Q01 | Khi nhận email PLHT, chị đặt hàng từ đâu trước? | A WFX; B AD portal; C Excel/email AD; D kết hợp | PUR | P0 |
| Q02 | File CMS nào là bản được phép dùng để đặt? | A PCMS; B CMS; C CMS 11.09; D bản khác đã duyệt | MER/PUR | P0 |
| Q03 | Đặt theo cả PID hay từng LOT/OC? | A Cả PID; B LOT; C OC; D từng Indent | PUR | P0 |
| Q04 | D14 và D21 trong email chia quantity như thế nào? | A Theo WFX; B CMS khác; C file mapping; D thủ công | MER/PUR | P0 |
| Q05 | Ký hiệu OC `->8`/`->9` có nghĩa gì? | A Dải OC; B revision; C ký hiệu nội bộ khác | MER/PUR | P0 |
| Q06 | Mỗi garment dùng bao nhiêu PLHT? | A 1 cái/loại; B theo BOM; C tùy size/type; D theo AD | MER/PUR | P0 |
| Q07 | Có cộng hao hụt hoặc MOQ không? | A Không; B % cố định; C theo mã; D AD pack/MOQ | PUR/AD | P0 |
| Q08 | Copy 5 refer to TPP lấy từ đâu? | A TPP file; B WFX; C approved artwork; D MER nhập | MER | P0 |
| Q09 | RFID size ngoài 2–16 cần gì? | A Vẫn đặt blank retail; B không đặt; C rule khác | MER/AD | P0 |
| Q10 | AD có form riêng Matchbook/RFID không? | A Riêng từng loại; B chung form; C portal schema; D khác | AD | P0 |
| Q11 | Một file/order có thể chứa gì? | A Một PID; B nhiều PID; C một product code; D nhiều product code | AD | P0 |
| Q12 | Ngày dùng để đặt ship date là gì? | A Đồng bộ PLHT trừ lead time; B FRD; C ngày user chọn; D AD xác nhận | PUR/AD | P0 |
| Q13 | P.O.# và ship-to/bill-to lấy từ đâu? | A WFX; B master; C email; D nhập tay | PUR/WFX | P0 |
| Q14 | Ai kiểm tra và duyệt trước khi gửi? | A MER; B PUR; C quản lý; D kết hợp | PPJ | P0 |
| Q15 | AD có hỗ trợ import file nhiều dòng? | A Excel; B CSV; C portal upload; D không | AD | P0 |
| Q16 | AD nhận đơn tự động từ ERP khách chưa? | A API; B EDI; C file exchange; D chưa/chưa rõ | AD IT | P0 |
| Q17 | AD trả gì sau khi nhận PO? | A Order ID; B accepted/rejected; C email; D portal status | AD | P0 |
| Q18 | WFX có thể lấy PO approved và nhận AD reference? | A API; B export/import; C custom integration; D chưa rõ | WFX | P0 |
| Q19 | Nếu đặt trùng hoặc sai quantity xử lý ra sao? | A Chặn tự động; B CS xử lý; C PPJ đối chiếu; D khác | AD/PUR | P0 |
| Q20 | Khi CMS/PO thay đổi sau khi gửi? | A Sửa portal; B gửi revision; C cancel/reorder; D CS xử lý | PUR/AD | P1 |
| Q21 | Có thể thử bằng môi trường nào? | A Sandbox; B sample offline; C controlled pilot; D chưa rõ | AD/WFX IT | P0 |
| Q22 | Ai hỗ trợ kỹ thuật và chi phí ra sao? | A Local IT; B Regional/global; C partner; D cần đánh giá | AD/WFX | P0 |
| Q23 | Một đơn mất bao lâu để chuẩn bị và gửi? | A <5 phút; B 5–15; C 15–30; D >30 (đo thực tế bổ sung) | PUR | P1 |
| Q24 | Phát sinh lỗi/rework chủ yếu ở đâu? | A Qty; B mã/size; C print content; D PO/ship date; E khác | PUR/MER | P1 |

### Evidence cần xin trong workshop

- Một walkthrough từ email → CMS → WFX PO → Excel/portal → AD acknowledgement; cho biết thao tác nào được lặp lại.
- Completed order form đúng UT27_06A02 và UT27_50A01, template trống/version, field instructions và sample accepted order (ẩn dữ liệu nhạy cảm nếu cần).
- Approved CMS version và bảng allocation OC/Indent/Dept của chính case KLG3MM/L03XPL.
- TPP/approved product content, BOM/consumption, allowance, MOQ/UOM, split/lead-time rule.
- WFX PO/export của cùng case, trạng thái approval, trường line/quantity/OC và khả năng đọc/ghi được xác nhận.
- AD B2B integration documentation, test environment, authentication mechanism và đầu mối technical. Không yêu cầu password/token thật trong workshop.

## 19. Delivery Roadmap & Deliverables

Không có estimate ngày công hoặc lịch cam kết khi chưa xác nhận dependencies. Các phase theo điều kiện hoàn thành, không phải mốc thời gian đã chốt.

| Phase | Work | Deliverable / exit gate |
|---|---|---|
| P0 — Discovery | Walkthrough, confirm AS-IS, rules, templates, roles | Signed discovery recap, rules/mapping baseline; Gate A |
| P1 — Parser & rule engine | CMS import, canonical model, request capture, reconciliation | Tested normalized dataset, validation report |
| P2 — Excel preparation | Approved templates, fill/export, preview, approval, audit | Vendor-ready test drafts + SOP; Gate B |
| P3 — Integration feasibility | AD/WFX workshop, supported protocol, access, message contract | Feasibility matrix, architecture, approved POC test plan |
| P4 — Integration POC | Sandbox submit/ack, mapping, exceptions & retries | Evidence pack; Gate C |
| P5 — Controlled rollout | Security, monitoring, training, support, sign-off | Production readiness review; Gate D |

P1 có thể bắt đầu với parser và internal review report trong khi P0 xác minh vendor templates. Không phát hành vendor-ready file hoặc order production trước khi dependencies tương ứng được đóng. P3 có thể chạy song song discovery/WS1 nếu có AD/WFX resources.

## 20. KPI & Benefits Measurement

| KPI | Definition | Baseline / target |
|---|---|---|
| Manual preparation time | Active minutes/request từ nhận đủ dữ liệu tới approved draft | Baseline TBD; so cùng order complexity |
| Re-entry count | Số trường/dòng phải nhập lại giữa WFX và AD | Baseline TBD; giảm qua WS1/WS2 |
| First-pass acceptance | Accepted first submission / total submitted | Baseline & target TBD |
| Reconciliation pass | Drafts pass quantity/identifier validation / drafts tested | UAT proposed: 100% approved test scope |
| Duplicate commercial orders | Orders trùng do automation | UAT proposed: 0 |
| Exception rate | Requests có blocking exception / total requests | Track theo cause; không che missing inputs |
| Traceability coverage | Approved order lines có source + rule + PO/ref mapping / total approved lines | UAT proposed: 100% |
| Acknowledgement lead time | Time from verified dispatch to business acknowledgement | Baseline TBD; phụ thuộc AD |
| Net labor saving | (baseline active minutes − post-automation active minutes) × actual volume / 60 | Đo sau pilot; chưa tính ROI |

Đo chi phí tích hợp, license/EDI/infra/support và exception handling trước business case; không lấy thời gian máy chạy làm thời gian lao động tiết kiệm.

## 21. Risk Register

| Risk | Impact | Mitigation | Status |
|---|---|---|---|
| Template hiện tại không phù hợp Matchbook/RFID | Sai nội dung, vendor reject | AD xác nhận đúng schema và completed sample | P0 OPEN |
| Quantity basis sai | Over/under-order | Approved basis + version-specific allocation + reconciliation | P0 OPEN |
| Nhân đôi khi mapping D14/D21 | Over-order | Allocation bridge; hold ambiguous match | P0 OPEN |
| Thiếu TPP/print content | Sai sản phẩm in | Mandatory review; no inferred content | P0 OPEN |
| API không hỗ trợ account/product/region | Không đạt full integration | WS1 độc lập; evaluate official file/EDI | P0 OPEN |
| WFX không cho writeback | Trạng thái phân mảnh | External reference tracking; supported import nếu có | OPEN |
| AD response ambiguity/duplicate | Đơn thật trùng | Idempotency, status query, manual reconciliation | OPEN |
| Template version thay đổi | Export lỗi | Registry, version pinning, regression tests | OPEN |
| Dữ liệu confidential bị chia sẻ ngoài quyền | Compliance issue | Access control, retention, authorized recipients | OPEN |
| Quy trình phê duyệt không rõ | Unauthorized order | Role matrix và signed release policy | OPEN |

## 22. Decision Log & Open Questions

| ID | Decision / gap | Status | Proposed next action |
|---|---|---|---|
| D01 | Mục tiêu giảm nhập lại giữa WFX và AD | USER-CONFIRMED OBJECTIVE | Giữ nguyên scope chính |
| D02 | Ưu tiên canonical order + Excel preparation trước production API | PROPOSED | PPJ business/IT chốt sequencing |
| D03 | WFX là authority PO; CMS approved version là authority garment qty | PROPOSED | Xác nhận với owner |
| D04 | Quantity basis T/U/V/Y và allocation group | OPEN P0 | MER/PUR approve theo case |
| D05 | Mapping D14/D21, OC ranges, Indent, CPOF/LOT | OPEN P0 | Thu thập bridge thật |
| D06 | AD template riêng hai product codes | OPEN P0 | AD cung cấp form/schema |
| D07 | Consumption/allowance/MOQ/UOM | OPEN P0 | BOM + vendor rule approval |
| D08 | TPP và final printing specs | OPEN P0 | MER/brand xác nhận |
| D09 | WFX PO data, approved trigger, AD writeback | OPEN P0 | Technical workshop |
| D10 | AD API/EDI, permission, sandbox, cost | OPEN P0 | Technical workshop |
| D11 | Dates, master, product grouping và approval roles | OPEN P0 | Validate with users/vendor |
| D12 | Tool stack, project schedule, budget, SLA | OPEN | Estimate sau Gate A |

## 23. Immediate Next Actions

| Action | Proposed owner | Required outcome |
|---|---|---|
| Walkthrough 1 đơn PLHT hoàn chỉnh cùng người đang đặt hàng | BA + PUR/MER | Confirm AS-IS và điểm nhập lặp |
| Chốt quantity source, allocation của hai PID | MER/PUR | Approved worksheet/mapping với đủ OC/Indent |
| Xin đúng template Matchbook & RFID Hangtag | PUR + AD CS | Template version + completed sample + field list |
| Bổ sung TPP/print specs và consumption | MER + PUR | Approved product profiles |
| Lấy WFX PO mẫu tương ứng | PPJ WFX owner | Verified fields/PO approval evidence |
| Build parser/validation internal prototype | PPJ IT/AI & Automation | 36-row normalized output + reconciliation report; no submission |
| Họp AD IT + WFX IT | PPJ IT/BA | Supported integration method, owners, access, POC prerequisites |

## 24. Collaboration brief (English — for discussion with AD)

We would like to explore a more efficient ordering process between PPJ and Avery Dennison. Our current order preparation requires information from merchandise requests, CMS files, and WFX purchase orders. We would like to reduce repetitive data entry and improve consistency, particularly for size-level quantities and variable printing information.

As a first step, could your team help us confirm the correct order templates and required data fields for Matchbook UT27_06A02 and RFID Hangtag UT27_50A01? We would also like to understand your bulk-order submission options and whether customer ERP systems can exchange purchase orders and order acknowledgements through an officially supported API, EDI, or file-based interface.

Once the ordering rules and templates have been confirmed, we propose reviewing a small sample order together and arranging a technical discussion with our WFX team to assess the feasibility of a controlled integration pilot. No production orders would be submitted as part of the technical test without prior agreement.

## 25. Final scope position

Dự án có hai phần cần tách bạch: **tự động hóa chuẩn bị đơn hàng** và **tích hợp trao đổi đơn hàng**. Phần thứ nhất giải quyết cấu trúc dữ liệu, quantity, nội dung in và template; phần thứ hai giải quyết transmission, acknowledgement và writeback. Hai phần dùng chung canonical order model để tránh xây lại logic khi đổi kênh tích hợp.

Có thể bắt đầu thiết kế parser và reconciliation từ nguồn mẫu hiện tại. Chưa đủ dữ liệu để phát hành một file đặt hàng AD hợp lệ cho KLG3MM/L03XPL, vì thiếu đúng template theo sản phẩm, approved quantity/allocation, TPP, PO reference và các master/rule cần thiết. Chưa có bằng chứng xác nhận API hoặc EDI cho tài khoản PPJ. Không coi tài liệu này là order instruction hay production authorization.

---
**Document control:** v0.1 / 02-12-2026 / Draft for review. Nguồn chính: hai workbook và ảnh email do người dùng cung cấp, cùng mục tiêu dự án đã trao đổi. Tính toán dựa trên giá trị lưu trong workbook và cộng lại detail rows; chưa recalculate toàn bộ workbook bằng Excel, chưa có vendor acceptance test. Các sơ đồ, object model, requirements, role assignments, phase gates và test thresholds là đề xuất thiết kế cần phê duyệt.
