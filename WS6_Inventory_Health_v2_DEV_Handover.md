---
title: "FIN AI | WS6.E — Inventory Health & BSC Analytics v2.0"
date: 2026-11-30
version: "2.0"
status: "API-ready prototype — browser mock-tested; internal API/UAT pending"
tags: [PPJ, FIN-AI, WS6, Inventory, BSC, API, UIUX]
---

# WS6.E — Inventory Health & BSC Analytics v2.0
## Developer handover — UI/UX, API integration & acceptance criteria

**Mục tiêu:** xây dựng module báo cáo tồn kho trong FIN AI Platform, phục vụ BOD, Finance, Warehouse, MER/Purchasing và QA. Giữ trải nghiệm đồng nhất với AR, OC, Leadership và Payment Term; dùng Stock Guard API làm nguồn chỉ số và truy xuất bản ghi. Không xây lại logic nghiệp vụ trong frontend.

**Nguồn ưu tiên:** `API.md` (Stock Guard, Dev cung cấp 30/11); quyết định nghiệp vụ 28/11 và WS6 v1.1 đã duyệt 27/11; `HMMM.html` (Payment Term UI); `problems.md`; bản đặc tả UI/UX trước. Khi số liệu cũ mâu thuẫn với kết quả API mới, cập nhật baseline theo API.md, không tự suy ra số liệu production đã được nghiệm thu.

**Artifact:** `WS6_Inventory_Health_v2_API_Ready.html` — standalone HTML/CSS/JS, không cần CDN. Mặc định offline/reference; người dùng chủ động chọn kết nối API nội bộ. Không chứa dữ liệu chi tiết giả. Không ghi DWH, chỉ GET. Đây là prototype triển khai được về mặt giao thức; không phải deployment FIN AI chính thức.

# 01. Executive recap — cập nhật từ API

> [!ppj-metrics] Baseline Dev báo cáo — 28/11/2026, scope report
>
>> [!ppj-stat] Tổng tồn
>> **1.287,3 tỷ VND**
>
>> [!ppj-stat] Số lô tồn
>> **485.342**
>
>> [!ppj-meter|16.54] Tồn ≥181 ngày / tổng tồn
>> 212,9 tỷ; 160.776 lô.
>
>> [!ppj-stat] Cảnh báo 30 ngày
>> **19,35 tỷ VND** — 19.164 lô, vượt mốc từ 29/11 đến 28/12.
>
>> [!ppj-stat] Tuổi tồn bình quân gia quyền
>> **103,6 ngày** — không phải BSC 3.3.
>
>> [!ppj-meter|18] Tồn / nhập mua YTD
>> 1.287,3 / 7.150,45 tỷ; ASN Supplier, GRN Date, Cancel ròng, giá trị đã hiệu chỉnh FX.

| Nội dung | Baseline cập nhật | Ý nghĩa |
| --- | ---: | --- |
| Tồn NPL | 989,39 tỷ | Category NPL tạm |
| Tồn NPL ≥181 ngày | 187,72 tỷ | Tử số 4.1 |
| NPL lâu / toàn bộ tồn | 14,58% | KPI BOD riêng, ngoài BSC |
| Liability / Liability lâu | 11,74 / 11,28 tỷ | Kho LBCW; tử số BSC 4.2 cần thuộc NPL |
| Lô chưa có giá | 206.084 (42,5%) | Giữ lại và thống kê riêng |
| Division trống | 30% lô, 42,3% giá trị (543,9 tỷ) | Khác 35% số dòng trong báo cáo trước do khác grain; chưa so sánh trực tiếp |
| Sales Group trống | 133,4 tỷ | Không tự chuyển thành OTHERS |
| Age Unknown | 0 lô theo overview | Vẫn hỗ trợ ngoại lệ khi có phát sinh |
| GRN cuối | 27/11/2026 | Snapshot tồn 28/11; không giả định đã nhập đủ ngày 28/11 |

Nguồn: API.md §5.4, §5.7a, §5.8, §5.9–5.11. Đây là số Dev cung cấp, chưa được xác minh trực tiếp từ endpoint nội bộ trong phiên này. Các nhóm không cùng grain không cộng trực tiếp. Số làm tròn không thay thế VND đầy đủ.

## 1.1 BSC — giữ đúng 6 chỉ tiêu

| Code | Target | Actual Dev báo cáo (report) | Status |
| --- | --- | --- | --- |
| 3.3 | 54 ngày | N/A | PENDING — COGS, tồn bình quân |
| 4.1 | <10% | 18,97% | OFF_TARGET |
| 4.2 | <0,75% | 1,14% | OFF_TARGET |
| 4.3 | >50% | N/A | PENDING — Sale-off |
| 4.4 | >50% | N/A | PENDING — Sale-off |
| NEW | Chưa có | 18,00% | NO_TARGET |

Scope `excl_fa` theo Dev: 4.1 = 24,65%; 4.2 = 1,06%; NEW = 19,48%. Không mặc định chuyển scope chính thức sang excl_fa; Finance cần chốt danh mục loại trừ ngoài FA. Không đưa các KPI BSC đã loại trở lại.

# 02. Information architecture — Inventory Health

> [!ppj-columns] Trải nghiệm phân tích
>
>> [!ppj-flow] BOD / Finance
>> 1. Tổng quan tồn, cơ cấu, tuổi tồn.
>> 2. Phát hiện điểm tập trung tồn lâu và cảnh báo sớm.
>> 3. Kiểm tra BSC, nhập mua, hiệu quả.
>
>> [!ppj-flow] Điều tra / đối soát
>> 1. Chọn snapshot, scope và dimension hợp lệ.
>> 2. Click KPI, cột hoặc ô aging.
>> 3. Xem summary toàn tập và bản ghi theo cursor.
>> 4. Export CSV đúng bộ lọc; truy chứng từ khi có key.

| Tab | Câu hỏi quản trị | Thành phần đã có trong HTML |
| --- | --- | --- |
| 01 Tổng quan | Giá trị tồn bao nhiêu, nằm ở đâu? | 4 KPI cards, aging chart, NPL/Liability/zero-value, breakdown xếp hạng, quantity theo UOM |
| 02 Tuổi tồn & rủi ro | Kho/nhóm nào tồn lâu, khi nào vượt ngưỡng? | Aging heatmap 6 nhóm, chọn dimension, timeline day/week, danh sách 100 lô cảnh báo |
| 03 Hiệu quả & BSC | Tồn so với nhập mua ra sao, BSC đạt hay không? | Scorecard 6 KPI, drill tử/mẫu, Value/Quantity, Category ratio, monthly purchase, GRN family, pending sources |
| 04 Chi tiết & dữ liệu | Ngoại lệ nào làm sai phân tích hoặc mất truy vết? | 8 loại exception từ API, GRN FX/Cancel, drill stock/GRN, data readiness |

Tầng phân tích P0 bao gồm quy mô, aging, efficiency, concentration, special stock và data health. Traceability / workflow xử lý tồn thuộc phase sau. Không tạo điểm sức khỏe tổng hợp 0–100 khi chưa có trọng số, mục tiêu và quy tắc được Finance duyệt. Không gọi tồn kho là vốn bị giam hoặc Liability là AP.

# 03. Design system — HMMM / FIN AI

HTML tái sử dụng stylesheet nội tuyến của prototype trước được trích từ HMMM; thêm component popup, matrix, drawer, trạng thái API. Dev production cần chuyển sang component/theme dùng chung, không duy trì CSS copy riêng dài hạn.

| Token / component | Light | Dark |
| --- | --- | --- |
| Background | #eef0f6 | #0d0f17 |
| Panel | #ffffff | #171a26 |
| Text | #161a33 | #eceef6 |
| Muted | #5d6481 | #959bb5 |
| Border | #dde1ee | #2a2f42 |
| Primary navy | #1b2563 | #222c6e |
| KPI label | #ffc94d | #ffc94d |
| Data blue | #24328a | #7487e0 |
| Selection | #f39c12 | #f5a524 |
| Aging ordinal ramp | #9aa6dd / #6474c4 / #3a4ba8 / #24328a / #141d5c | #3446a6 / #5065c8 / #7487e0 / #a0aff0 / #cdd5fa |

- Typography: Segoe UI/Roboto fallback, body 13.5px/1.5, title 20px/800, panel title 15px/800, KPI 26px/800, tabular numbers.
- Header → horizontal navigation → status line → sticky filter bar → KPI strip → panel/matrix → drill drawer. Radius 12px panel, 8px control, gap 14px, page padding 24px. Responsive 2-column KPI và stack panels ở viewport hẹp.
- Navy = dữ liệu, orange = selection/focus. Màu đỏ/xanh lục chỉ dùng nhãn trạng thái BSC (đề xuất extension, xác nhận token chung). Không dùng màu cam làm warning mặc định. Pending/N/A không thể hiện bằng 0 hoặc màu đạt.
- Header bảng navy, sticky first column khi cuộn, số có đơn vị. Detail giữ số VND/quantity đầy đủ theo field, tổng quản trị hiển thị tỷ VND. Biểu đồ magnitude có dấu âm ở nhãn; không giấu giao dịch âm.
- Production audit `static/theme.css`, `static/theme.js`, `static/msel.js` từ FIN AI repo, so sánh trực tiếp AR/OC/Leadership. Chưa có source của shared assets hoặc module khác để xác nhận pixel parity. Không copy script nghiệp vụ Payment Term hoặc dữ liệu của HMMM.
- Bổ sung tooltip công thức dạng popover theo component chung trong production; HTML hiện có title tooltip cho chart và hiển thị tử/mẫu trên scorecard/ratio table, chưa tích hợp tooltip chung toàn hệ thống.

# 04. Backend contract & integration

## 4.1 Source of truth

`DWH SQL Server → sg_raw → sg_core → sg_metric → Stock Guard API → FIN AI UI`

Theo API.md §4: raw là bản sao nguyên trạng; core làm sạch và gắn cờ; metric view tính chỉ số. SQL nằm `clickhouse/views/`; tham số nghiệp vụ trong `clickhouse/views/params.toml`. Frontend gọi API, không đọc trực tiếp DWH, không tự nhân tỷ giá, không tự tính BSC, không thay đổi scope ngầm. Chỉ format VND, tỷ lệ phân số ×100 và tổng hợp presentation-level cùng UOM (aging rows không giao nhau). KPI ratio dùng kết quả backend.

| Business source | Physical DWH confirmed in API.md | Field cần dùng |
| --- | --- | --- |
| Stock Overview As on Today | `StockOverviewAsOnToday` | `row_key`, `company`, `site_name`, `category`, `product_group`, `article_code`, `article_name`, `units`, `uom`, `value`, `grn_date`, `age_days`, `oc_no`, `oc_status`, `buyer`, `bd`, `sales_group`, `division`, `supplier`, `po_num` |
| GRN List | `tblGRNDetail` | `id`, `is_cancel`, `grn_date`, `gl_date`, `family`, `qty_net`, `uom`, `value_vnd_raw`, `value_vnd_fixed`, `value_vnd_net`, `fx_double` |

Stock lot grain = `row_key` ghép 14 cột, không phải khóa gốc WFX; GRN line key = (`id`, `is_cancel`) theo tài liệu. Cần test uniqueness và stability. `grn_date` của stock lấy `GRNDateDate`; GRN receipt `grn_date` từ `DocDate`, fallback `GlDate` nếu thiếu. Không đồng nhất hai ý nghĩa. `DivisionUserName` đang là tên người phụ trách, chưa phải Division master chuẩn.

## 4.2 Endpoint mapping

Base: `http://<host>:18800/api/v1`; chỉ GET. Swagger `/docs` trên host API. JSON; CSV streaming. `null` ratio = N/A. Không áp một tham số cho mọi endpoint.

| UI | Endpoint | Query | Response / mapping chính |
| --- | --- | --- | --- |
| API health | `/health` | none | `status`, `latest_snapshot`, `views` |
| Snapshot | `/meta/snapshots` | none | `data[].snapshot_date`, `loaded_at` (UTC), lots, stock_value mọi scope |
| Dynamic multi-select | `/meta/dimensions` | Stock filters | `data.{company,category,site,bd,sales_group}[]` → key, stock_value |
| KPI strip | `/stock/overview` | Stock filters | stock_value, aged_value/ratio, warning_value/lots, weighted_age_days, npl_*, liability_*, unvalued_lots, unknown_age_lots |
| Ranking | `/stock/breakdown` | Stock filters + `by` | `data[].key`, stock/aged/warning value, aged_ratio, lots, age, exception counts |
| Aging chart | `/stock/aging` | Stock filters; không by | age_band, age_band_order, stock_value, lots, units theo UOM |
| Aging matrix | `/stock/aging` | Stock filters + `by` | key × age_band; ô drill cả hai điều kiện |
| Warning detail | `/stock/early-warning` | Stock filters + limit=100, offset=0 | summary, data (aged_on, days_left, article, value...) |
| Warning timeline | `/stock/early-warning/timeline` | Stock filters + `grain=day/week` | summary, bucket, first_on, last_on, stock_value, lots, drill |
| Exception register | `/stock/exceptions` | Stock filters | kind, label, lots, stock_value, lot_share, value_share, drill |
| GRN purchase monthly | `/grn/ytd` | GRN filters + `by=month&purchase=true` | value_net, value_received, value_cancelled, last_grn_date, fx_fixed_lines, drill |
| GRN family | `/grn/ytd` | GRN filters + `by=family` | mọi family, không dùng tổng này làm mẫu số KPI |
| Inventory/GRN overall | `/kpi/stock-grn-ytd` | KPI filters | `data.value[]`, `data.quantity[]` |
| Inventory/GRN category | `/kpi/stock-grn-ytd` | KPI filters + `by=category` | ratio theo category, quantity theo category/UOM, drill hai vế |
| BSC | `/bsc/scorecard` | BSC filters | 6 dòng: code, name, unit, direction, target, actual, numerator, denominator, status, note, drill |
| Detail stock | `/drill/stock` | Stock filters + điều kiện drill | summary trang đầu, page, fields, data |
| Detail GRN | `/drill/grn` | GRN filters + điều kiện drill | summary trang đầu, page, fields, data |
| Export | `/drill/stock.csv`, `/drill/grn.csv` | cùng drill, bỏ limit/cursor | CSV streaming |

## 4.3 Filter applicability — bắt buộc

| Context | date | scope | company | category | site | bd | sales_group |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Stock + stock drill | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Meta dimensions | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| GRN YTD + GRN drill | ✓ | ✓ | ✓ | ✓ | ✓ | — | — |
| Inventory / GRN KPI | ✓ | report/excl_fa | — | ✓ | — | — | — |
| BSC | ✓ | report/excl_fa | — | — | — | — | — |

UI giữ scope từng panel và ghi rõ các filter không được áp dụng. Nếu đang chọn Company/BD/Sales Group, BSC vẫn toàn scope, không được mô tả là BSC của nhóm. KPI chỉ nhận category, không tự truyền company/site để làm tử/mẫu bất đối xứng. Purchase monthly chỉ đối soát với KPI khi cùng date/scope/category và không có filter company/site khác. Cần cân nhắc hiển thị scope chip trực tiếp trên từng card khi đưa vào production.

`Unknown` là dữ liệu trống; label có thể hiển thị `(Trống)` nhưng query gửi `Unknown`. Multi-select truyền repeated query parameters (`category=Trims&category=Yarns`), không CSV string. Facet endpoint thu hẹp từng dimension theo mọi filter trừ chính nó. Date picker chỉ dùng snapshot API trả về. Các chiều breakdown/aging có `buyer`, `division`, `product_group` không đồng nghĩa global filter cũng hỗ trợ; chỉ drill qua by/key. Không đưa thêm tham số `article`, `style`, `oc_status`, `warehouse_group` khi API chưa công bố.

| Scope | Mục đích | 28/11 |
| --- | --- | --- |
| report | Legacy report, đối soát mặc định (bỏ FA, 129 kho, TOOLS, VTJNTRANG) | 1.287,3 tỷ |
| excl_fa | Mọi dòng trừ FA; scope chi tiết chờ chốt | 1.405,5 tỷ |
| all | Audit raw có FA, không chấm BSC/KPI | 6.974,2 tỷ |

# 05. Drill-down & reconciliation

> [!ppj-columns] Hai dạng truy xuất
>
>> [!ppj-flow] Stock lot
>> 1. KPI tổng tồn / aged / warning / NPL / Liability.
>> 2. Breakdown by/key, aging by/key/age_band.
>> 3. Exception flag; hoặc drill descriptor từ API.
>> 4. Summary stock_value, lots, aged_value, by_uom.
>
>> [!ppj-flow] GRN line
>> 1. Purchase monthly / family / KPI denominator.
>> 2. Drill descriptor hoặc flag purchase/cancel/fx_fixed.
>> 3. Summary value_net, received, cancelled, fx_fixed_lines.
>> 4. GRN line ID, is_cancel, raw/fixed/net value.

| Click | Điều kiện bổ sung (giữ filter của con số) |
| --- | --- |
| Tổng tồn | `/drill/stock` |
| Tồn ≥181 ngày | `flag=aged` |
| Tồn NPL lâu | `flag=npl&flag=aged` |
| Liability lâu toàn scope | `flag=liability&flag=aged` |
| BSC 4.2 numerator | Descriptor hoặc `flag=liability&flag=npl&flag=aged` |
| Breakdown giá trị nhóm | `by=...&key=...`; nếu click aged/warning amount thêm flag tương ứng |
| Aging matrix cell | `by=...&key=...&age_band=...` |
| Timeline | Dùng descriptor `flag=warning&aged_from=...&aged_to=...`; tuần dùng first_on/last_on thực tế |
| Exception | Dùng `data[].drill`; không cộng chồng lấn |
| BSC/KPI numerator/denominator | Dùng descriptor `drill.numerator` / `.denominator`; fallback không tự đoán khi thiếu link |
| KPI Quantity | Descriptor tương ứng từng UOM |
| GRN FX | `/drill/grn?flag=fx_fixed` |
| GRN Cancel | `/drill/grn?flag=cancel` |

Khi click, mở detail drawer với title, context query, summary, sort, fields, table, page controls, export. Chỉ nhận path API allowlist (không theo URL tùy ý từ JSON). Descriptor params ưu tiên; bổ sung context phù hợp của panel. Không thêm filter từ panel khác. Summary trang đầu phải khớp số đã bấm; khi page sau summary=null vẫn giữ summary ban đầu. Prototype thêm đối chiếu tự động cho BSC/KPI Value nếu có expected; dung sai kỹ thuật đề xuất `max(1 VND, abs(expected)*1e-9)`, Finance/QA cần duyệt và mở rộng cho mọi KPI kể cả UOM. Ratio phải đối chiếu hai vế, không so trực tiếp ratio với stock_value.

Cursor: `limit=200`, dùng `page.next_cursor`; không offset cho drill. Giữ cursor stack để quay về trang trước, chỉ giữ 1 page rows trong DOM. Đổi sort/fields bắt đầu trang đầu. Đổi filter/scope/tab hủy truy vấn và đóng drawer. Dữ liệu cảnh báo nhanh là endpoint riêng cho phép offset; không nhầm với drill.

# 06. Data loading, errors & security

- Load health → snapshots → date/scope → facets & tab metrics. Mỗi tab chỉ gọi endpoint cần thiết, song song các truy vấn độc lập; không tải toàn bộ stock rows. Prototype gọi overview và facets khi đổi tab để giữ đồng nhất, có thể cache theo query fingerprint trong production.
- `AbortController` + revision guard ngăn response cũ overwrite khi đổi tab/filter; timeout JSON 35s, backend 30s theo tài liệu. Tách loading/empty/error; lỗi từng panel không đổi sang offline totals ngầm. Offline chỉ do người dùng chọn hoặc kết nối ban đầu thất bại và có nhãn reference.
- Export: giữ path và params đúng drill, bỏ cursor/limit. Nếu summary >600.000 dòng, chặn client và hướng dẫn thu hẹp (server vẫn là authority, cap configurable). Không tải file 210 MB vào JSON/Blob. Nếu browser có File System Access API và secure context, stream trực tiếp vào file; nếu không, chuyển native download (server error có thể xuất hiện ở tab mới). Xử lý 413/429/500; không retry vô hạn. Backend giới hạn 2 export cùng lúc, 10 phút timeout theo API.md; Dev cần test file lớn và export đồng thời.
- HTTP 400/422: log query context, không hiển thị raw SQL/exception; 404: chưa có snapshot; 413: thu hẹp; 429: thử lại sau; 500: retry thủ công. Lỗi network/mixed content/CORS: kiểm tra URL và proxy. API GET read-only không đồng nghĩa dữ liệu an toàn để public.
- API không auth; chỉ mạng nội bộ hoặc reverse proxy FIN AI có auth/RBAC. Dùng same-origin `/api/v1` trong production nếu route này được cấu hình; hoặc cấu hình base path đầy đủ của proxy. Phân quyền dữ liệu và CSV phía server/proxy, không chỉ hide UI. HTTPS production tránh mixed content. Không đưa credential vào URL, không lưu trong localStorage. Không tự bật CORS `*`.
- CORS Dev theo API.md cho `http://localhost:3000` và `http://127.0.0.1:3000`; env `API_CORS_ORIGINS`. Prototype không dùng trực tiếp `file://` để gọi live vì origin null có thể bị chặn. API base do người dùng cấu hình rõ.

# 07. Chạy prototype

Offline: mở file HTML, đọc baseline đã có. Filter và drill offline bị tắt, biểu đồ không có source chi tiết sẽ báo cần kết nối. Biểu đồ aging offline chỉ dùng ba nhóm tham chiếu từ problem report (967,1 / 107,3 / 212,9 tỷ, 2 nhóm đầu suy ra trên số làm tròn); không phải breakdown API đầy đủ. Không có dữ liệu giả trong artifact.

Chạy live trên máy Dev (Windows PowerShell, thay path bằng thư mục chứa HTML):

```powershell
cd 'D:\path\to\prototype'
python -m http.server 3000 --bind 127.0.0.1
```

Mở `http://localhost:3000/WS6_Inventory_Health_v2_API_Ready.html`. Khởi động Stock Guard trong thư mục backend theo hướng dẫn của Dev (`python main.py`, port 18800) nếu chưa có service. Nhấn **Kết nối API** → nhập URL `http://localhost:18800/api/v1` hoặc địa chỉ máy chủ nội bộ được cấp → Kết nối. Kiểm tra Swagger `/docs`. Không cần sửa code HTML để đổi base. Đừng mở server ngoài localhost nếu chưa có cấu hình mạng nội bộ/authorization. Khi host API không nằm cùng máy, thay localhost bằng hostname hợp lệ; frontend origin vẫn cần thuộc danh sách CORS.

# 08. Business rules — đã implement theo tài liệu và điểm còn mở

| Rule | Status theo nguồn | Dev action |
| --- | --- | --- |
| Aging ≥181, bands 0–90/91–180/181–270/271–365/>365 + Unknown | API mô tả đã có | Test 180/181, 365/366, thiếu ngày, ngày âm; xác minh GRNDateDate là GRN gốc qua transfer (yêu cầu 28/11) |
| Cảnh báo tuổi 151–180 | API mô tả đã có | 30 ngày sau snapshot, không dự báo stock-out; day/week tổng khớp list |
| NPL 4 category | Tạm | Finance xác nhận dictionary thực tế |
| Liability LBCW prefix | Mapping tạm | Xác minh 13 kho, NPL membership, không gán mọi warehouse thành liability chỉ theo tên nếu rule đổi |
| ASN purchase, no FA, exclude transfer/production | API mô tả đã có | Kiểm tra family mapping và scope tương thích |
| Cancel ròng | API quy ước trừ Cancel | Kiểm tra cặp id/is_cancel, tránh double reversal; return/adjustment/intercompany chưa có policy chi tiết |
| FX | API dùng value_vnd_fixed/net và fx_double | Đối chiếu 39 dòng lỗi trước đây với bản sửa thực tế và DWH source; không mặc định số lỗi hiện tại bằng 39 |
| GRN Date | DocDate fallback GlDate | Cần thống kê số fallback; xác nhận fallback phù hợp chỉ đạo chỉ dùng GRN Date |
| Opening stock | Tính trong numerator nếu còn tồn | Không lọc numerator theo năm GRN; ratio >100 hợp lệ |
| Apparel ratio | API cảnh báo ít ý nghĩa | Hiển thị hạn chế; không tự loại numerator hoặc cap 100 |
| BSC 4.1/4.2 | Tổng tồn NPL làm mẫu số | UI không recompute; test flag NPL + liability + aged đúng scope |
| Missing / zero-value | Giữ nguyên | Không tự gán OTHERS, không auto-map Free Stock từ missing OC |
| Số lượng | Theo UOM | Không sum cross-UOM; không tự quy đổi |
| BSC 3.3/4.3/4.4, tồn/DT | Chưa đủ source/API | Pending; bổ sung COGS/snapshot/sale-off/Sales Register sau |

# 09. Gap register — không mở scope bằng dữ liệu giả

| Gap | Vì sao chưa hoàn chỉnh | Đề xuất Dev / BA |
| --- | --- | --- |
| Top Article, OC Status, Style, Supplier, PO | Có trường trong fields=all, nhưng không có aggregate/search API cho các chiều này | P0/P1: đề xuất endpoint breakdown theo Article/OC status với top-N, server-side search và allowlist; chưa coi endpoint tồn tại. Không aggregate 200 dòng page để gọi Top toàn tập. |
| Special warehouse & Free Stock | Có site breakdown, LBCW flag; không có flag Free Stock/clearance độc lập | Chốt Warehouse Master/type và exclusion register; cung cấp mapping, filter, count và amount. Missing OC không phải Free Stock. |
| Scope 129 kho | Scope backend có, chưa có bảng thống kê lý do loại | Dùng all và report đối soát, đề xuất summary theo exclusion_reason/site; không tải toàn bộ data vào browser. |
| GRN gốc / lineage | API lấy GRNDateDate, chưa có bằng chứng lịch sử điều chuyển | P2: transaction trace, source GRN, allocation, article rename, history nhóm; không reset aging theo transfer. |
| Inventory / Revenue | API chưa có Sales Register endpoint | P0 theo readiness: aggregate doanh thu 2026, shared dimensions và drill; không đưa vào BSC 6 KPI. |
| BSC DIO/Sale-off | Backend báo Pending | Finance phê duyệt COGS/tồn bình quân và sale-off baseline; backend metric views. |
| GRN coverage / freshness | Có last_grn_date, snapshot loaded_at; chưa có trạng thái completeness ETL | Đề xuất metadata cutoff, sync status, expected load time, rule version; hiện hiển thị ngày thực có. |
| Kho vận vận hành | Chưa có demand, kiểm kê, capacity hoặc outbound | Future: stockout, accuracy, utilization, throughput, dead stock; không đưa vào P0 hay chấm health score giả. |
| Cross-module AR/OC/Leadership | Chưa có route contract và shared asset repo | Kiểm tra entity key, as-of/scope, permission và link routing. Dùng shared component, không tự đặt URL hoặc join theo tên. |
| Review Workflow | API chỉ GET | P3: link Automation Tool theo quyền; không ghi dữ liệu từ dashboard BOD. |

# 10. Acceptance criteria & QA

| ID | Test | Expected |
| --- | --- | --- |
| T01 | Health + snapshot | API ok, ngày thật; nếu 404 hiển thị chưa có dữ liệu |
| T02 | Faceted filter | Category lặp tham số; Company change thu hẹp facet khác, giữ own options; Unknown truyền đúng |
| T03 | Scope all | Không request KPI/BSC; audit được stock/GRN |
| T04 | Filter isolation | BSC date/scope only; KPI thêm category; GRN không BD/SG; label scope rõ |
| T05 | Overview & chart | Tổng age buckets khớp overview; click bucket summary đúng; NPL aged share khác 4.1 |
| T06 | Aging matrix | Key + age_band giữ filter; tổng theo nhóm; không hiển thị unknown như 0 khi thiếu |
| T07 | Early warning | 151–180; day/week summary/list đồng nhất; first_on/last_on đúng range |
| T08 | BSC scorecard | 6 rows, đúng status API, null=N/A, 4.2 numerator NPL+liability+aged |
| T09 | KPI value/quantity | 18% baseline report; UOM riêng; zero denominator null; >100 không cap |
| T10 | Purchase monthly | Tổng value_net khớp denominator khi context giống; Cancel âm và FX fixed đúng |
| T11 | Cursor | Trang 2 summary=null nhưng UI giữ tổng; đổi sort/filter reset; has_more=false dừng |
| T12 | Export | Query giống drill; không cursor; max rows; 413/429; streaming memory và auth |
| T13 | Race & error | Chuyển filter/tab nhanh, request cũ abort/ignore; 400/422/500, timeout, offline không lẫn live |
| T14 | Data quality | 8 exception, overlapping, zero-value giữ, unknown giữ, FX drill đúng |
| T15 | UI / accessibility | Light/dark, desktop 1440, hẹp, focus, popup, drawer, keyboard, contrast; so với AR/OC/Leadership |
| T16 | Real data reconciliation | Summary chính xác từng click (VND/UOM/lot); kiểm thử số âm, thiếu ngày, missing mapping; ký Finance |

## 10.1 Kết quả kiểm thử đã thực hiện

- `node --check` đối với JS nhúng: PASS.
- Chromium headless qua Playwright, nạp HTML vào document (`set_content`) và thay `fetch` bằng fixture mô phỏng hợp đồng API: PASS. 46 request mô phỏng trong luồng test; không phát hiện JavaScript page error. Fixture chỉ trong test, không nằm trong artifact chạy cho người dùng.
- Kiểm thử: offline render, dark/light, kết nối health/snapshot, multi-select hai Category, lặp query, cursor giữ summary, sort reset, timeline day và drill range, BSC filter isolation, Quantity, scope all guard, exception drill. Các test logic này không chứng minh backend thực trả dữ liệu đúng.
- Đã xem ảnh render desktop offline. Môi trường Chromium chặn navigation file:// và localhost qua policy; do đó không thực hiện HTTP navigation thật. Không có host nội bộ, không kiểm tra live CORS, proxy/auth, API latency, real-data reconciliation, CSV tải file thật, stress test lớn, toàn bộ error matrix hay responsive visual parity. Cần thực hiện tại môi trường Dev trước release.

# 11. Delivery plan

> [!ppj-priorities] Handover priorities
> 1. **P0 — Live connect & contract validation:** chạy service, cấu hình proxy/CORS, kiểm tra API response thật; xác nhận cutoff và scope.
> 2. **P0 — Reconciliation:** đối chiếu dashboard/summary/CSV, BSC 4.1/4.2/NEW, warning, Category/UOM; xác minh GRN gốc, FX, Cancel, mapping NPL/LBCW.
> 3. **P0 — Shared FIN AI UI:** tích hợp theme và multiselect chung, nav, tooltip, drill drawer; kiểm tra AR/OC/Leadership.
> 4. **P0/P1 — Coverage gaps:** Sales Register, aggregate Article/OC status, warehouse register, data freshness; giữ pending khi thiếu nguồn.
> 5. **P2/P3 — Traceability & Inventory Review:** xử lý Free Stock, lineage và link tool nghiệp vụ sau khi core dashboard ổn định.

| Owner đề xuất | Công việc | Điều kiện hoàn thành |
| --- | --- | --- |
| Backend/Data | Contract + corrected data + metadata | Actual response tương thích; reconciliation và source coverage có evidence |
| Frontend | Tích hợp module, route, shared components | UI/UX nhất quán và query không sai scope |
| Finance/BA | Rule validation, scope, target | Chốt mapping NPL/LBCW, GRN gốc/fallback, target và ngoại lệ |
| QA | Browser/UAT + export/security/performance | Test matrix lưu bằng chứng; không công bố KPI khi thiếu nguồn |

Không đánh dấu tuần triển khai vì nguồn chưa có lịch xác nhận. Không mở thêm BSC hoặc cam kết release date. Release gate: API thật + reconciliation + authorization + QA + Finance sign-off. HTML v2.0 đã sẵn sàng làm baseline frontend, chưa phải sản phẩm production đã xác minh.
