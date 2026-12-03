# PUR – AD AUTOMATION | PHÂN TÍCH KHẢO SÁT & ĐỊNH HƯỚNG TRIỂN KHAI

**Ngày họp:** 02/12/2026  
**Phiên bản tài liệu:** v1.0 – 03/12/2026  
**Đối tượng:** Purchasing, Merchandising, BA, AI/Automation, Dev, QA, Infra và Management  
**Khách hàng trọng tâm:** Target  
**Nhà cung cấp trọng tâm:** Avery Dennison (AD)  
**Trạng thái:** Khảo sát nghiệp vụ và điều chỉnh định hướng; chưa khóa đặc tả kỹ thuật hoặc nghiệm thu.

> Tài liệu tổng hợp cuộc họp PUR – AD AUTOMATION ngày 02/12/2026 (khoảng 1 giờ 32 phút), kết hợp với phạm vi GDI đã thống nhất trước đó. Các yêu cầu được ghi nhận, đề xuất triển khai và điểm chưa xác nhận được phân biệt rõ. Các thuật ngữ RFID, Matchbook, VBS/PVS, tên cột và mã vật tư cần đối chiếu file gốc do transcript có lỗi nhận diện giọng nói.

## 1. Executive Summary – Thay đổi định hướng

Ban đầu, team khảo sát automation tạo Order Form Excel từ CMS, PO WFX và thông tin do Mer gửi qua email. Khi Purchasing demo quy trình đặt hàng trực tiếp trên hệ thống AD, team nhận thấy việc nhập/cập nhật số lượng từng dòng trên Supplier Portal mới là điểm nghẽn cần ưu tiên. Việc tự động tạo toàn bộ Order Form không khả thi trong phạm vi MVP do có quá nhiều item, template và quy tắc riêng.

| Hạng mục | Hướng ban đầu | Hướng sau cuộc họp |
|---|---|---|
| Trọng tâm | Tạo Order Form | Ưu tiên khảo sát và tự động hóa nhập liệu trên Supplier Portal |
| Customer / Supplier | Có thể mở rộng nhiều đối tượng | Target / AD trước |
| Order Form | Nhiều loại item | Chỉ tập trung RFID và Matchbook trước |
| Portal | Chưa khảo sát sâu | Hai luồng Create New và Update Existing |
| Input | CMS, PO, email, template | Excel-first; dùng file PUR đang sử dụng, chuẩn hóa input Mer khi cần |
| Output | Order Form | Order Form Excel hoặc đơn đã Save trên portal |
| Confirm | Chưa xác định rõ | User kiểm tra và Submit/Confirm thủ công |
| GDI | Dự án đang triển khai | Tiếp tục độc lập, review UI và xác minh API/UAT/live |

### 1.1. Ba workstream đề xuất

```mermaid
flowchart TD
    A["PUR Automation Initiatives"] --> B["AD Portal Automation"]
    A --> C["AD Order Form Automation"]
    A --> D["GDI Automation"]
    B --> B1["Create New / Update Quantity / Save Order"]
    C --> C1["RFID / Matchbook / Batch Export"]
    D --> D1["WFX GET-POST / User Review / UAT / Live"]
```

| Workstream | Trọng tâm | Priority đề xuất |
|---|---|---|
| AD Supplier Portal Automation | Create/Update, Save Order và lấy reference | P0 – ưu tiên feasibility |
| GDI Automation | Hoàn thiện tích hợp, UI, UAT và release | P0 – duy trì tiến độ độc lập |
| AD Order Form Automation | RFID và Matchbook, không mở rộng toàn bộ danh mục | P1 |

Việc phân chia workstream và priority là đề xuất quản lý phạm vi, không phải assignment hay cam kết release đã được duyệt.

## 2. AS-IS – Quy trình đặt hàng hiện tại

### 2.1. Hệ thống và nguồn dữ liệu

| Hệ thống / Nguồn | Vai trò | Hạn chế |
|---|---|---|
| Mer Email | Gửi CMS, yêu cầu in, giá theo size, artwork, thông tin bổ sung | Dữ liệu phân tán, thay đổi theo đơn |
| CMS Excel | Thông tin sản phẩm, SKU/UPC, size, color, item | Cột bổ sung sau CMS Quantity có thể thay đổi theo style/item |
| WFX ERP | PUR tạo PO, lấy số lượng thực tế theo biến thể | User phải lấy và đối chiếu dữ liệu |
| PUR Working Excel | Chuẩn bị, lọc, chỉnh số lượng và mapping | File cá nhân, chưa có schema được chốt |
| Supplier Order Form | Form đặt hàng theo item/NCC | Nhiều định dạng, dropdown, formula hoặc VBA nghi vấn |
| AD Supplier Portal | Tạo đơn hoặc cập nhật dữ liệu buyer đã release | Theo user, thiếu chức năng mass import phù hợp |
| NCC / Warehouse | Sản xuất, giao nhận theo reference và item | Phụ thuộc độ chính xác PO, color, size, SKU |

### 2.2. Luồng tổng thể

```mermaid
flowchart TD
    A["Mer gửi CMS và yêu cầu đặt hàng"] --> B["PUR kiểm tra thông tin"]
    B --> C["Tạo PO trên WFX"]
    C --> D["Lấy số lượng theo color và size"]
    D --> E["Chuẩn bị dữ liệu Excel"]
    E --> F{"Phương thức đặt hàng"}
    F --> G["Điền Supplier Order Form"]
    F --> H["Nhập liệu trên Supplier Portal"]
    G --> I["Kiểm tra Order Form"]
    H --> J["Save Order"]
    J --> K["User kiểm tra và Confirm"]
    I --> L["Gửi nhà cung cấp"]
    K --> L
    L --> M["Theo dõi và giao nhận"]
```

### 2.3. Điểm nghẽn vận hành

| Điểm nghẽn | Nguyên nhân | Ảnh hưởng sơ bộ |
|---|---|---|
| Nhập liệu từng dòng portal | Thiếu mass import phù hợp | Rất cao |
| Mapping PO – Color – Size – SKU | Nhiều nguồn, format khác nhau | Rất cao |
| Lặp lại quantity cho item đi kèm | User nhập lại cùng dữ liệu | Cao |
| Tạo nhiều Order Form | Mỗi item có template riêng | Cao với item có volume lớn |
| Giá theo size | Mer gửi rule riêng qua email | Trung bình–cao |
| Size format khác nhau | Mất số 0, dấu ngoặc, suffix, fit | Cao |
| Color mismatch | Dữ liệu Mer/buyer sai hoặc thiếu | Cao |
| Copy email vào Excel | Input chưa chuẩn hóa | Trung bình |
| Quá nhiều format | Một subcategory có nhiều item và form | Cao về chi phí phát triển/bảo trì |

Các mức ảnh hưởng là đánh giá định tính. Chưa có thống kê volume, thời gian baseline hay ROI thực đo. Phần demo portal từ khoảng phút 58 đến phút 89 là căn cứ chính cho thay đổi định hướng.

## 3. WORKSTREAM 01 – AD Supplier Portal Automation

### 3.1. Phạm vi nghiệp vụ

| | Flow A – Create New Order | Flow B – Update Existing Data |
|---|---|---|
| Điều kiện | Item cần tạo dòng đặt mới | Buyer đã release dữ liệu trên portal |
| User hiện làm | Tìm item, Add/Copy dòng, điền thuộc tính và Qty | Tìm Buyer PO, Color/Item, dò size/SKU, sửa Qty |
| Automation đề xuất | Điền dòng mới theo dữ liệu đã xác nhận | Cập nhật Qty trên đúng dòng hiện có |
| Điểm dừng | Save Order | Save Order |
| Output | Saved Order + reference | Saved Order đã cập nhật + reference |
| Human control | User kiểm tra và Submit/Confirm | User kiểm tra và Submit/Confirm |

### 3.2. Flow A – Create New Order

| Bước | AS-IS | TO-BE / trách nhiệm |
|---|---|---|
| 1 | Chuẩn bị dữ liệu WFX/Excel | PUR xác nhận file đầu vào |
| 2 | Đăng nhập portal | Xác thực hợp lệ, theo quyền được cấp |
| 3 | Tìm item | Tool hỗ trợ tìm đúng item nếu được phép |
| 4 | Add/Copy dòng | Tạo đúng số dòng cần thiết |
| 5 | Chọn Size, Fit, thuộc tính | Mapping theo item đã kiểm chứng |
| 6 | Nhập Quantity | Lấy từ Excel đã xác nhận |
| 7 | Nhập Customer Item / PO reference | Mapping theo quy tắc đã kiểm chứng |
| 8 | Delivery / Instruction | Local Delivery theo demo; xác nhận phạm vi áp dụng |
| 9 | Save Order | Tool thực hiện nếu đủ điều kiện |
| 10 | Mở lại đơn, kiểm tra | User đối chiếu kết quả |
| 11 | Submit/Confirm | User thực hiện thủ công |

Lưu ý: Trong demo có Regular, Short và nhiều size. Customer Item có giới hạn ký tự và không nhận một số dấu như `/`; user lấy phần số cuối trong case được demo. Không mặc định áp dụng cách cắt chuỗi này cho mọi mã PO khi chưa xác nhận pattern và giới hạn độ dài. Không tự cắt gây mất định danh.

```mermaid
flowchart TD
    A["PUR chuẩn bị Excel"] --> B["Upload / Parse / Validate"]
    B --> C["Preview theo PO và Item"]
    C --> D{"User xác nhận dữ liệu?"}
    D -->|"Chưa"| C
    D -->|"Có"| E["Tìm đúng item trên portal"]
    E --> F["Tạo và điền dòng đặt hàng"]
    F --> G["Đối chiếu dữ liệu đã nhập"]
    G --> H["Save Order"]
    H --> I["Đọc Order Reference / Status"]
    I --> J["User kiểm tra và Submit thủ công"]
```

### 3.3. Flow B – Update Existing Quantity

Buyer đã release dữ liệu Style, Color, Size, SKU trên portal. Tuy nhiên quantity không nhất thiết khớp số lượng cần đặt trên WFX. PUR phải tìm Buyer PO, chọn màu, dò size/SKU rồi điều chỉnh số lượng. Các trường Style/SKU/Color/Size hiện có không được sửa nếu nghiệp vụ chỉ cần đổi Qty. Một số item đi kèm dùng cùng số lượng, nhưng cần xác nhận quan hệ trước khi tái sử dụng.

| Buyer PO | Item | Color | Size | Portal Qty | Requested Qty | Hành động |
|---|---|---|---|---:|---:|---|
| PO-001 | RFID | Cream | XS | 90 | 69 | Update |
| PO-001 | RFID | Cream | S | 150 | 150 | Không đổi |
| PO-001 | RFID | Cream | M | 200 | 276 | Update |
| PO-001 | VBS | Cream | XS | 90 | 69 | Update nếu đúng quan hệ |

*Dữ liệu ví dụ chỉ minh họa, không phải dataset nghiệm thu. Tên item VBS/PVS cần đối chiếu file gốc.*

```mermaid
flowchart TD
    A["Excel đã được PUR xác nhận"] --> B["Tìm Buyer PO và Item"]
    B --> C["Match Color, Size, SKU, Fit nếu cần"]
    C --> D{"Match duy nhất?"}
    D -->|"Không"| E["User xử lý ngoại lệ"]
    E --> C
    D -->|"Có"| F{"Qty có chênh lệch?"}
    F -->|"Không"| G["Giữ nguyên"]
    F -->|"Có"| H["Chuẩn bị cập nhật Qty"]
    G --> I["Review"]
    H --> I
    I --> J["Save Order"]
    J --> K["User kiểm tra và Confirm thủ công"]
```

### 3.4. Business Rules đề xuất

| ID | Quy tắc |
|---|---|
| BR-AD-01 | Excel đã được PUR xác nhận là nguồn quantity yêu cầu của automation; ghi nhận phiên bản và nguồn file. |
| BR-AD-02 | Không mặc định dùng quantity portal thay cho quantity cần đặt. |
| BR-AD-03 | Chỉ cập nhật khi xác định duy nhất Buyer PO, Item và biến thể vật tư. |
| BR-AD-04 | Không chỉnh Style/SKU/Color/Size có sẵn nếu chỉ cần sửa Qty. |
| BR-AD-05 | Tái sử dụng Qty giữa RFID và item đi kèm chỉ sau khi quan hệ được xác nhận. |
| BR-AD-06 | Không tự tạo dòng mới khi Update không tìm thấy dòng; chuyển ngoại lệ hoặc Create có xác nhận. |
| BR-AD-07 | Save-only: không Submit/Confirm đơn chính thức. |
| BR-AD-08 | Không sửa đơn đã Confirm hoặc trạng thái không cho phép chỉnh sửa. |
| BR-AD-09 | Không tự suy đoán color/size/SKU hoặc ghi đè dữ liệu khi match không rõ. |
| BR-AD-10 | Không retry thao tác Save chưa xác định kết quả; phải đối soát trước. |

BR-AD-07 phản ánh ranh giới được trao đổi rõ tại cuộc họp; các rule còn lại là đặc tả đề xuất cần kiểm chứng trong khảo sát/POC.

## 4. Input – Output của AD Portal Automation

### 4.1. Input strategy

| Phương án | Đánh giá |
|---|---|
| Đọc WFX trực tiếp | Có thể giảm copy nhưng phát sinh dependency, phân quyền và logic điều chỉnh số lượng |
| Excel-first | Dùng file PUR đã chuẩn bị; phù hợp để chứng minh giá trị nhập liệu trước |

Ưu tiên Excel-first cho MVP. Không bắt user tạo lại workbook từ đầu nếu file hiện tại đã chứa đủ dữ liệu. WFX vẫn là nguồn dữ liệu ERP; Excel là input giao dịch đã được PUR kiểm tra và có thể điều chỉnh. Không coi raw WFX quantity và final order quantity là luôn giống nhau.

### 4.2. Schema logic đề xuất

| Field | Điều kiện | Nguồn / diễn giải |
|---|---|---|
| Buyer PO | Bắt buộc Flow B | Tìm đúng PO khách hàng trên portal |
| PPJ/WFX PO | Theo flow | Reference nội bộ / đối soát |
| Item Code | Bắt buộc | File hoặc dropdown chung |
| Color | Nếu item phân màu | File / mapping đã duyệt |
| Size | Nếu item phân size | Giữ text, kể cả 0/00 |
| Fit | Nếu cần phân biến thể | Regular/Short hoặc giá trị thực tế |
| SKU | Nếu có hoặc cần định danh | Giữ text, không mất leading zero |
| Order Qty | Bắt buộc | Số lượng user xác nhận |
| Remark | Không | Ngoại lệ / ghi chú |

Đây là schema logic, không phải template vật lý đã khóa. Cần phân tích workbook thực tế để xác định cột có sẵn, cột suy ra được và cột cần bổ sung. Không tự suy diễn cấu trúc Buyer PO hoặc Color từ tên OC khi chưa xác nhận format.

### 4.3. Thông tin chung trên UI

| Field | Control |
|---|---|
| Company / Division / Branch | Dropdown phụ thuộc nhau, nếu cần cho phân quyền và context |
| Customer | Dropdown; Target trong MVP |
| Supplier | Dropdown; AD trong MVP |
| Item / Item Type | Searchable dropdown |
| Operation | Dropdown: Create New / Update Existing |
| Delivery Method | Dropdown với default được xác nhận |
| Input File | Upload Excel / Paste Grid |

### 4.4. Output

| Field | Diễn giải |
|---|---|
| PPJ PO / Buyer PO | Tham chiếu nội bộ và khách hàng |
| Item / Color | Phạm vi xử lý |
| Supplier Order Reference | Mã thật trả về hoặc đọc lại từ portal |
| Total Lines | Số dòng yêu cầu |
| Updated/Created Lines | Số dòng đã thực hiện |
| Failed Lines | Số dòng lỗi |
| Order Status | Saved / Failed / Unknown; Confirmed chỉ khi có bằng chứng |
| Error Message | Lỗi cụ thể theo đơn/dòng |
| Processed At / By | Audit |

Saved không đồng nghĩa với Submitted/Confirmed. Không tạo mã đơn giả; nếu chưa lấy được reference thì đánh dấu chưa xác định và đối soát.

## 5. UI/UX – AD Order Automation Workspace

### 5.1. Wireframe đề xuất

```text
PPJ | AD ORDER AUTOMATION

[Company v] [Division v] [Branch v]
[Customer v] [Supplier v] [Item Type v] [Operation v]

[Upload Excel] [Paste Data] [Download Template nếu cần]

[Select All] [Mass Apply] [Validate] [Show Errors]

| Select | Buyer PO | PPJ PO | Item | Color | Size | Fit | SKU |
| Portal Qty | Order Qty | Match Status | Error |

[Export Preview] [Review] [Process & Save Orders]

RESULT: Saved / Failed / Unknown / Order Reference
User kiểm tra và Submit trên portal
```

### 5.2. Module và chức năng

| Module | Chức năng | Priority |
|---|---|---|
| Master Context | Dropdown chung, context hợp lệ | P0 |
| Order Workspace | Upload/paste, preview, chỉnh input | P0 |
| Create Order | Tạo và điền dòng mới | P0 |
| Update Order | Mapping và cập nhật Qty | P0 |
| Validation | Missing/duplicate/ambiguous match | P0 |
| Order Review | Review trước Save | P0 |
| Processing Monitor | Tiến trình từng PO, trạng thái rõ ràng | P0 |
| History | Reference, status, error, audit | P0 |
| Bulk Processing | Queue nhiều PO | P1 |
| Export Results | Excel kết quả | P1 |
| Template Management | Mapping profile theo item | P1 |

### 5.3. UX rules

- Không bắt nhập lại mã đã có trong Excel hoặc chọn lặp lại context chung.
- Chỉ hiển thị field liên quan operation/item; dropdown cho master data, text/number cho dữ liệu chi tiết.
- Preview trước thao tác ghi dữ liệu. Hiển thị Qty cũ/mới và các dòng không đổi.
- Mass Apply chỉ tác động dòng được chọn, hiển thị số dòng bị ảnh hưởng.
- Giữ dòng lỗi để user sửa, không làm mất toàn bộ dữ liệu nhập.
- Không hiển thị Saved khi chưa đối chiếu kết quả; không đưa nút Submit/Confirm tự động vào scope MVP.

## 6. WORKSTREAM 02 – AD Order Form Automation

### 6.1. Scope và lý do thu hẹp

Cuộc họp demo ba form, sau đó thống nhất ưu tiên RFID và Matchbook vì user cho biết đây là hai loại tốn công nhất. Các form khác tiếp tục thủ công. Target có danh mục được user mô tả là trên 50 item; cùng một subcategory có thể có nhiều Order Form. Con số này chưa được kiểm kê độc lập.

```mermaid
flowchart TD
    A["Target"] --> B["AD"]
    A --> C["Supplier khác"]
    B --> D["RFID"]
    B --> E["Matchbook"]
    B --> F["Hang Tag / item khác"]
    D --> G["Form RFID"]
    E --> H["Form Matchbook"]
    F --> I["Nhiều form – ngoài MVP"]
```

Không xây engine tổng quát cho tất cả item ngay. Chỉ mở rộng khi volume và lợi ích đủ lớn, có file mẫu và mapping ổn định.

### 6.2. RFID Order Form

#### Input

| Nguồn | Dữ liệu |
|---|---|
| CMS Excel | Item, Color, Style, SKU/UPC, Size, thông tin in nhãn |
| WFX PO / Excel | PO reference và quantity thực tế theo size |
| Mer | Size nào được hiển thị giá, retail price, yêu cầu riêng |
| Supplier Template | Cấu trúc form cần điền |
| User | Ngày giao và trường còn thiếu |

#### Mapping sơ bộ

| Output | Source | Transformation |
|---|---|---|
| PO Number | WFX PO | Giữ reference chính xác |
| Order Date | PO/User | Format ngày theo template |
| Required Delivery Date | PO/User | Kiểm tra ngày |
| Item Code / Description | CMS/PO | Đúng item |
| Color / Style | CMS | Ghép bằng `/`, không khoảng trắng theo demo |
| Retail Price | Mer/CMS | Chỉ điền cho size được chỉ định |
| SKU | CMS – cột UPC theo transcript | Giữ dạng text, xác minh tên cột |
| Size | CMS | Normalize có kiểm soát, giữ giá trị gốc |
| Quantity | WFX PO/Excel | Join đúng size và key phân biệt; không copy theo thứ tự dòng |

Transcript có nhắc các cột E, Q, K, M, nhưng chưa đủ xác định mapping vật lý. Dev phải đối chiếu file input và output đã hoàn thành trước khi chốt.

#### Retail Price Rule

User mô tả Mer chỉ định size nào cần in giá. Ví dụ một yêu cầu có thể là size 2 đến 17 hiển thị 28 USD; các size khác để trống. Blank có thể là yêu cầu có chủ đích, không phải thiếu dữ liệu.

| Item | From Size | To Size | Retail Price | Show Price |
|---|---|---|---:|---|
| RFID | 2 | 17 | 28 | Yes |

Đề xuất sheet `PRINTING_RULES` hoặc cột tương đương trong file hiện tại. Cần xác nhận danh sách size hợp lệ và ý nghĩa của range; không mặc định mọi size là số liên tục. Khi chưa có rule, yêu cầu user xác nhận thay vì tự điền giá cho tất cả size.

### 6.3. Matchbook Order Form

#### Input

| Nguồn | Dữ liệu |
|---|---|
| Mer Email → Excel | Artwork/Copy instruction, Inseam, Color và các trường in |
| WFX PO/Excel | Quantity theo size |
| Supplier Template | Danh sách size, dropdown, suffix, format và ô cố định |
| User | Department, Item và context đặt hàng |

#### Mapping sơ bộ

| Requirement | Logic |
|---|---|
| Artwork Reference | AW Table 1 ↔ Copy 1, Table 2 ↔ Copy 2, Table 3 ↔ Copy 3 theo mẫu demo; đối chiếu chiều mapping và nội dung copy trong file |
| Inseam Mapping | Gán giá trị theo nhóm size được Mer chỉ định |
| Size Formatting | Dùng danh sách/format được supplier cung cấp, không tự đặt suffix |
| Quantity | WFX/Excel đã xác nhận |
| Color | Mapping đúng tên/mã |
| Department | Tách file khi nghiệp vụ yêu cầu, ví dụ các nhóm department khác nhau |
| Template | Giữ ô cố định, màu nền, dropdown, formula và định dạng cần thiết |

Ví dụ Inseam trong demo:

| Size Range | Value |
|---|---:|
| 00 – 16 | 2.75 |
| 17 – 30 | 3.5 |

Giá trị trên là ví dụ theo một đơn hàng, không phải rule cố định. Cách diễn giải dấu thập phân/format output và mã suffix phải xác nhận từ template gốc.

### 6.4. Engine design đề xuất

```mermaid
flowchart TD
    A["CMS và PO Excel"] --> C["Input Parser"]
    B["Mer Printing Rules"] --> C
    C --> D["Normalized Order Data"]
    D --> E{"Item Type"}
    E -->|"RFID"| F["RFID Mapping Profile"]
    E -->|"Matchbook"| G["Matchbook Mapping Profile"]
    H["Supplier Template Registry"] --> F
    H --> G
    F --> I["Output Validation"]
    G --> I
    I --> J["Generate Order Form Excel"]
```

Dùng chung parser, validation và export; tách mapping profile cho từng item. Không bắt buộc xây hai ứng dụng độc lập. Registry có version là đề xuất, chưa phải quyết định triển khai chính thức.

## 7. Chuẩn hóa đầu vào với Merchandiser

```mermaid
flowchart TD
    A["Email: printing rules"] --> D["PUR chuẩn bị dữ liệu"]
    B["CMS: SKU, size, color"] --> D
    C["WFX: PO, quantity"] --> D
    D --> E["Order Form / Supplier Portal"]
```

| Thông tin | AS-IS | TO-BE đề xuất |
|---|---|---|
| CMS | Excel | Giữ nguyên nếu format ổn định |
| Price Rules | Email | Sheet/cột bổ sung |
| Size Range | Email | Structured fields |
| Artwork Copy | Email | Structured fields |
| Inseam | Email | Structured fields |
| Item Type | Email/CMS | Cột hoặc context xác định item |
| Special Instruction | Email | Remark/Instruction |
| Quantity | WFX/Excel | PUR xác nhận trước xử lý |

Trong cuộc họp, hướng đưa các rule vào Excel thay vì chỉ để trong email đã được trao đổi tích cực; cần phối hợp với Mer để thống nhất mẫu và trách nhiệm cung cấp. Không cần tự động truy cập mailbox hoặc dùng LLM để đọc email trong MVP. Với dữ liệu có cấu trúc, rules và mapping phù hợp hơn về độ chính xác và khả năng kiểm thử.

## 8. Mass Processing – Nhiều PO trong một lần

### 8.1. Order Form: tổ chức input theo item và PO

```text
AD_ORDER_INPUT/
  RFID/
    PO_001/
      CMS.xlsx
      WFX_PO.xlsx
      Printing_Rules.xlsx
    PO_002/
      CMS.xlsx
      WFX_PO.xlsx
  MATCHBOOK/
    PO_003/
      WFX_PO.xlsx
      Matchbook_Instruction.xlsx
```

Đây là cấu trúc đề xuất dựa trên trao đổi gom folder theo item và PO. Tên file, cách nhận diện file bắt buộc và quy tắc đặt tên chưa khóa. Một folder PO có thể tạo nhiều form nếu phải tách màu/item/department; không mặc định một PO chỉ có một file output.

### 8.2. Input modes

| Mode | Input | Use case |
|---|---|---|
| Single | Một bộ file / một workbook | Đơn riêng, ngoại lệ |
| Bulk | Nhiều bộ file hoặc ZIP/folder | Nhiều Order Form |
| Portal Bulk | Workbook tổng hợp của PUR | Nhiều PO cần nhập/update |

Không bắt user chia folder cho Portal Automation nếu một workbook đã đủ thông tin. Các mode đều phải có bước preview, validation và xác nhận.

### 8.3. Output

```text
AD_ORDER_OUTPUT/
  RFID/
    PO_001_OrderForm.xlsx
    PO_002_OrderForm.xlsx
  MATCHBOOK/
    PO_003_OrderForm.xlsx
  Processing_Result.xlsx
```

- Tên file theo reference WFX PO mà PUR/kho đang dùng; bổ sung hậu tố item/color/department khi cần.
- Không ghi đè file cũ mà không thông báo.
- Trace từng output về input, PO và template version.
- Lỗi một PO không làm mất kết quả các PO độc lập khác.
- Portal queue cần kiểm soát tốc độ và không chạy đồng thời nếu chưa kiểm chứng session/throughput.

## 9. Các vấn đề kỹ thuật cần xử lý

### 9.1. Size normalization

| WFX / Input | Supplier / Target | Rủi ro |
|---|---|---|
| `00` | `00` | Mất số 0 khi đọc Excel |
| `0(0)` (minh họa) | `0` | Cần xác minh mapping theo nhóm hàng |
| `XS` | `XS` | Exact match nếu duy nhất |
| `28` | `28` + suffix | Cần template mapping |
| Regular | Fit code tương ứng | Không gộp với Short |
| Short | Fit code tương ứng | Không gộp với Regular |

Không parse size, SKU, PO thành integer. Giữ raw value và normalized value riêng; không xóa dấu ngoặc hoặc leading zero hàng loạt khi chưa có quy tắc xác nhận. Không match bằng thứ tự dòng. Key định danh cần kiểm chứng với dữ liệu thực tế.

### 9.2. Color matching

| Level | Ví dụ | Hành động |
|---|---|---|
| Exact | CREAM → CREAM | Auto nếu duy nhất |
| Normalized | `Cream ` → CREAM | Auto nếu duy nhất |
| Approved Alias | Mapping đã duyệt | Dùng mapping versioned |
| Fuzzy | CRAM → CREAM | Gợi ý, user xác nhận |
| Multiple/No Match | Không xác định | Block dòng, chuyển ngoại lệ |

Không dùng AI để tự quyết định dòng ghi dữ liệu. Fuzzy/AI chỉ hỗ trợ gợi ý; user xác nhận ngoại lệ.

### 9.3. Supplier Template / VBA

| Hướng | Ưu điểm | Hạn chế |
|---|---|---|
| Hard-code mapping | Nhanh cho một format | Dễ lỗi khi form thay đổi |
| Đọc template mỗi lần | Bám file mới | Phức tạp nếu logic nằm trong macro |
| Registry có version | Tái sử dụng và kiểm soát thay đổi | Cần quản lý version |

Khuyến nghị Registry có version, hỗ trợ upload template mới và kiểm tra tương thích. Dev cần phân tích Named Range, Data Validation, hidden sheet, formula, VBA, định dạng file và ô cố định. Giữ macro nếu format yêu cầu và thư viện hỗ trợ; không tự thực thi macro không tin cậy. Chưa có bằng chứng logic suffix thật sự nằm trong VBA.

### 9.4. Portal integration feasibility

```mermaid
flowchart TD
    A["Khảo sát AD Supplier Portal"] --> B{"Có API/Import chính thức?"}
    B -->|"Có"| C["Dùng interface được hỗ trợ"]
    B -->|"Không"| D{"UI automation được phép và khả thi?"}
    D -->|"Có"| E["UI automation có kiểm soát"]
    D -->|"Không"| F["Excel preparation và manual fallback"]
    C --> G["Save Order"]
    E --> G
    G --> H["User review / Confirm"]
```

| Dependency | Cần xác minh |
|---|---|
| API/Import | Interface chính thức, khả năng mass import |
| Authorization | Quyền tự động hóa và điều khoản NCC |
| Authentication | Login, MFA, session expiration; không bypass cơ chế bảo vệ |
| Session | Concurrent session, timeout, giới hạn sử dụng |
| Portal Stability | Field, form, thao tác và version |
| Save Behavior | Save có thể sửa và mở lại được không |
| Duplicate Protection | Cách xác định đã tạo đơn khi timeout |
| Test Environment | Sandbox hoặc test case được phép |
| Throughput | Giới hạn xử lý, benchmark thực tế |

User cho biết AD chưa hỗ trợ mass import phù hợp và portal có timeout/session conflict. Chưa kiểm chứng kỹ thuật độc lập. Cần dùng tài khoản được cấp phép, quản lý secret an toàn, không yêu cầu chia sẻ mật khẩu trong chat/tài liệu. Không cam kết thời gian xử lý 2–3 phút/đơn khi chưa benchmark.

### 9.5. Exception và kiểm soát dữ liệu

| Exception | Xử lý đề xuất |
|---|---|
| Thiếu PO/item/key | Không xử lý dòng; yêu cầu bổ sung |
| Nhiều dòng trùng key | Không tự chọn hoặc merge; user xác nhận |
| Quantity sai kiểu hoặc ngoài rule | Block; không tự làm tròn/đổi dấu |
| Quantity bằng 0 | Xác nhận portal/business rule; không tự bỏ qua hoặc ghi 0 |
| Portal data thay đổi sau preview | Refresh và review lại trước Save |
| Timeout khi đang Save | UNKNOWN; kiểm tra lại trước retry |
| Saved nhưng chưa có reference | Reconcile, không báo hoàn thành giả |
| Template mới không tương thích | Dừng form đó, yêu cầu mapping mới |

## 10. WORKSTREAM 03 – Cập nhật GDI Automation

GDI được đề cập ở cuối cuộc họp, khoảng 1:31:17–1:32:27. Nội dung chính là review UI với user và tình trạng API trên test server. Không có căn cứ kết luận cuộc họp đã thay đổi toàn bộ scope GDI; định hướng AD mới không thay thế GDI.

### 10.1. Trạng thái đến ngày 02/12/2026

| Hạng mục | Trạng thái ghi nhận | Việc cần làm |
|---|---|---|
| WFX GET/POST | WFX đã thông báo triển khai test trước đó; meeting đề cập API đang ở test | Xác nhận version và kiểm thử lại |
| Production API | Meeting cho biết chưa live | Follow-up WFX sau UAT |
| PPJ UI | Có giao diện để demo | Review với chị Lợi và user trực tiếp |
| Test Data | Có dữ liệu thử nghiệm | Đối chiếu real-case UAT |
| Input/Output | Chờ business review | Kiểm tra field, filter và tracking |
| GET Style/Article | WFX từng đặt target 17/11/2026 | Xác minh đã triển khai đúng enhancement hay chưa |
| Business UAT | Chưa có bằng chứng sign-off | Hoàn tất test và nghiệm thu |
| Release | Chưa xác nhận | Phụ thuộc API live, mapping và UAT |

### 10.2. Input – Processing – Output (scope hiện tại)

| Input | Processing | Output |
|---|---|---|
| Company / Division / Branch | Context dropdown, phân quyền và mapping | Context hợp lệ |
| Style / OC / FPO | GET WFX; FPO optional khi tìm kiếm theo Style/OC | Danh sách FPO phù hợp |
| Article / Category / Product Group / Sub Category | Filter vật tư | Material Allocation Lines |
| From Site / Linked Site | Chọn tuyến kho hợp lệ | Header transaction |
| Single / Paste / Excel | Chuẩn bị request, expand FPO/material | Preview Grid |
| Open Qty / Manual Qty | Auto Fill hoặc user chỉnh | Issue Qty |
| User Confirmation | POST WFX theo FPO và tuyến hợp lệ | Allocation / GDI nếu áp dụng |
| WFX Response | Lưu kết quả, đối soát | GDI No., status, error, history/export |

### 10.3. Các rule GDI cần giữ

- PPJ sở hữu UI, orchestration và tracking; WFX sở hữu dữ liệu ERP và transaction logic.
- GET enhancement theo SRS WFX ngày 28/10/2026: ít nhất một trong Style, OCNo, FPONo; Article không được dùng độc lập. Partial Style/Article; loại trừ FPO Completed/Closed/Cancelled theo phạm vi đã thống nhất và kiểm thử. Không yêu cầu nhập FPO khi Style/OC đã đủ tìm kiếm.
- User chọn đúng FPO từ kết quả; mọi material line phải gắn với FPO tương ứng. POST hiện được thiết kế theo header FPO và tuyến hợp lệ; chưa mặc định hỗ trợ multi-FPO POST.
- Auto Fill dựa trên Open Qty theo xác nhận của WFX; không tự đổi thành min(Open Qty, Stock Qty). WFX revalidate stock và eligibility khi POST.
- StockQty, StockSiteCode, StockUOM và các field POST bắt buộc phải có giá trị hợp lệ; stock null không được tự đổi thành 0 hoặc bịa mã kho.
- Original Article dùng cho equivalent-article case theo WFX; kiểm thử mapping cụ thể.
- WFX BRD mô tả tạo Transfer GDI khi FromSiteCode và LinkedSiteCode khác nhau. Không giả định mọi Stock FPO Material Allocation đều sinh GDI No.; kiểm thử same-site và different-site.
- Chỉ hiển thị GDI No. thực tế từ WFX; không blind retry khi POST timeout.
- History PPJ chỉ phản ánh giao dịch và kết quả đã đối soát; không mặc định có live dispatch/Pick List/GDN tracking nếu chưa có nguồn dữ liệu riêng.

```mermaid
flowchart TD
    A["Chọn Company / Division / Branch"] --> B["Single / Paste / Excel"]
    B --> C["GET theo Style / OC / FPO, Article tùy chọn"]
    C --> D["Chọn FPO, tuyến kho và material"]
    D --> E["Auto Fill Open Qty / Manual Qty"]
    E --> F{"Review và validation"}
    F -->|"Chưa đạt"| D
    F -->|"User xác nhận"| G["POST WFX"]
    G --> H["WFX revalidate / tạo giao dịch"]
    H --> I["Allocation / GDI nếu áp dụng"]
    I --> J["Result / History / Export"]
```

### 10.4. Next steps GDI

1. Review giao diện với chị Lợi và key users PUR/MER; xác nhận input/output, dropdown, filter, bulk workflow và tracking.
2. Xác minh GET enhancement trên test server; test partial Style/Article và multi-FPO.
3. Kiểm thử GET/POST end-to-end, field mapping, quantity, same/different site và lỗi.
4. Hoàn tất UAT sign-off; follow-up WFX về live API, credential và production configuration.
5. Chỉ release sau khi giao dịch, reference, phân quyền và fallback đã được kiểm chứng.

Target cuối tháng 12/2026 là kế hoạch trước đó; meeting chưa tái xác nhận mốc này. Không chuyển trạng thái sang production-ready chỉ vì UI hoặc API test đã có.

## 11. Kiến trúc dùng chung cho PUR Automation (đề xuất)

```mermaid
flowchart TD
    A["Material Allocation"] --> D["Shared Application Services"]
    B["GDI Automation"] --> D
    C["AD Order Automation"] --> D
    D --> E["Excel Parser / Master Data / Mapping"]
    D --> F["Validation / Queue / Audit / History"]
    E --> G["WFX API"]
    E --> H["Excel Engine"]
    E --> I["Supplier Interface"]
    F --> G
    F --> H
    F --> I
```

| Thành phần | Khả năng tái sử dụng |
|---|---|
| Excel Parser / Paste Grid | GDI, AD Portal, Order Form |
| Master Context / Dropdown | Company, Division, Branch, Customer, Supplier, Item theo module |
| Mapping / Validation | Shared framework; quy tắc từng nghiệp vụ riêng |
| Batch Queue | Kiểm soát xử lý nhiều request theo interface |
| Audit / History | Trace từ input đến output và trạng thái giao dịch |
| WFX Adapter | ERP GET/POST theo contract đã xác nhận |
| Supplier Adapter | Interface chính thức hoặc phương thức được phép |
| Template Engine | RFID, Matchbook; versioned mapping |

Không mở thêm dự án xây platform lớn tại thời điểm này. Chỉ tái sử dụng component phù hợp để giảm effort mà không làm chậm từng release. Các module không được chia sẻ business rule hoặc credential một cách mặc định.

## 12. Priority và đánh giá hiệu quả

| Use Case | Workload sơ bộ | Chuẩn hóa | Dependency | Priority đề xuất |
|---|---|---|---|---|
| AD – Update Existing Quantity | Rất cao | Khá cao | Supplier Portal | P0 |
| AD – Create New Order | Cao | Trung bình–cao | Supplier Portal | P0 |
| GDI – API/UI/UAT | Đã đầu tư phát triển | Cao | WFX / production API | P0 |
| AD – RFID Order Form | Cao so với form khác | Khá cao | CMS/PO/printing rules | P1 |
| AD – Matchbook Order Form | Cao so với form khác | Trung bình | Rule và template | P1 |
| Các Order Form khác | Chưa đo | Thấp–trung bình | Nhiều format | P2 |
| Email Extraction | Chưa đo | Thấp nếu input tự do | Bảo mật / format | P2 |
| Toàn bộ NCC | Chưa đo | Thấp | Nhiều hệ thống | Ngoài MVP |

P0 = cần để chứng minh feasibility hoặc release core; P1 = tiếp theo nếu đủ nguồn lực và dữ liệu; P2 = hoãn đến khi có căn cứ workload/ROI. Priority này là đề xuất, chưa phải phê duyệt ngân sách/nguồn lực.

### 12.1. Baseline cần đo

| Metric | Mục đích |
|---|---|
| PO/ngày hoặc tuần | Volume thực tế |
| Dòng/PO và số item | Độ lớn thao tác lặp |
| Thời gian tạo Order Form | Baseline Excel automation |
| Thời gian nhập portal/PO | Baseline Portal automation |
| Tỷ lệ Create vs Update | Chọn POC đầu tiên |
| Số lần nhập lại quantity | Đo workload lặp |
| Tỷ lệ lỗi Color/Size/SKU | Độ khó matching |
| Thời gian chuẩn bị, review, exception | Net saving sau automation |

### 12.2. Công thức ROI thời gian (minh họa)

```text
Hours saved/month = Orders/day × Working days/month
                    × (Manual minutes/order − Assisted minutes/order) / 60
Person-days saved = Hours saved/month / 8
```

| Giả định minh họa | Giá trị |
|---|---:|
| Orders/day | 20 |
| Working days/month | 22 |
| Manual minutes/order | 20 |
| Assisted minutes/order (gồm review) | 5 |
| Manual effort/month | 146.7 giờ |
| Assisted effort/month | 36.7 giờ |
| Net saving/month | 110 giờ |
| Quy đổi ngày công 8 giờ | 13.75 ngày |

Các số trên chỉ minh họa cách tính, không phải kết quả khảo sát. Cần đo cả chuẩn bị file, thao tác còn lại, thời gian review và exception. Không dùng ước tính này để tuyên bố ROI đã đạt. Nếu automation tốn thời gian hơn, giữ kết quả chênh lệch âm thay vì báo tiết kiệm.

## 13. Revised Roadmap – Khung 8 tuần AD (đề xuất)

Thời gian tính từ khi có đủ file mẫu, quyền truy cập phù hợp và nguồn lực. Không gộp release AD với GDI.

| Phase | Tuần | Deliverables | Exit criteria |
|---|---|---|---|
| Discovery & Feasibility | 1–2 | Sample files, AS-IS, baseline, quyền truy cập, interface, mapping | Có phương thức tích hợp được phép và test data |
| Update Existing | 2–4 | POC cập nhật Qty, mapping, Save và reference | Đúng key/Qty, không sửa field ngoài scope |
| Create New | 4–5 | Add/Copy dòng, thuộc tính, Save, tracking | Đơn mở lại được, không tự Submit |
| UAT & Hardening | 6–7 | Real cases, regression, exception/retry, SOP | P0 tests đạt, lỗi nghiêm trọng đóng |
| Controlled Release | 8 | Pilot key users, support và fallback | Business/IT sign-off |
| Order Form POC (song song nếu đủ nguồn lực) | 5–8 | RFID/Matchbook mapping và mẫu output | Đối chiếu form với business |

```mermaid
gantt
    title AD Automation – 8 tuần tham khảo (ngày bắt đầu minh họa)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Portal
    Discovery & Feasibility :a1, 2026-12-07, 14d
    Update Existing POC :a2, 2026-12-14, 21d
    Create New Order :a3, 2026-12-28, 14d
    UAT & Hardening :a4, 2027-01-11, 14d
    Controlled Release :a5, 2027-01-25, 7d
    section Order Form (optional parallel)
    RFID / Matchbook POC :b1, 2027-01-04, 28d
```

Ngày trong Mermaid chỉ nhằm biểu diễn khung tuần, không phải lịch đã thống nhất. Nếu không có interface được phép hoặc dữ liệu test, dừng tại feasibility gate và điều chỉnh scope. Nếu nguồn lực hạn chế, ưu tiên Update Existing trước; RFID/Matchbook không là điều kiện bắt buộc để release Portal.

## 14. Master Action Items / Requirements

| ID | Module | Requirement / Action | Chi tiết thực hiện / Acceptance sơ bộ | Priority | Owner đề xuất |
|---|---|---|---|---|---|
| AD-01 | Discovery | Thu thập sample files | CMS, WFX PO, working Excel và Order Form đã hoàn thành | P0 | PUR – chị Hiền |
| AD-02 | Discovery | Thu thập nhiều real cases | RFID, Matchbook, portal items, các trường hợp lỗi | P0 | PUR |
| AD-03 | Discovery | Đo workload | PO, số dòng, thời gian chuẩn bị/nhập/review | P0 | BA + PUR |
| AD-04 | Portal | Interface chính thức | Xác minh API, Excel Import, điều kiện tích hợp | P0 | BA + Dev + NCC |
| AD-05 | Portal | Technical Feasibility | Authorization, session, form, Save, sandbox | P0 | Dev + Infra |
| AD-06 | Data | Phân tích Excel | Schema, PO key, color, size, SKU, Qty | P0 | BA + Dev |
| AD-07 | Data | Size Mapping | 0/00, dấu ngoặc, suffix, Regular/Short | P0 | BA + Dev + PUR |
| AD-08 | Data | Color Mapping | Exact, normalized, approved alias; exception review | P0 | Dev + PUR |
| AD-09 | Data | Import Validation | Missing key, duplicate, invalid Qty, ambiguous match | P0 | Dev |
| AD-10 | Portal | Update Existing POC | Cập nhật đúng Qty trên dòng có sẵn | P0 | Dev |
| AD-11 | Portal | Create New POC | Add/Copy, điền dữ liệu, Save | P0 | Dev |
| AD-12 | Portal | Save-only | Không Submit/Confirm tự động | P0 | Dev + QA |
| AD-13 | Portal | Order Reference | Đọc reference thật; xác minh mở lại được | P0 | Dev |
| AD-14 | Portal | Duplicate Protection | Timeout/retry không tạo đơn trùng | P0 | Dev |
| AD-15 | UI | Context Dropdown | Customer, Supplier, Item, Operation và context chung | P0 | Frontend |
| AD-16 | UI | Excel / Paste | Dùng workbook PUR, giảm nhập lại | P0 | Frontend + Backend |
| AD-17 | UI | Preview Grid | PO, Item, Color, Size, Qty cũ/mới | P0 | Frontend |
| AD-18 | UI | Mismatch Review | User xác nhận các match không rõ | P0 | Frontend |
| AD-19 | UI | Result History | Saved Order, Reference, Status, Error | P0 | Dev |
| AD-20 | Bulk | Batch Processing | Queue nhiều PO, concurrency có kiểm soát | P1 | Backend |
| AD-21 | Bulk | Export Results | Kết quả theo PO và dòng | P1 | Dev |
| AD-22 | RFID Form | Mapping Spec | CMS/PO/Printing Rules → RFID Form | P1 | BA + PUR |
| AD-23 | RFID Form | Price Rules | Chỉ điền giá đúng size được chỉ định | P1 | BA + Dev |
| AD-24 | Matchbook Form | Mapping Spec | Copy/AW, Inseam, Size, Color, Qty | P1 | BA + PUR |
| AD-25 | Matchbook Form | Template Analysis | Validation, formula, hidden sheet, VBA | P1 | Dev |
| AD-26 | Mer Input | Chuẩn hóa input | Đưa yêu cầu in từ email vào Excel có cấu trúc | P1 | MER + PUR + BA |
| AD-27 | Template | Version Management | Template theo Customer/Supplier/Item | P1 | Dev |
| AD-28 | UAT | Real-case Testing | Đối chiếu từng field, ngoại lệ, Saved vs Confirmed | P0 | QA + PUR |
| AD-29 | Release | SOP & Training | Upload, review, save, user confirm, manual fallback | P0 | BA + PUR |
| GDI-01 | GDI UI | User Review | Review input/output với chị Lợi và key users | P0 | BA + PUR/MER |
| GDI-02 | GDI API | GET Enhancement | Xác minh Style/Article search trên test | P0 | Dev + WFX |
| GDI-03 | GDI API | GET/POST Validation | End-to-end Allocation/GDI, mapping và lỗi | P0 | Dev + QA |
| GDI-04 | GDI Release | Production Deployment | Follow-up live API sau UAT | P0 | WFX + Infra |
| GDI-05 | GDI Release | Business Sign-off | Nghiệm thu và controlled rollout | P0 | BA + Business |

Toàn bộ action items là đề xuất backlog sau khảo sát, không mặc định đã giao việc hoặc đang thực hiện. Chị Hiền, chị Lợi là các đầu mối được nhắc đến; assignment và due date chính thức cần xác nhận. Không gắn các ID trên với Jira issue key khi chưa có mapping thật.

## 15. Minimum UAT Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| UAT-AD-01 | Create New Order | Đúng item, size, fit, Qty |
| UAT-AD-02 | Update Existing | Chỉ đổi Qty cần thiết |
| UAT-AD-03 | Buyer PO không tồn tại | Báo lỗi, không tạo nhầm |
| UAT-AD-04 | Nhiều màu cùng PO | Match đúng màu |
| UAT-AD-05 | Size 0 / 00 | Không mất leading zero hoặc nhầm size |
| UAT-AD-06 | Regular / Short | Không nhầm fit |
| UAT-AD-07 | Color mismatch | User xác nhận trước khi ghi |
| UAT-AD-08 | Nhiều SKU cùng size | Không update nếu chưa phân biệt |
| UAT-AD-09 | Portal Qty khác Excel | Dùng Qty đã được PUR xác nhận |
| UAT-AD-10 | Dữ liệu thiếu | Không tạo/sửa sai giao dịch |
| UAT-AD-11 | Session timeout | Dừng an toàn, giữ trạng thái |
| UAT-AD-12 | Save thành công | Reference thật, mở lại được |
| UAT-AD-13 | Save chưa rõ kết quả | Không tự tạo lại, reconcile |
| UAT-AD-14 | User chưa Confirm | Không gửi đơn chính thức |
| UAT-AD-15 | RFID Price Rule | Giá đúng size; các size yêu cầu blank phải blank |
| UAT-AD-16 | Matchbook Inseam | Đúng range và format |
| UAT-AD-17 | Template thay đổi | Phát hiện không tương thích |
| UAT-AD-18 | Nhiều PO | Trace từng đơn và lỗi |

Các case này là danh sách đề xuất, chưa có kết quả Pass/Fail. Với GDI, giữ bộ UAT hiện hành: OC/FPO/Style/Article, multi-FPO mapping, stock/quantity, equivalent article, site routing, same/different site, response/reference, timeout, security và user review.

## 16. Definition of Done

### AD Supplier Portal Automation

PUR cung cấp Excel đã xác nhận, tool xác định đúng PO/Item/Color/Size/Fit/SKU khi áp dụng, tạo hoặc cập nhật đúng dòng, Save thành công và trả reference thực tế để user mở lại, kiểm tra và Confirm thủ công. Các case không xác định được phải dừng và chuyển user xử lý. Có bằng chứng UAT, phương thức tích hợp được phép, fallback và không tạo đơn trùng.

### AD Order Form Automation

PUR cung cấp CMS/PO/printing rules và template phù hợp để tạo RFID hoặc Matchbook Order Form đúng format, thông tin in, Qty theo SKU/Size và reference PO. Output được business đối chiếu với form chuẩn; không phát sinh yêu cầu mở rộng toàn bộ item để đạt DoD.

### GDI Automation

PUR/MER sử dụng PPJ UI để tìm kiếm, chọn FPO/material, chuẩn bị và tạo Stock FPO Material Allocation qua WFX API, nhận GDI No. khi có GDI, trạng thái và lỗi chính xác; có trace/history. Chỉ release sau khi API được nghiệm thu, live và đủ điều kiện vận hành.

## 17. Decision Log / Open Points

| Nội dung | Phân loại | Ghi chú / Dependency |
|---|---|---|
| Tập trung Target/AD trước | Định hướng đã trao đổi thống nhất | Không mở tất cả customer/NCC |
| Không phát triển toàn bộ Order Form | Định hướng đã trao đổi thống nhất | Quá nhiều item/template |
| RFID và Matchbook trong scope form | Đã thống nhất trong trao đổi | Cần file mẫu để khóa mapping |
| Portal là điểm nghẽn cần ưu tiên | Kết luận khảo sát | Cần đo baseline và feasibility |
| Portal có Create/Update | User đã demo | Cần xác minh theo từng item |
| Excel-first | Hướng triển khai được trao đổi | Schema vật lý chưa chốt |
| Save-only, user Confirm | Ranh giới được trao đổi | Kiểm thử không phát sinh submit |
| Đưa printing rules vào Excel | Đề xuất phối hợp Mer | Mẫu và owner cần thống nhất |
| Template Registry | Đề xuất kỹ thuật | Chưa phê duyệt |
| AD roadmap 8 tuần | Đề xuất kế hoạch | Phụ thuộc quyền, mẫu, nguồn lực |
| AD API/Import và quyền tích hợp | Chưa xác nhận | Feasibility gate |
| Mapping SKU/Size/Color, template | Chưa xác nhận | File gốc + business review |
| AD item names VBS/PVS | Chưa xác nhận | Đối chiếu tên/mã thực tế |
| GDI API production | Meeting cho biết còn test | Follow-up WFX |
| GDI GET Style/Article version | Chưa xác nhận | Test server / deployment evidence |
| GDI user review và sign-off | Chưa có kết quả trong meeting | Chị Lợi / business |
| Ngày release chính thức | Chưa chốt | Theo exit gates |

## 18. Kết luận và hướng hành động

| Thứ tự đề xuất | Workstream | Next action |
|---|---|---|
| 1 | AD Supplier Portal | Thu thập file, xác minh quyền/interface, POC Update Existing Quantity trước |
| 2 | GDI | Tiếp tục độc lập: user review, API validation, UAT, live deployment |
| 3 | AD Order Form | RFID/Matchbook; chuẩn hóa đầu vào với Mer, đối chiếu template |
| 4 | Other Items/Suppliers | Chưa triển khai; chỉ mở rộng khi volume và ROI đủ căn cứ |

Điểm thay đổi quan trọng là chuyển trọng tâm từ tạo file sang giảm thao tác nhập liệu thực tế trên AD Portal. Không loại bỏ Order Form nhưng giới hạn hai item có workload cao theo user. Bước tiếp theo cần thu thập nhiều file thực tế từ chị Hiền, đánh giá feasibility được phép, chứng minh POC Update Quantity, song song với hoàn thiện GDI cùng chị Lợi và WFX.

## Phụ lục A – Traceability theo transcript

| Timestamp | Nội dung được ghi nhận |
|---|---|
| 03:52–06:47 | CMS bắt buộc đối với luồng được demo; thông tin bổ sung theo item; WFX PO và Order Form |
| 06:47–11:55 | Ghép color/style; retail price chỉ cho size được chỉ định; đề xuất đưa rule vào Excel |
| 12:38–18:16 | Quantity từ WFX; mapping size/SKU; khác biệt ký hiệu size; dùng Excel thay cho copy thủ công theo thứ tự |
| 18:43–23:16 | Nhiều màu/item/form; đặt tên theo PO; đề xuất batch theo folder |
| 23:57–37:22 | Matchbook: artwork/copy, size suffix, inseam, department, template |
| 38:02–47:29 | Thông tin Matchbook trong email; phân chia item/folder; nhiều form riêng |
| 47:29–52:51 | Quá nhiều item/form; chọn RFID và Matchbook trước |
| 53:30–58:35 | Hạn chế mass import theo user; khảo sát truy cập portal |
| 58:35–1:10:27 | Create flow; Add/Copy dòng, Qty, customer reference, Local Delivery, Save và mở lại |
| 1:14:53–1:25:27 | Buyer-released data; tìm PO/color/size, sửa Qty, lặp item, Save/Submit distinction |
| 1:25:27–1:30:40 | Excel-first, yêu cầu file mẫu, ưu tiên nhập liệu portal |
| 1:31:17–1:32:27 | GDI UI, dữ liệu test, API chưa live theo meeting, review với chị Lợi |

**Nguồn chính:** `Pasted text(20261203-034945).txt` – transcript PUR – AD AUTOMATION, 02/12/2026.  
**Video tham chiếu trong transcript:** https://www.youtube.com/watch?v=o1pWzBo51HQ  
**Ngữ cảnh GDI:** WFX Stock FPO Material Allocation GET/POST API, SRS GET enhancement v1.0 ngày 28/10/2026, phản hồi WFX về target 17/11/2026, đặc tả PPJ GDI đã thống nhất trước đó.

**Giới hạn:** Tài liệu dựa trên transcript được cung cấp, không phải kiểm tra độc lập video hoặc portal. Chưa có workbook CMS, WFX PO, AD template và working Excel gốc của buổi khảo sát để khóa mapping vật lý. Chưa xác nhận quyền tích hợp, API AD, ROI, nguồn lực hoặc lịch release mới. Các ví dụ, UI, kiến trúc, roadmap, action items và tiêu chí UAT là đề xuất phân tích, không phải kết quả triển khai.

**Publishing note:** File sử dụng Markdown chuẩn và Mermaid code fences. Obsidian hoặc trình render hỗ trợ Mermaid sẽ hiển thị sơ đồ; BookStack PPJ cần Mermaid Viewer tương thích hoặc chuyển sơ đồ sang SVG/drawing. Wireframe và bảng ROI được trình bày tĩnh để dễ copy/publish; không có widget tương tác.
