# QUANT INVESTMENT INTELLIGENCE ACADEMY 3.0
## Zero to Independent Investor — Giáo trình tự học từ số 0

**Phiên bản:** 3.0 | **Thời lượng:** 28 tuần, 6–8 giờ/tuần (mục tiêu 196 giờ) | **Ngôn ngữ:** Tiếng Việt, thuật ngữ tiếng Anh | **Thị trường thực hành:** Việt Nam

### Lời mở đầu

Bạn không cần biết lập trình, kế toán hay xác suất để bắt đầu. Giáo trình này xây từ cách một lệnh được khớp đến cách đánh giá một doanh nghiệp, rồi mới kiểm định chiến lược và thiết kế AI agents. Hãy học để hiểu cơ chế, không phải để thuộc công thức mua bán. Các ví dụ số trong sách đều giả lập, trừ khi được ghi rõ có nguồn. Không phải khuyến nghị giao dịch hoặc cam kết sinh lời.

Đây là bản giáo trình cốt lõi bao quát 28 tuần; không phải bách khoa toàn thư về mọi phương pháp đầu tư. Các công thức nâng cao được giới thiệu đúng mức cần thiết; các chủ đề phái sinh, tối ưu hóa nâng cao, ML/DL và kinh tế lượng chuyên sâu là nhánh học tiếp. Các quy định giao dịch Việt Nam và biểu phí phải đối chiếu nguồn chính thức theo ngày nghiên cứu; giáo trình không đóng đinh quy định thay đổi theo thời gian.

### Cách học mỗi tuần

- 90 phút: đọc lý thuyết, tự giải thích lại từng khái niệm.
- 90 phút: tính tay, dùng máy tính/Excel để kiểm tra.
- 120 phút: thực hành dữ liệu hoặc case giả lập, viết nhận định.
- 60 phút: đọc nguồn bổ trợ và phản biện.
- 60 phút: làm bài tập, correction log, ôn kiến thức cũ.

Tổng 7 giờ. Nếu chưa đạt, dùng tuần bổ sung thay vì bỏ qua. Không dùng AI giải hộ ở lượt đầu. Làm bài, sau đó đối chiếu đáp án trong `02_Dap_an_va_Workbook.md`. Mỗi milestone chấm 100 điểm: giải thích 20, toán học 25, ứng dụng 35, phản chứng/rủi ro 20. Đạt từ 80 điểm và sửa hết lỗi nghiêm trọng. FVG-01 được chuyển thành bài thực hành sau khi học nền tảng, không còn là rào cản để người mới bắt đầu.

### Ký hiệu đọc công thức

- `×` nhân; `/` chia; `Σ` tổng; `√` căn bậc hai; `^` lũy thừa; `ln` logarithm tự nhiên; `t` thời điểm hiện tại; `t−1` thời điểm trước.
- 7% = 0,07. Một mức tăng từ 5% lên 7% là 2 điểm phần trăm, không phải tăng 2% tương đối.
- Khi nhân số tiền với tỷ lệ, luôn đổi tỷ lệ về số thập phân. Giá 24.150 trong tài liệu nghĩa là 24.150 VND, không phải 24,15 VND.
- `NAV` là giá trị tài sản ròng; `P` là giá; `Q` là số lượng; `R` là tỷ suất sinh lời. `E[R]` là kỳ vọng toán học, không phải lời hứa.

### Bản đồ học tập

| Học phần | Tuần | Sản phẩm |
|---|---|---|
| I. Foundations | 1–4 | Sổ tay giao dịch và calculator expectancy |
| II. Indicators | 5–8 | Indicator notebook BB / VP / MACD |
| III. Macro | 9–12 | Macro causal map và research memo |
| IV. Forensic & valuation | 13–16 | Báo cáo tài chính và mô hình định giá |
| V. Quant | 17–20 | Strategy lab và báo cáo kiểm định |
| VI. Portfolio risk | 21–24 | Risk policy và investment committee memo |
| VII. AI systems | 25–28 | Data contract, research agents và capstone |

# HỌC PHẦN I — TỪ TIỀN ĐẾN THỊ TRƯỜNG

## W1. Tiền, cổ phiếu và cơ chế khớp lệnh

### 1. Bắt đầu từ quyền sở hữu

Cổ phiếu là một phần quyền sở hữu doanh nghiệp. Nếu công ty có 1 triệu cổ phiếu và bạn nắm 1.000 cổ phiếu, bạn có 0,1% số cổ phiếu đó (giả định cùng loại). Bạn có thể nhận cổ tức nếu được quyết định chi trả, hưởng lợi khi giá tăng và chịu lỗ khi giá giảm. Trái phiếu là nghĩa vụ nợ, khác với quyền sở hữu. Sơ cấp là nơi phát hành vốn; thứ cấp là nơi nhà đầu tư trao đổi chứng khoán với nhau. Mua cổ phiếu trên sàn thường là mua lại quyền sở hữu của người khác, không trực tiếp đưa toàn bộ tiền mua vào doanh nghiệp.

**Đầu tư** tìm lợi nhuận từ dòng tiền, giá trị và thay đổi định giá; **trading** khai thác biến động giá theo quy tắc và thời gian nhất định. Hai hướng có thể cùng dùng dữ liệu nhưng không nên trộn lý do mua dài hạn với stop của một giao dịch ngắn hạn.

### 2. Giá hình thành từ giao dịch

Sổ lệnh (order book) là tập hợp lệnh mua/bán chưa khớp. Bid là giá người mua chào; ask là giá người bán chào. Best bid cao nhất; best ask thấp nhất. Last price là giá khớp gần nhất; nó không phải giá được bảo đảm cho lần giao dịch sau. Spread = best ask − best bid; midpoint = (best ask + best bid)/2. Spread tương đối = spread/midpoint. Depth là số lượng chờ ở từng mức; liquidity là khả năng giao dịch đủ nhanh với chi phí/ảnh hưởng giá thấp. Volume là số lượng đã giao dịch, không phải depth đang chờ.

| Bid (VND) | KL mua | Ask (VND) | KL bán |
|---:|---:|---:|---:|
| 24.100 | 200 | 24.150 | 100 |
| 24.050 | 300 | 24.200 | 200 |
| 24.000 | 400 | 24.250 | 300 |

Spread = 50; midpoint = 24.125. Giả định khớp liên tục theo ưu tiên giá rồi thời gian, không có lệnh mới/hủy. Lệnh LO mua đặt mức tối đa; LO bán đặt mức tối thiểu. Lệnh có thể khớp ngay, khớp một phần hoặc chờ. Lệnh mua chủ động ăn ask từ thấp lên; lệnh bán chủ động ăn bid từ cao xuống. Lệnh thị trường ưu tiên khả năng khớp nhưng điều kiện xử lý phụ thuộc sàn/loại lệnh.

### 3. Công thức giá khớp thực tế

Giá trị = Σ(P_i × Q_i). VWAP thực thi = Σ(P_i × Q_i)/ΣQ_i. Đây là giá bình quân của các fills, khác giá cuối cùng và khác VWAP toàn thị trường.

Mua 500 CP LO 24.250: 100×24.150 + 200×24.200 + 200×24.250 = 12.105.000 VND; VWAP = 24.210. Mua 700 cùng giá: chỉ 600 khớp ngay, 100 chờ tại giá giới hạn nếu lệnh còn hiệu lực. Bán 400 LO 24.050: 200×24.100 + 200×24.050 = 9.630.000; VWAP = 24.075.

### 4. Tại sao giá tăng dù mỗi giao dịch có cả mua và bán?

Giao dịch luôn có hai phía; giá dịch chuyển khi lệnh chủ động tiêu thụ thanh khoản tại mức đang có hoặc lệnh chờ dịch chuyển. Không cần giả định số lượng người mua nhiều hơn số người bán. Một bên bán có thể bị ép giá xuống nếu cần thanh khoản nhanh; ngược lại bên mua có thể trả cao hơn. Không suy ra danh tính quỹ, gom hàng hay phân phối từ volume một mình.

**Thất bại thường gặp:** dùng last price để tính giá có thể mua ngay, bỏ qua partial fill, mặc định stop được khớp đúng giá. Khi sổ lệnh thay đổi, ví dụ trên không còn dự báo chắc chắn.

**Bài W1:** Ask 25.000 (100), 25.050 (200), 25.100 (300); bid tốt nhất 24.950. LO mua 450 tại 25.100. Tính fills, giá trị, VWAP và spread. Nếu mua 800 thì sao? Giải thích sự khác nhau giữa chart price và execution price.

## W2. Lợi nhuận, xác suất và expectancy

### 1. Vốn và tỷ suất sinh lời

Vốn đầu tư = giá mua × số lượng. Lãi/lỗ tiền = tiền bán − tiền mua − chi phí + dòng tiền nhận được. Tỷ suất đơn giản R = (P1 − P0 + D)/P0, trước chi phí; D là cổ tức tiền mặt trên một cổ phiếu. Ví dụ mua 20.000, bán 21.000, không cổ tức: R = 5%. Nếu phí quy đổi 0,35% vốn mua, net return = 4,65%.

NAV = tổng tiền mặt + giá trị tài sản − nghĩa vụ nợ. Một cổ phiếu tăng 10% không có nghĩa NAV tăng 10% nếu chỉ chiếm một phần danh mục. Lãi/lỗ chưa thực hiện là thay đổi theo giá thị trường; thực hiện khi thoát vị thế. Cần tính cả cổ tức, điều chỉnh và chi phí.

### 2. Xác suất không phải sự chắc chắn

Xác suất p từ 0 đến 1; 40% = 0,4. Tần suất lịch sử = số lần xảy ra/số lần quan sát. Không được đánh đồng tần suất hữu hạn với xác suất tương lai đã biết. Conditional probability P(A|B) = P(A và B)/P(B), nếu P(B)>0. Ví dụ trong 20 lần có breakout, 12 lần tăng sau 5 phiên: tần suất điều kiện là 60%; chưa đủ chứng minh khả năng lặp lại.

### 3. Expectancy: cân trung bình của cả thắng lẫn thua

Nếu mọi giao dịch hoặc thắng hoặc thua: `E = p×W − (1−p)×L − c`.

- p: win rate; W: lợi nhuận trung bình khi thắng (số dương); L: độ lớn khoản lỗ trung bình (số dương); c: chi phí trung bình quy về vốn ban đầu.
- Nếu có giao dịch hòa vốn, thêm xác suất của nhóm đó; dùng tổng xác suất từng nhóm nhân kết quả, không ép loss rate = 1−win rate.
- Nếu chi phí đã nằm trong net win/loss, không trừ lần thứ hai.

Ví dụ 100 lệnh bằng vốn: 40 thắng +7%, 60 thua −4,5%. Gross = 0,4×7% − 0,6×4,5% = +0,1%. Net = +0,1% − 0,35% = −0,25% mỗi lệnh. Đây là trung bình số học trên giao dịch, không phải CAGR hay đường vốn ghép lãi.

Payoff ratio = W/L = 7/4,5 = 1,56. Break-even win rate = (L+c)/(W+L) = (4,5+0,35)/(7+4,5) = 42,17%. Nếu chi phí 0, tỷ lệ hòa vốn là L/(W+L). Thắng 70%, lãi 1%, thua 30%, lỗ 5% => −0,8% trước phí. Một win rate đẹp vẫn có thể là chiến lược tệ.

### 4. Position risk

Position weight = giá trị vị thế/NAV. Planned loss ≈ giá trị vị thế × (khoảng stop + chi phí quy đổi). Ví dụ NAV 100 triệu, vị thế 20 triệu, stop 5%, chi phí 0,35%: mất 1,07 triệu = 1,07% NAV. Nếu khớp ở −7%: 1,47 triệu = 1,47% NAV. Stop là quy tắc thoát, không bảo hiểm mức lỗ. Thị trường thiếu thanh khoản có thể khiến lỗ lớn hơn.

Nếu p thua = 60% và các kết quả độc lập cùng phân phối, xác suất 5 lệnh cụ thể liên tiếp đều thua = 0,6^5 = 7,776%; không phải xác suất gặp chuỗi 5 thua ở bất cứ đâu trong 100 lệnh. Trong thực tế lệnh có thể tương quan theo regime, làm giả định độc lập sai.

**Bài W2:** Win rate 45%, W=6%, L=4%, c=0,4%; tính gross/net/break-even. NAV 80 triệu, vị thế 12 triệu, stop 6%, chi phí 0,4%; tính lỗ NAV. Giải thích tại sao tăng win rate không tự động là cải thiện.

## W3. Toán thống kê cho người chưa học thống kê

### 1. Returns và compounding

Simple return `r_t = P_t/P_(t−1) − 1` khi không có cổ tức/điều chỉnh khác; log return `g_t = ln(P_t/P_(t−1))`. Log returns cộng được theo thời gian; simple returns ghép bằng tích. `V_T = V_0 × ∏(1+r_t)`. Tăng 20% rồi giảm 20%: 100→120→96, lỗ 4%. Giảm 50% cần tăng 100% mới trở về ban đầu. Recovery return = d/(1−d), với d là tỷ lệ drawdown dương.

### 2. Mean, median, variance, volatility

Mean = Σx/n, trả lời trung bình mỗi quan sát. Median là giá trị giữa sau sắp xếp; ít bị cực trị ảnh hưởng hơn. Dãy lợi nhuận −2%, 1%, 4% có mean 1%. Sai lệch so với mean: −3, 0, +3 điểm %. Population variance = Σ(x−mean)^2/n = 6 (điểm %)^2; population SD = √6 ≈ 2,45 điểm %. Sample variance dùng n−1 = 9; sample SD = 3 điểm %. Dùng sample SD khi ước lượng từ mẫu, phải ghi quy ước.

Volatility thường là độ lệch chuẩn của returns, không phải giá tuyệt đối. Annualized volatility ≈ SD_daily × √N nếu giả định phù hợp (N số phiên/năm, xác định theo dữ liệu). Không mặc định biến động độc lập hoặc phân phối chuẩn; biến động có thể tập trung thành cụm và có đuôi dày.

### 3. Covariance, correlation, beta

Covariance mẫu = Σ[(x_i−x̄)(y_i−ȳ)]/(n−1), đo xu hướng cùng biến động. Correlation ρ = Cov(x,y)/(σx σy), nằm giữa −1 và +1 nếu hai SD khác 0. ρ=0 không loại trừ quan hệ phi tuyến; tương quan không chứng minh nhân quả. Beta = Cov(R_asset,R_market)/Var(R_market), đo độ nhạy tuyến tính ước lượng với benchmark trong một cửa sổ.

### 4. Mẫu và sai số

Standard error của mean ≈ s/√n khi quan sát độc lập và phương sai hữu hạn. Khoảng tin cậy gần đúng 95% = mean ± 1,96×SE với mẫu lớn và điều kiện phù hợp; mẫu nhỏ dùng t-distribution theo giả định. Chuỗi giao dịch chồng lấp hoặc phụ thuộc thời gian không thỏa mãn độc lập; cần block bootstrap hoặc phương pháp phù hợp ở W18.

**Bài W3:** returns −4%, 0%, +4%. Tính mean, sample SD, tổng return ghép lãi. Nếu cổ phiếu giảm 25%, phải tăng bao nhiêu để hòa vốn? Giải thích vì sao volatility không chỉ đo lỗ.

## W4. Thị trường Việt Nam, quy tắc và chi phí thực thi

### 1. Chu kỳ giao dịch

Quy trình: quyết định → gửi lệnh qua broker → kiểm tra điều kiện → khớp toàn phần/một phần → xác nhận giao dịch → bù trừ/thanh toán → cập nhật tiền/chứng khoán khả dụng. Trade date khác settlement date. ATO/ATC là khớp định kỳ ở thời điểm mở/đóng cửa tùy sàn; cơ chế xác định giá khớp khác với khớp liên tục. Phiên nghỉ trưa, bước giá, lô giao dịch, giá trần/sàn, loại lệnh, hạn mức và chu kỳ thanh toán ảnh hưởng trực tiếp đến khả năng thực thi.

Không sử dụng một bảng quy định bất biến cho cả lịch sử. Khi mô phỏng Việt Nam phải lưu ngày hiệu lực, sàn, loại chứng khoán, lịch nghỉ, quy định settlement và quyền bán. Tra cứu HOSE, HNX, VNX, VSDC, UBCKNN và biểu phí công ty chứng khoán tại thời điểm áp dụng. Không giả định có thể mua và bán cùng ngày hoặc bán khống chỉ vì backtest cho phép.

### 2. Chi phí

Explicit costs: phí môi giới, thuế, phí liên quan theo quy định. Implicit costs: spread, slippage, market impact, opportunity cost do lệnh không khớp. Slippage signed cho lệnh mua = (fill−reference)/reference; lệnh bán = (reference−fill)/reference. Reference phải xác định trước (midpoint, signal price...). Nếu slippage đã gồm spread, không cộng spread lần hai.

Ví dụ mua 500×24.210, bán 500×24.500, tổng chi phí giả định 0,35% vốn mua: gross = 145.000 VND; phí = 42.367,5 VND; net = 102.632,5 VND. Không dùng tỷ lệ minh họa này như biểu phí thật. Participation rate = khối lượng lệnh/khối lượng giao dịch trong khoảng thực thi; chỉ là thước đo thanh khoản, không bảo đảm khớp.

### 3. Corporate actions

Chia tách, cổ tức, quyền mua, phát hành thêm làm dữ liệu giá/số lượng thay đổi. Tách dữ liệu raw để mô phỏng giá thực thi và adjusted/total return để tính returns tùy mục đích. Không dùng adjusted price trực tiếp làm giá khớp lịch sử nếu chưa chuyển đổi. Kiểm tra ngày công bố, ngày không hưởng quyền, ngày hiệu lực và khả năng biết thông tin tại thời điểm giao dịch.

**Bài W4:** mua 1.000 CP giá 20.000, bán bình quân 20.500, tổng chi phí giả lập 0,4% vốn mua. Tính gross/net. Liệt kê ba dữ liệu phải có để mô phỏng lệnh thoát ở một phiên giảm sàn. **Milestone I:** thực hiện lại A/B của FVG-01 với số mới; không còn nhầm bid/ask, dấu expectancy, NAV risk.

# HỌC PHẦN II — BÓC TÁCH CHỈ BÁO KỸ THUẬT

## W5. Nến, trend, SMA, EMA và dữ liệu đầu vào

### 1. Đọc một bar từ số 0

OHLCV = Open, High, Low, Close, Volume. Một bar 30 phút tóm tắt tất cả giao dịch trong 30 phút; không biết chính xác thứ tự high và low chỉ từ OHLCV. Thân nến = |Close−Open|; range = High−Low. Một nến xanh không chứng minh tổ chức mua; màu nến chỉ biểu thị quan hệ open/close theo quy ước. Bar chưa đóng có thể thay đổi; tính indicator trên bar chưa đóng phải đánh dấu provisional. Khung 3 giờ phải có quy tắc phiên/giờ nghỉ rõ, không tự chia từ UTC.

### 2. Moving average

SMA_N = (P_t + P_(t−1) + ... + P_(t−N+1))/N. SMA 3 của 10, 11, 12 = 11. Khi có giá 13, bỏ 10, thêm 13: SMA = 12. SMA làm mượt nhưng phản ứng trễ.

EMA_N,t = αP_t + (1−α)EMA_N,t−1, α=2/(N+1). N=5 => α=1/3; N=10 => α=2/11≈0,1818; N=8 => α=2/9≈0,2222. Giá mới có trọng số α, phần còn lại là thông tin quá khứ. Nếu EMA5 trước=100, giá mới=106: EMA5 mới=102. Nếu EMA10 trước=100, giá mới=106: EMA10 mới≈101,091. N nhỏ nhạy hơn nhưng nhiễu hơn. Giá trị khởi tạo có thể là SMA hoặc giá đầu tiên; phải có warm-up và đối chiếu nền tảng.

### 3. Trend và momentum không giống nhau

Trend là hướng biến động có tính bền trong một cửa sổ; momentum thường đo độ thay đổi giá trong một thời hạn. Rate of Change ROC_N = P_t/P_(t−N)−1. Giá có thể tăng nhưng momentum yếu đi; không nhất thiết đảo chiều. Support/resistance là vùng phản ứng được định nghĩa qua quy tắc; không phải bức tường đảm bảo giữ giá. Trend following và mean reversion là hai giả thuyết, không phải định luật.

**Chiến lược minh họa:** SMA nhanh > SMA chậm = bộ lọc trend; crossover từ dưới lên = sự kiện khác với trạng thái trên. Cần dữ liệu ngoài mẫu, chi phí và entry sau thời điểm signal. **Bài W5:** chuỗi giá 20, 22, 24, 23; tính SMA3 tại bar 3 và 4; EMA3 bắt đầu từ 20, tính từng bước. Giải thích vì sao smoothing gây lag.

## W6. Bollinger Bands — độ lệch, không phải lời tiên tri

### 1. Công thức và trực giác

BB cơ bản gồm trung tâm M = SMA_N, upper U = M+kσ, lower L = M−kσ; σ là độ lệch chuẩn giá trong cùng cửa sổ, k là hệ số. Cấu hình 20,2 thường gặp. Tính theo population hay sample SD cần khớp nền tảng. Ví dụ đơn giản 5 giá 98,99,100,101,102: M=100; population σ=√2≈1,4142; với k=2, U≈102,8284, L≈97,1716.

%B = (P−L)/(U−L); trên upper => >1, dưới lower => <0. BandWidth = (U−L)/M, thường nhân 100 nếu hiển thị %. Nếu giá=102 trong ví dụ, %B≈0,8536; BandWidth≈5,657%. Không tính nếu mẫu số 0. Z-score giá = (P−M)/σ, có quan hệ %B = (z+k)/(2k). BB không phải khoảng tin cậy dự báo; giá có autocorrelation, mean động, volatility thay đổi và không nhất thiết chuẩn.

### 2. Ý nghĩa hình ảnh

```
Upper band     /------------------\
Price       __/  /\/\___/\/\__    \__
Middle band  ------------------------
Lower band    \______________________/
```
Sơ đồ minh họa, không phải dữ liệu thật. Squeeze: BandWidth nhỏ tương đối so với lịch sử; expansion: bands mở rộng. Band walk: giá có thể đi sát upper hoặc lower lâu trong trend. Chạm band chỉ mô tả vị trí, không tự là tín hiệu. Quy tắc gốc của John Bollinger cũng nhấn mạnh điều này [S1].

### 3. Hai giả thuyết trái chiều

- Mean reversion: trong regime đi ngang đã định nghĩa trước, giá xuyên lower rồi đóng trở lại trong band; giả thuyết giá hồi về middle. Entry bar kế tiếp, exit middle/timeout, stop theo rủi ro. Thất bại nếu bắt đầu xu hướng giảm.
- Squeeze breakout: BandWidth nằm dưới percentile lịch sử định trước, sau đó đóng trên upper; giả thuyết expansion tiếp tục. Entry bar sau, exit theo trailing/timeout. Thất bại khi false breakout và chi phí tăng.

Không lấy kết quả đẹp nhất sau hàng trăm thử nghiệm rồi gọi đó là bằng chứng. BandWidth percentile phải tính chỉ từ lịch sử đến thời điểm signal.

**Bài W6:** giá 9,10,11,12,13; N=5, k=2, population SD. Tính M/U/L/%B/BandWidth tại giá 13. Giải thích khác biệt giữa squeeze và bullish signal. Vẽ hai tình huống band walk và mean reversion.

## W7. Volume Profile — thị trường đã giao dịch ở đâu?

### 1. Volume theo thời gian và theo giá

Volume thông thường: mỗi bar giao dịch bao nhiêu CP. Volume Profile: mỗi vùng giá được giao dịch bao nhiêu CP trong một khoảng thời gian. Nếu có dữ liệu tick, gán từng giao dịch theo price bin; nếu chỉ có OHLCV khung thấp, nền tảng phải dùng thuật toán phân bổ gần đúng. Hai profile có thể khác nhau vì bin, phiên, nguồn dữ liệu và thuật toán. TradingView mô tả phương pháp dựa trên dữ liệu khung thấp và quy tắc Value Area [S2].

| Giá | Volume (CP) | Profile minh họa |
|---:|---:|---|
| 23.900 | 100 | ██ |
| 24.000 | 200 | ████ |
| 24.100 | 500 | ██████████ |
| 24.200 | 300 | ██████ |
| 24.300 | 100 | ██ |

Tổng volume=1.200. POC (Point of Control) là bin có volume lớn nhất: 24.100. HVN/LVN là vùng volume cao/thấp tương đối theo quy tắc chọn. Value Area là vùng chứa mục tiêu tỷ trọng volume (thường 70%, tùy cấu hình); VAH/VAL là biên trên/dưới. Ví dụ phương pháp minh họa: bắt đầu POC 500, thêm vùng kề có volume lớn hơn (300 ở 24.200), tổng 800 < 840, thêm 200 ở 24.000, tổng 1.000. VAH=24.200, VAL=24.000. Đây là cách minh họa cho bins rời rạc; thuật toán thực tế có tie-breaking và quy tắc dừng khác nhau, có thể cho vùng khác.

VWAP toàn bộ dữ liệu = Σ(price×volume)/Σvolume. Ví dụ trên = 28.930.000/1.200 ≈ 24.108,33 VND. POC không phải VWAP: POC là mode của histogram; VWAP là trung bình trọng số. Giá hiện tại 23.900 dưới POC 24.100 không tự có nghĩa giá còn dư địa chắc chắn tăng 200 VND. POC chỉ phản ánh giao dịch quá khứ.

### 2. Auction market theory và giới hạn

Acceptance: thị trường giao dịch nhiều quanh vùng giá; rejection: thị trường rời vùng giá nhanh theo định nghĩa thời gian/volume. Đây là mô tả hành vi, không biết động cơ từng người. Volume Profile khác Market Profile/TPO (thời gian/period occupancy) và order book (lệnh chờ); không được gọi up/down volume suy ra từ nến là aggressor buy/sell volume nếu nguồn không cung cấp phía giao dịch.

### 3. Chiến lược minh họa

- Value-area rotation: trong balance regime, giá vượt VAL rồi quay vào vùng giá trị; giả thuyết hướng về POC. Cần exit/stop; POC được đóng băng trước signal.
- Value-area breakout: giá đóng trên VAH và giữ được vùng theo số bar đã định; giả thuyết tiếp diễn. False breakout, profile cũ không còn phù hợp và liquidity gaps là rủi ro.

**Bài W7:** giá 100,101,102,103,104; volume 100,300,500,200,100. Tính POC, VWAP, VA minh họa 70% bằng phương pháp trên. Thay bins xem kết quả đổi thế nào. Giải thích vì sao POC không phải giá mục tiêu.

## W8. MACD (5,10,8) — điều gì thực sự cắt lên?

### 1. Tách từng đường

Theo cấu hình EMA chuẩn: `MACD_t = EMA_fast(P)_t − EMA_slow(P)_t`. `Signal_t = EMA_signal(MACD)_t`. `Histogram_t = MACD_t − Signal_t`.

Với 5,10,8: alpha fast=2/6=0,3333; slow=2/11≈0,1818; signal=2/9≈0,2222. Giá trị MACD có đơn vị giá, không phải phần trăm; không so sánh trực tiếp giữa mã giá 10.000 và 100.000 mà không chuẩn hóa. Một số phần mềm cho phép SMA hoặc biến thể MACD; kiểm tra công thức và tham số thật [S3].

Ví dụ giá trước: EMA5=100, EMA10=100, signal trước=0. Giá mới 106 → EMA5=102, EMA10≈101,0909; MACD≈0,9091; Signal≈0,2020; histogram≈0,7071. Bar tiếp giá 106 → EMA5≈103,3333; EMA10≈101,9835; MACD≈1,3499; signal≈0,4571; histogram≈0,8928. Histogram dương nghĩa MACD trên signal, không chứng minh giá sẽ tăng.

### 2. Crossover, zero line, divergence

Bullish crossover là `MACD_(t−1) <= Signal_(t−1)` và `MACD_t > Signal_t`. Crossover zero khác crossover signal. MACD>0 nghĩa EMA nhanh cao hơn EMA chậm. Histogram có thể giảm nhưng vẫn dương: khoảng cách giữa MACD và signal đang thu hẹp. Divergence giá tạo đỉnh cao hơn còn indicator tạo đỉnh thấp hơn là quan sát; cần định nghĩa pivot không nhìn trước. Crossover trong sideways dễ whipsaw. MACD 5,10,8 nhạy hơn 12,26,9 ở fast/slow, nhưng độ trễ toàn hệ phụ thuộc cả ba tham số và dữ liệu.

### 3. Kết hợp BB + VP + MACD

Giả thuyết breakout: đóng cửa trên upper BB, MACD cắt signal từ dưới lên, close trên POC của 20 phiên hoàn thành trước ngày signal. Đóng bar T, vào sớm nhất T+1 nếu được khớp; thoát sau 10 phiên hoặc theo rule cố định và quy định settlement. Đây là ví dụ nghiên cứu, không phải khuyến nghị.

Giả thuyết khác phù hợp trực giác của bạn: trong trend tăng, close ở trong band và dưới upper, MACD crossover, close đang dưới POC cũ. Kiểm tra liệu POC có thực sự là vùng hồi giá có giá trị dự báo. Không trộn hypothesis breakout và pullback trong cùng backtest mà không ghi nhãn. Hai mẫu dùng BB/MACD đều dựa trên giá, VP thêm volume nhưng không mặc định độc lập. Ablation: so sánh BB, MACD, VP đơn lẻ; cặp; cả ba; đánh giá cùng universe, thời điểm, chi phí, OOS và số mẫu.

**Bài W8:** EMA5 trước=50, EMA10 trước=50, signal trước=0, giá mới=53. Tính ba đường. Nêu điều kiện crossover với bar trước và cách kiểm tra giá trị bổ sung MACD. **Milestone II:** tự dựng notebook 3 indicator, đối chiếu nền tảng (warm-up, source, SD, bins, bar), ghi ba failure modes.

# HỌC PHẦN III — HIỂU ĐƯỜNG ĐI CỦA TIỀN

## W9. Lãi suất, lạm phát và tiền có giá trị theo thời gian

### 1. Tại sao tiền hôm nay khác tiền ngày mai?

Lãi suất là giá của việc sử dụng tiền trong một khoảng thời gian. Người cho vay từ bỏ thanh khoản và chịu rủi ro, người đi vay trả chi phí vốn. Lãi đơn: FV=PV(1+rn); lãi kép: FV=PV(1+r)^n; PV=FV/(1+r)^n. PV là giá trị hiện tại, FV là giá trị tương lai, r là lãi suất mỗi kỳ, n là số kỳ. 100 triệu gửi với lãi kép 8%/năm trong 2 năm thành 116,64 triệu; 116,64 triệu sau 2 năm chiết khấu 8% về hiện tại là 100 triệu.

Lạm phát là tốc độ tăng mức giá chung theo chỉ số đo lường; không phải mọi mặt hàng tăng như nhau. Real return = (1+nominal return)/(1+inflation)−1. Danh nghĩa 8%, lạm phát 4% => thực khoảng 3,85%, không chính xác bằng 4% (đó là xấp xỉ).

### 2. Ngân hàng trung ương và transmission

Policy rate, nghiệp vụ thị trường mở, dự trữ và các công cụ khác ảnh hưởng điều kiện tiền tệ; không phải một nút bấm điều khiển tất cả lãi suất. Chuỗi phân tích: công cụ chính sách → thanh khoản liên ngân hàng/kỳ vọng → chi phí huy động → lãi vay và cung tín dụng → nhu cầu/đầu tư → lợi nhuận và định giá. Mỗi mũi tên có độ trễ và có thể bị đứt (ví dụ ngân hàng không muốn cho vay hoặc doanh nghiệp không muốn vay).

Yield curve biểu thị lợi suất theo kỳ hạn; lợi suất dài hạn gồm kỳ vọng lãi suất tương lai và term premium, cùng các phần bù khác tùy tài sản. Giá trái phiếu cố định = Σ(C_t/(1+y)^t)+F/(1+y)^n với C coupon và F mệnh giá; tăng y làm giá hiện tại giảm nếu dòng tiền không đổi. Trái phiếu 1 năm trả 108 cuối năm, y=8% => giá 100; y=10% => 98,18. Không mặc định cổ phiếu luôn giảm khi lãi suất tăng: tăng trưởng kỳ vọng có thể bù trừ discount rate.

**Bài W9:** 50 triệu, lãi kép 6% trong 3 năm; tính FV và real return một năm nếu lạm phát 4%. Vẽ transmission map và nêu hai điểm có thể đứt.

## W10. Tín dụng, ngân hàng và chu kỳ nợ

### 1. Bảng cân đối ngân hàng

Ngân hàng là trung gian tài chính và tạo tiền gửi thông qua cho vay trong các ràng buộc về vốn, thanh khoản, quản lý và nhu cầu tín dụng. Ví dụ đơn giản: ngân hàng cấp khoản vay 100, ghi tăng tài sản khoản vay 100 và tăng nợ phải trả tiền gửi 100. Khi khách chuyển tiền sang ngân hàng khác, ngân hàng cần thanh toán liên ngân hàng; không thể mở rộng vô hạn. Khi trả gốc từ tiền gửi, khoản vay và tiền gửi giảm trong ví dụ đơn giản.

Assets = Liabilities + Equity. Bank có khoản vay 900, tiền và tài sản khác 100, tiền gửi/nợ 920, vốn 80. Tỷ lệ vốn/tài sản đơn giản 8%; không đồng nghĩa CAR theo tài sản có trọng số rủi ro. NIM = net interest income/average interest-earning assets. Ví dụ thu lãi 80, trả lãi 45, tài sản sinh lãi trung bình 900 => NIM 3,89%. NPL ratio = dư nợ xấu/tổng dư nợ theo định nghĩa báo cáo. Coverage = dự phòng liên quan/nợ xấu (phải kiểm tra mẫu số từng nguồn).

### 2. Chu kỳ và rủi ro

Tín dụng tăng có thể kích cầu; tài sản tăng giá có thể cải thiện collateral; vay thêm có thể khuếch đại chu kỳ. Khi dòng tiền yếu, tái cấp vốn đắt và tài sản đảm bảo giảm, vòng lặp có thể đảo chiều. Maturity mismatch là kỳ hạn tài sản và nguồn vốn lệch nhau. Liquidity risk là không có tiền thanh toán đúng lúc; solvency risk là giá trị tài sản không đủ bù nghĩa vụ. Hai loại có thể liên quan nhưng không đồng nhất.

Debt service gồm gốc/lãi đến hạn. Debt/EBITDA là proxy đòn bẩy doanh nghiệp phi tài chính; EBITDA không phải tiền mặt. Interest coverage = EBIT/interest expense (nếu mẫu số dương). Một doanh nghiệp EBIT 60, lãi vay 20 => coverage 3×; nếu EBIT còn 30 và lãi 25 => 1,2×. Không kết luận mất khả năng trả nợ từ một tỷ số đơn lẻ.

**Bài W10:** ngân hàng thu lãi 100, trả 60, tài sản sinh lãi bình quân 1.000. Tính NIM. Doanh nghiệp có EBIT 80, lãi vay 20; nếu EBIT giảm 25% và lãi tăng 50%, coverage mới là bao nhiêu? Nêu ai hưởng lợi/thiệt khi chi phí vốn tăng.

## W11. Tỷ giá, dòng vốn và chu kỳ liên thị trường

FX USD/VND 25.000 nghĩa là một USD đổi 25.000 VND. USD/VND từ 25.000 lên 26.000 => USD tăng 4% tính bằng VND. Công ty nhập hàng 100.000 USD, không phòng hộ, chi phí VND tăng từ 2,5 lên 2,6 tỷ; nếu cũng có doanh thu USD hoặc hedge, mức exposure ròng khác. Không suy ra mọi doanh nghiệp xuất khẩu đều hưởng lợi: input nhập khẩu, nợ ngoại tệ và giá bán phải được tính.

Capital flow là tiền di chuyển giữa tài sản/khu vực. Foreign net flow = foreign buy value − foreign sell value, trong phạm vi nguồn báo cáo. ETF có thể tạo/rút chứng chỉ quỹ; dòng tiền vào ETF không đồng nghĩa toàn bộ tiền lập tức mua một mã. Phải xem cơ chế creation/redemption, danh mục, lịch tái cân bằng và giao dịch thực tế. Không gọi volume lớn là dòng tiền ròng vào cổ phiếu: mỗi giao dịch có bên mua và bán; net flow chỉ có nghĩa với nhóm nhà đầu tư đã định danh.

Cross-asset map: lãi suất Mỹ → USD/yield/chi phí vốn toàn cầu → điều kiện dòng vốn và FX tại Việt Nam → doanh thu/chi phí doanh nghiệp. Giá dầu cao có thể tăng doanh thu nhà sản xuất nhưng gây chi phí cho người tiêu thụ, hiệu ứng phụ thuộc hợp đồng, tồn kho và độ trễ. Không dùng mối tương quan một giai đoạn làm quan hệ nhân quả chắc chắn.

**Bài W11:** khoản phải trả USD 200.000, khoản phải thu USD 80.000, cùng kỳ hạn và không hedge. USD/VND tăng 1.000. Tính tác động VND lên vị thế tiền tệ ròng (giả định các yếu tố khác giữ nguyên). Viết ba kênh tác động dầu tăng lên doanh nghiệp Việt Nam.

## W12. Chính sách, thông tin, incentives và priced-in

### 1. Tin tức không đồng nghĩa alpha

Tin tức có thể là công bố, tin đồn, diễn giải, hoặc quảng bá. Giá phản ứng với sự khác biệt giữa thông tin mới và kỳ vọng trước đó; tin tốt nhưng thấp hơn kỳ vọng vẫn có thể đi cùng giá giảm. Priced-in là giả thuyết thị trường đã phản ánh một phần kỳ vọng, không thể quan sát trực tiếp. Surprise = actual − expected nếu có số kỳ vọng đo được. Ví dụ dự báo lợi nhuận tăng 30%, thực tế tăng 15%; lợi nhuận tăng nhưng surprise −15 điểm phần trăm.

### 2. Theo dấu lợi ích nhưng không tạo thuyết âm mưu

Với một chính sách hỗ trợ tín dụng, lập bảng: bên liên quan (người vay, ngân hàng, nhà đầu tư, người gửi tiền...), cơ chế hưởng lợi/chịu chi phí, bằng chứng cần có, rủi ro và phản chứng. Người hưởng lợi không tự động là người thiết kế chính sách hoặc thao túng tin tức. Phân biệt văn bản đã ban hành, đề xuất, ngày hiệu lực, thực thi và dữ liệu phản hồi. Đánh giá tác động chính sách trung lập, không suy đoán bí mật.

Event study đơn giản: abnormal return AR_t = R_stock,t − R_benchmark,t (mô hình điều chỉnh theo thị trường đơn giản); CAR = ΣAR_t trong cửa sổ sự kiện. Ví dụ cổ phiếu +3%, benchmark +1% => AR +2 điểm %. Không kết luận nguyên nhân: có thể đồng thời có BCTC, ngành tăng, thị trường đã phản ứng trước. Xác định thời điểm công bố có thể biết, cửa sổ và benchmark trước nghiên cứu.

**Bài W12:** tin lợi nhuận được công bố sau phiên T; T+1 cổ phiếu +4%, ngành +2,5%. Tính AR đơn giản. Nêu hai giả thuyết thay thế, hai nguồn chính thức cần đối chiếu và dữ kiện bác bỏ thesis. **Milestone III:** macro dossier gồm causal map, stakeholder map, fact/inference/hypothesis/unknown và phản chứng.

# HỌC PHẦN IV — ĐỌC DOANH NGHIỆP TRƯỚC KHI ĐỊNH GIÁ

## W13. Kế toán từ số 0: ba báo cáo nối với nhau

### 1. Ba câu hỏi khác nhau

Balance Sheet: doanh nghiệp sở hữu gì, nợ gì tại một thời điểm? Income Statement: kỳ này kiếm được bao nhiêu lợi nhuận theo nguyên tắc kế toán? Cash Flow Statement: tiền thực sự đi đâu trong kỳ? Assets = Liabilities + Equity. Revenue là doanh thu được ghi nhận; expense là chi phí được ghi nhận. Profit không phải số dư tiền mặt.

Ví dụ đơn giản (triệu VND): vốn ban đầu tiền 100. Mua hàng bằng tiền 40: tiền 60, tồn kho 40, vốn 100. Bán toàn bộ hàng giá 70, khách chưa trả: phải thu 70, tồn kho 0, tiền 60, tài sản 130, vốn 130; doanh thu 70, giá vốn 40, lãi 30 (bỏ qua thuế/chi phí khác). CFO kỳ này −40 vì chi tiền hàng và chưa thu khách. Khi khách trả 70, tiền thành 130, phải thu 0; không ghi nhận doanh thu lần thứ hai.

Gross profit = revenue−COGS. EBIT ≈ lợi nhuận hoạt động trước lãi vay/thuế theo định nghĩa nhất quán. EBITDA = EBIT + depreciation + amortization (cần hòa giải nếu công ty dùng adjusted EBITDA). Net income là lợi nhuận sau chi phí/thuế theo báo cáo. CFO/CFI/CFF lần lượt là dòng tiền hoạt động/đầu tư/tài chính. Cash end = cash beginning + CFO + CFI + CFF + FX/điều chỉnh nếu có. Depreciation là phân bổ chi phí tài sản, không nhất thiết dòng tiền kỳ hiện tại.

**Bài W13:** bán hàng 120, giá vốn 75, chi phí hoạt động 20, lãi vay 5, thuế 4. Tính gross profit, EBIT, lợi nhuận ròng (giả định không khoản khác). Nếu toàn bộ doanh thu bán chịu, không được kết luận gì về CFO nếu thiếu dữ liệu thanh toán chi phí?

## W14. Forensic finance: lợi nhuận có chuyển thành tiền?

Working capital hoạt động có thể đo bằng receivables + inventory − operating payables (định nghĩa đơn giản; loại tiền mặt/nợ tài chính). DSO ≈ average receivables/revenue×số ngày (tốt hơn dùng doanh thu bán chịu nếu có); DIO ≈ avg inventory/COGS×số ngày; DPO ≈ avg trade payables/purchases×số ngày, thường dùng COGS làm proxy và ghi rõ. Cash conversion cycle = DSO+DIO−DPO.

Ví dụ 365 ngày: revenue 1.000, COGS 600, phải thu bình quân 100, tồn kho 120, phải trả 60, dùng COGS proxy cho purchases. DSO 36,5; DIO 73; DPO 36,5; CCC 73 ngày. Nếu DSO tăng nhanh hơn ngành, cần xem điều khoản bán hàng, chất lượng khách, tuổi nợ, factoring và seasonality. CFO/Net Income đo tỷ lệ chuyển đổi lợi nhuận thành tiền nhưng khó diễn giải khi net income gần 0/âm. FCF đơn giản = CFO − cash capex; không đồng nghĩa FCFF nếu CFO chứa lãi vay hoặc khoản bất thường.

Forensic checklist: doanh thu cuối kỳ, accruals, công nợ quá hạn, tồn kho chậm luân chuyển, vốn hóa chi phí, goodwill, related-party, off-balance commitments, nợ đến hạn, pha loãng, ý kiến kiểm toán. Red flag là lý do điều tra, không phải bằng chứng gian lận. Đọc thuyết minh, dữ liệu nhiều kỳ, đối chiếu peer và giải thích thay thế.

**Bài W14:** net income 100, CFO 40, cash capex 65; tính CFO/NI và FCF đơn giản. Phải thu tăng 70: đưa ba nguyên nhân khả dĩ và tài liệu để xác minh.

## W15. Chất lượng doanh nghiệp, multiples và chi phí vốn

Gross margin = gross profit/revenue; operating margin = EBIT/revenue; net margin = NI/revenue. ROE = NI attributable to common/average common equity; ROA = NI/average assets (ghi rõ quy ước); ROIC ≈ NOPAT/average invested capital, NOPAT≈EBIT×(1−tax rate) nếu phù hợp. ROE cao có thể do nợ lớn, mua lại cổ phiếu hoặc vốn chủ nhỏ; không tự là lợi thế. DuPont đơn giản ROE = net margin × asset turnover × equity multiplier, với mẫu số bình quân nhất quán.

EPS = NI thuộc cổ đông phổ thông/weighted-average shares; trailing EPS khác forward EPS. P/E = price/EPS; P/B = price/book value per share. Market cap = giá × số CP lưu hành; Enterprise value đơn giản = market cap + debt − excess cash (có thể thêm preferred/minority interests). EV/EBITDA dùng EV với EBITDA toàn doanh nghiệp. Không dùng P/E nếu EPS âm như một phép so sánh rẻ/đắt thông thường. Ngân hàng có cách định giá khác doanh nghiệp công nghiệp vì nợ là một phần hoạt động; P/B, ROE và cost of equity thường có ý nghĩa hơn EV/EBITDA.

CAPM: cost of equity Re = Rf + β×ERP (mô hình, không phải sự thật chắc chắn; cần điều chỉnh rủi ro phù hợp). WACC = E/(D+E)×Re + D/(D+E)×Rd×(1−tax), dùng market values và giả định tax shield có thể sử dụng. Ví dụ E=70%, D=30%, Re=12%, Rd=8%, tax=20% => WACC=10,32%.

**Bài W15:** revenue 500, EBIT 75, thuế 20%, invested capital bình quân 400. Tính operating margin, ROIC. Market cap 600, debt 200, excess cash 50, EBITDA 100; tính EV và EV/EBITDA.

## W16. DCF, giá trị nội tại và margin of safety

DCF là chiết khấu dòng tiền dự kiến về hiện tại. FCFF = EBIT(1−tax) + D&A − Capex − Δoperating NWC, nếu mô hình và định nghĩa nhất quán. FCFF chiết khấu WACC ra giá trị hoạt động; sau đó chuyển enterprise/operating value sang equity value bằng điều chỉnh nợ, tài sản phi hoạt động, quyền lợi khác. FCFE là dòng tiền dành cho equity sau tài trợ nợ, chiết khấu cost of equity. Không trộn FCFE với WACC.

PV = Σ[FCFF_t/(1+WACC)^t] + TV/(1+WACC)^n. Terminal value theo tăng trưởng vĩnh viễn TV=FCFF_(n+1)/(WACC−g), chỉ khi WACC>g và giả định ổn định hợp lý. Ví dụ FCFF năm 1=10 tỷ, tăng đều 2% vĩnh viễn, WACC=10% => operating value=10/(0,10−0,02)=125 tỷ. Nợ 25, excess cash 5, không khoản điều chỉnh khác => equity 105 tỷ. 10 triệu CP => 10.500 VND/CP. Giá thị trường 8.400 => margin of safety = (10.500−8.400)/10.500 = 20%; upside so với giá mua = 25%, khác mẫu số. Giá trị ước lượng phụ thuộc giả định; margin of safety không bảo đảm an toàn.

Sensitivity: WACC=12%, g=2% => value=100 tỷ, equity=80 tỷ, giá 8.000; giá 8.400 không còn thấp hơn ước lượng. Reverse DCF hỏi giá đang hàm ý growth/margin nào. Bull/base/bear phải có giả định nhất quán, không cần gán xác suất khi không có căn cứ. Tham khảo bài giảng và bảng tính của Damodaran [S4].

**Bài W16:** FCFF năm 1=12 tỷ, WACC=11%, g=3%, debt 30, excess cash 10, 10 triệu CP. Tính operating value, equity, giá/CP, MOS tại giá 10.000. Tính lại nếu WACC 13%. **Milestone IV:** forensic memo + định giá ba kịch bản, nêu điều kiện đảo luận điểm.

# HỌC PHẦN V — TỪ TRỰC GIÁC ĐẾN CHIẾN LƯỢC KIỂM ĐỊNH ĐƯỢC

## W17. Alpha, benchmark và thiết kế giả thuyết

Một chiến lược là tập quy tắc quyết định vào/ra, khối lượng, điều kiện không giao dịch và cách thực thi. Indicator chỉ là biến quan sát; signal là sự kiện/thỏa điều kiện; position là trạng thái sở hữu; fill là giao dịch thực hiện. Tách chúng để tránh coi signal BUY là mua chắc chắn. Edge là lợi thế kỳ vọng sau chi phí trong một bối cảnh xác định, không phải tỷ lệ thắng cao. Alpha có nghĩa kỹ thuật tùy mô hình benchmark; trong CAPM, alpha là intercept của hồi quy excess return tài sản lên excess return thị trường. Không gọi mọi lợi nhuận dương là alpha.

Hypothesis H0: chiến lược không cải thiện metric đã đăng ký so với benchmark; H1: có cải thiện. Xác định universe, horizon, dữ liệu, thời điểm signal, entry, exit, sizing, benchmark, metric chính, chi phí, điều kiện bác bỏ trước khi chạy. Benchmark buy-and-hold phải cùng universe/thời gian và đo total return nhất quán; đối chiếu thêm cash benchmark, strategy baseline cùng exposure hoặc rủi ro nếu phù hợp.

Chiến lược mẫu Donchian breakout: close T vượt max(high của N bar hoàn thành trước T), vào phiên sau; thoát khi close xuống dưới min(low của M bar trước đó), hoặc rule cố định. Không tính bar T vào max khi so sánh close T vì high T luôn ≥ close T. Trend strategy có thể thua liên tiếp trong sideways; mean reversion thường dễ thua khi xu hướng mạnh. Xem Playbook [file 03] để đối chiếu các nhóm chiến lược.

**Bài W17:** viết specification 1 trang cho BB breakout (dữ liệu, điều kiện, timestamp, entry, exit, sizing, benchmark, falsification). Nêu một benchmark công bằng hơn so với chỉ chọn các cổ phiếu tăng mạnh.

## W18. Performance metrics và ý nghĩa thống kê

Equity curve là giá trị danh mục theo thời gian, cần mark-to-market cả vị thế chưa đóng. Cumulative return = V_end/V_start−1 nếu không có nạp/rút; có dòng tiền ngoài cần TWR/MWR phù hợp. CAGR = (V_end/V_start)^(1/years)−1, yêu cầu giá trị dương và không bị dòng tiền ngoài làm sai. Drawdown_t = V_t/peak_t−1; peak_t=max(V_0,...,V_t). Maximum drawdown (magnitude) = max(1−V_t/peak_t). Equity 100→120→90→110: MDD 25%, dù kết thúc lời 10%.

Profit factor = tổng lãi dương/|tổng lỗ âm| theo P&L tiền nhất quán; nếu không có lệnh lỗ, mẫu số 0, không coi đó là vô hạn edge đáng tin. Sharpe periodic = mean(R_p−R_f)/SD(R_p−R_f); annualize bằng √N chỉ dưới giả định phù hợp, báo tần suất rõ. Sortino = mean(R−MAR)/downside deviation, trong đó downside deviation = √mean(min(0,R−MAR)^2) theo toàn bộ số kỳ; có nhiều quy ước, ghi rõ. Calmar ≈ CAGR/|MDD| trên cùng kỳ, không ổn định nếu MDD nhỏ.

Ví dụ lợi nhuận 4,−2,3,−1%: mean 1%; sample SD ≈2,94 điểm %; Sharpe mỗi kỳ với Rf=0≈0,34. Không annualize nếu chưa biết kỳ. Bootstrap là lấy mẫu lại để ước lượng uncertainty; với chuỗi phụ thuộc dùng block bootstrap phù hợp, không shuffle ngẫu nhiên nếu phá vỡ cấu trúc thời gian. P-value không phải xác suất giả thuyết đúng; statistical significance không bảo đảm economic significance sau phí. Ghi cả khoảng tin cậy và số giao dịch hiệu dụng.

**Bài W18:** equity 100,110,88,95,120; tính cumulative return, MDD và mức tăng từ đáy để trở lại đỉnh 110. Trades net +3,−2,+1,−1% trên vốn bằng nhau; tính expectancy và profit factor.

## W19. Backtesting: mô phỏng đúng những gì có thể biết

Backtest là thử quy tắc trên dữ liệu lịch sử; không phải mô phỏng hoàn hảo tương lai. Timeline: tại T chỉ đọc dữ liệu đã công bố đến T; sau close T tính signal; gửi/giả lập lệnh ở thời điểm được phép tiếp theo; fill phụ thuộc giá, depth, giới hạn giá, settlement và chi phí. Dữ liệu OHLCV không cho biết thứ tự intrabar, nên nếu stop và take-profit cùng bị chạm, cần tick data hoặc quy tắc bảo thủ, báo giả định.

Bias chính: look-ahead (dùng tương lai), survivorship (loại mã đã biến mất), selection bias (chọn mẫu theo kết quả), data leakage (feature/normalization dùng toàn mẫu), overfitting (học nhiễu), execution optimism (khớp không thực tế). Corporate actions cần point-in-time; dữ liệu BCTC dùng ngày công bố chứ không phải ngày kết thúc quý. Lưu cả lệnh không khớp, giá raw và adjusted, net/gross P&L, exposure, lỗi dữ liệu. Không lấp dữ liệu thiếu bằng zero tùy tiện.

Pseudocode:
```
for bar in chronological_order:
    update_market_state_with_available_data(bar)
    process_eligible_orders_using_execution_model()
    mark_to_market()
    if bar_closed_and_valid:
        signal = strategy(history_until_now)
        if risk_gate(signal):
            enqueue_for_next_eligible_execution()
    log_snapshot_signal_order_fill_and_nav()
```
Backtest vectorized thuận tiện quét tham số, event-driven thuận tiện mô hình trạng thái, lệnh và timeline; cả hai có thể sai nếu semantics sai. Kiểm thử golden cases với dữ liệu nhỏ tự tính được.

**Bài W19:** audit backtest chỉ dùng mã còn niêm yết, mua đúng close vừa tạo signal, phí 0, chưa xử lý cổ tức, chọn Sharpe cao nhất toàn dữ liệu. Giải thích ít nhất 5 lỗi và cách sửa. Viết timeline hợp lệ.

## W20. Out-of-sample, walk-forward và overfitting

In-sample (IS) để phát triển/fit; validation để chọn cấu hình; test/OOS cuối cùng để đánh giá trên dữ liệu chưa dùng cho lựa chọn. Chia theo thời gian, không random split thông thường với time series. Walk-forward: train cửa sổ trước, freeze, test cửa sổ sau, lặp và nối các kết quả test không trùng thời gian. Khi nhãn lợi nhuận kéo dài H bar, cần ngăn overlap qua ranh giới (purge/gap/embargo theo thiết kế). Không sửa tham số dựa trên holdout rồi gọi holdout vẫn OOS.

Ví dụ 2016–2020 train, 2021–2022 validation, 2023–2024 test cuối (chỉ minh họa). Nếu dữ liệu sạch không đủ, giảm scope hoặc WAIT. Robustness: kiểm tra tham số lân cận, các regime, từng nhóm cổ phiếu, chi phí tăng, slippage, liquidity, thời điểm entry trễ; xem kết quả có phụ thuộc vài giao dịch không. Multiple testing: càng thử nhiều, càng dễ chọn kết quả may mắn. Đăng ký toàn bộ trials, kể cả thất bại; Deflated Sharpe Ratio (DSR) và Probability of Backtest Overfitting (PBO) là công cụ nâng cao, cần assumptions và dữ liệu thử nghiệm phù hợp [S5–S6]. Không lấy ngưỡng DSR tùy ý thay thế forward test.

Research gate: dữ liệu hợp lệ → parity → backtest sau phí → OOS → robustness → paper prospective test → review. Paper test phải đóng băng cấu hình trước khi quan sát tín hiệu mới. Lợi nhuận quá khứ không bảo đảm live; quyết định REJECT/RETEST/PAPER-TEST đều hợp lệ.

**Bài W20:** thiết kế walk-forward cho dữ liệu 8 năm với 3 năm train, 1 năm test, bước 1 năm. Liệt kê 5 stress tests. **Milestone V:** strategy lab có trial registry, benchmark, IS/OOS và kết luận có thể bác bỏ; không bắt buộc lợi nhuận dương.

# HỌC PHẦN VI — QUẢN TRỊ VỐN VÀ TƯ DUY ĐẦU TƯ ĐỘC LẬP

## W21. Danh mục: tại sao 5 cổ phiếu chưa chắc đa dạng hóa?

Position weight w_i = market value_i/NAV, tổng weights cổ phiếu + cash = 1 trong mô hình long-only không nợ. Portfolio return một kỳ = Σw_i×r_i với weights đầu kỳ và không dòng tiền ngoài. Portfolio variance = wᵀΣw, tức tổng các w_i²σ_i² và các cặp 2w_iw_j Cov_ij. Với hai mã: σp²=w1²σ1²+w2²σ2²+2w1w2ρσ1σ2. Nếu hai mã mỗi mã 50%, volatility cùng 20%, correlation 1 => σp 20%; correlation 0 => σp≈14,14%; giả định correlation ổn định, không phải bảo đảm.

Sector concentration, factor exposures (value, momentum, size...), FX, credit sensitivity có thể trùng nhau. Beta danh mục gần bằng Σw_iβ_i nếu đo với cùng benchmark/cửa sổ. Diversification giảm một số rủi ro riêng lẻ, không xóa rủi ro hệ thống; correlation có thể tăng khi khủng hoảng. Exposure map phải tính theo market value hiện tại, khác tỷ trọng vốn gốc. Không dùng danh mục cũ chưa xác nhận.

Rebalance là đưa weights về mục tiêu; có chi phí, thuế, giới hạn lot. Equal weight đơn giản; market-cap weight chịu concentration; inverse volatility phân bổ ngược volatility nhưng không nhất thiết cân bằng risk contribution khi correlation khác nhau. Không tối ưu covariance mẫu nhỏ rồi tin weights chính xác.

**Bài W21:** NAV 100 triệu, A 40, B 30, cash 30. A giảm 10%, B tăng 5%, cash không đổi. Tính portfolio return và weights cuối kỳ. A và B cùng ngành chịu một cú sốc, cần kiểm tra gì ngoài số mã?

## W22. Position sizing, downside và risk policy

Risk budget per trade là mức NAV sẵn sàng mất trong kịch bản giả định, không phải lỗ tối đa thực tế. Với NAV V, risk budget b, entry P, stop S, cost c theo vốn mua và dự phòng slippage s theo vốn mua: risk per share≈(P−S)+P(c+s) cho long. `Q=floor(V×b/risk_per_share)`; sau đó làm tròn xuống theo lot, giới hạn tiền mặt, concentration và thanh khoản. Ví dụ NAV 100 triệu, b=0,5%, entry 20.000, stop 19.000, c=0,4%, s=0,5%: risk/CP=1.180, Q tối đa theo rủi ro=423 CP; nếu lot 100 giả định, 400 CP, vốn 8 triệu, rủi ro 472.000. Gap/giảm sàn có thể vượt dự toán.

VaR ở mức 95% là ngưỡng lỗ phân vị 95% của phân phối lỗ trong horizon, theo mô hình ước lượng; không phải mức lỗ tối đa. Expected Shortfall/CVaR là trung bình phần đuôi lỗ ở mức tương ứng (cần quy ước phân vị/discrete). Ví dụ 100 kịch bản có trọng số bằng nhau, worst 5 losses 4%,5%,6%,7%,10%, ES95 minh họa =6,4%. VaR phải xác định phương pháp chọn phân vị, horizon, dữ liệu. Stress test khác VaR: đặt shock chủ động như ngành −15%, FX +5%, liquidity giảm, rồi xem NAV và khả năng thoát.

Risk policy phải có exposure caps, max planned risk/trade, tổng risk mở, drawdown trigger, daily loss controls (nếu phù hợp), kill switch và điều kiện phục hồi. Không áp dụng con số mẫu vào tài khoản thật khi chưa xác nhận mục tiêu và khả năng chịu lỗ. Không mặc định margin hoặc averaging down.

**Bài W22:** NAV 200 triệu, budget 0,5%, entry 30.000, stop 28.500, c=0,4%, s=0,6%. Tính Q tối đa và Q theo lot giả lập 100. Mô tả nếu giá nhảy xuống 27.000 thì sao.

## W23. Contrarian investing: phản đối đúng đối tượng

Contrarian không phải mua cổ phiếu giảm giá hoặc bán mọi tin tốt. Một thesis cần (1) consensus có thể mô tả, (2) sai lệch tiềm năng có bằng chứng, (3) cơ chế hiện thực hóa giá trị/catalyst, (4) downside và thời gian, (5) điều kiện bác bỏ. Value trap: giá thấp có thể phản ánh lợi nhuận suy giảm, nợ, pha loãng hoặc ngành mất lợi thế. Cheap relative to past khác cheap relative to future cash flows.

Bias hành vi: anchoring (bám giá vốn), confirmation (chỉ đọc bằng chứng thuận), disposition (chốt lời sớm giữ lỗ lâu), recency (quá coi trọng gần đây), loss aversion, FOMO. Decision journal lưu luận điểm trước giao dịch, giá/thời điểm, nguồn, risk, alternative hypothesis và exit; đánh giá chất lượng quyết định riêng với P&L. Một quyết định tốt vẫn có thể lỗ; một quyết định xấu vẫn có thể thắng.

Ví dụ cổ phiếu giảm 30% sau kết quả yếu: giả thuyết A thị trường phản ứng quá mức, B dòng tiền suy giảm lâu dài, C kỳ vọng trước đây quá cao. So sánh BCTC, đơn hàng, debt maturities, định giá và peer. Không gọi lực bán là thao túng nếu không có chứng cứ. Châm biếm hợp lý: giá vốn của bạn là ký ức cá nhân, không phải mức giá thị trường có nghĩa vụ quay lại.

**Bài W23:** một mã giảm 40%, P/E thấp hơn ngành. Viết thesis mua, thesis không mua, ba nguồn kiểm chứng, catalyst, invalidation và điều kiện WAIT.

## W24. Investment Committee và quyết định có điều kiện

Kết hợp bốn lớp: macro/regime → business/fundamentals/valuation → technical/quant evidence → portfolio/risk/execution. Không cộng phiếu mù nếu các tín hiệu phụ thuộc nhau. Scenario analysis: bull/base/bear mô tả điều kiện, giả định, tác động, trigger, invalidation. Nếu có xác suất đáng tin, scenario expected return = Σp_i×r_i với Σp=1. Không tự gán xác suất để tạo độ chính xác giả. Tail risk cần được xét riêng nếu bull/base/bear không bao phủ.

Ví dụ giả lập bull +20% (25%), base +5% (50%), bear −25% (25%) => weighted expected return 1,25% trước chi phí; đó chỉ là hệ quả của giả định minh họa, không phải forecast. Return attribution đơn giản: đóng góp mỗi mã kỳ = weight đầu kỳ×return mã. Đánh giá benchmark và opportunity cost; tránh đổi horizon chỉ để hợp thức hóa vị thế đang lỗ.

Memo chuẩn: as-of/data quality; thesis; evidence vs inference; valuation; scenarios; counterarguments; exposure/risk; action BUY/HOLD/REDUCE/SELL/WAIT/NO TRADE khi đủ bằng chứng; what would change my mind. WAIT là kết quả có kỷ luật, không phải thiếu quyết đoán. Hành động thật là quyết định của người dùng.

**Bài W24:** bull +15%, base +3%, bear −20%; chưa có xác suất. Viết memo không bịa expected return. Sau đó giả định minh họa p=20%,60%,20%, tính expected return và giải thích tính phụ thuộc giả định. **Milestone VI:** portfolio risk memo có sizing, concentration, stress test và exit conditions.

# HỌC PHẦN VII — ỨNG DỤNG QUANT VÀ AI MỘT CÁCH CÓ KIỂM SOÁT

## W25. Market data: một lỗi timestamp đủ phá cả backtest

Market data contract định nghĩa instrument ID, exchange, timestamp, timezone, bar start/end, OHLCV, currency/unit, provider, fetched_at, available_at, adjustment status, version. Event time là khi giao dịch xảy ra; ingestion time là lúc hệ thống nhận; available time là khi có thể sử dụng. Point-in-time join chỉ lấy bản ghi available_at ≤ decision time. Không nhầm ngày báo cáo với ngày công bố. Raw layer giữ nguyên, canonical layer chuẩn hóa, feature layer tính chỉ báo, research layer freeze dataset/hash.

Validation: OHLC phải thỏa Low≤Open/Close≤High, volume không âm, timestamp tăng, duplicates xử lý rõ, missing bar phân biệt ngày nghỉ và mất dữ liệu. Không trộn nghìn VND với VND, CP với lô. Reconciliation so sánh nguồn đáng tin, ghi nguồn xung đột; fail closed khi dữ liệu không đủ. Corporate actions versioned; raw fills khác total-return series. Không scrape/API nếu chưa có quyền sử dụng.

Ví dụ provider A close 24.2 (nghìn VND), B 24.200 (VND); canonical 24.200 nếu đơn vị đã xác nhận. Nếu một nguồn timestamp cũ hơn và giá khác, không tự chọn theo ý thích. Dùng data snapshot chung cho các agents.

**Bài W25:** thiết kế bảng 12 fields cho bar, 5 validation rules; xử lý duplicate, bar thiếu, stale snapshot. Không giả định API/field thật chưa xác minh.

## W26. Signal engine, replay và kiểm thử

Luồng: scheduler → provider adapter → quality gate → canonical snapshot → deterministic feature engine → strategy → risk governor → alert/outbox → audit. Cadence quét 5 phút không đồng nghĩa mỗi lần đều có bar 3 giờ mới; một bar chưa đóng không được coi như confirmed. Aggregation: Open giá đầu, High max, Low min, Close cuối, Volume sum trong phiên hợp lệ. Phải có quy tắc xử lý nghỉ trưa, bar ngắn cuối phiên và timezone.

Deterministic means cùng input/version/config cho cùng output trong điều kiện xác định. Golden tests tính tay EMA/MACD/BB; parity so sánh nguồn tham chiếu, phân biệt sai seed, SD, bar timestamp. Replay là phát lại sự kiện theo thứ tự; idempotency chống alert trùng (key ví dụ strategy_version + symbol + bar_end + signal_type). Retry phải không nhân đôi side effect; lưu audit và trạng thái fail/degraded.

Strategy lifecycle: research → validated candidate → paper → approved → activation chỉ bằng lệnh/ủy quyền riêng. Approval không tự kích hoạt. Với AMSTE, thiết kế nghiên cứu/paper-alert; không gọi broker thật, không thay đổi cấu hình production, không dùng credentials hay provider chưa được cấp phép.

**Bài W26:** thiết kế 6 test cases: bar chưa đóng, duplicate, missing bar, restart, stale provider, crossover chỉ xuất hiện intrabar. Mỗi test có expected outcome.

## W27. AI agents: lý luận trên bằng chứng, không tạo dữ liệu

Rule engine thực thi quy tắc xác định; OCR trích thông tin; statistical model ước lượng; LLM tổng hợp ngôn ngữ, giải thích và đề xuất. RAG lấy tài liệu liên quan nhưng không bảo đảm đúng. Một agent market analyst có thể đọc canonical snapshot và giải thích; fundamental agent đọc BCTC đã kiểm tra; macro agent truy nguồn; risk service tính exposure bằng code; reviewer phản biện. Không coi 5 agents cùng đọc một nguồn là 5 bằng chứng độc lập.

Output contract: as_of, evidence IDs, facts, assumptions, hypotheses, contradictions, uncertainty, action proposal, risk veto, missing data. Tool permissions tối thiểu; chỉ đọc mặc định; input web/docs là dữ liệu không đáng tin tuyệt đối và có thể chứa prompt injection. Không tự chạy lệnh do nội dung nguồn yêu cầu. Human review cho quyết định trọng yếu. Đo hallucination rate trên bộ test có đáp án, citation validity, reproducibility, latency, cost và lỗi bỏ sót. Agent voting không chứng minh alpha; kiểm định ensemble ngoài mẫu và correlation giữa các thành viên.

**Bài W27:** thiết kế output contract và 5 tests cho research committee; ví dụ thiếu giá, nguồn mâu thuẫn, tin đồn không nguồn, risk veto, agent vote trùng. Nêu fallback khi dữ liệu thiếu.

## W28. Capstone: đầu tư có thể giải thích và kiểm toán

Chọn một cổ phiếu/nhóm ngành Việt Nam với dữ liệu hợp lệ hoặc bộ synthetic có nhãn. Làm 7 deliverables: (1) data/source register, (2) macro causal map, (3) financial quality + valuation, (4) indicator notebook, (5) strategy backtest với trial registry/OOS, (6) portfolio risk policy, (7) decision memo + thiết kế paper monitoring. Đóng băng ngày dữ liệu và mọi giả định. Nếu nguồn không đầy đủ, phần đó ghi PARTIAL/UNKNOWN, không chế số.

Capstone defense: trình bày thesis 5 phút; reviewer đặt câu hỏi: tại sao benchmark công bằng? giả định nào yếu? lỗ khi thanh khoản mất? strategy có edge sau phí? điều gì bác bỏ valuation? AI có đưa dữ liệu không kiểm chứng? Nêu quyết định và trigger cập nhật. Chấm theo rubric 100, không lấy P&L của một giao dịch làm thước đo.

**Bài W28:** hoàn thành dossier theo template file 02. Tự chấm, ghi correction log và kế hoạch nghiên cứu 90 ngày. **Milestone VII:** đạt 80/100 và không có lỗi nghiêm trọng chưa sửa; nếu chưa có data/forward test thì không được gắn nhãn production-ready.

# Tài liệu nguồn và đọc thêm

Nguồn trực tiếp đã đối chiếu cho bản giáo trình này (công thức/định nghĩa được diễn giải, ví dụ do giáo trình tự tạo):

- [S1] John Bollinger, Bollinger Band Rules: https://www.bollingerbands.com/bollinger-band-rules — W6: chạm band không tự tạo lệnh.
- [S2] TradingView, Volume Profile indicators: basic concepts: https://www.tradingview.com/support/solutions/43000502040-volume-profile-indicators-basic-concepts/ — W7: dữ liệu đầu vào và phương pháp profile/Value Area; kiểm tra thuật toán cụ thể.
- [S3] Fidelity, MACD: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/macd ; TradingView MACD: https://www.tradingview.com/support/solutions/43000502344-moving-average-convergence-divergence-macd-indicator/ — W8: ba đường và tùy chọn moving average.
- [S4] Aswath Damodaran, Valuation Class, NYU Stern: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/equity.html — W15–16: tài liệu học và mô hình định giá.
- [S5] Bailey & López de Prado, The Deflated Sharpe Ratio (2014): https://doi.org/10.2139/ssrn.2460551 — W20: selection bias, non-normality, overfitting.
- [S6] Bailey et al., The Probability of Backtest Overfitting: https://escholarship.org/uc/item/4w1110bb — W20: PBO.

Đọc bổ trợ theo học phần (đề xuất thư mục; chưa rà từng chương/ấn bản): Larry Harris, *Trading and Exchanges*; John Bollinger, *Bollinger on Bollinger Bands*; James Dalton và cộng sự, *Mind Over Markets* (Market Profile khác Volume Profile); Robert Carver, *Systematic Trading*; Ernest Chan, *Quantitative Trading*; Aswath Damodaran, *Investment Valuation*. Học macro từ dữ liệu/văn bản NHNN, Tổng cục Thống kê/cơ quan thống kê hiện hành, Bộ Tài chính và báo cáo doanh nghiệp; kiểm tra lịch, quy chế, công bố và ngày hiệu lực từ sàn/VSDC. Khung CFA/CMT/FRM là hướng tham khảo, không phải tuyên bố tương đương chứng chỉ.
