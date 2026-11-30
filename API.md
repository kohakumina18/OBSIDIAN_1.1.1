# Tài liệu API stock-guard — Tồn kho & BSC

Phiên bản dữ liệu tham chiếu: tồn kho chụp ngày **28/11/2026**, phiếu nhập (GRN) từ 01/01 đến 27/11/2026.
Quy tắc nghiệp vụ: WS6 v1.1 (đã duyệt 27/11) và bản giải đáp vấn đề ngày 28/11 (ghi đè v1.1 khi mâu thuẫn).

Mục lục

1. [Nguyên tắc chung](#1-nguyên-tắc-chung)
2. [Thuật ngữ](#2-thuật-ngữ)
3. [Tham số dùng chung](#3-tham-số-dùng-chung)
4. [Nguồn dữ liệu và các trường](#4-nguồn-dữ-liệu-và-các-trường)
5. [Các API chỉ số (metrics)](#5-các-api-chỉ-số-metrics)
6. [Các API xem bản ghi chi tiết (drill-down)](#6-các-api-xem-bản-ghi-chi-tiết-drill-down)
7. [Quy tắc tải dữ liệu an toàn cho front-end](#7-quy-tắc-tải-dữ-liệu-an-toàn-cho-front-end)
8. [Bảng tra: từ con số trên dashboard đến bản ghi](#8-bảng-tra-từ-con-số-trên-dashboard-đến-bản-ghi)
9. [Mã lỗi](#9-mã-lỗi)

---

## 1. Nguyên tắc chung

| Mục | Quy ước |
|---|---|
| Địa chỉ gốc | `http://<host>:18800/api/v1` (chạy `python main.py`). Tài liệu tương tác tự sinh (Swagger): `/docs` |
| Phương thức | Chỉ `GET`. API chỉ đọc, không ghi gì vào dữ liệu |
| Định dạng | JSON (UTF-8); xuất file là CSV có dòng tiêu đề |
| Tiền | **VND**, số thực (ví dụ `1287300000000.0` = 1.287,3 tỷ). Giá trị tồn và phiếu nhập đã quy đổi VND |
| Tỷ lệ | **Phân số**, không phải phần trăm: `0.1654` = 16,54%. Front-end tự nhân 100 khi hiển thị |
| `null` ở tỷ lệ | **N/A**: mẫu số bằng 0 hoặc chưa có dữ liệu. Không hiển thị là 0% |
| Ngày | `YYYY-MM-DD`. Tháng dạng `YYYYMM` (ví dụ `202611`) |
| Số lượng | Luôn đi kèm đơn vị tính (UOM). **Không bao giờ cộng số lượng khác UOM** (mét, kg, cái…) |
| Ngày chốt | Mọi chỉ số tính trên **một ngày chụp tồn** (`date`); mặc định là ngày mới nhất có trong hệ thống |
| Tham số danh sách | Lặp lại tham số: `?category=Trims&category=Yarns` |
| CORS | Trình duyệt được gọi thẳng API từ `http://localhost:3000` và `http://127.0.0.1:3000`. Đổi bằng biến môi trường `API_CORS_ORIGINS` (nhiều địa chỉ cách nhau bằng dấu phẩy; `*` = mọi nơi; để trống = không gửi tiêu đề CORS, dùng khi proxy phục vụ cả giao diện lẫn API trên một địa chỉ). Chỉ cho phép `GET`, `OPTIONS` |
| Xác thực | API **không có đăng nhập** (chỉ đọc). Chỉ mở trong mạng nội bộ hoặc đặt sau reverse proxy có xác thực |

Mọi giá trị lọc được truyền xuống ClickHouse dưới dạng tham số, không ghép vào câu SQL. Các tham số dạng lựa chọn
(`scope`, `by`, `flag`, `sort`…) chỉ nhận đúng các giá trị liệt kê trong tài liệu; giá trị khác bị từ chối (mã 422).

---

## 2. Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| **Lô tồn (lot)** | Một dòng tồn kho sau khi gộp: cùng công ty, kho, vị trí, mã hàng, shade/lot, OC, phiếu GRN, màu, size, loại tồn… DWH không có khóa, nên hệ thống ghép 14 cột thành mã `row_key` |
| **Tuổi tồn (age, AgeDays)** | Số ngày từ **ngày GRN** của lô đến ngày chụp tồn |
| **Tồn trên 6 tháng (aged)** | Tuổi tồn **từ 181 ngày** trở lên |
| **Cảnh báo sớm (early warning)** | Lô sẽ vượt mốc 181 ngày trong **30 ngày** tới (tuổi 151–180), nếu vẫn còn tồn |
| **Nhóm tuổi (age band)** | `0-90`, `91-180`, `181-270`, `271-365`, `>365` ngày; `Age Unknown` khi lô không có ngày GRN |
| **NPL (nguyên phụ liệu)** | Category thuộc: Trims, Textiles/Fabric, Yarns, Fiber (danh mục tạm, chờ chốt) |
| **Liability** | Hàng nguyên phụ liệu khách đã thanh toán/bồi hoàn nhưng còn lưu kho; hiện xác định bằng **kho có tên bắt đầu bằng `LBCW`** (13 kho) |
| **Fixed Asset (FA)** | Tài sản cố định. **Không bao giờ tính vào tồn kho** của BSC/KPI |
| **Phạm vi báo cáo (report scope)** | Bộ lọc của báo cáo tuổi tồn cũ: loại Fixed Asset, 129 kho, nhóm hàng TOOLS, công ty VTJNTRANG |
| **GRN** | Phiếu nhập kho (Goods Received Note), bảng `tblGRNDetail` |
| **ASN Supplier** | Phiếu nhập mua từ nhà cung cấp (loại `ASN From Supplier …`). Đây là "nhập mua" trong KPI tồn/nhập |
| **Cancel** | Phiếu hủy một phiếu nhập trước đó; giá trị được **trừ đi** khi cộng tổng |
| **Lỗi FX (nhân tỷ giá hai lần)** | Một số dòng ngoại tệ bị DWH quy đổi VND hai lần. Hệ thống dùng giá trị đã sửa (`value_vnd_fixed`) và gắn cờ `fx_double` |
| **Lô chưa có giá (unvalued)** | Lô có số lượng nhưng giá trị = 0 (chưa có giá vốn). Vẫn giữ trong tổng, thống kê riêng |
| **BSC** | Balanced Scorecard. Phạm vi tồn kho gồm 6 chỉ tiêu: 3.3, 4.1, 4.2, 4.3, 4.4 và KPI tồn/nhập mua YTD |
| **YTD** | Từ đầu năm (01/01 của năm ngày chụp) đến ngày chụp |

---

## 3. Tham số dùng chung

### 3.1. Bộ lọc tồn kho (dùng ở mọi API `/stock/*`, `/drill/stock`, `/meta/dimensions`)

| Tham số | Kiểu | Mặc định | Ý nghĩa | Lấy giá trị ở đâu |
|---|---|---|---|---|
| `date` | ngày | ngày chụp mới nhất | Ngày chụp tồn | `GET /meta/snapshots` |
| `scope` | `report` \| `excl_fa` \| `all` | `report` | Phạm vi dòng tồn, xem 3.2 | Cố định |
| `company` | danh sách | (tất cả) | Công ty (CompanyShortName) | `GET /meta/dimensions` → `company` |
| `category` | danh sách | (tất cả) | Loại hàng | `GET /meta/dimensions` → `category` |
| `site` | danh sách | (tất cả) | Kho (tên kho đầy đủ) | `GET /meta/dimensions` → `site` |
| `bd` | danh sách | (tất cả) | Bộ phận kinh doanh (BD) | `GET /meta/dimensions` → `bd` |
| `sales_group` | danh sách | (tất cả) | Nhóm bán hàng | `GET /meta/dimensions` → `sales_group` |

Giá trị hiện có (28/11, trong phạm vi báo cáo):

- **company** (15): PPJ, VTJ, VTF, DMNT, PPJ-WISER, NHATEXCO, SINNHATRANG, SINVN, VINAKNIT, PHUYEN, PPJ-HNC, HMG,
  PPJ-TIC, SINHK, PPJHUE.
- **category** (7): Trims, Apparel, Textiles/Fabric, Miscellaneous, Yarns, Fiber, Fixed Asset (chỉ có khi
  `scope=all`).
- **site**: 414 kho; **bd**: 19 giá trị (BD1…BD6…); **sales_group**: 47 giá trị (PPJ8, PPJ29…).
- Giá trị **`Unknown`** = ô trống trong DWH. Lọc `bd=Unknown` để xem các lô không có BD.

### 3.2. Phạm vi (`scope`)

| Giá trị | Gồm những gì | Dùng khi | Tổng tồn 28/11 |
|---|---|---|---|
| `report` | Phạm vi báo cáo cũ: bỏ Fixed Asset, 129 kho, TOOLS, VTJNTRANG | Mặc định, đối soát với báo cáo cũ | 1.287,3 tỷ |
| `excl_fa` | Mọi dòng trừ Fixed Asset | Phạm vi theo Finance 28/11 (scope chi tiết còn chờ chốt) | 1.405,5 tỷ |
| `all` | Mọi dòng, kể cả Fixed Asset | Kiểm tra dữ liệu thô | 6.974,2 tỷ |

API BSC và KPI chỉ nhận `report` hoặc `excl_fa`, vì Fixed Asset không bao giờ được tính.

### 3.3. Chiều phân tích (`by`) và giá trị (`key`)

`by` chọn chiều chia nhóm; ở API drill-down, `by` + `key` là **ô / cột biểu đồ người dùng bấm vào**.

| `by` | Cột dữ liệu | Có ở API |
|---|---|---|
| `company` | Công ty | breakdown, aging, drill stock, grn, drill grn |
| `site` | Kho | breakdown, aging, drill stock, grn, drill grn |
| `category` | Loại hàng | breakdown, aging, drill stock, grn, drill grn, KPI |
| `product_group` | Nhóm hàng | breakdown, aging, drill stock |
| `bd` | BD | breakdown, aging, drill stock |
| `sales_group` | Sales Group | breakdown, aging, drill stock |
| `division` | Division (cột DivisionUserName của DWH, đang chứa tên người phụ trách; mapping chính thức còn mở) | breakdown, aging, drill stock |
| `buyer` | Khách hàng của OC | breakdown, aging, drill stock |
| `uom` | Đơn vị tính | breakdown, drill stock, drill grn |
| `age_band` | Nhóm tuổi | breakdown, drill stock |
| `family` | Nhóm loại phiếu nhập | grn, drill grn |
| `month` | Tháng của ngày GRN (`YYYYMM`) | grn, drill grn |

---

## 4. Nguồn dữ liệu và các trường

Luồng dữ liệu: DWH (SQL Server) → `sg_raw` (bản sao nguyên trạng) → `sg_core` (làm sạch, gắn cờ) → `sg_metric`
(view tính chỉ số) → API. API **chỉ đọc view** ở `sg_metric`, nên công thức nằm một chỗ là các file SQL trong
`clickhouse/views/`. Tham số nghiệp vụ (181 ngày, danh mục NPL, kho Liability, target BSC…) nằm ở
`clickhouse/views/params.toml`.

### 4.1. Tồn kho — bảng DWH `StockOverviewAsOnToday`

| Trường API | Cột DWH | Ý nghĩa | Đơn vị |
|---|---|---|---|
| `row_key` | (14 cột ghép) | Mã lô do hệ thống tạo | – |
| `company` | CompanyShortName | Công ty | – |
| `site_name` | SiteName | Kho | – |
| `category` | Category | Loại hàng | – |
| `product_group` | ProductGroup | Nhóm hàng | – |
| `article_code`, `article_name` | ArticleCode, ArticleName | Mã và tên hàng | – |
| `uom` | UOM | Đơn vị tính | – |
| `units` | Units | Số lượng tồn | theo `uom` |
| `units_frozen` | UnitsFreezed | Số lượng đang giữ (frozen) | theo `uom` |
| `value` | Value | Giá trị tồn | VND |
| `grn_date` | GRNDateDate | Ngày GRN của lô | ngày |
| `age_days` | (tính) | Ngày chụp − `grn_date` | ngày |
| `oc_no`, `oc_status` | OCNum, OCStatus | Đơn hàng (OC) và trạng thái | – |
| `buyer` | OCBuyerShortName | Khách hàng của OC | – |
| `bd`, `sales_group` | BD, SalesGroup | BD, Sales Group | – |
| `division` | DivisionUserName | Division | – |
| `supplier`, `po_num` | Supplier, PoNum | Nhà cung cấp, số PO | – |

### 4.2. Phiếu nhập — bảng DWH `tblGRNDetail`

| Trường API | Cột DWH | Ý nghĩa | Đơn vị |
|---|---|---|---|
| `id`, `is_cancel` | id, JournalTypeName | Khóa dòng phiếu: phiếu Cancel mang cùng `id` với phiếu gốc nên khóa là cặp (`id`, `is_cancel`) | – |
| `grn_date` | DocDate (thiếu thì GlDate) | **Ngày GRN**, dùng để lọc YTD | ngày |
| `gl_date` | GlDate | Ngày hạch toán (tham khảo) | ngày |
| `journal_type` | JournalTypeName | Loại phiếu gốc | – |
| `family` | (từ JournalTypeName) | Nhóm loại phiếu, xem 5.7 | – |
| `qty_net` | ReceivedUnit | Số lượng nhận, **âm với phiếu Cancel** | theo `uom` |
| `uom` | StoringUom | Đơn vị tính lưu kho | – |
| `currency`, `exchange_rate` | GrnCurrency, GRNExchangeRate | Tiền tệ, tỷ giá | – |
| `value_raw` | GDNValue | Giá trị theo tiền chứng từ | tiền tệ `currency` |
| `value_vnd_raw` | GDNValueVND | Giá trị VND như DWH lưu (có thể bị lỗi FX) | VND |
| `value_vnd_fixed` | (tính) | Giá trị VND đã sửa lỗi FX, luôn dương | VND |
| `value_vnd_net` | (tính) | `value_vnd_fixed`, **âm với phiếu Cancel**. Cộng cột này ra tổng nhập ròng | VND |
| `fx_double` | (tính) | 1 = dòng bị DWH nhân tỷ giá hai lần, đã sửa | – |

---

## 5. Các API chỉ số (metrics)

Mỗi API có: **vai trò**, **công thức**, **trường dữ liệu tác động**, **tham số**, **output** và **cách xem bản ghi**
(drill-down). Số ví dụ lấy từ ngày 28/11, phạm vi `report`.

### 5.1. `GET /health` — tình trạng hệ thống

- **Vai trò:** kiểm tra API có kết nối được ClickHouse không, ngày chụp mới nhất, và kết quả đồng bộ view lúc khởi động.
- **Tham số:** không có.
- **Output:**

| Trường | Ý nghĩa |
|---|---|
| `status` | `ok` khi kết nối được |
| `latest_snapshot` | Ngày chụp tồn mới nhất (ngày) |
| `views` | View được tạo / thay thế / xóa / giữ nguyên lúc khởi động (`null` nếu tắt tự đồng bộ) |

### 5.2. `GET /meta/snapshots` — các ngày chụp tồn đang có

- **Vai trò:** cung cấp danh sách ngày cho bộ chọn ngày (date picker).
- **Tham số:** không có.
- **Output** (`data`, mới nhất trước): `snapshot_date` (ngày), `lots` (số lô), `stock_value` (VND, mọi phạm vi),
  `loaded_at` (thời điểm nạp, giờ UTC).
- **Lưu ý:** DWH chỉ giữ tồn của hôm nay, nên lịch sử chỉ có từ khi job đồng bộ chạy hằng ngày (hiện có 28/11).

### 5.3. `GET /meta/dimensions` — giá trị cho các bộ lọc

- **Vai trò:** điền danh sách lựa chọn cho bộ lọc công ty, loại hàng, kho, BD, Sales Group.
- **Cách thu hẹp (faceted):** mỗi danh sách bị thu hẹp bởi **mọi bộ lọc trừ chính nó**. Ví dụ với `company=PPJ`, danh sách
  `company` vẫn đủ 15 công ty (để chọn thêm), còn `category` chỉ còn 4 loại và `site` còn 117 kho mà PPJ có tồn.
  Lần đầu gọi không tham số để lấy đầy đủ; khi người dùng chọn bộ lọc thì gọi lại kèm các bộ lọc đó.
- **Tham số:** bộ lọc tồn kho (3.1).
- **Output:** `data.company`, `data.category`, `data.site`, `data.bd`, `data.sales_group`; mỗi cái là danh sách
  `{key, stock_value}` xếp theo giá trị tồn giảm dần (VND).

### 5.4. `GET /stock/overview` — thẻ KPI tổng quan tồn kho

- **Vai trò:** các con số tiêu đề của dashboard: tổng tồn, tồn trên 6 tháng, cảnh báo sớm, tuổi tồn bình quân,
  cùng các tỷ lệ quản trị ngoài BSC.
- **Công thức** (trên các lô thỏa bộ lọc):
  - `stock_value` = Σ giá trị lô
  - `aged_value` = Σ giá trị lô có tuổi ≥ 181 ngày; `aged_ratio` = `aged_value / stock_value`
  - `warning_value` = Σ giá trị lô có tuổi 151–180 ngày
  - `weighted_age_days` = Σ(tuổi × giá trị) / Σ giá trị, chỉ trên lô có tuổi ≥ 0 và giá trị > 0
  - `npl_aged_share` = tồn NPL ≥ 181 ngày / **tổng tồn** (tỷ lệ BOD, khác BSC 4.1 vốn chia cho tồn NPL)
- **Trường tác động:** `value`, `age_days` (từ `grn_date`), `category`, `site_name`, `is_unvalued`.
- **Tham số:** bộ lọc tồn kho (3.1).
- **Output** (`data`, một dòng):

| Trường | Ý nghĩa | Đơn vị | 28/11 |
|---|---|---|---|
| `snapshot_date` | Ngày chụp | ngày | 2026-11-28 |
| `lots` | Số lô | lô | 485.342 |
| `stock_value` | Tổng giá trị tồn | VND | 1.287,3 tỷ |
| `aged_value` / `aged_ratio` | Tồn ≥ 181 ngày / tỷ trọng trên tổng tồn | VND / phân số | 212,9 tỷ / 0,1654 |
| `aged_lots` | Số lô ≥ 181 ngày | lô | 160.776 |
| `warning_value` / `warning_lots` | Sắp vượt 181 ngày trong 30 ngày tới | VND / lô | 19,3 tỷ |
| `weighted_age_days` | Tuổi tồn bình quân gia quyền theo giá trị (**không phải** BSC 3.3) | ngày | 103,6 |
| `unvalued_lots` | Lô có số lượng nhưng giá trị = 0 | lô | 206.084 |
| `unknown_age_lots` | Lô không có ngày GRN | lô | 0 |
| `npl_value` / `npl_aged_value` | Tồn NPL / tồn NPL ≥ 181 ngày | VND | 989,39 / 187,72 tỷ |
| `npl_aged_share` | Tồn NPL ≥ 181 ngày / tổng tồn | phân số | 0,1458 |
| `liability_value` / `liability_aged_value` | Tồn kho Liability / phần ≥ 181 ngày | VND | 11,74 / 11,28 tỷ |
| `source_rows` | Số dòng gốc DWH trước khi gộp lô | dòng | |

- **Xem bản ghi:** xem [mục 8](#8-bảng-tra-từ-con-số-trên-dashboard-đến-bản-ghi) (ví dụ tồn ≥ 181 ngày:
  `/drill/stock?flag=aged`).

### 5.5. `GET /stock/breakdown?by=` — cơ cấu tồn theo một chiều

- **Vai trò:** biểu đồ cột/bảng xếp hạng: tồn và tồn lâu theo công ty, kho, loại hàng…
- **Công thức:** như 5.4, tính riêng cho từng giá trị của chiều `by`. Xếp theo `aged_value` giảm dần (số tiền rủi ro
  tuyệt đối, không phải tỷ lệ).
- **Tham số:** bộ lọc tồn kho + `by` ∈ `company`, `site`, `category`, `product_group`, `bd`, `sales_group`,
  `division`, `buyer`, `uom`, `age_band` (mặc định `category`).
- **Output** (`data`, mỗi dòng một giá trị): `key` (giá trị của chiều) và các trường `lots`, `stock_value`,
  `aged_value`, `aged_ratio`, `warning_value`, `aged_lots`, `warning_lots`, `weighted_age_days`, `unvalued_lots`,
  `unknown_age_lots` (ý nghĩa và đơn vị như 5.4).
- **Xem bản ghi của một cột:** `/drill/stock?by=<by>&key=<key>` + cùng bộ lọc.

### 5.6. `GET /stock/aging?by=` — phân bổ theo nhóm tuổi

- **Vai trò:** biểu đồ aging (cột chồng theo nhóm tuổi), có thể chia thêm theo một chiều.
- **Công thức:** nhóm tuổi theo **ngày**: 0–90, 91–180, 181–270, 271–365, > 365, `Age Unknown`.
- **Tham số:** bộ lọc tồn kho + `by` ∈ `''` (không chia), `company`, `site`, `category`, `product_group`, `bd`,
  `sales_group`, `division`, `buyer`.
- **Output** (`data`, mỗi ô = một `key` × một nhóm tuổi):

| Trường | Ý nghĩa | Đơn vị |
|---|---|---|
| `key` | Giá trị của chiều (`All` khi không chia) | – |
| `age_band`, `age_band_order` | Nhóm tuổi và thứ tự hiển thị (1 = 0–90 … 6 = Age Unknown) | – |
| `lots`, `stock_value` | Số lô, giá trị | lô, VND |
| `unvalued_lots` | Lô chưa có giá | lô |
| `units` | Số lượng **theo từng UOM**: `{"YRD": 1200.5, "PCS": 300}` | theo UOM |

- **Xem bản ghi của một ô:** `/drill/stock?age_band=<age_band>` (+ `by=<by>&key=<key>` nếu có chia).

### 5.7. `GET /stock/early-warning` — danh sách cảnh báo sớm

- **Vai trò:** danh sách lô sắp thành tồn trên 6 tháng, sắp theo ngày vượt mốc để xử lý trước.
- **Công thức:** lô có tuổi từ 151 đến 180 ngày; `aged_on` = ngày GRN + 181 ngày; `days_left` = 181 − tuổi.
- **Tham số:** bộ lọc tồn kho + `limit` (1–1000, mặc định 100), `offset`.
- **Output:** `summary` = `lots`, `stock_value` (VND), `first_on`, `last_on` (ngày vượt mốc sớm nhất/muộn nhất);
  `data` = các lô với `row_key`, `company`, `site_name`, `category`, `product_group`, `article_code`,
  `article_name`, `uom`, `oc_no`, `buyer`, `bd`, `sales_group`, `division`, `grn_date`, `age_days`, `aged_on`,
  `days_left` (ngày), `units` (theo UOM), `value` (VND), `is_unvalued`.
- **Lưu ý:** đây là danh sách xem nhanh. Để duyệt hết hoặc xuất file: `/drill/stock?flag=warning&sort=aged_on`.

### 5.7a. `GET /stock/early-warning/timeline` — cảnh báo sớm theo thời điểm vượt mốc

- **Vai trò:** biểu đồ "mỗi ngày / mỗi tuần có bao nhiêu giá trị hàng chuyển thành tồn trên 6 tháng", để biết xử lý
  gấp vào lúc nào. Cùng tập lô với 5.7 (tuổi 151–180 ngày), nhưng gộp theo ngày vượt mốc.
- **Công thức:** ngày vượt mốc = ngày GRN + 181 ngày. Mỗi nhóm cộng giá trị và đếm lô của các lô có cùng ngày vượt
  mốc (`grain=day`) hoặc cùng tuần (`grain=week`, tuần bắt đầu từ **thứ Hai**).
- **Tham số:** bộ lọc tồn kho (3.1) + `grain` ∈ `day` (mặc định) \| `week`.
- **Output:** `grain`, `summary` và `data` (theo thứ tự thời gian):

| Trường | Ý nghĩa | Đơn vị |
|---|---|---|
| `bucket` | Ngày vượt mốc (`day`) hoặc thứ Hai của tuần (`week`) | ngày |
| `lots`, `stock_value` | Số lô, giá trị sắp vượt mốc trong nhóm | lô, VND |
| `unvalued_lots` | Lô chưa có giá trong nhóm | lô |
| `npl_value` | Phần giá trị thuộc NPL | VND |
| `first_on`, `last_on` | Ngày vượt mốc sớm nhất và muộn nhất **thực có** trong nhóm | ngày |
| `drill` | Đường dẫn xem các lô của nhóm (`/drill/stock` với `flag=warning`, `aged_from`, `aged_to`) | – |

  `summary` = `lots`, `stock_value` (tổng mọi nhóm, **bằng đúng `summary` của 5.7**), `first_on`, `last_on`.
- **Lưu ý khi hiển thị:** với `week`, tuần đầu tiên có thể bắt đầu **trước hôm nay** (`bucket` là thứ Hai). Hãy ghi nhãn
  trục bằng khoảng `first_on`–`last_on`, không bằng `bucket`. Cửa sổ 30 ngày nên có tối đa 30 cột theo ngày hoặc 5–6 cột
  theo tuần; ngày không có lô nào không xuất hiện trong `data`, front-end tự điền 0 nếu muốn trục liên tục.
- **28/11:** 19.164 lô, 19,35 tỷ, vượt mốc từ 29/11 đến 28/12; 28 nhóm theo ngày, 6 nhóm theo tuần.

### 5.8. `GET /stock/exceptions` — sổ ngoại lệ dữ liệu

- **Vai trò:** cho biết bao nhiêu lô/giá trị bị thiếu thông tin. Các lô này **vẫn nằm trong mọi tổng**, chỉ được
  đếm riêng ở đây (quyết định 28/11: không tự gán "OTHERS", không loại bỏ).
- **Công thức:** đếm lô và cộng giá trị theo từng loại ngoại lệ; `lot_share` = số lô / tổng lô; `value_share` =
  giá trị / tổng giá trị (cùng bộ lọc).
- **Tham số:** bộ lọc tồn kho.
- **Output** (`data`, 8 dòng):

| `kind` | Điều kiện | Cờ drill |
|---|---|---|
| `MISSING_OC` | Không có số OC | `missing_oc` |
| `MISSING_DIVISION` | Division trống | `missing_division` |
| `MISSING_BD` | BD trống | `missing_bd` |
| `MISSING_SALES_GROUP` | Sales Group trống | `missing_sales_group` |
| `UNVALUED` | Có số lượng nhưng giá trị = 0 | `unvalued` |
| `AGE_UNKNOWN` | Không có ngày GRN | `age_unknown` |
| `NEGATIVE` | Số lượng hoặc giá trị âm | `negative` |
| `GRAIN_CONFLICT` | Các dòng gộp chung một lô lệch thuộc tính (loại hàng, UOM, ngày GRN, khách) | `grain_conflict` |

  Mỗi dòng có: `label` (diễn giải tiếng Việt), `lots` (lô), `stock_value` (VND), `lot_share`, `value_share`
  (phân số), `total_lots`, `total_value`, `drill` (đường dẫn xem bản ghi).
- **Quan trọng:** các loại **chồng lấn nhau** (một lô có thể vừa thiếu OC vừa thiếu Division). Không cộng các dòng.
- **28/11:** Division trống 30% số lô nhưng 42,3% giá trị (543,9 tỷ); Sales Group trống 133,4 tỷ; 42,5% số lô chưa có giá.

### 5.9. `GET /grn/ytd?by=` — nhập kho từ đầu năm

- **Vai trò:** tổng hợp mọi phiếu nhập từ 01/01 đến ngày chụp, theo nhóm loại phiếu, loại hàng, công ty, kho, tháng.
- **Công thức:** lọc theo **ngày GRN**; `value_net` = Σ `value_vnd_net` (phiếu Cancel trừ đi, đã sửa lỗi FX).
- **Tham số:**

| Tham số | Giá trị | Mặc định |
|---|---|---|
| `date` | ngày chụp | mới nhất |
| `scope` | `report` \| `excl_fa` \| `all` | `report` |
| `by` | `''`, `family`, `category`, `company`, `site`, `month` | `family` |
| `family`, `category`, `company`, `site` | danh sách (lặp tham số); chỉ lấy các dòng thuộc những giá trị này | (tất cả) |
| `purchase` | `true` = chỉ **nhập mua** (ASN Supplier, không Fixed Asset): đúng các dòng làm mẫu số KPI tồn/nhập | `false` |

  **Nhập mua theo tháng:** `by=month&purchase=true`. Tổng các tháng **bằng đúng mẫu số của KPI** (28/11: 7.150,45 tỷ; tháng
  11 là 622,5 tỷ, tính đến ngày 27/11).
- **Giá trị `family`:** `ASN_SUPPLIER` (nhập mua từ nhà cung cấp, **là nhập mua của KPI**), `TRANSFER` (chuyển kho),
  `PRODUCTION_OUTPUT` (nhập thành phẩm/bán thành phẩm từ sản xuất), `PRODUCTION_RETURN` (trả từ sản xuất),
  `SAMPLE`, `TRANSFER_FIXED_ASSET`, `ALTERATION`, `BUYER_RETURN`, `OTHER`.
- **Output** (`data`):

| Trường | Ý nghĩa | Đơn vị |
|---|---|---|
| `key` | Giá trị của chiều | – |
| `lines` | Số dòng phiếu (kể cả Cancel) | dòng |
| `value_net` | Nhập ròng = nhận − hủy | VND |
| `value_received` | Tổng phiếu nhận (không gồm Cancel) | VND |
| `value_cancelled` | Tổng phiếu Cancel (số dương) | VND |
| `fx_fixed_lines` | Số dòng đã sửa lỗi FX | dòng |
| `last_grn_date` | Ngày GRN muộn nhất có dữ liệu (thường là ngày chụp − 1) | ngày |

- **Xem bản ghi:** mỗi dòng có sẵn `drill` (`/drill/grn` với đúng `by`, `key`, bộ lọc và `flag=purchase` nếu có).

### 5.10. `GET /kpi/stock-grn-ytd` — KPI Tồn hiện tại / Tổng nhập mua YTD

- **Vai trò:** chỉ tiêu BSC mới năm 2026: tồn hiện tại bằng bao nhiêu phần tổng hàng mua vào từ đầu năm. Tỷ lệ cao
  nghĩa là hàng mua vào đang nằm lại kho nhiều.
- **Công thức** (quyết định 28/11):
  - **Tử số (TOTAL INVENTORY):** giá trị tồn ngày chụp, **không gồm Fixed Asset**. Hàng nhập từ năm trước còn tồn
    vẫn được tính.
  - **Mẫu số (TOTAL GRN YTD):** chỉ phiếu **ASN Supplier** (nhập mua), ngày GRN từ 01/01 đến ngày chụp, trừ Cancel,
    đã sửa lỗi FX. Không tính chuyển kho, nhập từ sản xuất.
  - **Tỷ lệ** = tử số / mẫu số. Lớn hơn 1 (100%) vẫn hợp lệ, không chặn trên. Mẫu số = 0 → `null` (N/A).
  - Hai vế luôn **cùng phạm vi và cùng danh sách loại hàng**.
  - Theo số lượng: tính riêng từng UOM.
- **Trường tác động:** tồn: `value`, `units`, `uom`, `category`, `exclusion_reason`; nhập: `family`, `grn_date`,
  `value_vnd_net`, `qty_net`, `uom`, `category`.
- **Tham số:**

| Tham số | Giá trị | Mặc định |
|---|---|---|
| `date` | ngày chụp | mới nhất |
| `scope` | `report` \| `excl_fa` | `report` |
| `category` | danh sách loại hàng, áp cho cả hai vế (ví dụ 4 loại NPL) | tất cả |
| `by` | `''` (một dòng tổng) \| `category` (mỗi loại hàng một dòng) | `''` |

- **Output:** `data.value` (theo giá trị) và `data.quantity` (theo số lượng):

| Trường `value` | Ý nghĩa | Đơn vị | 28/11 |
|---|---|---|---|
| `key` | `All` hoặc tên loại hàng | – | All |
| `stock_value` | Tử số | VND | 1.287,3 tỷ |
| `grn_ytd_value` | Mẫu số | VND | 7.150,45 tỷ |
| `ratio` | Tỷ lệ | phân số | 0,1800 |
| `grn_last_date` | Ngày GRN muộn nhất trong mẫu số | ngày | 2026-11-27 |
| `drill.numerator` / `drill.denominator` | Đường dẫn xem bản ghi của tử số / mẫu số | – | |

| Trường `quantity` | Ý nghĩa | Đơn vị |
|---|---|---|
| `key`, `uom` | Loại hàng (hoặc `All`) và đơn vị tính | – |
| `stock_qty` / `grn_ytd_qty` | Số lượng tồn / số lượng nhập mua ròng | theo `uom` |
| `ratio` | Tỷ lệ số lượng; `null` nếu UOM không có nhập mua | phân số |
| `stock_value` / `grn_ytd_value` | Giá trị tương ứng, để xếp hạng UOM | VND |
| `drill` | Như trên, thêm `by=uom&key=<uom>` | – |

- **Lưu ý khi hiển thị:** chưa có target nên không chấm đạt/không đạt. Khi chia theo loại hàng, tỷ lệ của
  **Apparel** (thành phẩm) không có ý nghĩa vì thành phẩm do sản xuất ra, không mua vào (28/11: 402,7%).

### 5.11. `GET /bsc/scorecard` — bảng điểm BSC tồn kho

- **Vai trò:** 6 chỉ tiêu BSC tồn kho trên một bảng, với target, tử số, mẫu số, kết quả và trạng thái.
- **Công thức:**

| `code` | Chỉ tiêu | Công thức | Target |
|---|---|---|---|
| `3.3` | Số ngày tồn kho trung bình | **Chưa tính**: thiếu giá vốn (COGS) và tồn bình quân | 54 ngày |
| `4.1` | Tồn NPL trên 6 tháng | Tồn NPL ≥ 181 ngày / **tổng tồn NPL** | < 10% |
| `4.2` | Liability trên 6 tháng | Tồn kho LBCW thuộc NPL, ≥ 181 ngày / **tổng tồn NPL** | < 0,75% |
| `4.3` | Xử lý thanh khoản NPL qua sale-off | **Chưa tính**: chưa có nguồn sale-off | > 50% |
| `4.4` | Xử lý thanh khoản thành phẩm qua sale-off | **Chưa tính**: chưa có nguồn sale-off | > 50% |
| `NEW` | Tồn hiện tại / tổng nhập mua YTD (giá trị) | Như 5.10 | Chưa có |

- **Tham số:** `date`, `scope` (`report` | `excl_fa`, mặc định `report`).
- **Output** (`data`, 6 dòng theo thứ tự trên):

| Trường | Ý nghĩa | Đơn vị |
|---|---|---|
| `ord`, `code`, `name` | Thứ tự, mã, tên chỉ tiêu | – |
| `unit` | `ratio` (phân số) hoặc `days` (ngày) | – |
| `direction` | `below` = thấp hơn target là đạt; `above` = cao hơn là đạt; rỗng = chưa có chiều đánh giá | – |
| `target` | Target năm 2026 | theo `unit` |
| `numerator`, `denominator` | Tử số, mẫu số | VND |
| `actual` | Kết quả = tử / mẫu (`null` khi chưa tính hoặc N/A) | theo `unit` |
| `status` | `ON_TARGET` (đạt), `OFF_TARGET` (không đạt), `NO_TARGET` (chưa có target), `N/A` (mẫu số = 0), `PENDING` (chưa đủ nguồn/quy tắc) | – |
| `note` | Ghi chú giới hạn của chỉ tiêu | – |
| `drill.numerator`, `drill.denominator` | Đường dẫn xem bản ghi; `null` với chỉ tiêu PENDING | – |

- **28/11 (`report`):** 4.1 = 187,72 / 989,39 tỷ = **18,97%** (OFF_TARGET); 4.2 = 11,28 / 989,39 tỷ = **1,14%**
  (OFF_TARGET); NEW = 1.287,3 / 7.150,45 tỷ = **18,00%** (NO_TARGET). Với `scope=excl_fa`: 4.1 = 24,65%, 4.2 = 1,06%,
  NEW = 19,48%.
- **Không** dùng số chụp màn hình cũ (16,89%, 1,26%, 53 ngày…) làm kết quả.

---

## 6. Các API xem bản ghi chi tiết (drill-down)

Người quản lý thường bấm vào một con số hay một cột biểu đồ để xem **chính các bản ghi tạo nên nó**. Mọi con số ở
mục 5 đều xem được bản ghi qua hai API:

- `/drill/stock`: các **lô tồn**, cho mọi con số về tồn kho.
- `/drill/grn`: các **dòng phiếu nhập**, cho con số về nhập kho và mẫu số KPI.

Nguyên tắc đối soát: **`summary` của trang đầu tiên luôn bằng đúng con số đã bấm** (cùng bộ lọc, cùng điều kiện).
Đã kiểm tra trên dữ liệu 28/11 cho mọi tử số và mẫu số của BSC.

### 6.1. `GET /drill/stock` — lô tồn đằng sau một con số

- **Tham số:**

| Tham số | Giá trị | Mặc định | Ý nghĩa |
|---|---|---|---|
| bộ lọc tồn kho | như 3.1 | | Phải **giống bộ lọc của con số** |
| `flag` | danh sách, xem bảng dưới; **tất cả** phải thỏa | (không) | Điều kiện của con số |
| `by` + `key` | `by` như 3.3, `key` = giá trị | (không) | Cột/ô được bấm |
| `age_band` | danh sách nhóm tuổi | (không) | Ô của biểu đồ aging |
| `aged_from`, `aged_to` | ngày | (không) | Chỉ lấy lô **vượt mốc 181 ngày trong khoảng ngày này** (các lô của một cột ở 5.7a) |
| `sort` | `value` (giá trị giảm dần) \| `age` (tuổi giảm dần) \| `aged_on` (ngày vượt 181 tăng dần) \| `key` (mã lô) | `value` | Thứ tự |
| `fields` | danh sách tên cột, hoặc `all` | bộ cột gọn | Cột trả về |
| `limit` | 1–2000 | 200 | Số dòng mỗi trang |
| `cursor` | chuỗi `page.next_cursor` của trang trước | (trang đầu) | Trang tiếp theo |

  Các cờ `flag`: `aged` (tuổi ≥ 181), `warning` (151–180), `npl`, `liability`, `unvalued`, `negative`,
  `grain_conflict`, `missing_oc`, `missing_division`, `missing_bd`, `missing_sales_group`, `age_unknown`.

- **Output:**

| Trường | Ý nghĩa |
|---|---|
| `filters`, `drill` | Bộ lọc và điều kiện đã áp dụng (để hiển thị "bạn đang xem…") |
| `summary` | **Chỉ có ở trang đầu** (không có `cursor`): `lots` (lô), `stock_value` (VND), `aged_lots`, `aged_value` (VND), `unvalued_lots`, `by_uom` (tối đa 50 UOM: `uom`, `lots`, `units`, `stock_value`). Các trang sau trả `null` |
| `page` | `sort`, `limit`, `returned` (số dòng trang này), `has_more` (còn trang sau), `next_cursor` |
| `fields` | Danh sách cột trong `data` |
| `data` | Các lô |

- **Bộ cột gọn mặc định:** `row_key`, `company`, `site_name`, `category`, `product_group`, `article_code`,
  `article_name`, `uom`, `units`, `value`, `grn_date`, `age_days`, `age_band`, `aged_on`, `oc_no`, `buyer`, `bd`,
  `sales_group`, `division`.
- **Toàn bộ cột (`fields=all`):** thêm `snapshot_date`, `location_code`, `sub_category`, `article_id`,
  `color_code`, `size_code`, `shadelot`, `oc_status`, `style_code`, `supplier`, `grn_num`, `grn_tran_num`, `po_num`,
  `is_aged`, `is_warning`, `units_frozen`, `is_npl`, `is_liability`, `missing_oc`, `missing_division`, `missing_bd`,
  `missing_sales_group`, `age_unknown`, `exclusion_reason` (lý do ngoài phạm vi báo cáo: `FIXED_ASSET`,
  `EXCLUDED_SITE`, `TOOLS`, `COMPANY_VTJNTRANG`; rỗng = trong phạm vi), `in_report_scope`, `is_unvalued`,
  `is_negative`, `grain_conflict`, `source_rows`. Các cờ có giá trị 0/1.

### 6.2. `GET /drill/grn` — dòng phiếu nhập đằng sau một con số

- **Phạm vi thời gian:** ngày GRN từ 01/01 đến ngày chụp (`date`).
- **Tham số:**

| Tham số | Giá trị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `date` | ngày chụp | mới nhất | Kết thúc giai đoạn YTD |
| `scope` | `report` \| `excl_fa` \| `all` | `report` | Phạm vi |
| `flag` | `purchase` (nhập mua ASN, không Fixed Asset = mẫu số KPI), `cancel` (phiếu hủy), `fx_fixed` (dòng đã sửa lỗi FX) | (không) | Điều kiện |
| `by` + `key` | `family`, `category`, `company`, `site`, `month` (`YYYYMM`), `uom` | (không) | Cột/ô được bấm |
| `family`, `category`, `company`, `site`, `uom` | danh sách | (tất cả) | Lọc thêm |
| `sort` | `value` (nhập ròng giảm dần) \| `date` (ngày GRN mới nhất trước) \| `key` (`id`) | `value` | Thứ tự |
| `fields`, `limit`, `cursor` | như 6.1 | | |

- **Output:** như 6.1. `summary` gồm `lines` (dòng), `value_net`, `value_received`, `value_cancelled` (VND),
  `fx_fixed_lines`, `last_grn_date`, `by_uom` (`uom`, `lines`, `qty_net`, `value_net`).
- **Bộ cột gọn mặc định:** `id`, `is_cancel`, `grn_date`, `gl_date`, `family`, `journal_type`, `doc_no`, `company`,
  `site_name`, `category`, `article_code`, `oc_no`, `buyer`, `currency`, `qty_net`, `uom`, `value_vnd_raw`,
  `value_vnd_fixed`, `value_vnd_net`, `fx_double`.
- **Toàn bộ cột (`fields=all`):** thêm `month`, `is_purchase`, `tran_num`, `posted`, `status`, `to_site_name`,
  `product_group`, `article_id`, `sales_group`, `exchange_rate`, `price`, `value_raw`, `exclusion_reason`,
  `in_report_scope`, `update_date` (thời điểm DWH cập nhật dòng).

### 6.3. `GET /drill/stock.csv` và `GET /drill/grn.csv` — xuất file

- **Tham số:** giống 6.1 / 6.2 (bỏ qua `limit`, `cursor`). Nên truyền `fields` để file gọn.
- **Output:** file CSV có dòng tiêu đề, tải dạng luồng (không giữ toàn bộ trong bộ nhớ).
- **Giới hạn:**
  - Tối đa **600.000 dòng** mỗi file. Vượt mức thì trả **413** kèm số dòng khớp, và người dùng cần thu hẹp bộ lọc.
    Ví dụ: toàn bộ nhập mua YTD có 947.981 dòng, nên phải xuất theo từng tháng (`by=month&key=202611`) hoặc theo
    loại hàng.
  - Tối đa **2 file xuất cùng lúc** trên một máy chủ; vượt thì trả **429**, thử lại sau.
  - Có thể đổi bằng biến môi trường `API_EXPORT_MAX_ROWS`, `API_EXPORT_CONCURRENCY`.
- **Tham khảo:** toàn bộ 485 nghìn lô của phạm vi báo cáo, với đủ cột, khoảng 210 MB và mất khoảng 30 giây.

---

## 7. Quy tắc tải dữ liệu an toàn cho front-end

Mục tiêu: người dùng xem được bản ghi chi tiết mà không làm treo trình duyệt hay quá tải máy chủ.

1. **Hiện tổng trước, tải chi tiết sau.** Gọi trang đầu (`limit` nhỏ, ví dụ 100–200) để có `summary`. Hiển thị
   "N lô, tổng X tỷ" ngay, rồi mới tải thêm khi người dùng cuộn.
2. **Phân trang bằng cursor, không dùng offset.** Lấy `page.next_cursor` gửi lại ở tham số `cursor` để tải trang
   sau. Dừng khi `has_more = false`. Cursor gắn với `sort`: đổi `sort` hay bộ lọc thì bắt đầu lại từ trang đầu.
   Trang sâu vẫn nhanh như trang đầu (đo 28/11: trang thứ 20 × 2.000 lô mất khoảng 0,2 giây).
3. **Giới hạn kích thước trang.** `limit` tối đa 2.000. Khuyến nghị 200 cho bảng hiển thị, 1.000–2.000 cho cuộn vô hạn.
4. **Chỉ lấy cột cần hiển thị** bằng `fields`. Bộ cột gọn mặc định khoảng 450 byte/lô trước nén.
5. **Nén gzip** được bật cho mọi phản hồi trên 1 KB (trình duyệt tự gửi `Accept-Encoding: gzip`). Một trang 200 lô
   khoảng 15 KB khi truyền; trang 2.000 lô khoảng 0,9 MB trước nén, 100–150 KB sau nén.
6. **Giới hạn bộ nhớ trình duyệt.** Giữ trong bảng tối đa khoảng 10.000 dòng (cuộn ảo, virtual scroll). Cần nhiều hơn
   thì dùng **xuất CSV**, không tải hết qua JSON.
7. **Không gọi song song nhiều trang của cùng một danh sách**: trang sau cần cursor của trang trước. Có thể gọi song
   song các API khác nhau (thẻ KPI, biểu đồ).
8. **Hủy yêu cầu cũ** (AbortController) khi người dùng đổi bộ lọc, để không chờ kết quả không còn dùng.
9. **Thời gian chờ:** mỗi truy vấn bị ClickHouse dừng sau 30 giây (`API_QUERY_TIMEOUT_S`); xuất file sau 10 phút.
   Front-end nên đặt timeout khoảng 35 giây cho JSON.
10. **Dùng đường dẫn `drill` có sẵn** trong output của `/bsc/scorecard`, `/kpi/stock-grn-ytd`, `/stock/exceptions`:
    `{"path": "...", "params": {...}}`. Gọi `path` với `params` làm query string, danh sách thì lặp lại tham số.
11. **Xử lý lỗi:** 413 = hướng dẫn người dùng thu hẹp bộ lọc; 429 = thử lại sau vài giây; 400/422 = lỗi tham số
    (lỗi lập trình, không hiển thị cho người dùng cuối).

Ví dụ một vòng tải:

```
GET /api/v1/drill/stock?flag=npl&flag=aged&limit=200
  → summary.stock_value = 187.72 tỷ (bằng tử số BSC 4.1), page.next_cursor = "WyI0..."
GET /api/v1/drill/stock?flag=npl&flag=aged&limit=200&cursor=WyI0...
  → 200 lô tiếp theo, summary = null
```

---

## 8. Bảng tra: từ con số trên dashboard đến bản ghi

Luôn thêm **cùng bộ lọc** (`date`, `scope`, `company`, `category`, `site`, `bd`, `sales_group`) đang áp cho con số.

| Con số / biểu đồ | API chỉ số → trường | Xem bản ghi |
|---|---|---|
| Tổng tồn | overview → `stock_value` | `/drill/stock` |
| Tồn ≥ 181 ngày | overview → `aged_value` | `/drill/stock?flag=aged` |
| Cảnh báo sớm | overview → `warning_value` | `/drill/stock?flag=warning&sort=aged_on` |
| Một cột của biểu đồ cảnh báo sớm theo ngày/tuần | early-warning/timeline → dòng | trường `drill` của dòng |
| Lô chưa có giá | overview → `unvalued_lots` | `/drill/stock?flag=unvalued` |
| Tồn NPL / NPL ≥ 181 ngày | overview → `npl_value` / `npl_aged_value` | `/drill/stock?flag=npl` / `…&flag=aged` |
| Tồn Liability / ≥ 181 ngày | overview → `liability_value` / `liability_aged_value` | `/drill/stock?flag=liability` / `…&flag=aged` |
| Một cột cơ cấu | breakdown → dòng `key` | `/drill/stock?by=<by>&key=<key>` |
| Một ô aging | aging → (`key`, `age_band`) | `/drill/stock?age_band=<band>` (+ `by`/`key`) |
| "Ngoài nhóm 0–90 ngày" | aging | `/drill/stock?age_band=91-180&age_band=181-270&age_band=271-365&age_band=>365` |
| Một loại ngoại lệ | exceptions → dòng `kind` | trường `drill` của dòng |
| BSC 4.1 tử / mẫu | scorecard → `numerator` / `denominator` | `/drill/stock?flag=npl&flag=aged` / `?flag=npl` |
| BSC 4.2 tử / mẫu | scorecard | `/drill/stock?flag=liability&flag=npl&flag=aged` / `?flag=npl` |
| KPI tồn/nhập: tử số | kpi → `stock_value` | `/drill/stock` (+ `category`) |
| KPI tồn/nhập: mẫu số | kpi → `grn_ytd_value` | `/drill/grn?flag=purchase` (+ `category`) |
| KPI theo số lượng một UOM | kpi → `quantity` | thêm `by=uom&key=<uom>` cho cả hai |
| Nhập YTD một nhóm/tháng | grn/ytd → dòng `key` | trường `drill` của dòng (hoặc `/drill/grn?by=<by>&key=<key>`) |
| Nhập mua một tháng | grn/ytd?by=month&purchase=true → dòng | trường `drill` của dòng |
| Phiếu Cancel của nhập mua | – | `/drill/grn?flag=purchase&flag=cancel` |
| Dòng bị sửa lỗi FX | grn/ytd → `fx_fixed_lines` | `/drill/grn?flag=fx_fixed` |

Với BSC, KPI và ngoại lệ, front-end không cần tự ghép: API đã trả sẵn trường `drill`.

---

## 9. Mã lỗi

| Mã | Khi nào | Front-end xử lý |
|---|---|---|
| 200 | Thành công | |
| 400 | Tham số sai ở drill-down: cột không tồn tại, cursor hỏng, `by` thiếu `key` | Lỗi lập trình; ghi log |
| 404 | Chưa có ngày chụp tồn nào trong hệ thống | Hiện "chưa có dữ liệu" |
| 413 | Xuất file vượt giới hạn dòng (nội dung nêu số dòng khớp) | Yêu cầu người dùng thu hẹp bộ lọc |
| 422 | Giá trị tham số không thuộc danh sách cho phép (`scope`, `by`, `flag`, `sort`, `limit`…) | Lỗi lập trình; ghi log |
| 429 | Đang có quá nhiều file xuất cùng lúc | Thử lại sau vài giây |
| 500 | Lỗi máy chủ/ClickHouse (ví dụ quá 30 giây) | Thông báo và cho thử lại |

Nội dung lỗi có dạng `{"detail": "<mô tả>"}`.
