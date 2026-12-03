---
title: "WS2 P0 — MER Forecast, Costing & Accounting Actual Reconciliation"
project: FIN_AI_FINANCE_MANAGEMENT
workstream: WS2
version: "1.0-DRAFT"
date: 2026-12-03
status: PROPOSED_FOR_FINANCE_MER_REVIEW
parent: "WS2_Master_Rule_Catalogue_v4.1_DRAFT_2026-12-02"
references: [CI-02, CI-03, CI-04, CI-05, CI-06, CI-07, CI-08, CI-11, CI-12, DI-05, BC-03, BC-04, BC-12, BC-13]
tags: [ppj, finance-ai, ws2, costing, revenue-forecast, reconciliation]
---

# WS2 P0 — MER Forecast, Costing & Accounting Actual Reconciliation

> Working draft. Mở rộng CI-03 trong v4.1; không thay thế baseline 20 rules hoặc BC04r3. Không phải công thức đã được Finance phê duyệt.

## 1. Mục tiêu

Đối chiếu doanh thu và chi phí dự báo của MER/Sales với doanh thu, giá vốn và phân bổ ghi nhận của Accounting; phân biệt ảnh hưởng số lượng, đơn giá, cơ cấu, tỷ giá, thời điểm hạch toán và allocation. Phân tích tại cấp OC trước khi tổng hợp Buyer/Brand/Sales Group. Bảo toàn forecast lịch sử, không dùng snapshot hiện tại để giả lập kế hoạch ban đầu.

Nguồn yêu cầu: cuộc họp 01/12/2026 (03:22–05:17, 09:21–11:36, 20:42–22:36, 25:29–26:48, 30:26–34:35, 49:57–53:17, 58:20–1:01:27); ảnh DBeaver cung cấp cùng cuộc họp; master catalogue v4.1, chương 21–23. Transcript có đoạn nhận dạng không rõ; không suy diễn quyết định chưa chốt.

## 2. Quantity dictionary

| Logical metric      | Ý nghĩa                                       | Time basis                  | Sử dụng                      |
| ------------------- | --------------------------------------------- | --------------------------- | ---------------------------- |
| OrderQty            | Số lượng order được chấp nhận tại một version | Order lifecycle/as-of       | Full order budget            |
| ForecastShipmentQty | Số lượng dự kiến xuất theo forecast version   | Expected shipment period    | Forecast vận hành            |
| ForecastRevenueQty  | Lượng dự kiến ghi nhận doanh thu              | Expected recognition period | Forecast Revenue             |
| ForecastCOGSQty     | Lượng dự kiến ghi nhận giá vốn                | Expected COGS period        | Forecast cost                |
| ProducedQty         | Số lượng sản xuất theo cơ sở FG đã xác nhận   | Production/receipt          | Consumption, production cost |
| ShippedQty          | Số lượng thực xuất                            | Shipment period             | Delivery performance         |
| RevenueQty          | Lượng tương ứng doanh thu ghi nhận, nếu có    | Accounting period           | Revenue comparison           |
| COGSQty             | Lượng đã ghi nhận giá vốn                     | Accounting period           | Flexible cost comparison     |

Không bắt buộc các quantity bằng nhau. Phân biệt cumulative và period movement; không SUM cumulative snapshots. Dữ liệu return, cancellation, overship, intercompany cần policy và chứng từ. Các tên logic không phải physical field đã xác nhận.

## 3. Bốn bộ số liệu và ba lớp đối chiếu

- Order budget: ngân sách toàn OC tại version được chọn, bao gồm plan revenue và plan cost; chỉ tham chiếu khi so với một kỳ.
- Frozen forecast: forecast MER/Sales tại mốc chốt, lưu kế hoạch doanh thu, quantity, cost và margin dự kiến theo kỳ; không ghi đè.
- Flexible budget: định mức/đơn giá kế hoạch theo lượng thực tế tương ứng, loại ảnh hưởng volume trong phép so sánh cost/revenue.
- Accounting actual: doanh thu, COGS, expense phân bổ thực tế; giữ nguyên số nguồn, ghi trạng thái posting và completeness.
 ![[Pasted image 20261203121712.png]]

```mermaid
flowchart TD
    A[MER forecast snapshot] --> D[OC line and period alignment]
    B[MER Costing version] --> D
    C[Accounting revenue and COGS] --> D
    D --> E[Original forecast vs actual]
    D --> F[Flexible plan vs actual]
    D --> G[Quantity and timing exceptions]
    E --> H[Variance bridge]
    F --> H
    G --> H
    I[Accounting allocation evidence] --> H
    H --> J[OC to Buyer Brand Sales Group]
```

### A. Full Order Budget

Với thành phần thực sự tỷ lệ thuận theo quantity:

```text
OrderBudgetRevenue = SUM(OrderQty_line * PlannedSellingPrice_line)
OrderBudgetCost_component = SUM(OrderQty_line * PlannedUnitCost_component_line)
OrderBudgetGP = OrderBudgetRevenue - OrderBudgetCOGS
```

Nếu có giá trị ngân sách gốc được duyệt thì ưu tiên đối chiếu với giá trị đó; không tự thay bằng phép nhân nếu có chi phí cố định, tiered price, discount hoặc phí riêng. Không cộng X83 và X84 nếu chúng đại diện cùng chi phí. Indirect cost ngoài COGS phải tách riêng.

### B. Frozen MER Forecast vs Accounting Actual

```text
ForecastRevenue_t = SUM(ForecastRevenueQty_line,t * ForecastSellingPrice_line,t)
ForecastVariableCost_component,t = SUM(ForecastCOGSQty_line,t * ForecastUnitCost_component,line,t)
ForecastCOGS_t = ForecastVariableCost_t + ApprovedForecastFixedAndOtherCOGS_t
ForecastGP_t = ForecastRevenue_t - ForecastCOGS_t
RevenueVariance_t = ActualRevenue_t - ForecastRevenue_t
CostVariance_t = ActualCOGS_t - ForecastCOGS_t
GPVariance_t = ActualGP_t - ForecastGP_t
```

Dùng forecast chính thức của MER nếu đã có số được duyệt; công thức là phương án tính/reconcile, không tự ghi đè forecast gốc. Expected shipment period chỉ được thay expected accounting recognition period khi Finance xác nhận. Forecast không có OC hoặc chưa được phân bổ: giữ bucket UNALLOCATED_FORECAST, không tùy tiện map vào OC. Forecast, actual phải cùng currency/scope và cùng kỳ, nhưng không ép quantity bằng nhau.

### C. Flexible Budget vs Actual

```text
FlexibleRevenue_t = SUM(ActualRevenueQty_line,t * PlannedSellingPrice_line)
FlexibleVariableCost_component,t = SUM(ActualCOGSQty_line,t * PlannedUnitCost_component_line)
RevenuePriceVariance_t = ActualRevenue_t - FlexibleRevenue_t
CostExecutionVariance_component,t = ActualCost_component,t - FlexibleCost_component,t
```

Chỉ áp dụng với line có price, qty và version tương thích. Với chi phí cố định hoặc không tỷ lệ thuận, dùng policy riêng; nếu chưa có thì tách residual NOT_EVALUABLE. Khi revenue qty khác COGS qty, chỉ đánh giá hai bridge riêng ở cơ sở thích hợp, không diễn giải chênh lệch GP là execution thuần. BC-04/BC04r3 planned BOM consumption vẫn chạy theo rule riêng; không thay bằng MER unit costing.

## 4. Reconciliation bridge

```text
RevenueVariance = (FlexibleRevenue - FrozenForecastRevenue)
                + (ActualRevenue - FlexibleRevenue)
CostVariance = (FlexibleCost - FrozenForecastCost)
             + (ActualCost - FlexibleCost)
GPVariance = RevenueVariance - CostVariance
```

Đối với cost/qty chưa so sánh được, tách timing, allocation, mix, FX, non-linear cost và unexplained residual nếu có chứng từ hoặc phương pháp được duyệt. Không tính trùng. Revenue variance dương thuận lợi; cost variance dương bất lợi; GP variance dương thuận lợi. Với nhiều line, tính line-level trước khi sum để không nhầm mix thành price variance. Bridge chi tiết FX/mix cần policy và phương pháp riêng.

### Ví dụ minh họa (không phải dữ liệu PPJ)

OC 1.000 cái, MER dự báo 800 cái tháng A và 200 tháng B. Plan selling price 200.000 VND/cái, plan COGS 140.000 VND/cái, giả định toàn bộ COGS tỷ lệ thuận và cùng currency. Tháng A thực tế revenue qty = shipped qty = COGS qty = 700, revenue 147 triệu, COGS 105 triệu.

| Chỉ tiêu | Full order budget | Frozen forecast A | Flexible A | Actual A |
|---|---:|---:|---:|---:|
| Qty | 1.000 | 800 | 700 | 700 |
| Revenue (triệu VND) | 200 | 160 | 140 | 147 |
| COGS (triệu VND) | 140 | 112 | 98 | 105 |
| GP (triệu VND) | 60 | 48 | 42 | 42 |
| GM% | 30% | 30% | 30% | 28,57% |

GP bridge: 48 - 6 (volume) + 7 (price) - 7 (unit cost) = 42 triệu. Revenue variance -13 triệu; cost variance -7 triệu (nhìn bề ngoài tiết kiệm, nhưng execution cost +7 triệu bất lợi). Nếu COGSQty chỉ 680, không còn đủ điều kiện diễn giải bridge GP trên cùng qty như ví dụ. Tách period/quantity mismatch và điều tra chứng từ trước.

## 5. Revenue forecast: source và đối chiếu với MER

| Source | Evidence / role | Gap |
|---|---|---|
| MER/Sales official forecast | Cần lấy dữ liệu kế hoạch thực sự dùng để quản trị | Tên report, schema, OC/line mapping, forecast vintage, thời điểm freeze chưa có |
| MER Cost Sheet | Planned component cost, planned selling price, version | Point-in-time policy, cost mapping, historical coverage |
| OrderEfficiencywithUSD | Ảnh xác nhận tên object và OrderQty, OrderValue, ShippedQty, Production_Order_Qty | Currency, grain, snapshot/cumulative, OC/company keys, semantics, expected shipment date |
| OrderEfficiencywithUSDForecas... | Object khác có tên bị cắt trong ảnh | Tên đầy đủ và logic chưa được kiểm tra |
| Shipping plan | Nguồn lịch giao dự kiến cần xác minh | Owner, revision, delivery-to-recognition mapping |
| Accounting Sales Register / Order Efficiency | Nguồn nghiệp vụ actual revenue/COGS | Physical fields, accounting cutoff, revenue qty, COGS qty |
| Allocation / GL | Chi phí phân bổ và posting evidence | Component mapping, pool, driver, ledger evidence |

`OrderValue` là candidate order book, không mặc định là MER forecast hay doanh thu ghi nhận. Nếu đã xác nhận cùng grain và basis, dùng `OrderValue / OrderQty` như đơn giá suy ra để kiểm tra consistency; không ghi đè đơn giá MER. Ví dụ trong ảnh: 816 cái, OrderValue 11.464,8, ShippedQty 796 → còn 20 cái và giá trị tham chiếu 281,00 theo currency chưa xác nhận. Không gán 281 vào tháng nếu chưa có lịch giao. Overship phải review; không coi negative remainder là forecast âm.

```text
RemainingShipmentQty = valid order qty - cumulative net shipped qty
ForecastRemainingRecognizedRevenue = approved schedule and applicable price
LatestEstimateRevenue = recognized revenue through cutoff
                      + forecast revenue not yet recognized after cutoff / within approved scope
```

Hàng đã ship chưa ghi nhận doanh thu là bucket riêng; không bị loại chỉ vì đã ship, không cộng trùng vào actual và forecast. Latest Estimate (EAC) là phiên bản dự báo cập nhật, không thay Frozen Forecast. Có thể có forecast chưa có OC; báo riêng coverage và không tạo OC giả. Khi thiếu historical snapshot, gắn RECONSTRUCTED hoặc MISSING_ORIGINAL_PLAN, không gọi là original forecast.

## 6. Quy trình triển khai Data/BA

1. Finance/MER cung cấp report dự báo doanh thu và costing mẫu cùng kỳ, gồm version/as-of, OC/line, buyer/brand, planned qty, price, FX, cost breakdown và expected dates. Đối chiếu tổng theo Sales Group với report chính thức.
2. Data profile object từ ảnh và nguồn actual: grain, duplicates, period vs cumulative, currency, keys, source counts, totals. Chưa có schema thì không viết query giả định cột.
3. Chọn grain thấp nhất tương đồng (OC/line hoặc size/color nếu có) và aggregate từng nguồn trước join. Fact forecast và fact accounting không join raw many-to-many. Khóa logic: AnalysisCompany + OCNo + comparable line/key + reporting period; version/as-of là chiều của plan, không nhân actual theo số version. Nếu không map line thì chỉ tổng hợp ở OC khi basis tương thích; flag mapping gap.
4. Freeze baseline forecast theo thời điểm Finance/MER phê duyệt; lưu latest forecast riêng. Freeze Costing version phù hợp tại thời điểm lập forecast, không dùng MAX(RevisedOnDate) của hiện tại cho kỳ lịch sử. Thiếu lịch sử: gắn status.
5. Lập quantity ledger tại OC: order, forecast, produced, shipped, revenue qty, COGS qty, close status; trace GDN/GRN/invoice/posting theo nguồn thực tế. Gắn mismatch, không sửa actual để ép cân bằng.
6. Map từng cost component cùng cấp: NPL, CM nội bộ/ngoài, production OVH, common OVH, other COGS, post-gross expense. Tách phần direct, phần allocation nếu có evidence; không cộng lại allocation đã nằm trong actual COGS. Cấu trúc mapping cần Finance/MER duyệt.
7. Tính ba lớp và variance bridge. Đối chiếu total actual với Finance độc lập; full population gồm OC bình thường và OC bất thường. So sánh plan chỉ trên matched population, hiển thị coverage theo cả số OC và giá trị revenue. Forecast-only và actual-only cần full outer matching hoặc equivalent; không loại khỏi tổng nguồn.
8. Roll-up Buyer/Brand/Sales Group theo mapping có hiệu lực trong kỳ; tỷ lệ = tổng giá trị / tổng revenue tương ứng. Không average margin%; không lặp full order budget qua nhiều tháng. Hiển thị status của kỳ chưa đóng, gồm tháng 11 đang thiếu chi phí theo họp 01/12.
9. QA/UAT trên golden cases trước khi backfill nhiều tháng. Finance ký off policy và đối soát totals; MER ký forecast/costing basis; Data xác nhận lineage. Không thay đổi production trước sign-off.

## 7. Output đề xuất

| Metric | Frozen MER Forecast | Flexible Budget | Accounting Actual | Variance |
|---|---|---|---|---|
| Qty | Forecast qty | Actual comparable qty | Shipped / Revenue / COGS riêng | Volume, timing |
| Revenue | Forecast revenue | Planned price × actual revenue qty | Recognized revenue | Volume, price, FX, timing |
| Material | Forecast NPL | Plan NPL theo COGS qty | Actual NPL COGS | Volume, usage/price, timing |
| CM | Forecast CM | Plan CM theo basis | Actual CM | Volume, execution |
| OVH | Forecast OVH | Approved flexible policy | Actual OVH | Fixed cost/allocations |
| Gross Profit | Forecast GP | Flexible GP nếu comparable | Reported GP | Bridge |
| Allocated Expense | Nếu có plan cùng cấp | Policy | Accounting allocation | Allocation bridge |
| Profit after Expense | Nếu có plan cùng cấp | Nếu evaluable | Actual after approved expenses | Bridge |

Phải lưu original forecast, latest forecast, actual cutoff, cost version, mapped/unmapped revenue, source refresh và completeness. Không hiển thị Net Profit statutory nếu chưa có định nghĩa và phạm vi thuế/tài chính. Dashboard drill-down Buyer → Style → OC → period → evidence; hierarchy Buyer/Brand/Sales Group phải theo dimension chính thức.

## 8. Decision register — P0

| ID | Quyết định cần Finance/MER/Data xác nhận | Owner đề xuất |
|---|---|---|
| QA-D01 | Official MER forecast source, grain, forecast freeze cadence, forecast-only OC | MER/Sales |
| QA-D02 | Forecast shipment vs expected revenue/COGS recognition period | Finance + Sales |
| QA-D03 | Cost Sheet version, baseline date, lịch sử revision | MER Costing + Finance |
| QA-D04 | Quantity semantics (cumulative/period, return, close, overship) | Data/WFX + Finance |
| QA-D05 | Actual revenue qty, COGS qty và mismatch evidence | Finance + Data |
| QA-D06 | Cost component mapping, fixed/variable, indirect cost, allocation | Finance + MER |
| QA-D07 | Currency/FX policy theo forecast và actual | Finance |
| QA-D08 | Actual completeness, late cost, restatement, cutoff and materiality | Finance |
| QA-D09 | Mapping company, intercompany, FOB, receiving subcontract, trading/LDP | Finance + Data |

## 9. UAT checklist

- [ ] Full shipment, revenue and COGS cùng kỳ; đối chiếu plan/actual đúng.
- [ ] Partial shipment 80/20 qua hai kỳ; không lặp full order budget.
- [ ] ShippedQty khác RevenueQty và/hoặc COGSQty; timing exception, không ép qty.
- [ ] OC closed còn quantity, cancelled, return, overship; xử lý theo policy, không tự forecast phần không còn hợp lệ.
- [ ] Forecast revision thay đổi sau cutoff; original forecast giữ nguyên.
- [ ] Costing revised sau sản xuất; chọn bản đúng vintage hoặc flag gap.
- [ ] Forecast có OC chưa phát sinh revenue và forecast chưa có OC; giữ đầy đủ forecast.
- [ ] Actual có OC không có forecast hoặc thiếu costing; giữ actual, báo coverage.
- [ ] Duplicate join hoặc snapshot lũy kế; không nhân quantity/revenue/cost.
- [ ] COGSQty/RevenueQty bằng 0 hoặc null; no division by zero, không coi null là 0.
- [ ] OVH/expense phân bổ đã nằm trong COGS; không cộng hai lần.
- [ ] FX thay đổi, planned USD và actual VND; giữ currency basis, không quy đổi lại giá vốn VND tùy tiện.
- [ ] Chi phí posting tháng cuối OC; giữ reported ledger, tách timing; không backdate.
- [ ] Kỳ chưa đủ chi phí; trạng thái provisional/not evaluable, không kết luận lợi nhuận đáng tin.
- [ ] Roll-up 3/6/10 tháng và YTD; totals khớp report nguồn, margins weighted by revenue.

## 10. Definition of Done

P0 được coi hoàn thành khi có source register đã xác minh, frozen forecast + costing version, mapping quantity/cost/period/currency, báo cáo bridge giải thích đầy đủ hoặc gắn residual, tổng hợp Buyer/Brand khớp nguồn, UAT evidence và sign-off Finance/MER. Không dùng threshold material ±2%/±4% hoặc GM ±5pp cho toàn bộ forecast variance khi chưa có chính sách mới.

## 11. Giới hạn & change control

Đã đối chiếu file v4.1 chương 21–23 và transcript/ảnh do người dùng cung cấp. Chưa truy vấn database, chưa có MER forecast gốc, Cost Sheet snapshot hay actual extracts; không xác nhận các trường logic là physical fields. Các công thức, ID quyết định, cấu trúc dữ liệu và UAT là đề xuất BA. Tài liệu này là addendum riêng, chưa ghi đè v4.1 và không sửa source code/production.
