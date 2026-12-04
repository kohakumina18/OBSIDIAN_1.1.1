---
title: "WS6 — Inventory Health & Material Lifecycle Intelligence | Executive Status"
date: 2026-12-04
version: "3.0-status.1"
status: "CONDITIONAL GO — DEV/TEST"
business_validation: "PENDING"
production_release: "HOLD — NEW MODULES"
tags: [PPJ, FIN-AI, WS6, WS2, Inventory, Material-Lifecycle, DWH, BSC]
---

# WS6 — Inventory Health & Material Lifecycle Intelligence
## Executive Status & Development Readiness — 04/12/2026

**Đối tượng:** BOD, Finance, Warehouse, BA, Data, Dev, QA.

**Mục đích:** Ghi nhận trạng thái dự án sau Research Pass 1 và Pass 2 ngày 03/12/2026, thống nhất baseline để tiếp tục nâng cấp dashboard, dữ liệu và API; phân biệt phần có thể phát triển ngay, phần cần xác nhận và các điều kiện phát hành.

**Phạm vi:** WS6 Inventory Health, Material Disposal, Reference Valuation, Material Allocation, Production Return, Data Quality và các dependency liên quan đến WS2 OC/COGS, Leadership. Không mở thêm phạm vi dự án.

**Quy tắc phiên bản:** Bản này cập nhật trạng thái nghiên cứu và đề xuất hướng triển khai, không thay thế phê duyệt nghiệp vụ v1.1 hoặc tự xác nhận công thức mới. Quyết định 28/11 và các requirements đã bóc tách từ BOD Review 03/12 là baseline nghiệp vụ. Pass 2 ghi đè các phát hiện Pass 1 mâu thuẫn; giữ nguyên hồ sơ gốc để truy vết. Các phát hiện Pass 2 lấy từ bản bàn giao của research agent do người dùng cung cấp, chưa kiểm trực tiếp toàn bộ SQL/CSV Pass 2.

# 01. Executive Decision

**CONDITIONAL GO — CONTROLLED DEVELOPMENT & BUSINESS VALIDATION.**

Đã đủ thông tin về yêu cầu nghiệp vụ, nguồn dữ liệu và đường dẫn chứng từ để Dev tiếp tục thiết kế, phát triển và kiểm thử trên môi trường Dev/Test. Không cần thêm một vòng broad database research từ đầu.

Tập trung triển khai song song ba nhánh: hoàn thiện dashboard theo BOD, xây nền dữ liệu kiểm soát chất lượng và phát triển các module Material Intelligence đủ nguồn. Finance/Kho xác nhận từng rule, Data xử lý các điểm thiếu cụ thể, QA thực hiện regression và reconciliation. Không chờ toàn bộ các câu hỏi được giải quyết mới bắt đầu phần độc lập.

Chưa có đủ điều kiện công bố toàn bộ KPI mới như actual chính thức. Không ghi tăng giá trị tồn kho kế toán, không cộng chi phí xử lý NPL vào COGS khi chưa chứng minh inclusion, không ngoại suy giá trị của phần lô không truy được.

> [!ppj-priorities] Quyết định điều hành đề xuất
> 1. **GO — UI/UX và Data Foundation** — Bắt đầu thiết kế, triển khai và test có kiểm soát.
> 2. **GO — Material Disposal, Zero-value, Allocation** — Phát triển chức năng trên nguồn đã xác định; kết quả vẫn cần validation.
> 3. **CONDITIONAL GO — Reference Value, Production Return, Attribution, Ledger Cost** — Hiển thị coverage, scope, trạng thái và bằng chứng; chưa dùng làm actual đã duyệt.
> 4. **CONTINUE — Targeted Research & Finance Review** — Chỉ nghiên cứu lineage, COGS, tiêu hao thực tế, kho và sale-off còn thiếu.
> 5. **HOLD — Production Release của các KPI mới** — Chờ integration, reconciliation, UAT và phê duyệt tương ứng.

Đây là đề xuất quản lý triển khai, không phải văn bản cấp quyền sửa production hoặc Finance sign-off. Không hàm ý dừng các chức năng hiện có đã được phép vận hành.

# 02. Project Readiness & Research Evidence

> [!ppj-metrics] Khối lượng nghiên cứu cộng dồn
>
>> [!ppj-stat] Research passes
>> **2** — RD01–RD09 và P2-01–P2-09.
>
>> [!ppj-stat] SQL executions
>> **199** — 138 Pass 1 + 61 Pass 2.
>
>> [!ppj-meter|95.98] Query success
>> 191/199 lần chạy OK; không đồng nghĩa mọi test đạt.
>
>> [!ppj-stat] Research documents
>> **20** — 10 file mỗi pass.
>
>> [!ppj-stat] Evidence files
>> **210** — 157 Pass 1 + 53 Pass 2 theo báo cáo bàn giao; không khẳng định tất cả là CSV.
>
>> [!ppj-stat] BUSINESS_CONFIRMED
>> **0** — chưa có kết luận research được nghiệp vụ xác nhận.

| Hạng mục | Trạng thái | Ghi chú |
| --- | --- | --- |
| Business requirements | BASELINE AVAILABLE | v1.1, quyết định 28/11, BOD CR register 03/12 |
| Database discovery | EXECUTED / PARTIAL_VERIFIED | Hai pass đã chạy dữ liệu thật theo báo cáo |
| Transaction lineage | PARTIAL_VERIFIED | Có chứng từ mẫu, thiếu stable line ID và bridge đầy đủ |
| Data quality | ROOT CAUSES PARTIALLY IDENTIFIED | Chưa sửa production |
| Dashboard v2 | API-READY / MOCK-TESTED | JavaScript và Chromium fixture PASS; live chưa xác minh |
| Dashboard v3 | DEV-READY DESIGN | Chưa triển khai code v3 |
| Stock Guard integration | BLOCKED (research workspace) | Thiếu repo, ClickHouse; API :18800 không chạy tại lúc nghiên cứu |
| Finance validation | PENDING | D01–D12 cần review theo phạm vi còn mở |
| UAT / production release | PENDING / HOLD | Chưa có nghiệm thu module mới |

## 2.1. Lịch sử phiên bản

| Mốc | Nội dung | Trạng thái |
| --- | --- | --- |
| 27/11/2026 | WS6 Inventory Report & BSC Analytics v1.1 | Đã phê duyệt theo thông tin BA cung cấp |
| 28/11/2026 | Executive Override: scope, aging, GRN YTD, Unknown và zero-value | Quy tắc nghiệp vụ cập nhật |
| 30/11/2026 | Stock Guard API / HMMM Dashboard v2 | Có hợp đồng API; prototype mock-tested |
| 03/12/2026 | BOD Review và Material Lifecycle requirements | Đã bóc tách requirements và CR |
| 03/12/2026 | Research Pass 1 + Pass 2 | Read-only, partial verified, chưa BUSINESS_CONFIRMED |
| 04/12/2026 | Executive Status v3.0-status.1 | Đề xuất chuyển sang controlled development |

# 03. Business Rules Lock — không hỏi lại

| ID | Quy tắc áp dụng |
| --- | --- |
| BR01 | BSC Inventory giữ 6 chỉ tiêu: 3.3, 4.1, 4.2, 4.3, 4.4 và Tồn hiện tại / Tổng nhập mua YTD. |
| BR02 | Tồn trên 6 tháng = AgeDays ≥181. Aging theo ngày, dùng GRN gốc; nếu chưa truy được, giữ Age Unknown, không reset theo ENS. |
| BR03 | BSC 4.1 = giá trị NPL ≥181 ngày / tổng tồn NPL. BSC 4.2 = Liability ≥181 ngày / tổng tồn NPL. Cần kiểm chứng mapping kho và Category. |
| BR04 | Tồn/nhập YTD: TOTAL INVENTORY / TOTAL GRN YTD ×100; mẫu số chỉ ASN Supplier, theo GRN Date. Không tính chuyển kho và nhập từ sản xuất. |
| BR05 | Tính Value và Quantity; Quantity chỉ tổng hợp cùng UOM hoặc có quy đổi chính thức. Mẫu số 0/thiếu → N/A; tỷ lệ >100% không cap. |
| BR06 | Không tính Fixed Asset trong KPI tồn kho quản trị. Scope `report` tiếp tục là baseline demo; `excl_fa` hỗ trợ đối chiếu; danh mục loại trừ cần rà soát. |
| BR07 | Giữ tồn có Quantity nhưng Accounting Value = 0, giữ blank/Unknown riêng; không tự gán OTHERS hoặc tự bổ sung giá vốn. |
| BR08 | Current Inventory bao gồm tồn hợp lệ từ các năm trước; giao dịch chi phí phân tích theo kỳ phát sinh năm 2026. Không dựng lịch sử giả từ snapshot hiện tại. |
| BR09 | Phân biệt Accounting Value, Historical Original Value, Remaining Reference Value và Ledger Cost. Không cộng trùng vào tồn hoặc COGS. |
| BR10 | Phân biệt Allocation, Issue, Consumption, Return và Purchase Avoidance. Không gọi lượng phân bổ là tiêu hao hay tiết kiệm. |
| BR11 | Thu hồi NPL về công ty là luồng nhà máy → kho công ty; không gồm return nội bộ nhà máy. Danh mục site cụ thể còn cần xác nhận. |
| BR12 | Giữ HMMM design system và đồng nhất trải nghiệm AR/OC/Leadership; bổ sung màu đỏ cho tồn ≥181 ngày theo yêu cầu BOD. |

Các nguyên tắc quản trị bổ sung không tự trở thành công thức kế toán hoặc KPI BSC mới. Quy tắc chi tiết bucket đề xuất 0–90, 91–180, 181–270, 271–365, ≥366 và Unknown; cần test biên.

# 04. Research Pass 2 — Executive Override

| Hạng mục | Kết luận hiện tại | Điều kiện / giới hạn |
| --- | --- | --- |
| GRN duplicate | Rút lại DQ02 Pass 1: `(id, Cancel)` duy nhất 100% tháng 10/2026 | Chưa xác minh mọi tháng và toàn bộ scope; không áp dụng dedup kiểu GDN cho GRN một cách máy móc |
| GDN duplicate | Append nhiều phiên bản đầy đủ, có thay đổi giá trị; 28/11 trùng gấp đôi | Cần chọn version đúng grain, xử lý trùng cùng lần nạp |
| FX TCW | Cancel ASN ghi USD cho giá VND, nhân 26.080 lần; 1.133,7 tỷ giá trị hủy ảo | Tìm được nguyên nhân, chưa sửa nguồn production |
| FX toàn năm | 39 dòng lỗi chắc chắn: 65.658 tỷ thô, sau hiệu chỉnh nghiên cứu 2,53 tỷ; khoảng 1.364 dòng nghi vấn | Không auto-correct nhóm nghi vấn; kiểm chứng repo/API |
| TK 621.1 | +90,27 tỷ ghi Nợ; −72,23 tỷ ghi Có qua BITSR cùng kỳ kết chuyển 622/627x | Mẫu kết chuyển ứng viên; không có bằng chứng nối tới từng OC, không lấy 18,04 tỷ làm chi phí chưa kết chuyển |
| Kho ↔ Ledger | Chênh tuyệt đối 3,98 tỷ, chênh ròng 1,62 tỷ; có cặp lệch gấp đôi | Cần phân tích voucher và version/sign |
| ENS ↔ GDN | 17,0% ghép 1-1 hai chiều theo heuristic; 11 ENS mơ hồ; 76,9% không có GDN cùng qty trong 7 ngày | Không phải direct key; kiểm tra gộp/tách, chứng từ gốc và workflow thực tế |
| Reference Value | 6,43 tỷ historical; 6,11 tỷ remaining trên 821/5.513 lô LCW/LBCW 0 đồng năm 2026 | Coverage 14,9% theo lô; không ngoại suy phần Unknown |
| Production Return | 24,10–24,65 tỷ là return từ sản xuất; 143,35 tỷ là factory-to-company transfer | Hai đại lượng khác nhau; 143,35 tỷ là gross theo nhóm kho ứng viên, chưa phải net recovery đã duyệt |
| Actual Consumption | Chỉ đo được allocation; nguồn Consumption thiếu coverage năm 2026 | HOLD tiêu hao thực tế và saving |
| OC Group History | CDC OCLIST: 167 OC đổi SalesGroup, 55 OC đổi BD | Cần kiểm coverage CDC, effective date và group tại kỳ phát sinh |
| DIO | Tìm được số dư cuối tháng; `AdhocCOGSValue` âm 716–1.186 tỷ/tháng ở dòng OC trống | Chưa chốt COGS, tồn bình quân và scope; chưa tính DIO |
| StockMovement loader | Tìm thấy thủ tục trong `StockMovement_ModuleBackup`, loại kho SCW/FA/outsourced và bỏ `RecordID` | Cần xác định hiệu lực loader, coverage và cách giữ khóa nguồn; không tự sửa ETL |

**Correction control:** File 01, 07, 08 của Pass 1 chứa giả định cũ về GRN duplicate. Không dùng phần đó làm implementation rule. Phần Pass 2 chưa có raw evidence trong bộ file đang review; cần Dev đối chiếu evidence trong workspace khi triển khai.

# 05. Material Lifecycle — trạng thái theo từng nghiệp vụ

> [!ppj-columns] Hai lớp phân tích cần tách biệt
>
>> [!ppj-flow] Vòng đời NPL vật lý
>> 1. Chuyển NPL dư về LCW.
>> 2. Transfer out of System và Enter New Stock tạo lô 0 đồng (thứ tự thời gian có thể khác nhau).
>> 3. Phân bổ lại cho OC / chuyển kho / thanh lý.
>> 4. *Truy GRN gốc, source lot và actual consumption khi có bằng chứng.*
>
>> [!ppj-flow] Vòng đời giá trị
>> 1. Giá trị kho tại chứng từ xuất xử lý.
>> 2. Sổ chi phí theo voucher, TK và Department.
>> 3. Kết chuyển chi phí ứng viên qua BITSR.
>> 4. *Chưa chứng minh đường đi tới giá vốn từng OC.*

## 5.1. Material Disposal & Ledger Cost — GO / Conditional

- Nguồn đã tìm: `StockMovement`, `tblGDNDetail`, `Fact_FALedgerBookList`.
- 8.095 dòng Enter New Stock tại LCW năm 2026 (T1–T11 theo nghiên cứu), 100% Value = 0. Hai mẫu T01 khớp qty/value và ledger cấp chứng từ. Không suy ra mọi lô zero-value đều do write-off; mẫu T01 có trường hợp ENS trước GDN vài phút.
- Tổng Out of System T1–T11: gross 460,53 tỷ; Cancel 12,39 tỷ; net 448,14 tỷ (Pass 1, mọi Reason, chưa lọc đầy đủ NPL). Completed Order net 78,916 tỷ theo Reason; không đồng nghĩa toàn bộ là chi phí lãng phí.
- Đối soát 14.121/19.069 chứng từ bên StockMovement (74,1% theo số chứng từ); 421,22 tỷ kho so với 422,84 tỷ ledger. 95,3% **trong tập ghép** nằm trong dung sai max(1.000 VND; 0,5%). 670 chứng từ ngoài dung sai; 4.948 chỉ có bên kho và 2.869 chỉ có bên ledger theo Pass 1.
- `FactCOGS.OutofSystemCogsValue` khớp tổng TK 6321 khoảng 1,90 tỷ (lệch 0,03 VND), chưa chứng minh line-level hoặc inclusion TK 621.1.

Dev có thể làm Reason breakdown, gross/cancel/net, trend tháng, kho, Article, voucher drill-down và ledger cost theo Department. Các tổng phải tái lập sau version-selection, FX và scope validation. Reason `GDN for Completed Order`, `Transfer to Clearing stock`, `Transfer to Production` phải tách; không gộp mọi Out of System vào chi phí NPL dư. Phát triển Reason catalogue chuẩn hóa, nhưng không tạo master code production khi chưa duyệt.

## 5.2. Reference Valuation & Original Age — Conditional GO

> [!ppj-metrics] Giá trị tham chiếu — phạm vi lô 0 đồng năm 2026 tại LCW/LBCW, Pass 2
>
>> [!ppj-stat] Historical Original Value
>> **6,43 tỷ VND**
>
>> [!ppj-stat] Remaining Reference Value
>> **6,11 tỷ VND** — phần ghép được, không phải tổng tồn 0 đồng.
>
>> [!ppj-meter|14.9] Coverage theo số lô
>> 821/5.513 lô; 4.692 lô còn lại Unknown (85,1%).
>
>> [!ppj-meter|17] ENS → GDN ghép 1-1
>> Heuristic; mẫu số khác với coverage lô hiện tại.

Giữ Accounting Value gốc; lưu Reference Value, confidence tier, source evidence, remaining quantity và UOM riêng. Đề xuất tiers DIRECT_KEY / UNIQUE_CANDIDATE / AMBIGUOUS / ESTIMATED / UNKNOWN; chỉ dùng estimated khi Finance duyệt phương pháp. Không coi heuristic `EXACT` là direct key. 81,6% snapshot → ENS của Pass 1 dùng tập LCW/LBCW GRN ≥2025, không nhân trực tiếp với 17% hoặc 14,9%.

N07 (GDN → GRN gốc) chưa chạy; không tự coi ngày GDN hoặc ENS là ngày GRN gốc. Aging cần tách ngày tạo lô khỏi ngày gốc và báo coverage. Không đánh đồng giá trị gốc của tập ENS 8,40 tỷ ở Pass 1 với Remaining Reference Value 6,11 tỷ ở Pass 2.

## 5.3. Material Allocation — GO; Consumption — HOLD

Có thể đo lượng phân bổ theo COR `Indent Same Article`, `Indent Equivalent Article`, các loại `Unreserve`/reallocation, dùng `GDNGRNCorrectionID` làm khóa ứng viên để kiểm cặp ra/vào. Tách pool nguồn, OC nhận, số lượng/UOM, net điều chuyển; không cộng cả hai phía.

Chưa đủ nguồn actual consumption năm 2026 (các nguồn khảo sát dừng 2025 hoặc 06/2026); truy OC nhận trên StockMovement bị timeout. Không công bố Actual Reuse, Purchase Avoidance, Saving hoặc ROI. UI dùng nhãn Allocated Quantity/Allocation Value và Pending cho tiêu hao.

## 5.4. Production Return — Conditional GO

> [!ppj-columns] Hai chỉ số độc lập
>
>> [!ppj-flow] Production Return
>> - Chuyền → kho nhà máy/gia công.
>> - 24,10–24,65 tỷ theo Pass 2, phù hợp khoảng 25 tỷ demo.
>> - Không tính là thu hồi về công ty.
>
>> [!ppj-flow] Factory-to-Company Transfer
>> - Nhà máy → kho công ty.
>> - 143,35 tỷ gross theo danh mục kho ứng viên.
>> - *Cần xác nhận site, Category, Cancel, multi-hop.*

Không ép hai số khớp. Dev thiết kế hai metric families riêng; chốt danh mục LCW, LBCW, SOFFCW, FFW/TFW, FCW/TCW, SCW và hiệu lực. Kiểm tra có tính FFW → LCW, kho gia công và các luồng ngoài NPL không. Chỉ đếm qua ranh giới hợp lệ, tránh đếm trùng multi-hop; mẫu số ASN Supplier YTD không thay đổi.

## 5.5. Attribution & Profitability — Conditional / HOLD

Department tại thời điểm hạch toán có nhóm Sale 67,1%, blank 32,5%, còn lại khoảng 0,4 điểm % là bộ phận khác/làm tròn theo Pass 1. CDC đã phát hiện 167 OC đổi SalesGroup, 55 OC đổi BD. Lưu Department nguồn, OC gốc, OC nhận, nhóm tại thời điểm phát sinh và nhóm hiện tại; không ghi đè lịch sử.

Có thể phát triển bảng chi phí ledger tuyệt đối theo Department, giữ Unknown và tỷ lệ mapping. Không xếp hạng hiệu quả chuẩn hóa khi chưa chốt doanh thu/COGS; không kết luận nhóm chi phí cao là kém hiệu quả. HOLD điều chỉnh OC Material Cost, Total COGS, Gross Profit, Profit Margin cho đến khi truy được 621.1 → BITSR → giá thành/FactCOGS và Finance xác nhận.

# 06. BSC & Inventory Dashboard Baseline

Các số sau là baseline từ `API.md` ngày tồn 28/11/2026, không phải snapshot live ngày 04/12. GRN đến 27/11 theo tài liệu API. Không thay thế bằng tổng tồn ngày 02/12 khi chưa đối soát scope và cutoff.

| KPI | Target | Scope report | Scope excl_fa | Readiness |
| --- | ---: | ---: | ---: | --- |
| 3.3 — Số ngày tồn kho BSC | 54 ngày | Pending | Pending | HOLD: COGS và tồn bình quân |
| 4.1 — NPL ≥181 ngày / tổng NPL | <10% | 18,97% | 24,65% | Retest GRN gốc, NPL scope |
| 4.2 — Liability ≥181 ngày / tổng NPL | <0,75% | 1,14% | 1,06% | Retest warehouse mapping |
| 4.3 — Sale-off NPL | >50% | Pending | Pending | HOLD: baseline và giao dịch |
| 4.4 — Sale-off thành phẩm | >50% | Pending | Pending | HOLD: baseline và giao dịch |
| NEW — Tồn / nhập mua YTD | Chưa có | 18,00% | 19,48% | Retest FX/API parity; Quantity theo UOM |

> [!ppj-metrics] Inventory API baseline 28/11 — scope report
>
>> [!ppj-stat] Tổng tồn
>> **1.287,3 tỷ VND**
>
>> [!ppj-stat] Tồn ≥181 ngày
>> **212,9 tỷ VND**
>
>> [!ppj-meter|16.54] Tồn ≥181 ngày / tổng tồn
>> 16,54% — KPI quản trị ngoài BSC.
>
>> [!ppj-stat] ASN Supplier YTD
>> **7.150,45 tỷ VND** — mẫu số API được báo cáo, chưa replay sau nghiên cứu FX.
>
>> [!ppj-meter|18] Tồn / nhập mua YTD
>> 18,00%, chưa có target.
>
>> [!ppj-stat] Tuổi tồn bình quân theo giá trị
>> **103,6 ngày** — không phải BSC 3.3.

Các scope API: `report` = 1.287,3 tỷ, `excl_fa` = 1.405,5 tỷ, `all` = 6.974,2 tỷ theo baseline 28/11; `all` phục vụ audit, không dùng cho BSC/tồn–nhập. Snapshot nghiên cứu 02/12: 7.009,8 tỷ gồm FA 5.575,1 tỷ, loại FA còn 1.434,8 tỷ theo Pass 1. Khác ngày và phạm vi, chưa được dùng để kết luận tăng/giảm tồn.

Tồn NPL ≥181 ngày / tổng tồn (KPI riêng BOD) là 14,58% theo số tổng 28/11, khác với 4.1 (18,97%) và toàn bộ tồn ≥181 ngày / tổng tồn (16,54%). Tồn/DT vẫn là KPI ngoài BSC, chỉ phạm vi 2026, cần chốt doanh thu chính thức. Tồn cuối tháng từ `StockMovement.Direction=99` là nguồn lịch sử ứng viên, phải đối soát scope/valuation trước khi hiển thị trend. BSC 3.3 không dùng tuổi tồn bình quân thay DIO; nguồn COGS, kỳ và phương pháp tồn bình quân cần Finance duyệt. Sale-off cần baseline đã duyệt và chứng từ thực tế, không suy ra từ Value = 0.

# 07. Development Readiness Matrix

GO = đề xuất cho phép phát triển Dev/Test, không phải business sign-off. CONDITIONAL = triển khai với giới hạn rõ ràng. HOLD = chưa tính hoặc công bố actual; có thể làm data contract/UI Pending.

| Module | Decision | Authorized Dev/Test scope | Release gate riêng |
| --- | --- | --- | --- |
| Existing Inventory UI/UX | GO | BOD quick wins, filters, sort, drill, export | Live API + regression, permission |
| Data Quality Foundation | GO | Version control, FX, Cancel, grain, exceptions | Reconciliation và rule correction được duyệt |
| Material Disposal | GO | Reason, transaction value, voucher drill | Grain, version, scope, Reason được xác nhận |
| Zero-value Inventory | GO | Thống kê qty/UOM, loại kho, unknown | Phân loại kho và nguyên nhân |
| Material Allocation | GO | COR allocation, OC nhận, net reallocation | Test split/merge, cancel, không gắn nhãn consumption |
| Ledger Cost Analytics | CONDITIONAL | Giá trị hạch toán, TK, Department, đối soát | Finance xác nhận account semantics và delta |
| Reference Valuation | CONDITIONAL | Partial value, coverage, source evidence | Duyệt heuristic, qty/UOM, lineage |
| Original Aging | CONDITIONAL | Tách ngày ENS/ngày gốc, Age Unknown | Truy GDN → GRN gốc, test 180/181 |
| Production Return | CONDITIONAL | Tách return và factory-to-company | Site master, scope NPL, cancel, multi-hop |
| Sales Group Attribution | CONDITIONAL | Lịch sử nhóm và chi phí tuyệt đối | Duyệt rule attribution và effective date |
| Historical Inventory | CONDITIONAL | Số dư cuối tháng ứng viên | Đối soát cùng scope/cutoff, kiểm ETL |
| Existing BSC 4.1/4.2/NEW | CONDITIONAL | Giữ logic hiện tại, retest ảnh hưởng DQ | API replay, Finance xác nhận scope và lineage |
| Actual Consumption / Saving | HOLD | Data contract / Pending | Nguồn tiêu hao và bằng chứng thay thế nhu cầu mua |
| OC Profitability Adjustment | HOLD | Research-only cost bridge | Chứng minh inclusion 621.1 vào COGS từng OC |
| BSC 3.3 / 4.3 / 4.4 | HOLD | Giữ target, actual Pending | COGS/tồn bình quân hoặc sale-off baseline |
| Tồn/DT và ranking theo tỷ lệ | HOLD actual | Thiết kế dữ liệu, UI Pending | Doanh thu/COGS cùng kỳ và scope được duyệt |

# 08. Data Sources, Mapping & Architecture

## 8.1. Physical source catalogue (đã thấy metadata/dữ liệu)

| Database | Object | Vai trò |
| --- | --- | --- |
| DWH_inventory_Datamart | `dbo.StockMovement` | Movement, disposal, allocation, transfer, số dư tháng; khoảng 79,5 triệu dòng theo Pass 1 |
| DWH_inventory_Datamart | `dbo.tblGDNDetail` | Phiếu xuất, Reason, voucher, GL; nhiều version |
| DWH_inventory_Datamart | `dbo.tblGRNDetail` | Phiếu nhập, GRN type, Cancel |
| DWH_inventory_Datamart | `dbo.StockOverviewAsOnToday` | Snapshot hiện tại, không có lot ID trực tiếp |
| DWH_inventory_Datamart | `dbo.SiteList` | Site master; nhóm kho theo tiền tố mới là ứng viên |
| DWH_Finance_Datamart | `dbo.Fact_FALedgerBookList` | Voucher, GL date, ExpenseLedger, Department |
| DWH_Finance_Datamart | `dw.FactCOGS` | COGS theo OC/kỳ, semantics chưa chốt |
| DWH_Finance_Datamart | `dbo.SalesRegister` | Doanh thu ứng viên |
| DWH-PPJ | `dbo.OCLIST` + CDC | OC, SalesGroup, BD, Division và lịch sử thay đổi |
| Nguồn loader phát hiện Pass 2 | `StockMovement_ModuleBackup` | Tham khảo logic ETL; chưa xác minh đầy đủ hiệu lực |

`DWH_Core` và các nguồn bị giới hạn quyền không tự suy ra schema. Không nhầm WFX (business source) với DWH (dữ liệu phục vụ phân tích). `StockMovement.Direction=99` là số dư tháng, phải tách khỏi flow (0/1). API mô tả stock `row_key` ghép 14 cột; đây không phải native lot ID hoặc khóa trực tiếp sang giao dịch lịch sử.

## 8.2. Join paths và trạng thái

| Mapping | Join / phương pháp | Verification |
| --- | --- | --- |
| Movement → GDN | `DocNum = TranNum`, chọn version phù hợp | SAMPLE_VERIFIED |
| GDN → Ledger | `DocNo = VoucherNo` | SAMPLE_VERIFIED |
| Movement → Ledger | `DocNum` = số WFX trích từ `Narration` | RECONCILED cấp chứng từ, còn delta |
| Movement → OC | `OcNum = OCNo` | SAMPLE_VERIFIED; lịch sử group cần CDC |
| COR Out → In | `GDNGRNCorrectionID` | PARTIAL, kiểm split/merge |
| Snapshot → ENS | Site, Article, Color, Size, timestamp | PARTIAL |
| ENS → GDN | Site/Article/Color/Size/Qty/time | CANDIDATE heuristic |
| GDN → GRN gốc | Chưa hoàn tất | NOT RUN (N07) |
| TK 6321 → FactCOGS | Tổng `OutofSystemCogsValue` | RECONCILED cấp tổng |
| TK 621.1 → OC COGS | BITSR ứng viên, thiếu bridge | BLOCKED / OPEN |

Cần kiểm uniqueness, cardinality, Company scope, UOM và reconciliation trước/sau join. Không join fact-fact trực tiếp làm nhân bản giá trị, không tạo stable key giả khi thiếu RecordID. Truy vấn nghiên cứu phải lọc tháng/công ty phù hợp, kiểm snapshot consistency vì Pass 1 dùng READ UNCOMMITTED khi ETL đang chạy.

## 8.3. Kiến trúc logic đề xuất

```mermaid
flowchart TD
    W[WFX - Business Sources] --> D[SQL Server DWH]
    D --> R[Raw - existing sg_raw and source evidence]
    R --> C[Core - grain, GDN version, FX, cancel, warehouse, group history]
    C --> M[Material Intelligence - disposal, allocation, valuation, recovery]
    C --> E[Data Quality and reconciliation]
    M --> K[Metric layer - sg_metric]
    E --> K
    K --> A[Stock Guard API]
    A --> I[WS6 Inventory]
    A --> O[WS2 OC and COGS]
    A --> L[Leadership]
```

Theo API.md, Stock Guard hiện mô tả SQL Server → ClickHouse `sg_raw` → `sg_core` → `sg_metric` → API. Đường dẫn thực tế chưa replay/kiểm tra repo trong research workspace. Sơ đồ trên là thiết kế logic mở rộng, không phải deployment mới đã hoàn thành. Ưu tiên tái sử dụng lớp hiện hành và shared components thay vì tạo database độc lập.

| Logical object đề xuất | Nội dung | Priority |
| --- | --- | --- |
| `prop_core_gdn_line_latest` | Version-selection có kiểm grain | P0 |
| `prop_core_valuation_exception` | FX, valuation, Cancel anomaly register | P0 |
| `prop_core_disposal_event` | Reason và event xuất xử lý | P0 |
| `prop_fact_disposal_cost` | Ledger cost theo voucher/TK | P0 |
| `prop_bridge_reentry_to_disposal` | ENS ↔ GDN, confidence tier | P0 |
| `prop_bridge_lot_to_reentry` | Snapshot ↔ ENS | P0 |
| `prop_fact_reference_value` | Partial reference value và coverage | P0 |
| `prop_fact_reuse_allocation` | Allocation event và OC nhận | P0 |
| `prop_dim_warehouse_class` | Site class có hiệu lực | P0 |
| `prop_dim_oc_group_history` | Group history theo thời điểm | P0 |
| `prop_fact_production_return` | Return/transfer theo ranh giới kho | P0 |
| `prop_fact_monthly_inventory` | Số dư cuối tháng đã kiểm chứng | P1 |

Tên `prop_*` chỉ là đề xuất, chưa tồn tại. Dev audit repository, đối chiếu naming/ETL và thiết kế API contract trước khi tạo object. Không ghi đè production. Backend chịu trách nhiệm tính KPI, frontend chỉ trình bày và tương tác.

# 09. Dashboard v3 — phạm vi nâng cấp

Tổ chức thành các nhóm chức năng dưới đây; có thể gộp tabs/sub-tabs phù hợp với UX, không bắt buộc tám tab cấp cao. Giữ HMMM, navy `#1B2563`, KPI label vàng `#FFC94D`, orange selection, Light/Dark; màu đỏ cho tồn lâu theo BOD và trạng thái rủi ro. Tái sử dụng shared theme, không duy trì CSS riêng dài hạn.

| Module | Nội dung | Status |
| --- | --- | --- |
| Executive Overview | Tổng tồn, cơ cấu, tổng tồn vs tồn lâu trong cùng biểu đồ, management attention | Existing + upgrade |
| Aging & Risk | Aging theo ngày, Unknown, early warning, matrix, Article/OC detail | Existing + upgrade |
| Efficiency & BSC | 6 KPI, target/actual, numerator/denominator, ASN YTD, Pending cho phần thiếu | Partial upgrade |
| Material Disposal | Reason, gross/cancel/net, ledger cost, trend, Department, voucher | New / Dev-ready |
| Reference Value | Zero-value lot, historical/remaining value, coverage, lineage confidence | New / Conditional |
| Material Allocation | Allocated qty/value, OC nguồn/nhận, net reallocation | New / Dev-ready |
| Production Return | Return nội bộ và transfer về công ty tách biệt | New / Conditional |
| Detail & Data Quality | Duplicate, FX, missing lineage, blank groups, valuation, drill/export | Major upgrade |

BOD quick wins: đổi màu tồn ≥181 ngày sang đỏ; gộp tổng tồn và tồn lâu theo Company (thêm Unknown nếu có); đặt tên rõ mẫu số; bỏ visual trùng; tách Target/Actual/Pending; sort theo GRN Date; drill đầy đủ có cursor pagination/export; hiện cutoff, scope và nguồn; giải thích tỷ lệ >100% qua tử/mẫu. Cung cấp link và phân quyền được duyệt. Không mặc định BOD có thể xem mọi dữ liệu chi phí nếu quyền chưa xác nhận.

Prototype v2 hiện có: `WS6_Inventory_Health_v2_API_Ready.html`, tài liệu `WS6_Inventory_Health_v2_DEV_Handover.md`. Theo handover, `node --check` PASS, Chromium/Playwright mock test 46 requests, không page error. Chưa kiểm live API, CSV thực tế, CORS, DWH reconciliation, permission hay pixel parity AR/OC/Leadership. V3 là scope đề xuất, chưa có code triển khai được xác nhận.

# 10. P0 Data Quality & Regression Controls

| Control | Hành động | Tiêu chí kiểm chứng |
| --- | --- | --- |
| GDN versions | Chọn phiên bản nạp hợp lệ theo grain và phạm vi; xử lý duplicate cùng load | Không nhân giá trị, không mất dòng hợp lệ; test 28/11 |
| GRN key | Mở rộng test `(id, Cancel)` theo tháng/công ty | Không áp dụng dedup vô căn cứ; lưu coverage |
| FX confirmed | Audit 39 dòng theo currency, amount, rate, chứng từ gốc–hủy | Chứng minh trước/sau; không nhân FX lần hai |
| FX suspected | Register ~1.364 dòng nghi vấn | Không tự sửa hoặc loại khỏi báo cáo mà không giải trình |
| TCW anomaly | Replay mẫu lỗi Cancel USD/VND | Giá trị ảo không ảnh hưởng metric sau rule được duyệt |
| Stock grain | Khôi phục RecordID nếu có thể; nếu không, kiểm composite key/conflict | Không join nhầm line hoặc double count |
| Cancel / reversal | Ghép gốc–đảo, không vừa loại gốc vừa trừ hủy | Net đúng theo chứng từ |
| Aging reset | Giữ original GRN và ENS date riêng | Test 180/181, 365/366, Age Unknown |
| Fixed Asset | Loại FA khỏi scope quản trị | Tổng detail/summary đối soát |
| Attribution | CDC + Department nguồn, Unknown riêng | Test đổi nhóm/BD, không viết lại lịch sử |
| Monthly balance | Tách Direction=99 khỏi flow | Không cộng số dư tháng như transaction |
| Reconciliation | Matched/unmatched, gross absolute/net delta | Hiển thị coverage, lý do và ngưỡng do Finance duyệt |

# 11. Blockers & Finance Decision Register

| Blocker | Trạng thái 04/12 | Cách xử lý |
| --- | --- | --- |
| Transcript BOD chưa có trong workspace research | WAIVED làm blocker requirements theo chỉ đạo người dùng | Dùng CR/requirements đã tổng hợp; không yêu cầu tìm lại transcript |
| Thiếu văn bản quyết định 28/11 gốc, handover | Không chặn design; cần baseline đồng bộ | Dùng rule lock trong tài liệu này; chuyển handover khi integration |
| Thiếu repo Stock Guard, kết nối ClickHouse | BLOCKED integration | Dev cung cấp repo/authorized environment |
| API :18800 không chạy tại thời điểm research | BLOCKED replay | Kiểm health, config, quyền và replay contract khi có môi trường |
| Thiếu VIEW DEFINITION, quyền DWH_Core, 4 DB không thấy object | BLOCKED từng nhánh | DBA cấp quyền phù hợp hoặc xuất metadata đã duyệt |
| Thiếu RecordID và lineage nguồn | PARTIAL | Data/WFX khảo sát loader, keys và chứng từ |
| Consumption 2026 thiếu coverage | BLOCKED actual reuse | Tìm nguồn hiện hành; không dùng allocation thay |
| Chưa BUSINESS_CONFIRMED | PENDING release | Finance/Kho xác nhận rule, mẫu chứng từ, scope và KPI |

Không coi việc có tài liệu API trong cuộc trò chuyện là repo/API đã chạy tại máy Dev. Không tự cấp quyền, copy production hay sửa dữ liệu nguồn.

## 11.1. Các quyết định còn mở (tham chiếu D01–D12)

| ID | Nội dung cần chốt | Owner đề xuất |
| --- | --- | --- |
| D01 | Danh mục và ý nghĩa các nhóm kho LCW, LBCW, SOFFCW, LFGCW, factory/company/subcon | Kho + Finance |
| D02 | Ý nghĩa `XUAT XLGT` và Reason master, phân loại xử lý NPL | Finance + WFX |
| D03 | ENS 0 đồng có phải workflow chuẩn; vì sao nhiều ENS không ghép cùng qty; ghi source GDN/OC từ nay | Kho + WFX |
| D04 | Heuristic, confidence tier, trường hợp split/merge và có được estimated không | Finance + Data |
| D05 | GRN gốc đã chốt; chỉ còn cách truy lineage và hiển thị Unknown | Data + BA |
| D06 | 621.1/BITSR, ConsVariance, các TK liên quan và đường đi tới OC COGS | Finance giá thành |
| D07 | Delta voucher, N003, Prepaid, cặp lệch gấp đôi và unmatched | Finance + Data |
| D08 | Ranh giới factory → company đã chốt; danh mục site, FFW → LCW, kho gia công còn mở | Kho + Finance |
| D09 | Department nguồn hay group OC tại thời điểm phát sinh làm attribution chính thức | Finance + Sales Ops |
| D10 | COGS, AdhocCOGSValue, scope và cách tính tồn bình quân/DIO | Finance |
| D11 | Sale-off baseline, nguồn giao dịch, kỳ và cơ sở giá trị | Finance + Kho |
| D12 | Xác nhận FX correction và cách xử lý chứng từ lỗi/Cancel | Finance + Data |

D01–D11 lấy từ file 09 Pass 1 và cập nhật theo Pass 2; D12 được báo cáo là câu hỏi mới về FX. Chưa đọc file Finance Decision Pack Pass 2 nên đây là diễn giải phục vụ bàn giao, không thay thế nguyên văn D01–D12 mới nhất.

# 12. Development Backlog & Parallel Execution

> [!ppj-priorities] P0 — Deliverables cần ưu tiên
> 1. **Data Quality Foundation** — GDN version, FX, Cancel, grain và kiểm regression các KPI hiện hành.
> 2. **Disposal & Zero-value** — Reason, voucher, ledger cost, quantity, accounting value.
> 3. **Reference & Allocation** — Partial valuation, coverage, Unknown và phân bổ OC.
> 4. **Production Return & Attribution** — Hai family riêng, warehouse classification và group history.
> 5. **Dashboard v3** — BOD quick wins, HMMM, drill/export và trạng thái dữ liệu.
> 6. **Integration & Validation** — API parity, UAT, release từng module đủ điều kiện.

| ID | Priority | Owner đề xuất | Deliverable / task | Dependency |
| --- | --- | --- | --- | --- |
| DEV-01 | P0 | Dev/BA | UI/UX BOD quick wins | HMMM + hiện trạng UI |
| DEV-02 | P0 | Dev/Data | Disposal & Ledger Cost module | Validated GDN/ledger |
| DEV-03 | P0 | Dev/Data | Zero-value / Reference Value UI, coverage, source drill | Confidence rule; chưa publish official |
| DEV-04 | P0 | Dev/Data | Allocation analytics, OC receiving | COR pairing |
| DEV-05 | P0 | Dev/Data | Return & Transfer analytics | Warehouse classification |
| DEV-06 | P0 | Dev/QA | Detail, filter, sort, cursor/export, regression | API contract/repo |
| DEV-07 | P0 | Dev/QA | DQ exceptions, Pending/Unknown, permission | Data controls |
| DATA-01 | P0 | Data | GDN version-selection, GRN uniqueness | Stable grain |
| DATA-02 | P0 | Data/Finance | FX and Cancel reconciliation | Source vouchers / correction rule |
| DATA-03 | P0 | Data/WFX | RecordID, ENS–GDN bridge, original GRN | Metadata / lineage |
| DATA-04 | P0 | Kho/Data | Warehouse classification, multi-hop netting | D01/D08 |
| DATA-05 | P0 | Data | OC group history from CDC | Effective date / coverage |
| DATA-06 | P0 | Finance/Data | 621.1 → BITSR → COGS, gross/net delta | Ledger semantics |
| DATA-07 | P1 | Data/Finance | Monthly balance & Sales Register reconciliation | Scope, COGS/revenue |
| DATA-08 | P1 | Data/WFX | Actual consumption và sale-off source | Authorized source access |
| FIN-01 | P0 | Finance/Kho/BA | Review D01–D12 theo nhánh | Chứng từ mẫu / decision pack |
| QA-01 | P0 | QA/Data/Finance | API parity, DQ regression, UAT | Env + rules được duyệt |

Các ID/owner là đề xuất tổ chức công việc, chưa phải phân công Jira hoặc cam kết deadline. Chỉ implement branch có đủ quyền và nguồn; các nhánh bị chặn ghi BLOCKED, tiếp tục nhánh độc lập. Không cần broad research Pass 3.

# 13. Testing, Roadmap & Release Gates

## 13.1. Research test status

Pass 1: T01 PASS mẫu; T02/T05/T09/T10 PARTIAL; T03/T04 OPEN; T07 CANDIDATE; T11 đạt phần coverage; T12 đạt nguyên tắc; T06/T08 NOT RUN. Pass 2 bổ sung evidence FX, ENS, CDC, return và ledger nhưng không có test nào BUSINESS_CONFIRMED; chưa có đủ test matrix chi tiết Pass 2 để gán lại PASS toàn bộ. Các nhánh còn chưa chạy theo bàn giao: N07 GDN→GRN gốc, T08, N09 giao nhiều đợt/nhiều OC, truy OC nhận StockMovement bị timeout và API replay. Không coi query OK là test PASS.

| Gate | Điều kiện |
| --- | --- |
| G0 — Baseline & access | Requirements/rule lock, repo/API test environment được cấp quyền |
| G1 — Source & grain | Physical source, keys, version, scope, cutoff và lineage evidence |
| G2 — Data correctness | FX/Cancel/duplicate, split/merge, group history, Unknown; đối soát gross/net và detail/summary |
| G3 — Business validation | Finance/Kho xác nhận rule và mẫu; các KPI thiếu nguồn giữ Pending |
| G4 — Integration & regression | Live API parity, filter applicability, pagination/export, UI parity, performance, permission; không làm hỏng module hiện hành |
| G5 — UAT & release | Evidence, sign-off, rollback plan, release từng module đủ điều kiện; không tự promote production |

## 13.2. Roadmap (chưa có lịch tuần phê duyệt)

| Phase | Status | Nội dung |
| --- | --- | --- |
| 1. Business Requirements | BASELINE AVAILABLE | v1.1, override 28/11, BOD requirements 03/12 |
| 2. Database Research | EXECUTED / PARTIAL | Pass 1 và 2; targeted research tiếp tục |
| 3. Controlled Development | NEXT — CONDITIONAL GO | UI, data foundation, modules đủ nguồn |
| 4. Business Validation | PARALLEL / PENDING | Finance/Kho xác nhận từng nhánh |
| 5. Integration & UAT | PENDING / BLOCKED LIVE | API, DWH, regression và security |
| 6. Production Release | HOLD NEW MODULES | Release theo gate từng module |

> [!ppj-roadmap] Roadmap theo tuần — chưa chốt lịch
> | Hạng mục | W1 | W2 | W3 | W4 |
> | --- | :-: | :-: | :-: | :-: |
> | *Data quality / access* | | | | |
> | Dashboard / Material modules | | | | |
> | Finance validation | | | | |
> | **Integration & UAT** | | | | |

Không đánh dấu tuần vì chưa có bằng chứng lịch triển khai được phê duyệt. Thứ tự phụ thuộc không phải deadline.

# 14. Source Register & Handover

| Source | Vai trò / trạng thái |
| --- | --- |
| `WS6_Inventory_Report_BSC_Analytics_v1.1(1).docx` | Baseline v1.1 ngày 27/11 |
| Quyết định 28/11 và problem resolution | Rule lock; thông tin từ trao đổi BA/Finance đã tổng hợp |
| BOD Requirements Analysis 03/12 | CR baseline; không yêu cầu research agent tìm lại transcript |
| `API.md` | Stock Guard contract và baseline 28/11; không phải API replay |
| `WS6_Inventory_Health_v2_DEV_Handover.md` | UI/UX/API spec và mock-test evidence |
| `WS6_MATERIAL_DATA_RESEARCH_20261203/` | Pass 1: 10 docs, 145 SQL files, 157 CSV evidence theo báo cáo |
| `WS6_MATERIAL_DATA_RESEARCH_20261203/PASS_02_20261203/` | Pass 2: 10 docs, 47 query files, 53 evidence files; summary do user cung cấp |
| `07_FINANCE_DECISION_PACK.md` (Pass 2) | File cần Finance/Kho review, chưa có nội dung đầy đủ trong phiên lập status |

Pass 1 và Pass 2 được báo cáo đã thực thi read-only, không có thay đổi hệ thống. Pass 1 có 135/138 query OK, 3 timeout; Pass 2 có 56/61 OK, 4 timeout và 1 bị policy chặn. Không chỉnh sửa evidence hoặc đánh dấu lại kết luận cũ trong source; lưu override mới riêng. Khi Dev tiếp nhận, đối chiếu `00_EXECUTIVE_DELTA.md`, `07_FINANCE_DECISION_PACK.md`, query/evidence manifest Pass 2 và cập nhật mapping có version.

Workspace nghiên cứu theo bàn giao:

```text
D:\2026_PRO\PPJ\FIN\WS6-INV\WS6_MATERIAL_DATA_RESEARCH_20261203\
    PASS_02_20261203\
```

# 15. Executive Close

**CURRENT STATUS: DEVELOPMENT READY (CONDITIONAL) — BUSINESS VALIDATION IN PARALLEL — NEW MODULE PRODUCTION RELEASE PENDING.**

Không chờ thêm broad scan. Dev có thể bắt đầu trên môi trường Dev/Test với các module GO, thiết kế có kiểm soát đối với Conditional và giữ Pending đối với Hold. Tập trung research đúng điểm thiếu: original GRN, 621.1/COGS, actual consumption, warehouse mapping, sale-off và API replay.

**Giới hạn bản status:** đối chiếu tài liệu chi tiết Pass 1, API.md, handover và thông tin bàn giao Pass 2; chưa kiểm tra độc lập toàn bộ SQL/CSV hoặc truy cập database/repo/live API. Các logical objects, backlog, readiness gates và cấu trúc v3 là đề xuất, không phải xác nhận đã triển khai. Không có lịch tuần hay Finance sign-off mới.
