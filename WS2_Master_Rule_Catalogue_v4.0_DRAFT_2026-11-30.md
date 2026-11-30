---
title: "FIN-AI | Workstream 2 — Master Business Rule Catalogue"
project: FIN_AI_FINANCE_MANAGEMENT
workstream: WS2
version: "4.0-DRAFT"
date: 2026-11-30
status: CONSOLIDATED_DRAFT
baseline: "v3.9.8"
master_rules: 20
reported_subchecks: 76
tags:
  - ppj
  - finance-agentic
  - ws2
  - business-rules
  - oc-efficiency
  - rule-engine
---

# FINANCE AGENTIC PLATFORM — WORKSTREAM 2
## Master Business Rule Catalogue v4.0 — Consolidated Draft

**Phân tích hiệu quả OC và kiểm soát bất thường chi phí**  
**Ngày tổng hợp:** 30/11/2026  
**Đối tượng:** Finance, Accounting, MER Costing, BA, Data/WFX, Dev, QA, Production, Warehouse và Management.

> [!important] Trạng thái tài liệu
> Đây là bản hợp nhất đề xuất, không phải catalogue đã được Finance phê duyệt hoặc chứng nhận production. Giữ nguyên ID của 20 master rules lịch sử. BC04r3 và yêu cầu mở rộng tháng 11 được quản lý riêng, không mặc định là logic đang chạy. 76 subchecks là số lượng được báo cáo tại mốc 16/10, chưa kiểm chứng từng dòng trong workbook gốc.

## 1. Executive Summary

WS2 nhằm trả lời ba câu hỏi: hiệu quả OC đang báo cáo có đáng tin không; nếu bất thường thì nguyên nhân và ảnh hưởng tài chính là gì; bộ phận nào cần xử lý và bằng chứng nào cần bổ sung. Hệ thống đối soát dữ liệu trước, phân tích doanh thu, giá vốn, NPL, gia công và Overhead, sau đó cung cấp finding có thể truy vết cho Finance. Reported GM không bị ghi đè bằng kết quả mô phỏng.

| Lớp | Phạm vi | Trạng thái |
|---|---|---|
| L1 | DI-01–DI-07: 7 Data Integrity Rules | Baseline lịch sử |
| L2 | BC-01–BC-13: 13 Business Controls | Baseline lịch sử |
| L3 | BC04r3: Daily và Period-end Material Control | Draft / chưa DEV_READY theo mốc 16/10 |
| L4 | OC nhận gia công nội bộ, Expense Allocation, Profit after Expense | Enhancement / cần quyết định |

Ngày 18/11 có ghi nhận chức năng phân tích hiệu quả OC đã vận hành. Điều đó không chứng minh toàn bộ 20 rules hoặc 76 subchecks đang chạy, đã UAT hay được nghiệm thu. v3.9.8 ghi 20/20 TEST_PENDING, đồng thời vẫn có các điểm technical/business pending. Không dùng nhãn ALL CONFIRMED trong tài liệu cũ để thay thế bằng chứng nghiệm thu hoặc xác nhận công thức mới.

### 1.1. Nguồn tài liệu và ưu tiên xử lý xung đột

| ID | Nguồn | Vai trò / trạng thái |
|---|---|---|
| S01 | Rule Base Catalogue v3.0, v3.9.1 | Lịch sử; hai workbook được đánh dấu inactive trên Drive |
| S02 | WS2 Business Rule Confirmation Responses v3.9.5 — 18/08/2026 | Phản hồi nghiệp vụ Finance |
| S03 | WS2 Process Documentation v3.9.6.3 | Baseline trước architecture revision |
| S04 | WS2 Process Documentation v3.9.8 | Architecture revision: Common OVH, screening modes, ComparablePlannedGM |
| S05 | WS2 Data Interpretation Guide v3.9.8 | Công thức, dữ liệu mẫu, cell mapping |
| S06 | WS2 Rule Engine Complete v3.9.8 | Logic và luồng xử lý |
| S07 | BC04r3 — 16/10/2026, qua báo cáo tiến độ và hồ sơ 18/11 | Redesign hai lớp; chưa đối chiếu workbook gốc |
| S08 | PPJ Portfolio Weekly Update 23/10, 30/10, 06/11, 13/11 | Trạng thái, blockers và quyết định cần khóa |
| S09 | FINAI WS2 Rule Routing Matrix v1.0 | Đề xuất owner và hướng xử lý |
| S10 | Hồ sơ Finance Agentic WS1–WS6 — 18/11/2026 | Phân biệt chức năng live và backlog |
| S11 | Yêu cầu Finance 04/11 và trao đổi WS2/WS6 16/11 | Enhancement; transcript 16/11 chưa đủ để đối chiếu từng yêu cầu |

Links đã xác định:
- [FIN-AI](https://drive.google.com/drive/folders/1fYi1Bpp93Gamh0jrdznvt9c_dulx14Tg)
- [RULES ENGINE](https://drive.google.com/drive/folders/1da5JoVp8ApEHeZfNsqFHVMOf2sH-Tp3T)
- [Business Rule Confirmation Responses v3.9.5](https://docs.google.com/spreadsheets/d/1gRhkZ_FoRydsdoovD4rPAdaY0aorY1tGCHvuQvTjxCQ/edit)

Nguyên tắc đề xuất: ưu tiên xác nhận Finance có ngày và phạm vi rõ ràng; sử dụng phiên bản architecture mới hơn cho phần đã được thay thế; giữ công thức redesign ở trạng thái draft cho đến khi được duyệt. Nếu nguồn mâu thuẫn, đưa vào Decision Register, không tự chọn công thức để triển khai.

## 2. Architecture & Execution Modes

```mermaid
flowchart TD
    A[WFX / DWH / Finance Reports] --> B[DI-01 to DI-07: Data Integrity]
    B --> C{Analysis Mode}
    C -->|Auto| D[Independent Screening Triggers]
    C -->|Manual| E[Selected OC]
    D -->|Flagged| F[BC-01 Production Route / BC-02 Quantity / BC-03 Costing]
    E --> F
    D -->|No trigger| Z[Retain screening result]
    F --> G[BC-04 to BC-06 Material]
    F --> H[BC-07 CM]
    F --> I[BC-08 and BC-09 OVH]
    G --> J[BC-10 to BC-13 COGS and Profitability]
    H --> J
    I --> J
    J --> K[Root Cause and Evidence]
    K --> L[Finance Review and Resolution]
    L --> M[Refresh and Rerun]
```

BC-10 và BC-12 có thể chạy sớm ở Fast-Path nếu đủ dữ liệu. Sơ đồ trên là luồng khái quát, không quy định thứ tự thực thi cứng. Rule phụ thuộc dữ liệu không đạt gate phải được đánh dấu chưa thể đánh giá; không chặn mọi domain độc lập một cách mặc định.

| Mode | Scope | Logic |
|---|---|---|
| AUTO_SCREENING | OC có doanh thu trong kỳ | Trigger độc lập: Material, GM, gross loss, period, quantity, cost completeness, data integrity |
| MANUAL_OC_ANALYSIS | OC được người dùng chọn | Phân tích đầy đủ các domain áp dụng, không yêu cầu GM vượt ±5pp; vẫn phải qua data gate |
| Daily run | Kiểm tra/cảnh báo định kỳ | Theo thiết kế lịch chạy; khả năng chạy BC04r3 phụ thuộc nguồn daily |
| Period run / rerun | Kỳ do người dùng chọn | Đối chiếu theo kỳ, lưu cutoff, version và lịch sử chạy; không ghi đè kết quả kỳ cũ không có audit trail |

Daily/period run là chiều thời gian thực thi, khác với Auto/Manual là cách lựa chọn và phân tích OC.

## 3. Master Rule Index — 20 rules

| Rule ID | Rule | Domain | Nguồn |
|---|---|---|---|
| DI-01 | Audit Population & Scope | Data Integrity | S02–S05 |
| DI-02 | Business Key & Join | Data Integrity | S03–S05 |
| DI-03 | Grain & Fan-out | Data Integrity | S03–S05 |
| DI-04 | Company Mapping & Scoping | Data Integrity | S04–S05, S09 |
| DI-05 | Period & Cut-off | Data Integrity | S02–S05 |
| DI-06 | UOM / Currency / Precision | Data Integrity | S03–S05, S07 |
| DI-07 | Source Readiness & Version | Data Integrity | S03–S05, S07 |
| BC-01 | Production Route | Production | S02–S05 |
| BC-02 | FG Quantity Reconciliation | Quantity | S02–S05 |
| BC-03 | Costing Baseline | Costing | S03–S05, S07 |
| BC-04 | Planned vs Actual Material COGS | Material | S02–S05, S07 |
| BC-05 | Material Movement Reconciliation | Material | S02–S05 |
| BC-06 | Price & Fabric Drill-down | Material | S02–S05 |
| BC-07 | CM Cost Reconciliation | Subcontracting | S02–S05 |
| BC-08 | OVH GRN & Quantity Completeness | Overhead | S02–S06 |
| BC-09 | OVH Value & COGS Posting | Overhead | S02–S05 |
| BC-10 | COGS Component Integrity | COGS | S03–S05 |
| BC-11 | Required Cost Domain | Cost Completeness | S02–S05 |
| BC-12 | GM & Plan Variance Signal | Profitability | S02–S05 |
| BC-13 | Profitability Reliability | Profitability | S02–S05 |

## 4. Stream A — Data Integrity Rules

### DI-01 — Audit Population & Scope

**Mục tiêu:** Xác định đúng tập OC kiểm tra và phạm vi vòng đời. **Nguồn:** SalesRegister, OCList, kỳ người dùng chọn. **Owner đề xuất:** Finance Sales Accounting + Data.

| Điều kiện | Logic / Output |
|---|---|
| Revenue > 0 trong kỳ | Đưa vào Auto Screening |
| Chưa có revenue | Ngoài population mặc định; manual có thể kiểm các domain đủ điều kiện |
| OC xuất hàng nhiều kỳ | Phân tích kỳ được chọn, truy lịch sử liên quan đến audit cutoff |
| Sản xuất phát sinh trước kỳ doanh thu | Không cắt bỏ lifecycle trước kỳ |
| OC thiếu/trùng trong population | REVIEW / kiểm tra source và join |

Phân biệt Selection Period, Production Lifecycle, Accounting Posting Period và OVH Period. Không đồng nhất thời gian sản xuất với thời gian ghi nhận giá vốn.

### DI-02 — Business Key & Join

**Nguồn:** SalesRegister, OCList, Cost Sheet, Inventory, Invoice. **Owner đề xuất:** Data/WFX + report owner.

- Join SalesRegister → OCList bằng OCNo theo baseline B01.
- Nếu không tìm thấy OC master: mapping exception, kiểm tra khóa gốc.
- Bảo toàn quan hệ một-nhiều với chứng từ; không suy diễn khóa bằng tên Style, Factory, Supplier.
- Cost Sheet, GRN hoặc Invoice không map được: phân biệt source chưa đầy đủ và record thiếu thực sự.

**Output:** key mapping evidence, unmatched records và join status.

### DI-03 — Grain & Fan-out

| Nguồn | Guard lịch sử / yêu cầu |
|---|---|
| Cost Sheet | `ColorSizeWise = 0` cho summary |
| Consumption | `ShowSummary = 1` cho summary |
| Sales / COGS | Tổng hợp đúng OC, công ty và kỳ |
| Inventory Transaction | Giữ transaction lineage; đối chiếu qty/value |
| Supplier Invoice | Không nhân giá trị khi join nhiều process hoặc chứng từ |

Không đồng nhất mức chi tiết dùng để drill-down với mức tổng hợp để tính KPI. Đối chiếu tổng trước và sau join. **Owner đề xuất:** Data/BI.

### DI-04 — Company Mapping & Scoping

| Concept | Định nghĩa |
|---|---|
| OC Owner Company | Pháp nhân sở hữu OC |
| Execution Company | Đơn vị thực hiện công đoạn |
| Factory | Nhà máy thực hiện sản xuất |
| FA Company | Công ty ghi nhận thành phẩm |
| Analysis Company | Phạm vi công ty phân tích |

Inventory Transaction dùng Execution để phân loại Own Factory / Other Factory / Outsourced; FACompanyShortName được ghi nhận là căn cứ scope report trong dữ liệu mẫu. Khi OC có cả báo cáo PPJ và PHUYEN, không mặc định cộng gộp; xác định phạm vi công ty nhận FG cuối và truy liên công ty riêng. Việc chọn Analysis Company cho loại OC nhận gia công mới cần Finance chốt. **Owner đề xuất:** Finance + Data/WFX.

### DI-05 — Period & Cut-off

- Revenue và COGS phải được đối chiếu theo kỳ ghi nhận.
- `DispatchedQty != COGSQty` là tín hiệu REVIEW, không tự khẳng định nguyên nhân là sai kỳ; có thể do short ship, tolerance hoặc posting timing.
- Raise `PERIOD_MISMATCH` khi có evidence lệch kỳ; không tự phân loại nguyên nhân khách quan/chủ quan.
- Không tự backdate hoặc sửa sổ kế toán. Manual vẫn chạy các domain có đủ điều kiện.

**Nguồn:** SalesRegister, Order Efficiency, invoice/GDN, GL. **Owner:** Revenue/GL Accounting + Warehouse/Shipping (đề xuất).

### DI-06 — UOM / Currency / Precision

| Nội dung | Baseline lịch sử |
|---|---|
| Reporting currency | VND |
| PlannedBOMValue | Đã là VND |
| PPJA/SINHK FX | 25.000 VND/USD theo xác nhận lịch sử |
| UOM | Plan và Actual cùng UOM theo xác nhận lịch sử |
| Precision | Phân biệt phần trăm tương đối (%) với điểm phần trăm (pp) |

Không quy đổi hai lần. Không áp FX cố định ngoài phạm vi đã xác nhận. UOM, denominator và FX policy phải được kiểm chứng cho BC04r3 và loại OC mở rộng. **Owner:** Finance + Data + MER/Technical.

### DI-07 — Source Readiness & Version

| Tình trạng | Output đề xuất |
|---|---|
| Source thiếu | DATA_GAP |
| Source stale / chưa refresh | SOURCE_NOT_READY |
| Không có Cost Sheet phù hợp | NOT_EVALUABLE cho rule phụ thuộc |
| Source đủ nhưng chứng từ nghiệp vụ thiếu | REVIEW |
| Null | Không chuyển thành 0 nếu chưa có rule nghiệp vụ |

Historical Cost Sheet predicate: `CostsheetType = 3`, `Status = 'Accepted'`, `MAX(RevisedOnDate)`. Point-in-time version policy và source readiness BC04r3 chưa khóa. **Owner:** Data/WFX + report owner.

## 5. Production & Quantity

### BC-01 — Production Route & Production Model

**Nguồn:** Inventory Transaction, OC List. **Owner đề xuất:** Production/PPC + Warehouse.

| Model | Phân loại |
|---|---|
| M1 — Own Factory | Sản xuất nội bộ |
| M2 — Other Factory / Subsidiary | Gia công tại đơn vị khác trong PPJ |
| M3 — External / Outsourced | Gia công ngoài hệ thống |
| Hybrid | Kết hợp execution models; phải phân tích từng process |

M2/M3 được gộp vào EXTERNAL trong một số baseline. Tách các model cho mục đích phân tích không đồng nghĩa đã phê duyệt Production Type mới.

| Subcheck | Logic |
|---|---|
| Sequence | Theo SortColumn |
| Final Process | Process có SortColumn lớn nhất |
| Output Without Input | REVIEW ngay theo xác nhận lịch sử |
| Input Without Output | REVIEW khi OC Closed |
| Hybrid | Xét cost applicability từng process |
| Missing Execution | Chưa đủ dữ liệu phân loại |

### BC-02 — Finished Goods Quantity Reconciliation

**Nguồn:** Inventory Transaction, FG receipt, buyer dispatch, transfer và stock. **Owner:** Warehouse + Production + QC + Logistics (đề xuất).

| Disposition | Xử lý lịch sử |
|---|---|
| FGCW | FG tốt |
| LFGCW | Reject / thanh lý |
| B-Group | Gộp FGCW |
| Sample FG | Loại khỏi reconciliation theo baseline |
| FG tồn | Truy số lượng/vị trí và movement phù hợp |
| OrderQty | Chỉ tham chiếu, không raise chênh lệch đơn thuần |

```text
ProducedQty = FG_FGCW + FG_LFGCW
ResidualQty = TotalFinalFGReceiptQty - ReconciledFGQty
```

ReconciledFGQty phải phản ánh đầy đủ disposition/movement hợp lệ, không cộng trùng receipt, dispatch và tồn. Residual khác 0 → REVIEW (zero tolerance); giữ UNEXPLAINED_QTY nếu chưa có evidence. Gate cho các phép tính phụ thuộc ProducedQty và BC-06. Không sử dụng số lượng đơn hàng thay số lượng FG thực nhận.

### BC-03 — Costing Baseline

**Nguồn:** MER Cost Sheet. **Owner:** MER Costing + Finance.

```sql
-- Historical selection predicate; not a physical query
CostsheetType = 3
AND Status = 'Accepted'
ORDER BY RevisedOnDate DESC
```

Chọn bản mới nhất thỏa điều kiện theo baseline, nhưng phải chốt version áp dụng tại cutoff khi phân tích quá khứ.

| Costing component | Cell tham chiếu file mẫu |
|---|---|
| NPL | X103 |
| CM cắt may | X83 |
| CM gia công ngoài / wash trong ví dụ | X78 |
| OVH | X84 |
| Selling Price | F107 |
| Indirect Costs | Cost Sheet Indirect Costs |

Đây là cell Excel mẫu, không phải physical fields đã được xác nhận. X83/X84 mapping có điểm chưa thống nhất, xem BC-12 và Decision Register. Không thay thế Cost Sheet lịch sử bằng bản hiện tại một cách mặc định.

## 6. Material Controls

### BC-04 — Planned vs Actual Material COGS

**Mục tiêu:** phát hiện chi phí NPL cao hoặc thấp bất thường, trên cùng cơ sở số lượng và kỳ. **Owner:** Cost Accounting + MER/Technical + PUR/Warehouse.

#### 6.1. Baseline v3.9.8

```text
PlannedMaterial = (PlannedBOMValue / TotalProducedQty) * DispatchedQty
ActualMaterial = (TotalMaterial / SUM(COGSQty)) * DispatchedQty
MaterialVariance_pct = (ActualMaterial - PlannedMaterial) / PlannedMaterial * 100
```

| Input | Nguồn / cell mẫu |
|---|---|
| PlannedBOMValue | Consumption SP H10 (VND) |
| TotalProducedQty | Consumption SP header E5 |
| DispatchedQty | Order Efficiency D |
| TotalMaterial | Order Efficiency M; ConsVariance đã bao gồm |
| COGSQty | Order Efficiency J |

| OC status | Tolerance lịch sử |
|---|---:|
| Closed cùng kỳ | ±2% |
| Open / Partial Shipment | ±4% |
| Closed khác kỳ | ±4% theo tài liệu lịch sử |

Vượt ngưỡng cả hai chiều → REVIEW; Material là trigger độc lập, không cần chờ GM lệch ±5pp. Chi phí thấp bất thường có thể là saving hợp lệ, thiếu posting, sai OC hoặc timing. Cần chốt boundary đúng ngưỡng cho triển khai chính thức; minh họa dùng điều kiện vượt ngưỡng.

#### 6.2. BC04r3 — Two-layer Control (Draft)

**Layer A — Daily Material Control**

```text
PlannedMaterialCOGS = (PlanValue / TotalProducedQty) * SUM(COGSQty)
ActualMaterialCOGS = TotalMaterial
Variance_pct = (ActualMaterialCOGS - PlannedMaterialCOGS) / PlannedMaterialCOGS * 100
```

Khác baseline v3.9.8: dùng COGSQty làm cơ sở scale, không dùng DispatchedQty để rescale actual. Hai cách không tương đương khi DispatchedQty khác COGSQty. Không trộn công thức giữa các phiên bản.

**Layer B — Period-end Costing Control**

```text
ActualMaterialUnitCost = TotalMaterial / SUM(COGSQty)
PlannedMaterialUnitCost = MaterialUnitCost from Cost Sheet
```

Đối chiếu actual unit cost và planned unit cost trên cùng UOM, currency, cost composition và version. Công thức variance và threshold chi tiết Layer B chưa khóa.

| Decision / dependency | Status |
|---|---|
| Thiết kế Daily + Period-end | Ghi nhận trong hồ sơ 16/10 và 18/11 |
| CostsheetType / version policy | OPEN |
| Daily Actual Material source | OPEN; có thể chưa sẵn sàng đến khoảng ngày 15 |
| TotalMaterial khi OC Open | OPEN |
| Denominator và UOM | OPEN |
| Layer B timing / threshold | OPEN |
| Cost Sheet extraction | OPEN |
| Backport toàn bộ subchecks | Chưa kiểm chứng |

**Guard đề xuất:** khi TotalProducedQty = 0, COGSQty = 0, PlannedMaterial = 0 hoặc nguồn null, không chia cho 0 và không trả PASS giả; trả NOT_EVALUABLE hoặc REVIEW thích hợp với nguyên nhân. Không dùng ngưỡng 10% NPL của WS4 Fabric cho WS2 nếu chưa có xác nhận riêng.

### BC-05 — Material Movement Reconciliation

**Nguồn:** `xspRptMaterialConsumptionDetail` (tên SP đã ghi nhận), Inventory Transaction và chứng từ liên quan. **Owner:** Warehouse + Production + PUR.

| Field / concept | Ý nghĩa |
|---|---|
| PlannedBOMQty | Số lượng NPL kế hoạch |
| IssuedQty | Số lượng đã cấp |
| ActConQty | Tiêu hao thực tế |
| ReturnedQty | Đã hoàn trả |
| BalanceToReturn | Còn phải trả |
| ClosingQty | Tồn cuối, cần xác định semantics để tránh trùng BalanceToReturn |
| Inter-OC Transfer | Chuyển NPL giữa OC |

```text
IssuedQty = ActualConsumption + ReturnedQty + BalanceToReturn
            + OtherValidMovements (signed, non-overlapping)
```

Đây là nguyên tắc đối soát nghiệp vụ, không phải mapping field đã khóa. Phải chuẩn hóa dấu, phạm vi và chứng từ để tránh double count.

| Scenario | Output |
|---|---|
| Movement đủ evidence | RECONCILED |
| Inter-OC transfer có trace | EXPLAINED_TRANSFER |
| NPL ngoài kế hoạch, thiếu hoàn trả, sai OC/kỳ hoặc residual | REVIEW khi source đủ; cần xác định nguyên nhân |
| Thiếu nguồn | NOT_EVALUABLE / DATA_GAP |

### BC-06 — Material Price & Fabric Drill-down

**Dependency:** BC-02 reconciled cho phép tính theo ProducedQty; BC-04 variance và chính sách drill. **Owner:** PUR + MER/Technical + Warehouse.

```text
SectionUnitCost = SUM(ConsumptionValue for section) / TotalProducedQty
Price comparison = PlannedPricePerUnit vs ActualAVGPricePerUnit
```

| Section | Costing cell mẫu |
|---|---|
| Fabric | X4 |
| Sewing Trims | X11 |
| Packing Trims | X28 |
| Washing | X66 |
| Total Material | X103 |

Main Fabric: `BOMCode = 'FABRIC'` theo baseline. Phân tích price variance, usage variance, substitution, plan/version, wrong OC, issue/return. Không áp dụng một ngưỡng % chung cho mọi fabric drill; Finance định nghĩa theo completion/status.

## 7. CM / Subcontracting

### BC-07 — CM Cost Reconciliation

**Nguồn:** MER Cost Sheet, Supplier Invoice Detail, Order Efficiency/COGS, process evidence. **Owner:** Purchasing/Subcontracting + AP + Production.

```mermaid
flowchart LR
    A[MER Costing: Planned CM] --- B[Supplier Invoice: Actual CM]
    B --- C[COGS: Recognized CM]
    A --- C
```

| Subcheck | Logic |
|---|---|
| Applicability | External/Other Factory process có CM required theo baseline |
| Invoice completeness | Process complete nhưng chưa có invoice → REVIEW ngay |
| Quantity | Kiểm InvoiceQty với cơ sở qty hợp lệ |
| Rate | So planned, invoice và COGS unit cost |
| Process mapping | Trace supplier/invoice tới process; không suy từ tên factory |
| OC mapping | Xác nhận đúng OC và phân bổ nếu một invoice nhiều OC |
| Posting | Invoice có nhưng chưa ghi nhận chi phí → REVIEW |
| Period | Kiểm tra kỳ ghi nhận |

```text
InvoiceCMUnitCost = GrossInvoiceValue_VND_BeforeVAT / InvoiceQty
COGSCMUnitCost = TotalCM / COGSQty
```

Gross Invoice Value trước VAT. Không áp ngưỡng pass/fail ±2% hoặc ±4% cho CM. Variance là RCA driver; kiểm từng process rồi roll-up OC, chỉ raise process có vấn đề. Điều này không loại bỏ OC khỏi exception report nếu OC có process vi phạm.

## 8. Overhead Controls

### 8.1. Production OVH và Common OVH

| Tiêu chí | Production OVH | Common OVH |
|---|---|---|
| Applicability | Own Factory có output và đến hạn allocation | Theo FG/Packing receipt và chính sách phân bổ |
| Factory-specific | Có | Không mặc định gán FactoryID |
| External process | Không có Production OVH của OC owner tại process external | Có thể có Common OVH |
| Evidence | GRN, qty, allocation, COGS | Packing receipt, allocation, COGS |

v3.9.8 thay thế logic cũ “External = không có OH”. Common OVH cho External/Other Factory được kiểm khi có FG Packing receipt. Một số tài liệu trình bày Common OVH cho cả ba models, cần khóa chính xác điều kiện applicability và nguồn. Không dùng TotalOVH = 0 để kết luận hợp lệ trước khi kiểm điều kiện.

### BC-08 — OVH GRN & Quantity Completeness

**Nguồn:** Inventory Transaction, Overhead OC-wise Summary/Detail, GRN và ledger evidence. **Owner:** Factory Cost Accounting + Warehouse + Production + Data.

| Level / subcheck | Logic |
|---|---|
| Level 1: GRN completeness | Mỗi GRN FG đủ điều kiện có record allocation; kiểm nhiều tháng |
| Level 2: Quantity completeness | Bao gồm FG tốt và reject; 950 good + 50 reject = 1.000 eligible |
| Final Process | Allocation vào FG công đoạn cuối theo xác nhận lịch sử |
| Common OVH | Kiểm FG receipt tại Packing, không bỏ qua external |
| Missing GRN | Xác nhận report/source đầy đủ trước khi kết luận thiếu allocation |
| Due date | OH thường phân bổ khoảng ngày 10; raise từ khoảng ngày 11 theo baseline |

Trước hạn, OH chưa phân bổ có thể là OH_NOT_DUE. Mốc ngày 11 là lịch sử cần Finance xác nhận theo kỳ thực tế, không tự mặc định là SLA cứng.

### BC-09 — OVH Value & COGS Posting

**Nguồn:** OVH Detail, Order Efficiency, accounting ledger. **Owner:** Factory Cost Accounting + GL/Cost Accounting.

```mermaid
flowchart LR
    A[OVH incurred] --> B[OVH allocated to FG]
    B --> C[OVH recognized in COGS]
```

| Check | Logic |
|---|---|
| Allocation balance | Đối chiếu phần còn pending |
| FG allocation | Đúng GRN, eligible qty và kỳ |
| Applicable qty | FGQTYAsPeriod cho phép tính theo kỳ đã ghi nhận |
| COGS posting | Kiểm OVH đã vào giá vốn của phần hàng tương ứng |
| Ledger evidence | 154-OVH và 6321 trong case phù hợp, không mặc định mọi giao dịch dùng cùng account |
| Waive-off | Có evidence và phê duyệt; không suy từ Balance = 0 |

`OVH Balance = 0` chỉ cho thấy balance allocation đã clear; không chứng minh OVH đã vào COGS. Complete cần balance clear, eligible FG/GRN covered và applicable OH đã vào COGS. Không coi toàn bộ OVH chưa ghi vào COGS là lỗi nếu FG chưa được ghi nhận giá vốn.

## 9. COGS & Profitability

### BC-10 — COGS Component Integrity

```text
TotalCOGS = TotalMaterial + TotalCM + TotalOVH + TotalOtherCOGS
```

| Component | Order Efficiency cell mẫu |
|---|---|
| TotalCOGS | L |
| TotalMaterial | M |
| TotalCM | N |
| TotalOVH | O |
| TotalOther | P |

ConsVariance đã nằm trong TotalMaterial; không cộng lần hai. Mismatch → REVIEW, xác định mapping, dữ liệu hay hạch toán; precision/tolerance số tiền cần thống nhất với Finance. **Owner:** Cost Accounting/GL + Data.

### BC-11 — Required Cost Domain

| Model | Material | CM | Production OVH | Common OVH |
|---|---|---|---|---|
| Own Factory | Required | Nếu có external process | Khi applicable | Theo điều kiện |
| Other Factory | Required* | Theo process | Không áp cho external process | Theo điều kiện |
| External | Required* | Theo process | Không áp cho external process | Theo điều kiện |
| Hybrid | Required* | Theo external process | Theo own process | Theo điều kiện |

*Material required là baseline FOB; chưa tự áp cho OC nhận gia công mới khi bên chịu NPL chưa được xác nhận.

Required domain có value = 0 → REVIEW nếu đủ điều kiện và nguồn. Phân biệt không phát sinh, chưa đến hạn, thiếu invoice, thiếu allocation/posting, sai OC/kỳ hoặc thiếu source. Không tự kết luận Missing Cost vì value = 0. **Owner:** Cost Accounting + domain owner.

### BC-12 — Reported GM & Comparable Planned GM

```text
ReportedGM_pct = (Revenue - TotalCOGS) / Revenue * 100
```

Reported GM không trừ BHQLDN. Cost Sheet GM có thể chứa Indirect Costs không cùng cấp; cần tạo Comparable Planned GM.

**Phương án tài liệu Process v3.9.8:**

```text
ComparablePlannedGM = (SellingPrice - (FinalTotal - IndirectCosts)) / SellingPrice
```

**Phương án Data Interpretation v3.9.8 (file mẫu):**

```text
ActualSellingPrice = Revenue / DispatchedQty
ComparablePlannedUnitCost = X103 + X83 + X78  # sample only
ComparablePlannedGM_pct = (ActualSellingPrice - ComparablePlannedUnitCost) / ActualSellingPrice * 100
ActualUnitCOGS = (TotalMaterial + TotalOVH + TotalCM) / COGSQty  # sample Other=0
ActualComparableGM_pct = (ActualSellingPrice - ActualUnitCOGS) / ActualSellingPrice * 100
```

Hai phương án chưa thống nhất hoàn toàn. Đặc biệt ActualComparableGM trên đơn giá không mặc định bằng ReportedGM khi DispatchedQty khác COGSQty hoặc OtherCOGS khác 0. Trong mẫu, X83 (CM cắt may) được map sang OVH thực tế, X78 sang CM, X84 không cộng riêng trong công thức sample; tránh cộng trùng. Cần Finance/MER ký xác nhận cost composition, denominator, sign convention và Indirect Costs.

**Screening:** `ABS(GMVariance_pp) > 5` → REVIEW, áp dụng cả hai chiều; đúng 5pp không trigger rule này. Quy ước trình bày đề xuất `GMVariance_pp = ActualGM_pct - PlannedGM_pct`; file mẫu sử dụng chiều Plan − Actual cho cost drivers, không trộn dấu.

| Plan GM | Actual GM | Actual − Plan | Rule result |
|---:|---:|---:|---|
| 20% | 23% | +3pp | Within tolerance |
| 20% | 25% | +5pp | Within tolerance |
| 20% | 25,1% | +5,1pp | REVIEW |
| 20% | 14% | −6pp | REVIEW |
| 20% | −5% | −25pp | GROSS LOSS / REVIEW |

Gross loss là trigger độc lập. GM cao bất thường có thể do missing cost. Revenue = 0 → GM không xác định. **Owner:** Finance reviewer + MER Costing.

### BC-13 — Profitability Reliability

```text
ReportedGrossProfit = Revenue - ReportedCOGS
AnalyticalCOGS = ReportedCOGS + ConfirmedMissingCostAdjustment
AnalyticalGM_pct = (Revenue - AnalyticalCOGS) / Revenue * 100
ConsolidatedGM_pct = SUM(GrossProfit) / SUM(Revenue) * 100
```

- Accounting View: giữ nguyên Reported GM và nguồn kế toán.
- Analytical View: mô phỏng adjustment có evidence và Finance xác nhận; không writeback.
- Cost bổ sung khác kỳ: tính analytical scenario, không tự backdate sổ.
- Tổng hợp nhiều kỳ/OC theo tỷ lệ tổng, không average monthly GM%.

Reliability states lịch sử: REPORTED, UNDER_REVIEW, VALIDATED, CORRECTION_REQUIRED, RECALCULATED. **Owner:** Finance Approver + Cost Accounting.

Ví dụ minh họa (triệu VND, không phải dữ liệu case thực): Revenue 1.000, Reported COGS 460, confirmed missing cost 220 → Reported GM 54%, Analytical GM 32%, adjustment −22pp.

## 10. Screening Trigger Register

Các mã TR dưới đây là mã đề xuất quản lý, không phải ID master rules lịch sử.

| Trigger | Điều kiện | Rule liên quan |
|---|---|---|
| TR-01 | Material variance vượt tolerance | BC-04 |
| TR-02 | GM variance tuyệt đối > 5pp | BC-12 |
| TR-03 | Gross loss | BC-12 |
| TR-04 | Revenue/COGS mismatch | DI-05 |
| TR-05 | Required cost chưa đầy đủ | BC-11 |
| TR-06 | FG quantity chưa reconcile | BC-02 |
| TR-07 | COGS components mismatch | BC-10 |
| TR-08 | Data Integrity exception | DI-01–DI-07 |

```text
FlagForReview = TR01 OR TR02 OR TR03 OR TR04 OR TR05 OR TR06 OR TR07 OR TR08
```

Phân biệt flag dữ liệu và business finding. Một rule chưa đánh giá được không có nghĩa OC đã pass. Manual analysis bỏ qua ngưỡng chọn OC, không bỏ qua data quality gates. Auto screening không yêu cầu GM > 5pp mới phân tích material.

## 11. Root Cause Analysis (RCA)

| Classification | Ý nghĩa |
|---|---|
| Primary Root Cause | Driver có ảnh hưởng tài chính bất lợi lớn nhất hoặc nguyên nhân chính theo evidence |
| Secondary Root Cause | Các driver khác góp phần gây sai lệch |
| Offsetting Factor | Yếu tố bù trừ ảnh hưởng bất lợi |
| Data Issue | Dữ liệu thiếu/sai, mapping hoặc source readiness |
| Timing Issue | Chênh thời điểm ghi nhận |
| Unexplained | Chưa đủ chứng từ hoặc chưa reconcile |

Ví dụ từ S05, theo quy ước dấu chi phí bất lợi dương:

| Driver | Impact (pp) |
|---|---:|
| NPL | -3,68 |
| OVH | +30,06 |
| CM | -0,93 |
| Tổng driver tính từ số hiển thị | +25,45 |
| GM variance Plan − Actual trong ví dụ | +25,01 |
| Residual cần giải thích | -0,44 |

Không tự phân bổ residual vào một domain; kiểm tra rounding, qty basis, cost components và phương pháp phân rã. Overhead là driver bất lợi lớn nhất trong ví dụ này.

**RCA output đề xuất:** RootCause, VarianceAmount, Direction, FinancialImpact, Priority, Evidence, SourceReadiness, Owner, ResolutionStatus. AI diễn giải findings và đề xuất bước kiểm chứng; không tự tính accounting numbers từ raw data thay Rule Engine hoặc tự phê duyệt adjustment.

## 12. Enhancement Register — November 2026

Các ID ENH là mã backlog đề xuất, không phải rules đã sign-off. Yêu cầu 04/11 xác nhận có đề nghị mở rộng OC nhận gia công nội bộ và Expense Allocation để phân tích lợi nhuận thuần; các mục chi tiết khác là phân rã BA hoặc cần kiểm chứng với transcript 16/11, không coi là quyết định meeting đã khóa.

| ID | Nội dung | Rule ảnh hưởng | Status |
|---|---|---|---|
| ENH-01 | Phân tích OC nhận gia công nội bộ | DI-01, DI-04, BC-01, BC-07, BC-11–13 | Requested 04/11 |
| ENH-02 | Phân loại Production Type chi tiết | BC-01, BC-11 | Proposed refinement |
| ENH-03 | Xử lý Mixed Production | BC-01, BC-07–09 | Proposed refinement trên baseline |
| ENH-04 | Chuẩn hóa CM/OVH Allocation | BC-07–09 | Proposed refinement |
| ENH-05 | Costing vs Actual chi tiết | BC-03, BC-04, BC-12 | Proposed refinement |
| ENH-06 | OC Efficiency Dashboard | Reporting | Proposed / scope to confirm |
| ENH-07 | Expense Allocation tới OC | BC-13, rules mới | Requested 04/11 |
| ENH-08 | Profit after Expense / Net Profit | Profitability extension | Requested 04/11; definition open |

### 12.1. OC nhận gia công nội bộ

Nhận gia công và thuê đơn vị khác trong tập đoàn gia công là hai góc nhìn nghiệp vụ khác nhau. Không gộp chung chỉ vì có Other Factory.

| Decision | Cần Finance xác nhận |
|---|---|
| OC type | Tiêu chí phân biệt FOB, nhận gia công và mô hình khác |
| Revenue | Doanh thu gia công, đơn giá, kỳ ghi nhận |
| Material | Bên nào cung cấp/chịu chi phí NPL; cách xử lý NPL khách cấp |
| CM | Chi phí thực hiện và cost composition của OC nhận gia công |
| OVH | Điều kiện và cơ sở phân bổ |
| Intercompany | Entity view vs Group view, elimination nếu thuộc phạm vi |
| Profitability | Công thức theo loại OC và cost applicability |

### 12.2. Expense Allocation và Profitability Extension

```mermaid
flowchart TD
    A[Revenue] --> B[Less: Material / CM / OVH / Other COGS]
    B --> C[Gross Profit]
    C --> D[Less: Approved Allocated Expenses]
    D --> E[Profit after Allocated Expenses]
```

```text
GrossProfit = Revenue - COGS
ProfitAfterAllocatedExpenses = GrossProfit - AllocatedExpenses
```

Chỉ là khung minh họa; không gọi kết quả là Net Profit chính thức nếu chưa xác định đầy đủ expense, other income/expense, financial expense và tax theo phạm vi Finance.

| Decision | Cần xác nhận |
|---|---|
| Expense Pool | Tài khoản/nhóm chi phí thuộc phạm vi |
| Allocation Driver | Revenue, Qty, labor hoặc driver được duyệt |
| Allocation Scope | Company, Buyer, OC, period |
| Direct Expense | Chi phí trực tiếp tới OC, tránh phân bổ lại |
| Shared Expense | Chi phí chung cần phân bổ |
| Financial Expense / Tax | Có thuộc phạm vi hay không |
| Unallocated Expense | Xử lý phần chưa phân bổ và denominator bằng 0 |
| Reconciliation | Tổng direct + allocated + unallocated phải khớp pool tương ứng; không double count |

Không tự mặc định driver là doanh thu. AR Warning Dashboard và Buyer Credit Limit (Sales + buyer payment terms) cũng được yêu cầu ngày 04/11 nhưng theo dõi riêng, chưa đưa vào 20 master rules WS2.

## 13. Business Source Catalogue

| Source | Dữ liệu chính | Rules |
|---|---|---|
| Sales Register | Revenue, SalesQty, OC, period | DI-01, DI-05, BC-12 |
| OC List | OC, status, master | DI-02, BC-01, BC-04 |
| Order Efficiency / COGS | Revenue, Qty, Material, CM, OVH, Other | BC-04, BC-07, BC-09–13 |
| MER Cost Sheet | Planned unit cost, cost structure, version | BC-03–04, BC-06–07, BC-12 |
| Material Consumption | BOM, issue, consumption, balance | BC-04–06 |
| Inventory Transaction | Process, execution, GRN, SiteCode, Qty | DI-04, BC-01–02, BC-05, BC-08 |
| Supplier Invoice Detail | Invoice value, qty, supplier, CM | BC-07 |
| Overhead Summary | Allocation overview | BC-08–09 |
| Overhead Detail | GRN, eligible qty, allocation balance | BC-08–09 |
| Accounting Ledger | Posting evidence | DI-05, BC-07, BC-09–11 |
| Expense / GL | Expense pool và allocation | Enhancement |

WFX là hệ thống nghiệp vụ nguồn; DWH/Databricks là lớp dữ liệu phục vụ xử lý. Không đồng nhất report/cell mẫu với physical table, API hoặc column. Data Team cần xác nhận lineage, extraction, refresh, key, grain, currency, UOM và lịch sử version. Daily Actual Material và Cost Sheet extraction vẫn là blocker đã ghi nhận.

## 14. Rule-to-Owner Matrix

| Rule | Owner/phối hợp đề xuất |
|---|---|
| DI-01 | Finance Sales Accounting + Data |
| DI-02 | Data/WFX + report owner |
| DI-03 | Data/BI |
| DI-04 | Finance + Data/WFX |
| DI-05 | Finance Revenue/GL + Warehouse/Shipping |
| DI-06 | Finance + Data + Technical/MER |
| DI-07 | Data/WFX + report owner |
| BC-01 | Production/PPC + Warehouse |
| BC-02 | Warehouse + Production + QC + Logistics |
| BC-03 | MER Costing + Finance |
| BC-04 | Cost Accounting + MER/Technical + PUR/Warehouse |
| BC-05 | Warehouse + Production + PUR |
| BC-06 | PUR + MER/Technical + Warehouse |
| BC-07 | PUR/Subcontracting + AP + Production |
| BC-08 | Factory Cost Accounting + Warehouse + Production + Data |
| BC-09 | Factory Cost Accounting + GL Accounting |
| BC-10 | Cost Accounting/GL + Data |
| BC-11 | Cost Accounting + Domain Owner |
| BC-12 | Finance reviewer + MER Costing |
| BC-13 | Finance approver + Cost Accounting |

Nguồn S09 là working draft; tên người accountable, SLA và escalation chưa được phê duyệt. Kế toán chịu trách nhiệm kết luận tài chính; owner nghiệp vụ cung cấp chứng từ và giải thích; Data xử lý lỗi lineage/source, không tự điều chỉnh chứng từ nghiệp vụ.

## 15. Exception Management & Reporting

```mermaid
flowchart TD
    A[Finding + Evidence] --> B{Source verified?}
    B -->|No| C[Data gap / Source remediation]
    B -->|Yes| D[Assign domain owner]
    D --> E[Investigate]
    E --> F{Resolution}
    F -->|Correct| G[Correct source under authority]
    F -->|Explain or Waive| H[Finance approval]
    F -->|Unresolved| I[Escalate / Open]
    C --> J[Refresh and rerun]
    G --> J
    H --> J
    J --> K[Recalculate analytical result if applicable]
    K --> L[Finance final resolution]
```

### 15.1. Status dictionary

| Status | Ý nghĩa |
|---|---|
| PASS | Rule đánh giá được và không vi phạm |
| REVIEW | Cần kiểm tra |
| DATA_GAP | Thiếu dữ liệu nguồn |
| SOURCE_NOT_READY | Nguồn chưa sẵn sàng |
| NOT_EVALUABLE | Không đủ cơ sở đánh giá |
| NOT_APPLICABLE | Không thuộc điều kiện áp dụng |
| OH_NOT_DUE | Chưa đến hạn allocation theo policy |
| CORRECTED_PASS | Đã sửa và rerun đạt |
| EXPLAINED_ACCEPTED | Giải thích được Finance chấp nhận |
| WAIVED_APPROVED | Ngoại lệ được duyệt |
| ESCALATED | Chuyển cấp xử lý |
| RECALCULATED | Đã tính lại analytical result |
| OPEN | Chưa giải quyết |

Một số nhãn trên là đề xuất chuẩn hóa. Tách evaluation status, profitability reliability và case resolution; không dùng một cột status thay thế tất cả.

### 15.2. Output requirements đề xuất

- OC Efficiency overview: Revenue, COGS components, Reported GM, comparable plan, variance, reliability.
- Exception list: OC/company/period, Rule ID, trigger, actual, expected, variance, source readiness, evidence và owner.
- Drill-down: process, material section/article, invoice, GRN, OVH allocation/posting.
- Run history: run ID, mode, selection period, audit cutoff, source refresh timestamp, rule version, costing version, rerun reason.
- Export chi tiết OC bất thường và summary tổng hợp; phân biệt báo cáo gốc và analytical adjustments.
- Finance review: evidence, owner, response, resolution, reviewer, approval timestamp, audit trail.

Các fields/output trên là yêu cầu thiết kế đề xuất; chưa khẳng định toàn bộ đã có trong UI production.

## 16. Golden Cases & Acceptance Test Register

### 16.1. Golden Cases được ghi nhận trong tài liệu

| OC | Model / case | Mục đích |
|---|---|---|
| PPJ/REITMANS/25/234.1 | Own Factory | OVH pending; reported GM ~54%, sau bổ sung chi phí ~32% theo tài liệu |
| PPJ/DIVIDEDHM/26/73.7 | Hybrid | Mixed production và cost applicability |
| PPJ/LANEBRYANT/26/42.2 | Other Factory | Common OVH khoảng 218,7 triệu VND theo tài liệu |
| SINVN/CAB/26/262.1 | OVH completeness | GRN 901 và OC-wise report; cần xác minh scope WS2/WS4 trước khi đưa vào UAT |

Các case là bằng chứng lịch sử được ghi nhận, không phải kết quả rerun độc lập tại thời điểm tạo file.

### 16.2. UAT checklist tối thiểu đề xuất

| ID | Scenario | Expected result |
|---|---|---|
| T01 | OC Closed cùng kỳ, Material > 2% | REVIEW theo baseline |
| T02 | OC Open, Material > 4% | REVIEW theo baseline |
| T03 | Material thấp hơn plan quá ngưỡng | REVIEW, không tự kết luận saving |
| T04 | GM variance đúng 5pp | Không trigger riêng BC-12 |
| T05 | GM variance > 5pp hoặc < -5pp | REVIEW |
| T06 | Gross loss | Independent alert |
| T07 | Revenue/COGS khác kỳ | REVIEW / PERIOD_MISMATCH khi có evidence |
| T08 | External process complete, thiếu invoice | REVIEW process |
| T09 | Common OVH applicable nhưng thiếu allocation | REVIEW khi source đủ và đến hạn |
| T10 | OVH Balance = 0 nhưng applicable cost chưa vào COGS | REVIEW BC-09 |
| T11 | FG residual khác 0 | REVIEW; gate rule phụ thuộc qty |
| T12 | COGSQty = 0 | NOT_EVALUABLE cho phép chia; không PASS giả |
| T13 | Daily Material source null | DATA_GAP/SOURCE_NOT_READY, không thay bằng 0 |
| T14 | Nhiều Cost Sheet versions | Chọn theo policy đã phê duyệt, lưu version; chưa khóa → pending |
| T15 | Inter-OC transfer có evidence | EXPLAINED_TRANSFER, không tính trùng missing material |
| T16 | Mixed production | Applicability theo từng process |
| T17 | OC liên công ty | Không cộng trùng report khác entity |
| T18 | ConsVariance đã trong TotalMaterial | Không cộng lần hai |
| T19 | Manual analysis khi GM trong tolerance | Chạy các domain áp dụng, đủ dữ liệu |
| T20 | Confirmed missing cost adjustment | Analytical GM riêng; Reported GM giữ nguyên |

### 16.3. Bổ sung regression theo redesign (đề xuất)

| ID | Scenario | Expected result |
|---|---|---|
| T21 | DispatchedQty khác COGSQty | Không trộn formula v3.9.8 với BC04r3 |
| T22 | PlannedMaterial = 0 / ProducedQty = 0 | Không chia cho 0; phân loại nguyên nhân |
| T23 | OtherCOGS > 0 | GM bridge phải bao gồm thành phần applicable |
| T24 | Historical rerun sau khi Cost Sheet revised | Không look-ahead; policy cutoff được áp dụng |
| T25 | Chi phí OVH chưa đến hạn | Phân biệt OH_NOT_DUE và missing cost |
| T26 | Source đầy đủ, invoice record thiếu | Business exception thay vì DATA_GAP |
| T27 | OC nhận gia công có NPL khách cấp | Rule applicability theo policy mới; chưa duyệt thì không kết luận |
| T28 | Expense pool có direct/shared cost | Không phân bổ hai lần; reconcile pool |

> [!note] UAT Gate
> Toàn bộ test trên là đề xuất, chưa đánh dấu pass. Mỗi test cần input snapshot, expected output Finance duyệt, actual output, evidence, rule version, tester và sign-off. Không thay thế danh mục 76 subchecks gốc bằng bộ test này.

## 17. Open Decision Register

Priority và owner là đề xuất BA để tổ chức workshop, chưa phải cam kết của các bộ phận.

| Decision ID | Priority | Nội dung | Owner đề xuất | Status |
|---|---|---|---|---|
| DEC-01 | P0 | CostsheetType và applicable version tại cutoff | Finance + MER | OPEN |
| DEC-02 | P0 | TotalMaterial definition khi OC Open | Finance | OPEN |
| DEC-03 | P0 | Daily Actual Material source và refresh readiness | Data/WFX | OPEN |
| DEC-04 | P0 | Layer B timing, formula và threshold | Finance | OPEN |
| DEC-05 | P0 | BC04r3 denominator, UOM, boundary và currency | Finance + Data | OPEN |
| DEC-06 | P0 | ComparablePlannedGM, Actual vs Reported GM, X83/X84, Indirect Costs và sign convention | Finance + MER | OPEN |
| DEC-07 | P0 | Packing FG receipt detection field | Data/WFX | OPEN |
| DEC-08 | P0 | Common OVH source và applicability | Finance + Data | OPEN |
| DEC-09 | P1 | OC nhận gia công và Production Type | Finance | OPEN |
| DEC-10 | P1 | CM/OVH cho mixed production và entity view | Finance + Factory | OPEN |
| DEC-11 | P1 | Expense pool, allocation driver/scope | Finance | OPEN |
| DEC-12 | P1 | Profit after Expense / Net Profit definition | Finance | OPEN |
| DEC-13 | P1 | Accountable owners, SLA, escalation | Finance + Operations | OPEN |
| DEC-14 | P1 | Production release vs 20-rule catalogue và 76 subchecks | BA + Dev + QA | OPEN |
| DEC-15 | P1 | RCA sample residual 0,44pp | Finance + Data | OPEN |
| DEC-16 | P1 | OVH calendar, source cutoff, monetary precision | Finance + Data | OPEN |

## 18. Proposed Folder Structure (Obsidian / Project Repository)

```text
FIN_AI/
└── WORKSTREAM_02/
    ├── 00_GOVERNANCE/
    │   ├── MASTER_DOCUMENT.md
    │   ├── CHANGELOG.md
    │   └── DECISION_REGISTER.md
    ├── 01_BUSINESS_RULES/
    │   ├── WS2_MASTER_RULE_CATALOGUE.xlsx
    │   ├── DI_RULES.md
    │   ├── BC01_BC13_RULES.md
    │   └── BC04_TWO_LAYER_CONTROL.md
    ├── 02_DATA_SPECIFICATION/
    │   ├── SOURCE_CATALOGUE.xlsx
    │   ├── DATA_MAPPING.xlsx
    │   └── DATA_LINEAGE.md
    ├── 03_BUSINESS_PROCESS/
    │   ├── WS2_PROCESS_FLOW.md
    │   ├── EXCEPTION_HANDLING_SOP.md
    │   └── RULE_OWNER_MATRIX.xlsx
    ├── 04_ENHANCEMENTS/
    │   ├── INTERNAL_SUBCONTRACTING.md
    │   ├── EXPENSE_ALLOCATION.md
    │   └── OC_DASHBOARD_REQUIREMENTS.md
    ├── 05_TESTING/
    │   ├── GOLDEN_CASES/
    │   ├── RULE_TEST_CASES.xlsx
    │   └── UAT_SIGNOFF.md
    └── 99_ARCHIVE/
        └── Historical Rule Catalogues and Superseded Documentation
```

Đây là cấu trúc đề xuất, chưa tạo thư mục hoặc di chuyển/ghi đè file trên Drive, Obsidian hoặc local repo.

## 19. Next Actions & Freeze Criteria

- [ ] Thu hồi workbook BC04r3 gốc và đối chiếu đầy đủ 76 subchecks với 20 master rules.
- [ ] Lập ma trận `LIVE vs BASELINE vs REDESIGN vs ENHANCEMENT` theo từng rule, phiên bản và evidence.
- [ ] Khóa P0 policies với Finance/MER; xử lý conflict BC-03/04/12.
- [ ] Data/WFX xác nhận extraction, source lineage, point-in-time version, grain và refresh.
- [ ] Reconcile golden cases; chạy boundary, null, period, source readiness và cross-company tests.
- [ ] Xác nhận scope các request 16/11 từ transcript/meeting notes gốc.
- [ ] Finance sign-off rule logic, exception handling và acceptance criteria.
- [ ] Dev/QA đối chiếu code/config thực tế với rule catalogue; lưu release evidence.
- [ ] Chỉ freeze v4.0 chính thức sau khi phạm vi, quyết định, kiểm thử và sign-off đủ điều kiện.

## 20. Limitations & Change Log

### 20.1. Giới hạn rà soát

- Bản Markdown này chuyển đổi và hợp nhất kết quả rà soát đã thực hiện trong cuộc trao đổi trước; không phải một lượt scan mới toàn bộ ổ đĩa hoặc hệ thống production.
- Phạm vi nguồn đã rà: tài liệu truy xuất được từ Library, Project history, Google Drive FIN-AI/RULES ENGINE và phản hồi xác nhận rules ngày 18/08.
- Chưa truy cập toàn bộ Obsidian/local folders; không khẳng định đã scan mọi file dự án.
- Chưa có workbook BC04r3 gốc để xác nhận đủ 76 subchecks, IDs, điều kiện và kết quả từng subcheck.
- Chưa có đầy đủ transcript 16/11; chỉ yêu cầu rõ từ 04/11 được đánh dấu Requested, các phân rã khác là đề xuất cần xác nhận.
- Chưa kiểm tra code, production configuration, DWH schema hoặc rerun độc lập golden cases.
- Tên phiên bản v4.0-DRAFT, mã TR/ENH/DEC/T, priority, test bổ sung và folder layout là quyết định biên tập/đề xuất BA; không phải phê duyệt Finance.

### 20.2. Version history

| Version | Mốc | Nội dung |
|---|---|---|
| v3.0 / v3.9.1 | Historical | Inactive workbooks tìm thấy trên Drive |
| v3.9.5 | 18/08/2026 | Business Rule Confirmation Responses |
| v3.9.6.3 | 21/08/2026 theo tài liệu | Process documentation trước architecture revision |
| v3.9.8 | Tài liệu ghi 20/08/2026; các bản Library xuất hiện sau đó | Architecture revision; chronology metadata không hoàn toàn nhất quán |
| BC04r3 | 16/10/2026 | Two-layer material control; 76 subchecks reported, 0 DEV_READY |
| Nov enhancements | 04/11–18/11/2026 | Internal subcontracting, expense allocation; phân biệt live feature và redesign |
| v4.0-DRAFT | 30/11/2026 | Hợp nhất tài liệu; không thay đổi rule chính thức hoặc production |

**Kết luận:** sử dụng file này làm Master Reference cho WS2. Giữ baseline lịch sử, redesign và enhancement riêng biệt cho đến khi Finance duyệt và Dev/QA kiểm chứng. Không dùng file này như bằng chứng toàn bộ rules đã production-ready.
