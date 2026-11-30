# PUR.GDI_AUTOMATION — Tổng quan dự án & đặc tả Input/Output

| Thông tin | Nội dung |
|---|---|
| Project / Jira key | PUR.GDI_AUTOMATION / PUR |
| Phạm vi | Common GDI for FPO / Stock FPO Material Allocation |
| Đối tượng sử dụng | Purchasing (PUR), Merchandising (MER) |
| Hệ thống | PPJ Automation UI + PPJ Backend + WFX ERP |
| Mục đích tài liệu | Thống nhất luồng nghiệp vụ, dữ liệu đầu vào/đầu ra và yêu cầu triển khai cho Business, BA, Dev và QA |
| Phiên bản | 1.0 — tổng hợp ngày 30/11/2026 |

## 1. Bài toán và mục tiêu

Hiện tại, PUR/MER phải tìm đơn hàng trên WFX, xác định FPO, chọn kho và nhóm NPL, tải Material Allocation, nhập hoặc Auto Fill số lượng, Issue, sau đó tra cứu GDI No. và cập nhật file Excel theo dõi. Thời gian tạo GDI từng đơn được ghi nhận khoảng 2–5 phút; chưa có số đo đầy đủ cho toàn bộ thời gian tìm kiếm, kiểm tra và theo dõi.

Dự án xây dựng ứng dụng PPJ để giảm thao tác lặp lại, đặc biệt khi xử lý nhiều Style/OC/FPO. User chỉ cung cấp thông tin cần thiết để xác định công việc và xác nhận cấp phát. Dữ liệu nghiệp vụ lấy từ WFX; WFX thực hiện kiểm tra cuối và tạo giao dịch chính thức.

**Phân định trách nhiệm:** PPJ xây UI, xử lý Excel, mapping, điều phối request và theo dõi kết quả; WFX cung cấp API, dữ liệu chính thức, quy tắc tồn kho và giao dịch. Đây là automation tích hợp API, không yêu cầu LLM/AI để tính số lượng hoặc tạo GDI.

### Phạm vi Phase 1

| Trong phạm vi | Ngoài phạm vi / chưa chốt |
|---|---|
| Tìm Style/OC/FPO và NPL cần cấp; chọn FPO | Các loại GDI khác, GTAS outbound / Sales ASN |
| Full Issue, nhập lượng cấp một phần theo quyền và rule WFX | Unreserve/điều chuyển allocation ngoài luồng GDI này |
| Fabric, trims, bao bì và nhóm NPL được WFX hỗ trợ | Auto Fill as per PD: chưa có logic/API xác nhận |
| Single Entry, Paste List, Excel Upload và cập nhật hàng loạt dữ liệu chuẩn bị | Sửa/hủy GDI đã tạo qua API: chưa có contract |
| Tạo giao dịch qua POST; kết quả, lịch sử PPJ, xuất Excel | Đồng bộ trạng thái Pick List, GDN, dispatch thực tế: cần nguồn/API riêng |

## 2. Trạng thái API và phụ thuộc

| Hạng mục | Trạng thái có căn cứ |
|---|---|
| GET/POST Stock FPO Material Allocation | WFX xác nhận đã triển khai trên PPJ test server trong email tháng 10/2026; đã cung cấp tài liệu request/sample. Chưa có kết quả PPJ UAT sign-off trong hồ sơ hiện có. |
| GET tìm theo FPO/OC | BRD GET và SRS WFX xác nhận hỗ trợ. Tài liệu triển khai minh họa FPONo; cần kiểm thử OC thực tế. |
| GET mở rộng Style/Article | SRS v1.0 ngày 28/10/2026; WFX thông báo ngày 04/11 dự kiến giao 17/11/2026. Chưa có bằng chứng giao đúng hạn, triển khai live hoặc nghiệm thu sau mốc này. |
| Auto Fill | WFX xác nhận dựa trên Open Qty; full/partial và các tình huống phân tách nguồn cần kiểm thử. |
| GET → POST codes | WFX cam kết bổ sung mã cần thiết, nhưng sample GET tháng 10 chưa thể hiện đầy đủ. |
| Release PPJ | Kế hoạch đã điều chỉnh hướng tới cuối tháng 12/2026. Đây là mục tiêu kế hoạch, không phải cam kết go-live đã xác nhận. |

## 3. Luồng nghiệp vụ TO-BE

```mermaid
flowchart TD
    A[Đăng nhập PPJ và chọn Company / Division / Branch] --> B{Cách nhập}
    B --> C[Single Entry]
    B --> D[Paste List]
    B --> E[Excel Upload]
    C --> F[Tìm theo Style / OC / FPO và Article tùy chọn]
    D --> F
    E --> F
    F --> G[GET WFX: danh sách FPO và vật tư]
    G --> H[Chọn đúng FPO / OC / tuyến kho / nhóm NPL]
    H --> I[Chọn dòng vật tư và Auto Fill hoặc nhập Issue Qty]
    I --> J{Review và kiểm tra dữ liệu}
    J -->|Thiếu hoặc sai| H
    J -->|User xác nhận| K[PPJ điều phối POST theo FPO và tuyến hợp lệ]
    K --> L[WFX kiểm tra và tạo Allocation / GDI nếu áp dụng]
    L --> M[Trả kết quả thực tế / lỗi / chưa xác định]
    M --> N[Lịch sử PPJ và xuất Excel]
```

- **Luồng bao/thùng:** user thường có OC từ file theo dõi; tìm OC, chọn FPO tương ứng và đúng loại bao/thùng. Tách carton và polybag theo tuyến cấp phát nghiệp vụ: carton thường về thẳng nhà máy, polybag có thể về kho trước. Không tự suy đoán tuyến kho.
- **Luồng cấp NPL theo mã hàng:** user thường biết Style (có thể chỉ nhớ một phần tên) và Article. Một Style có thể có nhiều OC/HOL/LOT/FPO; cho phép chọn đúng OC hoặc nhiều FPO phù hợp nếu muốn cấp toàn bộ Style. Không mặc định chọn tất cả kết quả tìm gần đúng.
- Các nhóm vải, phụ liệu may, nhãn, dây kéo, chỉ… có thể do nhiều người phụ trách; cần giới hạn theo nhóm vật tư và quyền thực tế để tránh cấp nhầm phần việc của người khác. Quy tắc phân quyền chi tiết cần Business/WFX xác nhận.

## 4. Input nghiệp vụ — user cần nhập gì?

### 4.1. Thông tin chung: chọn một lần qua dropdown

| Field UI | Control | Bắt buộc / hành vi | Nguồn |
|---|---|---|---|
| Company | Searchable dropdown | Bắt buộc; chỉ company được phép thao tác | Master WFX / mapping PPJ được xác nhận |
| Division | Dropdown | Bắt buộc; phụ thuộc company | Master đã xác nhận |
| Branch | Dropdown | Chọn trong phạm vi quyền; quan hệ với division cần xác nhận | Master / mapping đã xác nhận |
| User | Read-only từ đăng nhập | Không nhập lại tài khoản trong file | PPJ identity và WFX user mapping |
| From Site | Searchable dropdown | Bắt buộc trước POST; áp dụng chung hoặc theo FPO | WFX / mapping được xác nhận |
| Linked Site / Linked Store | Searchable dropdown | Bắt buộc trước POST; chỉ site hợp lệ với FPO | WFX / mapping được xác nhận |
| Category | Dropdown | Chọn nhóm phù hợp; ALL chỉ là lựa chọn rõ ràng | Master WFX |
| Product Group | Cascading dropdown | Theo Category | Master WFX |
| Sub Category | Cascading dropdown | Optional cho user; dùng mã hợp lệ hoặc `[ALL]` nếu được phép | Master WFX |

Dropdown hiển thị tên dễ hiểu, giữ ID/code ở backend. Có thể preselect khi dữ liệu xác định duy nhất. Khi đổi Company/Division/Branch hoặc kho phải kiểm tra lại dữ liệu và lựa chọn phụ thuộc, không giữ giá trị không còn hợp lệ. Kho chung chỉ là giá trị mặc định; từng FPO/tuyến có thể cần giá trị khác.

### 4.2. Input tìm kiếm

| Field | Kiểu | Quy tắc |
|---|---|---|
| Search By | Dropdown | Style / OC No. / FPO No. |
| Search Value | Text / paste nhiều dòng | Ít nhất một Style, OC hoặc FPO theo mode đã chọn |
| Article | Text search hoặc searchable multi-select | Optional; tìm theo tên hoặc mã NPL; giới hạn vật tư cần xử lý |
| OC/FPO selection | Danh sách / checkbox | Chọn rõ kết quả cần xử lý, đặc biệt khi một Style có nhiều OC/FPO |
| Issue Qty | Number input trên grid | Auto Fill hoặc sửa thủ công theo từng dòng |
| Remark | Text optional | Ghi chú nội bộ PPJ; không mặc định truyền WFX |

**FPO không bắt buộc tại thời điểm tìm kiếm khi enhancement hỗ trợ Style**, nhưng phải xác định FPO trước khi tạo POST.

### 4.3. Quy tắc GET mới (theo SRS WFX ngày 28/10)

| Style | Article | OCNo | FPONo | Kỳ vọng theo SRS |
|---|---|---|---|---|
| Có | Không | — | — | Tìm theo Style |
| Có | Có | — | — | Tìm FPO và vật tư thỏa cả Style và Article |
| — | — | Có | — | Tìm theo OC |
| — | — | — | Có | Tìm theo FPO |
| — | Có | Có | — | Lọc Article trong OC — cần xác nhận do SRS có mô tả chưa nhất quán |
| — | Có | — | Có | Lọc Article trong FPO — cần xác nhận tương tự |
| — | Có | — | — | Không hợp lệ |
| — | — | — | — | Không hợp lệ |

Style hỗ trợ partial match trên Style Name, Style Code hoặc Buyer Style Reference; Article hỗ trợ partial match trên Article Name hoặc Article Code. Ví dụ `445149 TEST CASE` tìm bằng `149`, `TEST`, `CASE`; `075LOPV` tìm bằng `LO`, `LOPV`, `PV`. Các FPO Completed/Closed/Cancelled được yêu cầu loại khỏi kết quả theo SRS enhancement; cần kiểm thử ảnh hưởng tới lookup theo OC/FPO cũ.

**Điểm cần xác nhận:** bảng parameter trong SRS vẫn ghi FPONo/OCNo mandatory và Style bắt buộc với Article, trong khi phần logic cho phép Style độc lập hoặc Article đi cùng một trong Style/OC/FPO. Dùng phần logic làm thiết kế mục tiêu, yêu cầu WFX xác nhận contract cuối và test trên server. Không giả định enhancement đã live.

## 5. Input hàng loạt — Excel tối giản

### 5.1. Format `GDI_IMPORT.xlsx`

Sheet `GDI_IMPORT`; dòng 1 là header. User chọn Company/Division/Branch, Search By và các bộ lọc chung trên UI trước khi import.

| Tên cột | Kiểu | Required | Quy tắc |
|---|---|---|---|
| `ReferenceNo` | Text | Có | Style, OC hoặc FPO tương ứng với Search By trên UI |
| `ArticleCode` | Text | Không | Mã Article chính xác; trống thì dùng phạm vi vật tư đã được chọn/xác nhận trên UI |
| `IndentNo` | Text | Không | Dùng khi cần chỉ định dòng; không phải lúc nào cũng đủ để xác định duy nhất |
| `IssueQty` | Decimal | Không | Trống = Auto Fill theo OpenQty trên dòng đã chọn; có giá trị = lượng user yêu cầu |
| `Remark` | Text | Không | Ghi chú nội bộ |

Chỉ `ReferenceNo` là bắt buộc trong file. Có thể chấp nhận file một cột `ReferenceNo`; các cột optional không có được hiểu là trống. Template chuẩn có đủ 5 cột để hỗ trợ ngoại lệ. Giữ mã dưới dạng text, không tự chuyển sang số; không yêu cầu công thức Excel.

Ví dụ minh họa (Search By = OC; mã không phải dữ liệu được xác nhận tồn tại):

| ReferenceNo | ArticleCode | IndentNo | IssueQty | Remark |
|---|---|---|---:|---|
| OC-001 | | | | Cấp nhóm NPL đã chọn |
| OC-002 | ZIPPER-001 | | | Cấp dây kéo |
| OC-003 | LABEL-002 | IND-003 | 250 | Cấp một phần |

Nếu Search By = Style, `ReferenceNo` chứa từ khóa Style. Có thể chọn Article bằng filter chung trên UI để tránh lặp trong file. Kết quả partial match cần được xác nhận trước khi mở rộng thành material lines.

**Không yêu cầu nhập vào Excel:** CompanyCode, DivisionCode, site codes, ArticleID, OpenQty, StockQty, UOM, Style/OC/FPO mapping hay API credentials. Hệ thống truy xuất hoặc giữ mã từ dropdown và nguồn được xác nhận.

### 5.2. Xử lý file và mass actions

1. Parse Excel/Paste → giữ số dòng gốc → kiểm tra format → GET WFX theo reference duy nhất trong cùng context.
2. Hiển thị các FPO/material phù hợp → cho chọn đúng phạm vi, resolve trường hợp trùng mã hoặc nhiều FPO.
3. Mass Apply From Site, Linked Site, Category, Product Group, Sub Category, Article filter cho dòng được chọn; hỗ trợ Fill Down, Auto Fill Selected, Clear Qty và Remove Selected.
4. Review kết quả, lỗi và cảnh báo trước khi user xác nhận gửi. Chỉ gửi những nhóm đã đủ dữ liệu và được chọn; không POST ngay sau upload.
5. Chạy queue có giới hạn tải, lưu kết quả từng request, xuất Excel.

Nếu Article/Indent trống, không được tự động cấp mọi NPL vượt ngoài phạm vi user đã chọn. Nếu `IssueQty` có giá trị và match nhiều FPO, variant, indent hoặc stock site, bắt buộc user xác định dòng hoặc phân bổ lượng; không nhân bản quantity cho tất cả dòng. Phát hiện cả dòng import trùng và overlap sau khi mở rộng, không tự cộng dồn. `IssueQty = 0` là giá trị đã nhập, không phải blank; không tạo giao dịch cho dòng 0. Không tự bỏ qua lỗi của dòng bị ảnh hưởng.

## 6. Input từ WFX — dữ liệu GET hệ thống cần lấy

GET `GetStockFPOMaterialAllocationData`. Baseline: `FPONo` hoặc `OCNo`; enhancement: `Style`, `Article` theo mục 4.3. Authentication bằng API Key/Secret Key theo member company, backend xử lý; không lưu trong browser hoặc file import.

| Nhóm | Field trong sample GET tháng 10/2026 | Sử dụng |
|---|---|---|
| Order/FPO | `ProductionOrderNum`, `FPONum`, `OCNum`, `StyleName`, `StyleCode` | Tìm, hiển thị, group và tracking |
| Production | `ProductionQty`, `PlannedStartDate`, `PlannedEndDate`, `FactoryDeliveryDate`, `Factory`, `Status` | Kiểm tra context và khả năng xử lý |
| Linked store | `LinkdedStoreSiteCode` | Danh sách code phân cách bằng dấu phẩy; chọn site đã xác nhận hợp lệ |
| Material/FPO | `FPONum`, `IndentNo`, `ArticleID`, `ArticleCode`, `ArticleName` | Mapping từng dòng; join header theo FPO trong đúng company/context |
| Variant | `ColorCode`, `ColorName`, `SizeCode`, `Equivalent Article (Color/Size)` | Hiển thị và xác định vật tư gốc |
| Classification | `Product Group`, `SubCategory` | Filter; sample chưa có đầy đủ code/ID |
| Demand | `UOM`, `QtyReq`, `QtyReqinclAllowance`, `QtyInstructed`, `QtyUnreseved`, `NetQtyInstructed`, `OpenQty` | Review số lượng, Auto Fill |
| Stock | `AvailableStockInMainOC`, `StockSite`, `StockUOM`, `StockQty` | Review nguồn và lượng stock; không đồng nhất hai chỉ tiêu stock |
| Response envelope | `responseID`, `responseData`, `errorMsg`, `status`, `statusCode` | Kiểm tra thành công/lỗi ở cả HTTP và nghiệp vụ |

Giữ đúng tên field WFX, kể cả `LinkdedStoreSiteCode` và `QtyUnreseved`; normalize về tên nội bộ ở backend. `null` khác `0`; không thay OpenQty bằng QtyReq hoặc gán kho/UOM mặc định để lấp dữ liệu thiếu.

## 7. Quy tắc Issue và mapping POST

### 7.1. Quantity và lựa chọn

| Tình huống | Hành vi PPJ |
|---|---|
| Full Issue | Auto Fill lượng theo OpenQty WFX cho dòng được chọn và đủ điều kiện |
| Partial Issue | User nhập quantity cụ thể; không tự giảm lượng theo tồn kho |
| OpenQty = 0 | Không Issue dòng chuẩn đã hết nhu cầu; ngoại lệ cần rule WFX |
| StockQty nhỏ hơn IssueQty | Cảnh báo và không gửi giá trị biết rõ vượt stock; user sửa hoặc bỏ chọn, WFX vẫn revalidate |
| StockQty / StockSiteCode / StockUOM thiếu | Chưa đủ POST mandatory fields: block dòng, tải lại hoặc xác định nguồn hợp lệ; không tự thay null bằng 0 |
| Nhiều stock site cho cùng nhu cầu | Không Auto Fill toàn bộ OpenQty lặp lại ở từng nguồn; xác nhận cách chia stock theo WFX hoặc yêu cầu user xử lý |
| Equivalent Article | Gửi Original Article details theo xác nhận WFX; mapping variant và nguồn stock phải được kiểm thử |
| Dữ liệu thay đổi trước Submit | Tải lại khi cần, hiển thị chênh lệch và yêu cầu review lại; WFX revalidate tại thời điểm POST |

Không tự áp dụng `MIN(OpenQty, StockQty)` làm Auto Fill mặc định. Số lượng dùng UOM hợp lệ WFX; không tổng hợp số lượng khác UOM thành một tổng duy nhất.

### 7.2. POST API

`SaveStockFPOMaterialAllocationData` — gồm `StockFPOMaterialAllocationHeader.JsonData` và `StockFPOMaterialAllocationMaterialDetail.JsonData`.

| POST field | Bắt buộc theo BRD | Nguồn |
|---|---|---|
| `UserName` | Có | WFX user mapping được cấp quyền từ PPJ login |
| `MemberCompanyCode` | Có | Context/master hoặc GET theo cam kết WFX |
| `CompanyDivisionCode` | Có | Context/master hoặc GET theo cam kết WFX |
| `FPOTranNum` | Có | GET `FPONum` của FPO đã chọn |
| `FromSiteCode` | Có | Dropdown / WFX code hợp lệ |
| `LinkedSiteCode` | Có | Linked store đã chọn từ nguồn hợp lệ |
| `CategoryCode` | Có | Master code hoặc `[ALL]` nếu được phép |
| `ProductGroupID` | Có | Master ID / GET theo cam kết WFX hoặc `[ALL]` |
| `SubCategoryCodeList` | Có | Master code/list / GET theo cam kết WFX hoặc `[ALL]` |
| `ArticleID` | Có | GET Original ArticleID |
| `ColorCode`, `ColorName`, `SizeCode` | Không | GET variant gốc |
| `SizeName` | Không | BRD có, sample POST triển khai không có; xác nhận nếu cần |
| `IndentNo` | Có | GET của dòng thuộc FPO |
| `StockSiteCode` | Có | Code kho tồn từ nguồn WFX được xác nhận; không suy diễn từ tên kho |
| `StockUOM` | Có | GET StockUOM đã kiểm tra |
| `StockQty` | Có | GET StockQty của nguồn tương ứng; WFX kiểm tra lại |
| `IssueQty` | Có | Auto Fill hoặc user nhập và xác nhận |

Sample POST triển khai có cách viết `CompanyDivisionCode` và kiểu dữ liệu khác một số mô tả BRD ban đầu (ví dụ company/division là string trong sample, integer trong bảng BRD). QA cần xác nhận casing, datatype, trường optional và format danh sách code thực tế trước khi freeze mapping.

**Đề xuất MVP:** mỗi POST có một header FPO và các material lines thuộc đúng FPO, cùng context/tuyến kho hợp lệ. PPJ chia queue theo FPO và tuyến; không giả định một POST tạo đúng một GDI hoặc một GDI luôn chỉ chứa một FPO theo business rule WFX. Gộp nhiều FPO vào một POST chưa được xác nhận.

## 8. Output của thao tác GDI Automation

### 8.1. Output WFX

| Kết quả | Nội dung |
|---|---|
| Stock FPO Material Allocation | Giao dịch phân bổ/cấp vật tư theo FPO do WFX tạo |
| Transfer-from-Site GDI | Theo BRD, tạo khi `FromSiteCode` khác `LinkedSiteCode`; cần xác nhận kết quả trường hợp cùng site |
| Success/Failure response | BRD minh họa `Status`, `Message`, `GDI No`, `FPOTranNum`; failure có `Status`, `Message` |

Tài liệu triển khai tháng 10 có sample POST và ảnh kết quả, nhưng chưa đủ contract response dạng text để khẳng định mọi tình huống. Cần kiểm thử raw response, mã giao dịch, trường hợp không có GDI, tạo nhiều GDI và xử lý partial failure.

### 8.2. Output hiển thị trên PPJ UI

| Nhóm | Thông tin |
|---|---|
| Nhận diện | Company, Division, Branch, người thao tác, ReferenceNo, OC, Style, FPO, Article/Indent |
| Tuyến cấp | From Site, Linked Site, Stock Site |
| Quantity | Open Qty/Stock Qty tại lần review, Issue Qty yêu cầu, lượng thực tế nếu WFX trả/xác nhận, UOM |
| Kết quả | GDI No. thực tế, allocation/transaction reference nếu có, trạng thái gửi, thông báo lỗi, thời điểm |
| Truy vết PPJ | Internal Request ID, Batch ID (nếu xử lý nhiều request), dòng Excel nguồn |

Chỉ hiển thị GDI No. khi WFX thực sự trả về hoặc đối soát xác nhận. Không tự sinh GDI No. giả; không hiển thị success trước khi POST thành công. Nếu chỉ tạo Allocation mà không có GDI theo rule WFX, hiển thị đúng loại giao dịch. GDI instruction đã tạo không đồng nghĩa kho đã dispatch hoặc hàng đã nhận.

### 8.3. Output Excel — `GDI_RESULT.xlsx`

Đề xuất 2 sheets: `RESULT` (mỗi request/transaction kết quả một dòng) và `DETAILS` (mỗi material/stock line một dòng, liên kết với Request ID). Một input có thể sinh nhiều FPO và nhiều kết quả, nên phải giữ `SourceRow`.

| Sheet | Cột đề xuất |
|---|---|
| RESULT | SourceRow, ReferenceNo, Company, Division, Branch, OCNo, StyleName, FPONo, FromSite, LinkedSite, RequestID, GdiNo, TransactionType, Status, Message, ProcessedAt |
| DETAILS | RequestID, SourceRow, FPONo, IndentNo, ArticleCode, ArticleName, Color, Size, StockSite, UOM, OpenQty, StockQty, RequestedIssueQty, ConfirmedIssueQty (nếu có), GdiNo, LineStatus, ErrorMessage |

Khi kết quả chưa xác định hoặc không có GDI thì để trống GdiNo và hiển thị trạng thái thích hợp. Không ghi quantity yêu cầu thành lượng đã cấp nếu chưa có bằng chứng. Cho phép xuất cả kết quả lỗi để user follow-up, không mặc định dùng lại file kết quả làm lệnh tạo mới.

## 9. UI/UX và trạng thái xử lý

| Màn hình | Thành phần tối thiểu |
|---|---|
| Create GDI | Global dropdowns; Search By/Value; danh sách FPO; material filters; checkbox grid; Auto Fill; Manual Qty; Review/Confirm & Issue |
| Bulk Workspace | Paste/Upload/Download Template; preview; filter; mass apply; validate; submit selected/valid; tiến độ queue; export |
| GDI History | Filter theo Company, thời gian, user, OC, Style, FPO, GDI No., kết quả; mở chi tiết; copy GDI No. |
| Admin/Dev Diagnostics | API health, request/response đã che dữ liệu nhạy cảm, cấu hình mapping và môi trường theo quyền |

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Ready: Chọn dòng và dữ liệu hợp lệ
    Draft --> Error: Thiếu dữ liệu hoặc chưa resolve
    Error --> Draft: Sửa dữ liệu
    Ready --> Queued: User xác nhận
    Queued --> Processing
    Queued --> Cancelled: Hủy request chưa gửi
    Processing --> Success: WFX xác nhận tạo
    Processing --> Failed: Lỗi xác định, không tạo
    Processing --> Unknown: Timeout / kết quả không rõ
    Failed --> Draft: Sửa và kiểm tra an toàn
    Unknown --> Success: Đối soát xác nhận đã tạo
    Unknown --> Failed: Đối soát xác nhận chưa tạo
```

Đây là trạng thái request của PPJ, không phải enum chính thức của WFX. Warning hiển thị song song với Draft/Ready theo loại cảnh báo. Không tự retry POST khi Unknown; dừng hoặc cách ly nhóm bị ảnh hưởng, đối soát WFX trước khi gửi lại. Batch ID/Request ID nội bộ không thay thế idempotency phía WFX.

## 10. Các yêu cầu cần hoàn thiện trước release

| Hạng mục | Action / tiêu chí | Priority | Owner đề xuất |
|---|---|---|---|
| Search enhancement | Xác nhận UAT/live status; test Style partial + Article khi không có FPONo/OCNo, chọn nhiều FPO đúng quyền | P0 | WFX + PPJ Dev/QA |
| Master & mapping | Bổ sung/xác nhận company, division, branch, user, site codes, category/group/subcategory và dropdown data. Nếu thiếu API, đề nghị WFX cung cấp read-only SP/view/table, cột, join và rule liên quan | P0 | WFX + BA/Data |
| Contract GET/POST | Kiểm tra datatype/casing, stable line/stock source identity, null stock, equivalent article, cùng/khác site, transaction response và lỗi từng nhóm | P0 | WFX + Dev/QA |
| Single & bulk UI | Dựng chung work grid; tối giản file; lookup/preview; chọn đúng phạm vi; Auto Fill/partial; review trước POST | P0 cho single; bulk cần chốt phạm vi release | PPJ Dev + BA |
| An toàn giao dịch | Không POST sample, không tự sinh GDI No., không retry mù; xác nhận phương án đối soát, duplicate protection và grouping | P0 | PPJ Backend + WFX |
| Bảo mật | Xóa credentials khỏi app.js/HTML; rotate key đã xuất hiện trong prototype/tài liệu; backend giữ secret, mask log, phân quyền, tách UAT/PROD; xác nhận kết nối bảo mật | P0 | PPJ Infra + WFX |
| UAT & nghiệm thu | So sánh API với WFX UI và dữ liệu sau giao dịch; kiểm thử nhóm NPL, nhiều FPO, stock thiếu/thay đổi, partial, Excel, lỗi/timeout | P0 | QA + PUR/MER + WFX |
| History & export | Trace từ dòng input tới FPO/GDI thật; trạng thái PPJ rõ ràng, không nhận là trạng thái dispatch live | P0 cho trace/result; history nâng cao theo scope | PPJ Dev |

### Definition of Done

- User có thể tìm bằng OC/FPO hoặc Style + Article khi enhancement đã sẵn sàng; không cần nhớ FPO nếu tìm được bằng Style.
- Dropdown chỉ dùng giá trị hợp lệ, user xác nhận đúng FPO/OC, loại vật tư và kho; không phải nhập technical ID.
- Full/partial Issue được kiểm tra đối chiếu WFX; chỉ tạo giao dịch sau xác nhận, không gửi sai vật tư hoặc sai FPO.
- Nhận và truy vết kết quả thật; xử lý lỗi, timeout và chống tạo trùng có phương án đã kiểm thử.
- Business và IT nghiệm thu luồng chuẩn trước release; nếu bulk chưa được nghiệm thu thì chỉ mở single flow đã đạt và ghi rõ phần còn lại.

## 11. Nguồn và giới hạn của tài liệu

1. Transcript khảo sát PUR/MER ngày 31/07/2026 — `Pasted text(20261023-043559).txt`: hai luồng theo OC và Style, nhu cầu nhiều request, chọn nhóm vật tư, full/partial issue, OC/Style tracking.
2. `PPJ_WFX_Common_GDI_FPO_API_Integration_SRS_V3.0.docx` ngày 30/07/2026 — phạm vi PPJ-owned UI, yêu cầu API và tracking ban đầu.
3. `WFX ERP - Stock FPO Material Allocation API BRD.docx` — POST contract, validation, điều kiện Transfer GDI, sample response.
4. `Pasted markdown(3).md` — BRD GET ban đầu.
5. `PPJ Stock FPO Material Allocation GET POST API.docx` — sample GET/POST triển khai UAT tháng 10/2026.
6. `Get API - GetStockFPOMaterialAllocationData - Need to add additional parameters Style and Article.[V1].docx` — SRS enhancement 28/10/2026.
7. Trao đổi WFX và PPJ trong dự án: xác nhận Auto Fill theo OpenQty, Original Article, GET-to-POST mapping, revalidation và target delivery 17/11/2026.
8. Prototype `index.html`, `app.js`, `style.css` và các trao đổi thiết kế UI/Excel/bulk trong dự án.

Các format Excel, work grid, queue, internal status, transaction grouping và release gate trong tài liệu là thiết kế đề xuất của PPJ, không phải WFX API contract. Không có dữ liệu xác nhận UAT mới nhất hoặc kết quả deployment live sau thông báo 04/11; không gọi API thực tế trong quá trình lập tài liệu này. Tài liệu chủ động không sao chép credentials hoặc URL chứa bí mật từ nguồn.
