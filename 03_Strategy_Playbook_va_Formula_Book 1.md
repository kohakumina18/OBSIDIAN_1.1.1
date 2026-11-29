# STRATEGY PLAYBOOK & FORMULA BOOK — ACADEMY 4.0

## Cách sử dụng

Đây là danh mục các phương pháp tiêu biểu, không phải danh sách chiến lược đã chứng minh có alpha trên thị trường Việt Nam. Các tham số là cấu hình minh họa để học cách nghiên cứu, không phải tối ưu hoặc lời khuyên mua bán. Mỗi chiến lược long-only, không margin, không bán khống, trừ phần giải thích học thuật ghi rõ. Mọi signal xác định sau bar đóng; lệnh mô phỏng sớm nhất ở thời điểm tiếp theo được phép giao dịch, có phí, thuế, spread/slippage không trùng, liquidity, settlement, giới hạn giá. Stop có thể không khớp. Quy tắc exit, sizing và universe phải được khóa trước khi test. Không so sánh chiến lược với benchmark khác horizon/exposure mà không giải thích.

## 1. Từ trường phái đến strategy

| Trường phái | Nguồn lợi thế giả định | Điều kiện có thể bất lợi | Horizon minh họa |
|---|---|---|---|
| Buy & hold | Tăng trưởng, risk premium, dòng tiền | Định giá quá cao, doanh nghiệp suy thoái | Nhiều năm |
| Value / quality | Giá thấp hơn giá trị, doanh nghiệp sinh tiền bền vững | Value trap, thay đổi mô hình kinh doanh | Quý/năm |
| Momentum | Xu hướng tương đối có thể tiếp tục | Momentum crash, đảo chiều | Tuần/tháng |
| Trend following | Trend bền, lợi nhuận từ biến động lớn | Sideways, whipsaw | Ngày/tháng |
| Breakout | Thoát range, volatility expansion | False break, gap, chase giá | Ngày/tuần |
| Mean reversion | Sai lệch tạm thời có thể thu hẹp | Structural trend, thông tin mới | Bar/ngày |
| Auction/value area | Vùng giá giao dịch quá khứ có giá trị mô tả | Regime đổi, profile không phù hợp | Bar/ngày |
| Event-driven | Thông tin mới và kỳ vọng thay đổi | Tin đã priced-in, execution cost | Ngày/quý |
| Statistical relative value | Quan hệ giá có thể tái cân bằng | Structural break, phí, hạn chế short | Ngày/tuần |
| Multi-factor | Kết hợp nguồn thông tin khác nhau | Crowding, phụ thuộc và data mining | Tuần/quý |

## 2. Strategy cards — 16 giả thuyết có thể nghiên cứu

### S01. Buy-and-hold benchmark

**Cơ chế:** nắm quyền sở hữu tài sản để hưởng tăng trưởng và dòng tiền. **Rule:** tại ngày bắt đầu mua danh mục/universe được định nghĩa point-in-time, giữ đến cuối kỳ; xử lý cổ tức, delisting và quyền mua. **Exit:** cuối kỳ hoặc quy tắc hủy niêm yết xác định trước. **Benchmark:** chỉ số total return hoặc cash, phù hợp với mục tiêu. **Rủi ro:** drawdown dài, định giá quá cao, concentration. Dùng làm baseline trước khi thêm complexity.

### S02. Periodic investment / DCA

**Cơ chế:** phân bổ khoản tiền cố định định kỳ, giảm phụ thuộc vào một thời điểm mua. **Rule:** mỗi tháng đầu tư khoản tiền đã định vào danh mục đủ điều kiện; phần không khớp giữ cash. **Exit:** theo mục tiêu tài chính hoặc review danh mục; không DCA vô hạn vào doanh nghiệp thesis hỏng. **Benchmark:** lump sum với cùng nguồn vốn thực có thể đầu tư tại từng thời điểm (không cho DCA vốn tương lai mà benchmark không có). **Rủi ro:** không bảo đảm giá vốn thấp, có opportunity cost; không averaging down mù.

### S03. Moving-average trend following

**Cơ chế:** giá/MA có tính bền theo hướng. **Entry:** SMA20 cắt lên SMA50 khi close xác nhận; mua bar sau nếu eligible. **Exit:** SMA20 cắt xuống SMA50 hoặc risk exit đã định. **Benchmark:** buy-and-hold và SMA50 đơn giản. **Failure:** whipsaw, lag, turnover. **Thí nghiệm:** thay N lân cận và stress phí; không chọn bộ tốt nhất trên toàn mẫu.

### S04. Donchian channel breakout

**Cơ chế:** phá vùng cực trị quá khứ có thể báo xu hướng tiếp diễn. **Entry:** close T > max(high của 20 bar trước T). **Exit:** close < min(low của 10 bar trước T), thực thi sau xác nhận. **Benchmark:** SMA trend hoặc buy-and-hold. **Failure:** false breakout, gap vượt risk budget. **Lưu ý:** không đưa high của bar T vào ngưỡng đang so sánh.

### S05. Bollinger squeeze breakout

**Cơ chế:** volatility hẹp có thể chuyển sang expansion, chưa biết hướng. **Entry:** BandWidth hôm trước thấp hơn percentile 20 của 120 bar lịch sử hoàn thành trước hôm đó; hôm nay close > upper BB20,2. **Exit:** close < middle BB hoặc timeout 10 phiên theo thiết kế. **Benchmark:** breakout không squeeze. **Failure:** nén kéo dài, phá vỡ giả, đuổi giá. **Thử:** xem squeeze filter có cải thiện kết quả ngoài mẫu không.

### S06. Bollinger mean reversion

**Cơ chế:** lệch giá trong regime balance có thể quay về mean. **Entry:** close trước < lower BB, close hiện tại trở lại trong band; range regime phải định nghĩa trước, ví dụ độ dốc SMA50 chuẩn hóa nhỏ hơn ngưỡng đã đăng ký. **Exit:** close chạm/vượt middle, timeout hoặc invalidation. **Benchmark:** mua khi lower band touch đơn giản. **Failure:** bắt dao rơi, giá tiếp tục band walk xuống. Không dùng tín hiệu đảo chiều nếu dữ liệu regime thiếu.

### S07. MACD modified (5,10,8) crossover

**Cơ chế:** chênh lệch EMA đổi tương đối với EMA của chênh lệch. **Entry:** MACD_(t−1) ≤ signal_(t−1), MACD_t > signal_t. **Exit:** crossover ngược hoặc rule cố định. **Benchmark:** MACD12,26,9; EMA crossover; buy-and-hold. **Failure:** nhiễu, lag, nhiều lệnh thua nhỏ sau phí. **Thử:** khóa timeframe, bar aggregation, EMA seed, oscillator MA type. MACD > signal không phải xác suất tăng đã biết.

### S08. Volume Profile value-area rotation

**Cơ chế:** trong range, giá quay lại vùng từng có khối lượng cao. **Entry:** fixed profile 20 phiên kết thúc trước T; giá trước dưới VAL, close T trở lại VA, balance filter hợp lệ. **Exit:** POC hoặc timeout; nếu xác định bằng close thì vào/ra sau close, không giả định chạm intrabar là khớp. **Benchmark:** mean reversion quanh SMA. **Failure:** regime chuyển trend, profile cũ, bins gây sai. Không xem POC là giá mục tiêu đảm bảo.

### S09. Volume Profile value-area breakout

**Cơ chế:** giá duy trì ngoài vùng giá trị cũ có thể tạo auction mới. **Entry:** hai close liên tiếp trên VAH của fixed profile đã khóa trước lần breakout đầu tiên; volume filter nếu đăng ký. **Exit:** trở lại VA hoặc timeout. **Benchmark:** Donchian breakout. **Failure:** giá quay vào range, data volume không đủ. **Thử:** so sánh profile tick với approximation nếu có quyền dữ liệu.

### S10. BB + VP + MACD — Breakout consensus

**Entry:** close T vượt upper BB20,2; MACD5,10,8 bullish crossover cùng bar; close > POC 20 phiên trước T. **Exit:** 10 phiên hoặc close dưới middle theo quy tắc khóa trước. **Sizing:** risk budget + liquidity cap. **Benchmark:** các thành phần đơn lẻ/cặp, cùng universe, costs và horizon. **Failure:** cả BB/MACD phản ứng cùng cú tăng giá; signal trễ; số lệnh quá ít; selection bias. **Falsification:** không có cải thiện OOS sau chi phí so với baseline, hoặc không đủ evidence. Không yêu cầu 3/3 như thể ba phiếu độc lập.

### S11. BB + VP + MACD — Pullback/recovery thesis

**Cơ chế:** sau nhịp giảm tạm thời, động lượng phục hồi có thể tiếp tục về vùng giao dịch quá khứ. **Entry minh họa:** SMA50 tăng trong 5 bar; close nằm giữa middle và upper BB; MACD bullish crossover; close dưới POC của profile 20 phiên trước T. **Exit:** đóng cửa ≥ POC đã khóa tại entry hoặc timeout 10 phiên; risk exit riêng. **Benchmark:** pullback chỉ dùng SMA/BB; bỏ lần lượt MACD và VP. **Failure:** POC là vùng cung lịch sử, không phải nam châm; thesis hồi giá không thành; target thay đổi nếu vô tình tính lại profile. Đây là giả thuyết gần với trực giác của bạn, không phải chiến lược đã được kiểm chứng.

### S12. RSI mean reversion & ATR risk overlay

RSI_N = 100−100/(1+RS), RS = average gain/average loss theo Wilder smoothing chuẩn; gain=max(Δclose,0), loss=max(−Δclose,0); xử lý mẫu số 0 theo nền tảng. ATR_N = Wilder-smoothed True Range; TR=max(H−L, |H−C_prev|, |L−C_prev|). ATR có đơn vị giá, không chỉ hướng.

**Entry:** RSI14 từ dưới 30 quay lên trên 30 trong range regime. **Exit:** RSI ≥ 50 hoặc timeout. **Risk overlay:** stop distance minh họa 2×ATR khi entry; sizing theo distance, không giả định stop fill. **Benchmark:** BB mean reversion, có/không ATR sizing. **Failure:** RSI thấp kéo dài, ATR lag, gap. Không dùng 70/30 như giới hạn chắc chắn của giá.

### S13. Cross-sectional momentum

**Cơ chế:** cổ phiếu mạnh tương đối trong một cửa sổ có thể tiếp tục mạnh. **Rule:** cuối tháng xếp hạng total return 12 tháng, bỏ 1 tháng gần nhất nếu thiết kế chọn 12–1; mua top quantile đủ thanh khoản, rebalance tháng sau. **Exit:** rơi khỏi nhóm đủ điều kiện hoặc risk cap. **Benchmark:** equal-weight cùng universe và market index total return. **Failure:** momentum reversal, crowding, turnover, survivorship. **Test:** dùng dữ liệu universe point-in-time, ngăn cổ phiếu không khả dụng lọt vào ranking.

### S14. Value + quality portfolio

**Cơ chế:** mua doanh nghiệp giá hợp lý, sinh lời trên vốn và chuyển lợi nhuận thành tiền. **Rule:** xếp hạng valuation và quality bằng BCTC đã công bố; ví dụ earnings yield (E/P) với lợi nhuận dương và ROIC/CFO quality cho doanh nghiệp phi tài chính; chuẩn hóa theo ngành; top nhóm, review quý. **Exit:** thesis hỏng, valuation không còn margin of safety, rủi ro nợ vượt policy. **Benchmark:** equal-weight, value-only, quality-only. **Failure:** value trap, stale BCTC, cyclicality, ngành không so sánh được. Không dùng cùng metric ROIC/EV cho ngân hàng mà không điều chỉnh.

### S15. Event-driven earnings / policy reaction

**Cơ chế:** surprise so với kỳ vọng có thể ảnh hưởng giá trong cửa sổ sau công bố. **Rule:** lấy timestamp công bố thật và consensus hợp lệ nếu có; signal surprise dương vượt ngưỡng đăng ký; entry ở thời điểm eligible sau công bố. **Exit:** horizon cố định, ví dụ 5 phiên. **Benchmark:** ngành và buy-and-hold cùng horizon; event study adjusted return. **Failure:** tin đã priced-in, announcement time sai, confounders, gap và không khớp. Không thay dữ liệu consensus thiếu bằng suy đoán.

### S16. Regime-filtered strategy ensemble

**Cơ chế:** trend và mean reversion có điều kiện hoạt động khác nhau. **Rule:** regime classifier chỉ dùng dữ liệu đã biết (ví dụ slope MA, breadth, realized volatility); trend regime kích hoạt S03/S04, balance kích hoạt S06/S08; unknown hoặc risk-off có thể không giao dịch. **Exit:** theo strategy con hoặc rule chuyển regime khóa trước. **Benchmark:** từng strategy đơn, static mixture; so sánh exposure/risk. **Failure:** phân loại regime sai/trễ, nhiều tham số, vote phụ thuộc. **Test:** ablation, OOS, stress, prospective paper; không triển khai nếu không đủ dữ liệu. Cash là vị thế hợp lệ.

## 3. Hướng nghiên cứu tiếp, không phải nội dung bắt buộc

- **Pairs trading / statistical arbitrage:** kiểm tra quan hệ spread và mean reversion, không coi correlation là cointegration. Mô hình hai phía long-short đòi hỏi quyền bán khống, borrowing, funding; không mặc định khả dụng ở Việt Nam. Có thể nghiên cứu relative strength long-only thay thế với quy tắc riêng.
- **ML/DL:** classification/regression của return/risk theo horizon; train trên dữ liệu point-in-time, tránh label overlap, leakage, hyperparameter selection và regime shift. Baseline đơn giản trước. AUC/accuracy cao không bảo đảm P&L sau chi phí. Không học ML để né hiểu cơ chế tài chính.
- **Options, futures, leverage:** payoff phi tuyến, margin, basis, funding và gap risk; cần chương trình riêng trước khi sử dụng. Không đưa vào giao dịch thật trong khóa nhập môn.

## 4. Formula book — bảng tra cứu công thức

Mỗi công thức có quy ước, đơn vị và điều kiện. Tỷ lệ dùng số thập phân khi tính; không trộn VND/nghìn VND hoặc tần suất ngày/tháng/năm.

| Nhóm | Công thức | Giải thích |
|---|---|---|
| Market | Spread = Ask−Bid | Chênh lệch chào bán/mua tốt nhất |
| Market | Midpoint=(Ask+Bid)/2 | Giá giữa, không nhất thiết khớp |
| Market | VWAP=Σ(P_i Q_i)/ΣQ_i | Giá trung bình trọng số; tổng Q>0 |
| Return | R=(P1−P0+D)/P0 | Tỷ suất gồm cổ tức trước phí |
| Return | V_T=V_0∏(1+r_t) | Ghép lãi, không dòng tiền ngoài |
| Return | Log return=ln(P1/P0) | P dương; cộng theo thời gian |
| Probability | P(A\|B)=P(A∩B)/P(B) | Xác suất điều kiện; P(B)>0 |
| Expectancy | E=pW−(1−p)L−c | W/L dương, 2 trạng thái, cùng cơ sở vốn |
| Expectancy | BE=(L+c)/(W+L) | Win rate hòa vốn, giả định cố định |
| Expectancy | Payoff=W/L | Mức thắng trung bình trên độ lớn lỗ |
| Statistics | Mean=Σx/n | Trung bình |
| Statistics | Sample variance=Σ(x−mean)^2/(n−1) | n>1; SD=căn variance |
| Statistics | Cov=Σ(x−mean_x)(y−mean_y)/(n−1) | Đồng biến động |
| Statistics | Correlation=Cov/(SD_x SD_y) | SD khác 0 |
| Statistics | Beta=Cov(asset,market)/Var(market) | Độ nhạy tuyến tính, benchmark nhất quán |
| Statistics | SE≈s/√n | Mẫu độc lập, phương sai hữu hạn |
| Indicator | SMA_N=ΣP/N | Trung bình N bar |
| Indicator | EMA_t=αP_t+(1−α)EMA_prev | α=2/(N+1), kiểm tra seed |
| Indicator | BB=M±kσ | M=SMA, SD cùng cửa sổ |
| Indicator | %B=(P−Lower)/(Upper−Lower) | Vị trí chuẩn hóa trong bands |
| Indicator | BandWidth=(Upper−Lower)/M | Nhân 100 nếu biểu diễn %, M khác 0 |
| Indicator | Z=(P−M)/σ | Độ lệch chuẩn, không phải xác suất |
| Indicator | POC=argmax_bin(volume) | Bin có volume cao nhất, quy tắc tie |
| Indicator | MACD=EMA_fast−EMA_slow | Chênh lệch hai EMA |
| Indicator | Signal=EMA(MACD); Hist=MACD−Signal | Xác minh loại MA nền tảng |
| Indicator | ROC=P_t/P_(t−N)−1 | Đổi giá trong N bar |
| Indicator | TR=max(H−L, abs(H−C_prev), abs(L−C_prev)) | Range gồm gap |
| Indicator | ATR=Wilder smoothing(TR) | Biến động giá tuyệt đối |
| Indicator | RSI=100−100/(1+RS) | RS=smoothed gains/losses |
| Macro | FV=PV(1+r)^n | Giá trị tương lai |
| Macro | PV=FV/(1+r)^n | Giá trị hiện tại |
| Macro | Real r=(1+nominal r)/(1+inflation)−1 | Lợi nhuận thực |
| Banking | NIM=NII/avg earning assets | Biên lãi ròng theo kỳ |
| Banking | NPL ratio=NPL/loans | Định nghĩa theo báo cáo |
| Accounting | Assets=Liabilities+Equity | Phương trình kế toán |
| Accounting | Gross profit=Revenue−COGS | Lãi gộp |
| Accounting | Margin=Profit/Revenue | Chỉ rõ loại profit |
| Accounting | CFO−Capex | FCF đơn giản, không đồng nhất FCFF |
| Accounting | CCC=DSO+DIO−DPO | Chu kỳ chuyển đổi tiền mặt |
| Accounting | ROE=NI/avg equity | NI và equity tương ứng |
| Accounting | ROIC=NOPAT/avg invested capital | NOPAT≈EBIT(1−tax) |
| Valuation | EPS=NI_common/weighted avg shares | Lợi nhuận mỗi CP |
| Valuation | P/E=Price/EPS; P/B=Price/BVPS | Multiple, mẫu số hợp lệ |
| Valuation | EV≈Market cap+Debt−Excess cash | Điều chỉnh khác nếu có |
| Valuation | Re=Rf+βERP | CAPM, giả định mô hình |
| Valuation | WACC=wE×Re+wD×Rd×(1−tax) | Market-value weights, tax shield |
| Valuation | FCFF=EBIT(1−tax)+D&A−Capex−ΔNWC | Operating cash flow cho vốn chung |
| Valuation | TV=FCFF_next/(WACC−g) | WACC>g, giả định ổn định |
| Valuation | DCF=ΣFCFF_t/(1+WACC)^t+TV/(1+WACC)^n | Giá trị hoạt động |
| Valuation | MOS=(Intrinsic−Price)/Intrinsic | Không phải upside; intrinsic>0 |
| Backtest | CAGR=(End/Start)^(1/years)−1 | Không dòng tiền ngoài, giá trị dương |
| Backtest | DD=V/Peak−1; MDD=max(1−V/Peak) | Drawdown âm; MDD độ lớn dương |
| Backtest | Recovery=d/(1−d) | d là drawdown dương, d<1 |
| Backtest | PF=Σwinning P&L/abs(Σlosing P&L) | P&L tiền, mẫu số khác 0 |
| Backtest | Sharpe=mean(R−Rf)/SD(R−Rf) | Cùng tần suất, SD khác 0 |
| Backtest | Sortino=mean(R−MAR)/downside SD | Quy ước downside như W18 |
| Portfolio | Weight=Position value/NAV | Theo market value hiện tại |
| Portfolio | R_p=Σw_i r_i | Weights đầu kỳ, không dòng tiền ngoài |
| Portfolio | Var_p=wᵀΣw | Covariance matrix, nhất quán kỳ |
| Risk | Planned risk≈Position×(stop distance%+cost%) | Không phải max loss |
| Risk | Q=floor(NAV×budget/risk per share) | Rounding lot, cash, caps |
| Risk | VaR_α=quantile_α(loss) | Horizon, phương pháp rõ |
| Risk | ES_α=mean tail loss theo quy ước | Không bảo đảm giới hạn lỗ |
| Scenario | E[R]=Σp_i r_i | Chỉ khi p có căn cứ, tổng p=1 |

## 5. Strategy research template — dùng trước khi chạy backtest

| Trường | Nội dung cần điền |
|---|---|
| Strategy ID / version | |
| Mechanism / hypothesis / counter-hypothesis | |
| Universe point-in-time / exclusions | |
| Data source, units, bar, timestamp, adjustment | |
| Feature formulas, parameters, warm-up | |
| Signal condition / earliest execution | |
| Entry / exit / timeout / unfilled handling | |
| Position sizing / cash / liquidity constraints | |
| Fees, tax, slippage, execution model | |
| Benchmark / metric chính / risk limits | |
| Train / validation / OOS / forward plan | |
| Trial registry / parameter ranges | |
| Falsification / REJECT / RETEST / PAPER-TEST | |
| Results / uncertainty / known limitations | |

**Tiêu chí nghiên cứu:** không chọn candidate chỉ vì CAGR cao; phải đối chiếu chi phí, drawdown, exposure, data quality, số mẫu, selection bias và tính ổn định ngoài mẫu. Không chuyển paper sang live chỉ vì một báo cáo đã PASS.


## 6. Forensic & liquidity overlays — bộ lọc bảo vệ vốn

Các overlay sau không phải chiến lược kiếm alpha độc lập, không phải tín hiệu phát hiện gian lận. Cần đánh giá out-of-sample, dữ liệu point-in-time và chi phí. Không áp ngưỡng tùy ý hoặc loại mã dựa trên dữ liệu tương lai.

| Overlay | Dữ liệu | Logic đánh giá | Failure mode |
|---|---|---|---|
| F01 Ownership concentration | Số CP, sở hữu chiến lược, float, as-of | Flag cấu trúc tập trung và giới hạn thanh khoản theo policy đã duyệt | Float ước tính sai, chủ sở hữu dài hạn hợp pháp |
| F02 Liquidity stress | Spread, traded value, depth nếu có, suspension | Mô phỏng khả năng thoát trong shock và giảm thanh khoản | OHLCV không đủ đo depth, giao dịch bất thường |
| F03 Earnings quality | CFO, net income, phải thu, tồn kho, thuyết minh | So sánh nhiều kỳ và ngành, yêu cầu human review | Mùa vụ/mở rộng hợp lý, số liệu kế toán khác ngành |
| F04 Collateral exposure | Tài sản bảo đảm và dư nợ nếu công khai, bảo lãnh | Stress giá trị thu hồi và nghĩa vụ đến hạn | Hợp đồng thiếu, nhầm nợ cổ đông với công ty |
| F05 Insider disclosure | Đăng ký/kết quả giao dịch, thời điểm công bố | Reconcile holdings, không coi đăng ký là đã bán | Giao dịch hợp pháp, thiếu cập nhật, trùng chủ thể |
| F06 Narrative divergence | Công bố gốc, financials, benchmark và giá | Event study + giải thích thay thế; research note | Tin trùng, causal inference yếu, priced-in |
| F07 Data integrity | Timestamp, corporate actions, source, status | Veto nếu dữ liệu đầu vào không hợp lệ | False block do provider outage; fallback có kiểm soát |

Đánh giá overlay: so sánh cùng universe/dữ liệu/chi phí giữa strategy baseline và strategy + overlay. Báo số lệnh bị chặn, opportunity cost, net return, drawdown, liquidity stress và độ phủ dữ liệu. Nếu phát hiện nhiều cảnh báo nhưng ít sự kiện xác minh, báo false alerts và UNKNOWN; không tối ưu để khớp các vụ việc đã biết rồi gọi là predictive.

## 7. Formula Book mở rộng — market intelligence

| Chỉ tiêu | Công thức | Điều kiện / giới hạn |
|---|---|---|
| Ownership % | Shares held / shares outstanding | Cùng loại CP, cùng ngày; không cộng trùng |
| Market capitalization | P × N | Last price không phải giá thanh lý toàn bộ |
| Float-adjusted capitalization | P × float shares | Phương pháp float rõ ràng, không phải liquidity guarantee |
| Share turnover | Period volume / float shares | Cùng cổ phiếu có thể giao dịch nhiều lần |
| Closing holdings | Opening + acquisitions − disposals ± corporate actions | Chỉ dùng giao dịch hoàn tất; trạng thái rõ |
| Gross proceeds | Σ(fill price × fill quantity) | Tiền từ giao dịch đã thực hiện, không dùng giá đỉnh thay fill |
| Realized P&L | Net proceeds − cost basis | Cơ sở giá vốn, thuế/phí và đơn vị rõ |
| Net wealth | Assets − liabilities | Tách pháp nhân; tiền vay có nghĩa vụ đối ứng |
| LTV thô | Outstanding loan / collateral value | Giá trị tham chiếu cùng ngày; hợp đồng có định nghĩa riêng |
| Collateral shortfall | max(0, outstanding debt − realized recovery) | Trước lãi/chi phí khác nếu chưa tính; không phải lỗ cuối cùng của lender |
| EPS minh họa | Earnings / share count | EPS công bố dùng bình quân gia quyền và điều chỉnh chuẩn mực |
| EV đơn giản | Market cap + financial debt − eligible cash | Có thể cần preferred equity, NCI và điều chỉnh |
| Reverse DCF (perpetuity) | g = r − FCF1/V | r>g; cùng loại FCF/V; giả định rất đơn giản |
| AR (market-adjusted) | Stock return − benchmark return | Giả định alpha 0, beta 1 |
| CAR | Σ abnormal returns | Khác compounded return; event window khóa trước |
| Precision | TP / (TP+FP) | Chỉ trên labels xác minh, UNKNOWN không ép negative |
| Recall | TP / (TP+FN) | Mẫu có sự kiện xác minh; thiếu nhãn gây sai lệch |
| Stress portfolio loss | Σ(weight × loss magnitude) | Kịch bản nhất quán, không phải dự báo |

## 8. Research guardrails — đọc thị trường như forensic analyst

Phân biệt cơ chế kinh tế với quy kết pháp lý. Không thiết kế, tối ưu hay mô phỏng thao túng giá, nguồn vốn để tạo giá, cách né công bố hoặc vay trên định giá sai lệch. Thay vào đó, thiết kế nghiên cứu về thiệt hại, độ tin cậy của nguồn, quyền lợi cổ đông thiểu số, thanh khoản và stress nợ. Mọi thông tin thiếu ghi UNKNOWN; không đặt lệnh từ research output. Các nguồn bổ sung S7–S18 nằm ở giáo trình chính. Case X chỉ là bài học phòng vệ.
