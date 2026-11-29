# QUANT INVESTMENT INTELLIGENCE ACADEMY 4.0
## Zero to Independent Investor — Giáo trình tự học từ số 0

**Phiên bản:** 4.0 | **Thời lượng:** 28 tuần, 6–8 giờ/tuần (mục tiêu 196 giờ) | **Ngôn ngữ:** Tiếng Việt, thuật ngữ tiếng Anh | **Thị trường thực hành:** Việt Nam

### Lời mở đầu

Bạn không cần biết lập trình, kế toán hay xác suất để bắt đầu. Giáo trình này xây từ cách một lệnh được khớp đến cách đánh giá một doanh nghiệp, rồi mới kiểm định chiến lược và thiết kế AI agents. Hãy học để hiểu cơ chế, không phải để thuộc công thức mua bán. Các ví dụ số trong sách đều giả lập, trừ khi được ghi rõ có nguồn. Không phải khuyến nghị giao dịch hoặc cam kết sinh lời.

Đây là bản giáo trình cốt lõi bao quát 28 tuần; không phải bách khoa toàn thư về mọi phương pháp đầu tư. Các công thức nâng cao được giới thiệu đúng mức cần thiết; các chủ đề phái sinh, tối ưu hóa nâng cao, ML/DL và kinh tế lượng chuyên sâu là nhánh học tiếp. Các quy định giao dịch Việt Nam và biểu phí phải đối chiếu nguồn chính thức theo ngày nghiên cứu; giáo trình không đóng đinh quy định thay đổi theo thời gian.

### Lớp kiến thức nâng cấp 4.0 — Market Intelligence

Giữ nguyên 28 tuần và thời lượng mục tiêu 196 giờ. Bản 4.0 bổ sung các mục **Đào sâu 4.0** ngay trong chương có liên quan, từ cơ cấu sở hữu, free float và cơ chế định giá tới cầm cố, quản trị, vi cấu trúc, dòng vốn, kiểm định bất thường. Người mới đọc phần cốt lõi trước. Dùng 30–60 phút trong khối đọc nguồn và bài thực hành để học mục đào sâu; chọn một bài nâng cao phù hợp mỗi tuần, không bắt buộc làm tất cả. Case X và workbook forensic là phần ôn liên chương, có thể học tiếp sau W28 nếu không đủ thời gian.

Các ví dụ đều giả lập, không gắn với doanh nghiệp thật. Mục đích là phát hiện xung đột lợi ích, kiểm tra bằng chứng, bảo vệ cổ đông và chủ nợ; không phải hướng dẫn tạo giá giả, lách giám sát hoặc khai thác tín dụng bằng tài sản bị định giá sai. Phân loại bằng chứng: VERIFIED (được nguồn xác nhận), INFERENCE (suy luận), HYPOTHESIS (giả thuyết cần kiểm định), UNKNOWN (chưa biết). Một dấu hiệu đỏ không phải kết luận vi phạm.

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

### Đào sâu 4.0 — Quyền sở hữu, free float và vốn hóa

**Shares outstanding** là cổ phiếu đang lưu hành; không đồng nghĩa số cổ phiếu được phép phát hành. **Free float** là phần cổ phiếu được xem là sẵn có cho giao dịch công chúng theo một phương pháp phân loại. Cổ phần chiến lược, cổ phần bị hạn chế và một số sở hữu dài hạn có thể bị loại khỏi free float; cần đối chiếu phương pháp của nguồn dữ liệu. MSCI, chẳng hạn, dùng khái niệm khả dụng đối với nhà đầu tư quốc tế [S7].

**Beneficial ownership** là quyền hưởng lợi kinh tế thực tế, khác người đứng tên. Nhóm liên quan có thể sở hữu qua nhiều pháp nhân; không cộng trùng cùng một khối cổ phiếu. Quyền biểu quyết cũng có thể khác quyền hưởng dòng tiền vì loại cổ phần, thỏa thuận hoặc cấu trúc công ty. Chỉ vẽ mạng sở hữu dựa trên tài liệu công bố; đường liên kết chưa xác minh phải có nhãn UNKNOWN.

- Tỷ lệ sở hữu = số cổ phiếu của chủ thể / số đang lưu hành.
- Vốn hóa = giá thị trường × số đang lưu hành.
- Vốn hóa free float = giá × số cổ phiếu được phân loại free float.

Ví dụ: X có 100 triệu CP, nhóm A giữ 85 triệu. Ở giá 30.000 VND, vốn hóa là 3.000 tỷ; giá trị đánh dấu của A là 2.550 tỷ. Nếu 15 triệu CP còn lại đều được phân loại free float, vốn hóa free float là 450 tỷ. Không có nghĩa 450 tỷ đang chờ sẵn để mua cổ phiếu. Cũng không có nghĩa A có thể bán toàn bộ khối sở hữu tại last price.

**Tại sao điều này quan trọng?** Giá là kết quả của giao dịch ở biên. Giá có thể thay đổi mạnh ngay cả khi tổng giá trị giao dịch nhỏ so với vốn hóa. Tuy nhiên mức độ tác động giá phụ thuộc order book, nhu cầu thực, trạng thái thị trường, không suy ra từ free float một mình. Free float thấp có thể là kết quả sở hữu ổn định hợp pháp.

**Bài nâng cao W1:** 80 triệu CP, cổ đông chiến lược 60 triệu, giá 25.000. Tính vốn hóa, tỷ lệ sở hữu và vốn hóa float giả định. Giải thích tại sao vốn hóa không phải số tiền thu được khi thanh lý cả doanh nghiệp.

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

### Đào sâu 4.0 — Dòng tiền, tài sản ròng và lãi trên giấy

Một chủ thể có 100 triệu tiền mặt, vay thêm 50 triệu: tiền mặt thành 150 triệu nhưng nợ tăng 50 triệu. NAV vẫn 100 triệu trước chi phí. **Cash inflow ≠ income ≠ profit ≠ wealth.** Khi cổ phiếu tăng, mark-to-market wealth tăng; chưa có cash inflow nếu chưa bán. Khi bán, tiền thu về khác lợi nhuận vì còn giá vốn và chi phí. Khi vay, phải theo dõi tài sản đối ứng và nghĩa vụ trả nợ.

Ba sổ phân tích: (1) sổ số lượng cổ phiếu, (2) sổ tiền mặt thực nhận/thực trả, (3) sổ tài sản và nghĩa vụ nợ. Cùng một giao dịch có thể làm cả ba sổ thay đổi. Không cộng tiền vay vào lãi đầu tư, không cộng giá trị cầm cố lần hai vào tài sản.

**Bài nâng cao W2:** Nhà đầu tư có 100 triệu tiền mặt, vay 40 triệu, mua tài sản 120 triệu. Sau đó tài sản giảm còn 90 triệu, không lãi/phí. Lập NAV trước/sau, xác định chủ thể gánh lỗ trước.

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

### Đào sâu 4.0 — Fat tails, skewness và rủi ro ẩn

Phân phối chuẩn là mô hình tham chiếu, không phải định luật của returns. **Fat tails** nghĩa là biến động cực đoan có thể xảy ra thường hơn mô hình chuẩn phù hợp phương sai dự đoán. **Skewness** là bất đối xứng; chiến lược có nhiều lệnh lời nhỏ và thua hiếm nhưng lớn có thể có đuôi trái nặng. Volatility clustering nghĩa là các giai đoạn biến động cao thường đi cùng nhau; volatility không cố định.

Median, percentile và histogram giúp nhìn thấy điều mean che giấu. Hai chuỗi cùng average return có thể rất khác drawdown. Ví dụ 9 lệnh +1%, một lệnh −15%: hit rate 90%, expectancy −0,6% trước phí. Nếu đầu tư tuần tự toàn bộ NAV, kết quả ghép lãi khác phép cộng. Không suy ra xác suất tương lai từ đúng mười lệnh này.

**Bài nâng cao W3:** so sánh chuỗi A [+2%, +2%, +2%, −6%] và B [0%, 0%, 0%, 0%]. Tính mean; nhận xét biến động, drawdown và thông tin mean bỏ sót.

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

### Đào sâu 4.0 — Thanh khoản thật, thanh khoản biểu kiến và market abuse

Volume lớn không đảm bảo có đủ người mua khi bạn cần bán. **Market depth** là lượng chờ tại từng giá; **resiliency** là khả năng sổ lệnh phục hồi sau cú sốc; **turnover** là tỷ lệ volume hoặc giá trị giao dịch so với cơ sở đã chọn. Tỷ lệ volume/free float có thể vượt 100% vì cùng cổ phiếu đổi chủ nhiều lần. Không dùng nó để suy ra lượng cổ phiếu độc nhất đã chuyển chủ.

**Market abuse** là nhóm hành vi xâm hại tính toàn vẹn thị trường. Cảnh báo nhà đầu tư của SEC đề cập quảng bá sai lệch, giao dịch tạo tín hiệu giả và cổ phiếu ít thanh khoản [S8–S9]. Các thuật ngữ thường gặp khi đọc tài liệu điều tra: wash trading (giao dịch không phản ánh thay đổi lợi ích sở hữu thực), spoofing/layering (lệnh gây ấn tượng sai về cung cầu), marking the close (tác động sai lệch giá đóng cửa), pump-and-dump (thổi phồng rồi bán), insider trading (giao dịch dựa trên thông tin nội bộ trái quy định). Các thuật ngữ có phạm vi pháp lý khác nhau giữa thị trường. Mục đích học là nhận diện dấu hiệu, không suy diễn từ hình nến và không mô phỏng phương thức thực hiện.

Tại Việt Nam, Điều 12 Luật Chứng khoán và sửa đổi theo Luật 56/2024/QH15 quy định cấm thao túng; Điều 4 có nội dung định nghĩa liên quan [S10–S11]. Điều 211 Bộ luật Hình sự quy định tội thao túng khi đáp ứng điều kiện cấu thành [S12]. Người nội bộ và người liên quan còn có nghĩa vụ công bố/báo cáo trong trường hợp luật quy định [S13]. Tra văn bản hiệu lực tại ngày vụ việc, không áp ngưỡng của tài liệu cũ vào mọi tình huống. Không đánh đồng bán cổ phiếu, mua lại cổ phiếu hoặc cầm cố hợp pháp với thao túng.

**Bài nâng cao W4:** cổ phiếu tăng 30%, turnover tăng, spread tăng và không có BCTC mới. Viết ba giả thuyết hợp pháp, một giả thuyết cần cơ quan chức năng kiểm chứng, cùng dữ liệu cần thu thập. Không kết luận có vi phạm.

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

### Đào sâu 4.0 — Price action, order flow và những gì chart không biết

Market order chủ động thường tiêu thụ thanh khoản đang chờ; limit order có thể cung cấp hoặc tiêu thụ thanh khoản tùy mức giá. Order-flow imbalance theo các định nghĩa nghiên cứu có thể dùng signed trades hoặc thay đổi book; phải có dữ liệu và quy tắc phân loại. Delta = volume mua chủ động − volume bán chủ động (theo phương pháp gán phía); CVD là delta tích lũy. Nếu chỉ có OHLCV, không quan sát trực tiếp delta thật. Giá tăng với volume lớn chỉ cho thấy giao dịch diễn ra cùng biến động; không tự tiết lộ danh tính người mua.

**Absorption** là giả thuyết có thanh khoản đối ứng hấp thụ giao dịch chủ động mà giá dịch chuyển ít; cần dữ liệu đủ chi tiết. **Auction acceptance** là giả thuyết một vùng giá được giao dịch nhiều hoặc duy trì, không phải cam kết giữ giá. VWAP, CVD, Volume Profile và order book là các loại dữ liệu khác nhau.

**Bài nâng cao W5:** hai bar OHLCV giống nhau có thể có thứ tự giao dịch khác không? Viết hai đường giá nội bar khả dĩ, nêu tại sao không thể xác định chính xác stop hay take-profit xảy ra trước.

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

### Đào sâu 4.0 — Regime và nhầm lẫn xác suất của Bollinger Bands

Nếu giả định biến X chuẩn với mean và SD cố định đã biết, khoảng mean ± 2 SD chứa khoảng 95,45% phân phối. Điều đó không biến BB tính từ 20 giá quan sát thành khoảng dự báo 95,45% cho giá ngày mai. Giá có xu hướng, tự tương quan và SD ước lượng động. Chạm band không nói xác suất quay về middle.

Để kiểm định, định nghĩa trước event (ví dụ close trên upper), outcome (return sau H bar), baseline (tất cả ngày đủ điều kiện), thời gian nắm giữ, regime và chi phí. So sánh conditional forward return với baseline, khoảng tin cậy, drawdown và số quan sát; tránh nhãn chồng lấp. Regime trend/range chỉ là mô hình phân loại, không phải sự thật cố định.

**Bài nâng cao W6:** tại sao BB trên dữ liệu giá và volatility trên returns có thể phản ứng khác nhau? Nêu hai biến nhiễu của một backtest mean reversion.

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

### Đào sâu 4.0 — POC dịch chuyển, anchored VWAP và inventory risk

POC là mode của histogram volume theo giá; VWAP là weighted mean. Hai chỉ báo có thể cách xa nhau nếu phân phối lệch hoặc nhiều đỉnh. Anchored VWAP là VWAP kể từ một mốc được định nghĩa trước (ví dụ ngày công bố kết quả); không tùy ý chọn mốc sau khi thấy chart. Công thức Σ(P×Q)/ΣQ áp dụng cho giao dịch thực nếu có dữ liệu tick; bar-based VWAP có thể dùng giá đại diện nên chỉ xấp xỉ.

Một cụm volume lớn có thể phản ánh giao dịch hai chiều, tái cân bằng, sự kiện thông tin hoặc chuyển nhượng; không đủ để gán là vùng gom hàng. POC dịch chuyển khi cửa sổ, bins hoặc dữ liệu thay đổi. **Inventory risk** là rủi ro đối với người đang nắm vị thế; volume lịch sử không cho biết số cổ phiếu còn nằm trong tay một nhóm.

**Bài nâng cao W7:** 1.000 CP ở 20.000, 500 CP ở 24.000. Tính POC/VWAP. Một người nói 24.000 là mức giá thị trường bắt buộc quay tới; hãy phản biện.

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

### Đào sâu 4.0 — MACD là bộ lọc giá, không phải ba nguồn thông tin

EMA là bộ lọc làm mượt dạng đệ quy; MACD lấy hiệu hai bộ lọc. Signal lại làm mượt MACD, histogram lấy hiệu giữa MACD và signal. Histogram tăng nghĩa chênh lệch đó tăng, không nhất thiết giá tăng. Nếu MACD âm nhưng histogram dương, động lượng tương đối có thể đang cải thiện trong khi EMA nhanh vẫn dưới EMA chậm. Bullish crossover không tự đồng nghĩa xu hướng đã đảo chiều.

**Ablation study:** giữ nguyên dữ liệu, entry/exit, chi phí và tập OOS; so sánh baseline BB+VP với BB+VP+MACD. Đồng thời đo số tín hiệu, tỷ lệ trùng, phân bố regime, turnover, expectancy và uncertainty. Khác dữ liệu hoặc thay exit đồng thời sẽ không cô lập được giá trị bổ sung của MACD. Chọn 5/10/8 là một giả thuyết, cần xác minh quy ước nền tảng và đối chiếu cấu hình khác; tránh tuning liên tục trên holdout.

**Bài nâng cao W8:** MACD từ −1 lên −0,5, signal −0,8. Tính histogram mới, giải thích vì sao không thể gọi đây là xác nhận xu hướng tăng dài hạn.

# HỌC PHẦN III — HIỂU ĐƯỜNG ĐI CỦA TIỀN

## W9. Lãi suất, lạm phát và tiền có giá trị theo thời gian

### 1. Tại sao tiền hôm nay khác tiền ngày mai?

Lãi suất là giá của việc sử dụng tiền trong một khoảng thời gian. Người cho vay từ bỏ thanh khoản và chịu rủi ro, người đi vay trả chi phí vốn. Lãi đơn: FV=PV(1+rn); lãi kép: FV=PV(1+r)^n; PV=FV/(1+r)^n. PV là giá trị hiện tại, FV là giá trị tương lai, r là lãi suất mỗi kỳ, n là số kỳ. 100 triệu gửi với lãi kép 8%/năm trong 2 năm thành 116,64 triệu; 116,64 triệu sau 2 năm chiết khấu 8% về hiện tại là 100 triệu.

Lạm phát là tốc độ tăng mức giá chung theo chỉ số đo lường; không phải mọi mặt hàng tăng như nhau. Real return = (1+nominal return)/(1+inflation)−1. Danh nghĩa 8%, lạm phát 4% => thực khoảng 3,85%, không chính xác bằng 4% (đó là xấp xỉ).

### 2. Ngân hàng trung ương và transmission

Policy rate, nghiệp vụ thị trường mở, dự trữ và các công cụ khác ảnh hưởng điều kiện tiền tệ; không phải một nút bấm điều khiển tất cả lãi suất. Chuỗi phân tích: công cụ chính sách → thanh khoản liên ngân hàng/kỳ vọng → chi phí huy động → lãi vay và cung tín dụng → nhu cầu/đầu tư → lợi nhuận và định giá. Mỗi mũi tên có độ trễ và có thể bị đứt (ví dụ ngân hàng không muốn cho vay hoặc doanh nghiệp không muốn vay).

Yield curve biểu thị lợi suất theo kỳ hạn; lợi suất dài hạn gồm kỳ vọng lãi suất tương lai và term premium, cùng các phần bù khác tùy tài sản. Giá trái phiếu cố định = Σ(C_t/(1+y)^t)+F/(1+y)^n với C coupon và F mệnh giá; tăng y làm giá hiện tại giảm nếu dòng tiền không đổi. Trái phiếu 1 năm trả 108 cuối năm, y=8% => giá 100; y=10% => 98,18. Không mặc định cổ phiếu luôn giảm khi lãi suất tăng: tăng trưởng kỳ vọng có thể bù trừ discount rate.

**Bài W9:** 50 triệu, lãi kép 6% trong 3 năm; tính FV và real return một năm nếu lạm phát 4%. Vẽ transmission map và nêu hai điểm có thể đứt.

### Đào sâu 4.0 — Discount rate, duration và giá tài sản

Một dòng tiền 110 triệu nhận sau 1 năm có PV = 110/(1+r) triệu. Với r=10%, PV=100; r=20%, PV≈91,67. Dòng tiền càng xa thường càng nhạy với discount rate, nếu giữ các yếu tố khác cố định. **Duration** là thước đo nhạy cảm giá của trái phiếu với thay đổi lợi suất trong mô hình nhất định; cổ phiếu có thể có tính chất tương tự về thời điểm dòng tiền, nhưng không có lịch trả cố định.

Thị trường có thể tăng khi lãi suất chưa giảm nếu kỳ vọng giảm đã thay đổi; hoặc giảm sau tin hạ lãi suất nếu lý do hạ là triển vọng kinh tế xấu. Phải phân biệt mức lãi suất, biến động, kỳ vọng và bất ngờ thông tin. Real rate xấp xỉ nominal rate − expected inflation; không trừ lạm phát thực hiện quá khứ rồi gọi đó là kỳ vọng tương lai.

**Bài nâng cao W9:** so sánh PV của 100 triệu sau 1 năm và sau 5 năm khi r tăng từ 8% lên 12%. Nêu điều kiện giữ nguyên cash flow.

## W10. Tín dụng, ngân hàng và chu kỳ nợ

### 1. Bảng cân đối ngân hàng

Ngân hàng là trung gian tài chính và tạo tiền gửi thông qua cho vay trong các ràng buộc về vốn, thanh khoản, quản lý và nhu cầu tín dụng. Ví dụ đơn giản: ngân hàng cấp khoản vay 100, ghi tăng tài sản khoản vay 100 và tăng nợ phải trả tiền gửi 100. Khi khách chuyển tiền sang ngân hàng khác, ngân hàng cần thanh toán liên ngân hàng; không thể mở rộng vô hạn. Khi trả gốc từ tiền gửi, khoản vay và tiền gửi giảm trong ví dụ đơn giản.

Assets = Liabilities + Equity. Bank có khoản vay 900, tiền và tài sản khác 100, tiền gửi/nợ 920, vốn 80. Tỷ lệ vốn/tài sản đơn giản 8%; không đồng nghĩa CAR theo tài sản có trọng số rủi ro. NIM = net interest income/average interest-earning assets. Ví dụ thu lãi 80, trả lãi 45, tài sản sinh lãi trung bình 900 => NIM 3,89%. NPL ratio = dư nợ xấu/tổng dư nợ theo định nghĩa báo cáo. Coverage = dự phòng liên quan/nợ xấu (phải kiểm tra mẫu số từng nguồn).

### 2. Chu kỳ và rủi ro

Tín dụng tăng có thể kích cầu; tài sản tăng giá có thể cải thiện collateral; vay thêm có thể khuếch đại chu kỳ. Khi dòng tiền yếu, tái cấp vốn đắt và tài sản đảm bảo giảm, vòng lặp có thể đảo chiều. Maturity mismatch là kỳ hạn tài sản và nguồn vốn lệch nhau. Liquidity risk là không có tiền thanh toán đúng lúc; solvency risk là giá trị tài sản không đủ bù nghĩa vụ. Hai loại có thể liên quan nhưng không đồng nhất.

Debt service gồm gốc/lãi đến hạn. Debt/EBITDA là proxy đòn bẩy doanh nghiệp phi tài chính; EBITDA không phải tiền mặt. Interest coverage = EBIT/interest expense (nếu mẫu số dương). Một doanh nghiệp EBIT 60, lãi vay 20 => coverage 3×; nếu EBIT còn 30 và lãi 25 => 1,2×. Không kết luận mất khả năng trả nợ từ một tỷ số đơn lẻ.

**Bài W10:** ngân hàng thu lãi 100, trả 60, tài sản sinh lãi bình quân 1.000. Tính NIM. Doanh nghiệp có EBIT 80, lãi vay 20; nếu EBIT giảm 25% và lãi tăng 50%, coverage mới là bao nhiêu? Nêu ai hưởng lợi/thiệt khi chi phí vốn tăng.

### Đào sâu 4.0 — Tín dụng, collateral, LTV và vòng xoáy giải chấp

Tín dụng là quyền nhận tiền hiện tại đổi lấy nghĩa vụ hoàn trả. **Collateral** là tài sản bảo đảm; **haircut** là phần giảm trừ giá trị trong một phương pháp định giá tài sản; **LTV** = dư nợ / giá trị tài sản bảo đảm theo cơ sở đã nêu. Không nhầm haircut với tỷ lệ LTV, và không mặc định một tỷ lệ chung cho mọi tổ chức. **Margin loan** của công ty chứng khoán và khoản vay ngân hàng bảo đảm bằng cổ phiếu có hợp đồng, phạm vi pháp lý, quyền xử lý và quy tắc riêng. Cần biết ai vay, ai sở hữu tài sản, ai bảo lãnh và khoản vay phục vụ mục đích gì.

Ví dụ phòng thủ độc lập: một khoản vay dư nợ 60 tỷ, tài sản bảo đảm được định giá 100 tỷ, LTV thô 60%. Sau cú sốc, giá trị chỉ còn 40 tỷ: LTV thô 150%; nếu xử lý thu thực tế 35 tỷ, thiếu 25 tỷ trước lãi/chi phí. Khoản thiếu không tự biến mất: xử lý phụ thuộc quyền truy đòi, bảo lãnh, tài sản khác, thủ tục và hợp đồng. Lender có thể yêu cầu bổ sung tài sản hoặc trả nợ khi điều kiện hợp đồng bị vi phạm; không phải mọi mức giá giảm đều gây bán bắt buộc. Tài liệu SEC về SBLOC minh họa cơ chế này ở Mỹ [S14]; không suy ra mức cho vay của ngân hàng Việt Nam.

Vòng xoáy có thể xảy ra khi giá giảm làm tài sản mất giá, gây áp lực thanh khoản, dẫn đến bán bắt buộc và giảm giá thêm. BIS nghiên cứu rủi ro ký quỹ và fire sale ở thị trường tài chính [S15]. Đây là cơ chế phản hồi có điều kiện, không phải bằng chứng người trong cuộc cố tình gây sụt giá.

**Bài nâng cao W10:** dư nợ 30 tỷ, tài sản bảo đảm 60 tỷ, sau shock còn 36 tỷ. Tính LTV thô trước/sau. Nếu thu hồi thực tế 24 tỷ, khoản thiếu trước chi phí là bao nhiêu? Nêu ba dữ kiện hợp đồng còn thiếu.

## W11. Tỷ giá, dòng vốn và chu kỳ liên thị trường

FX USD/VND 25.000 nghĩa là một USD đổi 25.000 VND. USD/VND từ 25.000 lên 26.000 => USD tăng 4% tính bằng VND. Công ty nhập hàng 100.000 USD, không phòng hộ, chi phí VND tăng từ 2,5 lên 2,6 tỷ; nếu cũng có doanh thu USD hoặc hedge, mức exposure ròng khác. Không suy ra mọi doanh nghiệp xuất khẩu đều hưởng lợi: input nhập khẩu, nợ ngoại tệ và giá bán phải được tính.

Capital flow là tiền di chuyển giữa tài sản/khu vực. Foreign net flow = foreign buy value − foreign sell value, trong phạm vi nguồn báo cáo. ETF có thể tạo/rút chứng chỉ quỹ; dòng tiền vào ETF không đồng nghĩa toàn bộ tiền lập tức mua một mã. Phải xem cơ chế creation/redemption, danh mục, lịch tái cân bằng và giao dịch thực tế. Không gọi volume lớn là dòng tiền ròng vào cổ phiếu: mỗi giao dịch có bên mua và bán; net flow chỉ có nghĩa với nhóm nhà đầu tư đã định danh.

Cross-asset map: lãi suất Mỹ → USD/yield/chi phí vốn toàn cầu → điều kiện dòng vốn và FX tại Việt Nam → doanh thu/chi phí doanh nghiệp. Giá dầu cao có thể tăng doanh thu nhà sản xuất nhưng gây chi phí cho người tiêu thụ, hiệu ứng phụ thuộc hợp đồng, tồn kho và độ trễ. Không dùng mối tương quan một giai đoạn làm quan hệ nhân quả chắc chắn.

**Bài W11:** khoản phải trả USD 200.000, khoản phải thu USD 80.000, cùng kỳ hạn và không hedge. USD/VND tăng 1.000. Tính tác động VND lên vị thế tiền tệ ròng (giả định các yếu tố khác giữ nguyên). Viết ba kênh tác động dầu tăng lên doanh nghiệp Việt Nam.

### Đào sâu 4.0 — Dòng vốn tổ chức, ETF và dòng tiền không nhìn thấy

ETF creation/redemption có thể trao đổi rổ tài sản với authorized participants hoặc dùng tiền tùy cấu trúc quỹ. Giao dịch ETF thứ cấp giữa hai nhà đầu tư không nhất thiết tạo vốn mới vào quỹ. Index rebalance thay đổi danh mục theo quy tắc; giao dịch liên quan có thể tạo áp lực mua/bán không phải đánh giá chất lượng doanh nghiệp.

Foreign net buy là mua trừ bán của nhóm phân loại nhà đầu tư nước ngoài trên phạm vi dữ liệu xác định. Không đồng nghĩa toàn bộ vốn quốc tế vào Việt Nam, không nói được hedge FX, derivatives hoặc sở hữu cuối cùng nếu thiếu dữ liệu. **Flow** là giao dịch trong kỳ; **stock** là số dư tại một thời điểm. Giá trị nắm giữ tăng có thể chỉ do giá tăng.

**Bài nâng cao W11:** quỹ giữ 1 triệu CP, giá tăng từ 20.000 lên 22.000 và không có giao dịch. Giá trị nắm giữ tăng bao nhiêu? Có phải net buy tương ứng không? Nếu có giao dịch ETF thứ cấp, cần dữ liệu nào để kết luận quỹ tạo thêm chứng chỉ?

## W12. Chính sách, thông tin, incentives và priced-in

### 1. Tin tức không đồng nghĩa alpha

Tin tức có thể là công bố, tin đồn, diễn giải, hoặc quảng bá. Giá phản ứng với sự khác biệt giữa thông tin mới và kỳ vọng trước đó; tin tốt nhưng thấp hơn kỳ vọng vẫn có thể đi cùng giá giảm. Priced-in là giả thuyết thị trường đã phản ánh một phần kỳ vọng, không thể quan sát trực tiếp. Surprise = actual − expected nếu có số kỳ vọng đo được. Ví dụ dự báo lợi nhuận tăng 30%, thực tế tăng 15%; lợi nhuận tăng nhưng surprise −15 điểm phần trăm.

### 2. Theo dấu lợi ích nhưng không tạo thuyết âm mưu

Với một chính sách hỗ trợ tín dụng, lập bảng: bên liên quan (người vay, ngân hàng, nhà đầu tư, người gửi tiền...), cơ chế hưởng lợi/chịu chi phí, bằng chứng cần có, rủi ro và phản chứng. Người hưởng lợi không tự động là người thiết kế chính sách hoặc thao túng tin tức. Phân biệt văn bản đã ban hành, đề xuất, ngày hiệu lực, thực thi và dữ liệu phản hồi. Đánh giá tác động chính sách trung lập, không suy đoán bí mật.

Event study đơn giản: abnormal return AR_t = R_stock,t − R_benchmark,t (mô hình điều chỉnh theo thị trường đơn giản); CAR = ΣAR_t trong cửa sổ sự kiện. Ví dụ cổ phiếu +3%, benchmark +1% => AR +2 điểm %. Không kết luận nguyên nhân: có thể đồng thời có BCTC, ngành tăng, thị trường đã phản ứng trước. Xác định thời điểm công bố có thể biết, cửa sổ và benchmark trước nghiên cứu.

**Bài W12:** tin lợi nhuận được công bố sau phiên T; T+1 cổ phiếu +4%, ngành +2,5%. Tính AR đơn giản. Nêu hai giả thuyết thay thế, hai nguồn chính thức cần đối chiếu và dữ kiện bác bỏ thesis. **Milestone III:** macro dossier gồm causal map, stakeholder map, fact/inference/hypothesis/unknown và phản chứng.

### Đào sâu 4.0 — Follow the money: bản đồ lợi ích thay vì đoán âm mưu

Tách một sự kiện thành (1) văn bản/thông tin thực, (2) cơ chế tác động, (3) người hưởng lợi và người chịu chi phí, (4) giá kỳ vọng trước sự kiện, (5) biến số khác có thể giải thích, (6) dữ kiện bác bỏ. **Regulatory capture** là khái niệm nghiên cứu về nguy cơ chính sách bị chi phối bởi lợi ích riêng; không phải nhãn dùng để cáo buộc bất cứ chính sách nào có người hưởng lợi. **Moral hazard** là nguy cơ chủ thể hành xử rủi ro hơn khi không chịu toàn bộ hậu quả; cần xác minh hợp đồng và cơ chế bảo lãnh.

Ví dụ giảm chi phí vay có thể hỗ trợ doanh nghiệp đòn bẩy cao; người gửi tiền có thể nhận lãi thấp hơn; ngân hàng có thể hưởng lợi hoặc chịu giảm biên lãi tùy cấu trúc tài sản/nợ. Không suy ra người soạn chính sách có mục tiêu bí mật chỉ từ kết quả kinh tế. Đánh giá trung lập, dùng số liệu tín dụng, lãi suất thực tế, dòng tiền và báo cáo công bố.

**Bài nâng cao W12:** lập bảng stakeholders cho một chính sách giả định giảm lãi suất. Nêu kênh tác động, độ trễ, phản chứng và hai yếu tố gây nhiễu. Không gán động cơ không có nguồn.

# HỌC PHẦN IV — ĐỌC DOANH NGHIỆP TRƯỚC KHI ĐỊNH GIÁ

## W13. Kế toán từ số 0: ba báo cáo nối với nhau

### 1. Ba câu hỏi khác nhau

Balance Sheet: doanh nghiệp sở hữu gì, nợ gì tại một thời điểm? Income Statement: kỳ này kiếm được bao nhiêu lợi nhuận theo nguyên tắc kế toán? Cash Flow Statement: tiền thực sự đi đâu trong kỳ? Assets = Liabilities + Equity. Revenue là doanh thu được ghi nhận; expense là chi phí được ghi nhận. Profit không phải số dư tiền mặt.

Ví dụ đơn giản (triệu VND): vốn ban đầu tiền 100. Mua hàng bằng tiền 40: tiền 60, tồn kho 40, vốn 100. Bán toàn bộ hàng giá 70, khách chưa trả: phải thu 70, tồn kho 0, tiền 60, tài sản 130, vốn 130; doanh thu 70, giá vốn 40, lãi 30 (bỏ qua thuế/chi phí khác). CFO kỳ này −40 vì chi tiền hàng và chưa thu khách. Khi khách trả 70, tiền thành 130, phải thu 0; không ghi nhận doanh thu lần thứ hai.

Gross profit = revenue−COGS. EBIT ≈ lợi nhuận hoạt động trước lãi vay/thuế theo định nghĩa nhất quán. EBITDA = EBIT + depreciation + amortization (cần hòa giải nếu công ty dùng adjusted EBITDA). Net income là lợi nhuận sau chi phí/thuế theo báo cáo. CFO/CFI/CFF lần lượt là dòng tiền hoạt động/đầu tư/tài chính. Cash end = cash beginning + CFO + CFI + CFF + FX/điều chỉnh nếu có. Depreciation là phân bổ chi phí tài sản, không nhất thiết dòng tiền kỳ hiện tại.

**Bài W13:** bán hàng 120, giá vốn 75, chi phí hoạt động 20, lãi vay 5, thuế 4. Tính gross profit, EBIT, lợi nhuận ròng (giả định không khoản khác). Nếu toàn bộ doanh thu bán chịu, không được kết luận gì về CFO nếu thiếu dữ liệu thanh toán chi phí?

### Đào sâu 4.0 — Phát hành mới, pha loãng và giao dịch cổ đông

Primary issuance: công ty phát hành cổ phiếu mới; dòng tiền từ nhà đầu tư vào công ty nếu phát hành thu tiền. Secondary sale: cổ đông bán cổ phiếu hiện có, tiền chuyển cho cổ đông bán, không mặc định vào công ty. Cổ phiếu thưởng hoặc chia tách có thể tăng số lượng mà không tạo tiền mới. Buyback có thể làm giảm lượng cổ phiếu đang lưu hành tùy cách xử lý, dùng tiền công ty và phải tuân thủ quy định; không tự tạo giá trị nếu mua quá đắt.

Ví dụ công ty 100 triệu CP, lợi nhuận 200 tỷ, EPS đơn giản 2.000 VND. Phát hành thêm 25 triệu CP, giả định lợi nhuận chưa thay đổi và tính theo số cổ phiếu cuối kỳ cho minh họa: EPS 1.600, giảm 20%. Trong báo cáo thực tế EPS dùng mẫu số bình quân gia quyền và các điều chỉnh theo chuẩn mực. Nếu phát hành thu tiền, tài sản và vốn chủ tăng; tác động kinh tế còn phụ thuộc giá phát hành, sử dụng vốn, lợi nhuận tăng thêm, quyền mua.

**Bài nâng cao W13:** A có 40 triệu trong 100 triệu CP. Công ty phát hành 20 triệu CP cho nhà đầu tư khác, A không tham gia. Tính tỷ lệ mới; phân biệt pha loãng tỷ lệ sở hữu với mất giá trị kinh tế.

## W14. Forensic finance: lợi nhuận có chuyển thành tiền?

Working capital hoạt động có thể đo bằng receivables + inventory − operating payables (định nghĩa đơn giản; loại tiền mặt/nợ tài chính). DSO ≈ average receivables/revenue×số ngày (tốt hơn dùng doanh thu bán chịu nếu có); DIO ≈ avg inventory/COGS×số ngày; DPO ≈ avg trade payables/purchases×số ngày, thường dùng COGS làm proxy và ghi rõ. Cash conversion cycle = DSO+DIO−DPO.

Ví dụ 365 ngày: revenue 1.000, COGS 600, phải thu bình quân 100, tồn kho 120, phải trả 60, dùng COGS proxy cho purchases. DSO 36,5; DIO 73; DPO 36,5; CCC 73 ngày. Nếu DSO tăng nhanh hơn ngành, cần xem điều khoản bán hàng, chất lượng khách, tuổi nợ, factoring và seasonality. CFO/Net Income đo tỷ lệ chuyển đổi lợi nhuận thành tiền nhưng khó diễn giải khi net income gần 0/âm. FCF đơn giản = CFO − cash capex; không đồng nghĩa FCFF nếu CFO chứa lãi vay hoặc khoản bất thường.

Forensic checklist: doanh thu cuối kỳ, accruals, công nợ quá hạn, tồn kho chậm luân chuyển, vốn hóa chi phí, goodwill, related-party, off-balance commitments, nợ đến hạn, pha loãng, ý kiến kiểm toán. Red flag là lý do điều tra, không phải bằng chứng gian lận. Đọc thuyết minh, dữ liệu nhiều kỳ, đối chiếu peer và giải thích thay thế.

**Bài W14:** net income 100, CFO 40, cash capex 65; tính CFO/NI và FCF đơn giản. Phải thu tăng 70: đưa ba nguyên nhân khả dĩ và tài liệu để xác minh.

### Đào sâu 4.0 — Agency problem, quyền kiểm soát và forensic accounting

**Agency problem:** người quản lý/cổ đông kiểm soát có động cơ không hoàn toàn trùng cổ đông thiểu số. **Related-party transaction (RPT):** giao dịch với bên liên quan có thể hợp pháp và có lý do thương mại; rủi ro khi điều khoản không công bằng, thiếu công bố hoặc không được phê duyệt đúng. **Tunneling:** khái niệm chỉ chuyển lợi ích/tài sản khỏi công ty vì lợi ích của người kiểm soát, cần bằng chứng cụ thể. OECD nhấn mạnh công bố sở hữu, RPT, xung đột lợi ích và bảo vệ cổ đông thiểu số [S16–S17].

Kiểm tra BCTC: khoản phải thu khác, ứng trước, cho vay bên liên quan, tài sản bảo đảm, bảo lãnh, giao dịch không thường xuyên, doanh thu cuối kỳ, chính sách vốn hóa chi phí, ý kiến kiểm toán, thay đổi kiểm toán viên, cam kết ngoại bảng. Lợi nhuận tăng cùng CFO giảm có thể do mở rộng hợp lý, mùa vụ hoặc chất lượng lợi nhuận kém. Phải đọc thuyết minh, kỳ trước, ngành, xác nhận dòng tiền sau kỳ và khả năng thu hồi. Red flag không phải chẩn đoán gian lận.

**Bài nâng cao W14:** lãi ròng 100 tỷ, CFO 20 tỷ; phải thu tăng 90 tỷ; chưa rõ dòng tiền khác. Tính CFO/lợi nhuận; viết ba giải thích thay thế và các tài liệu xác minh, không suy diễn 80 tỷ bị lấy đi.

**Case Study X — xem Phụ lục A cuối giáo trình:** kiểm toán giả định cổ đông tập trung, chuyển nhượng, cầm cố và sụt giá. Đọc lại sau W22 để kết nối risk transfer.

## W15. Chất lượng doanh nghiệp, multiples và chi phí vốn

Gross margin = gross profit/revenue; operating margin = EBIT/revenue; net margin = NI/revenue. ROE = NI attributable to common/average common equity; ROA = NI/average assets (ghi rõ quy ước); ROIC ≈ NOPAT/average invested capital, NOPAT≈EBIT×(1−tax rate) nếu phù hợp. ROE cao có thể do nợ lớn, mua lại cổ phiếu hoặc vốn chủ nhỏ; không tự là lợi thế. DuPont đơn giản ROE = net margin × asset turnover × equity multiplier, với mẫu số bình quân nhất quán.

EPS = NI thuộc cổ đông phổ thông/weighted-average shares; trailing EPS khác forward EPS. P/E = price/EPS; P/B = price/book value per share. Market cap = giá × số CP lưu hành; Enterprise value đơn giản = market cap + debt − excess cash (có thể thêm preferred/minority interests). EV/EBITDA dùng EV với EBITDA toàn doanh nghiệp. Không dùng P/E nếu EPS âm như một phép so sánh rẻ/đắt thông thường. Ngân hàng có cách định giá khác doanh nghiệp công nghiệp vì nợ là một phần hoạt động; P/B, ROE và cost of equity thường có ý nghĩa hơn EV/EBITDA.

CAPM: cost of equity Re = Rf + β×ERP (mô hình, không phải sự thật chắc chắn; cần điều chỉnh rủi ro phù hợp). WACC = E/(D+E)×Re + D/(D+E)×Rd×(1−tax), dùng market values và giả định tax shield có thể sử dụng. Ví dụ E=70%, D=30%, Re=12%, Rd=8%, tax=20% => WACC=10,32%.

**Bài W15:** revenue 500, EBIT 75, thuế 20%, invested capital bình quân 400. Tính operating margin, ROIC. Market cap 600, debt 200, excess cash 50, EBITDA 100; tính EV và EV/EBITDA.

### Đào sâu 4.0 — Market cap, enterprise value và giá trị kiểm soát

Market cap định giá quyền sở hữu vốn chủ theo giá thị trường. EV xấp xỉ market cap + nợ tài chính + cổ phần ưu đãi + lợi ích không kiểm soát − tiền mặt phù hợp (cần điều chỉnh thực tế). EV là thước đo giá trị doanh nghiệp phục vụ so sánh hoạt động, không phải khoản thanh toán chắc chắn khi mua công ty. Không trừ tiền mặt bị hạn chế như tiền mặt tự do mà không giải thích. Không cộng nợ cá nhân của cổ đông vào nợ công ty nếu công ty không có nghĩa vụ liên quan.

**Control premium** là mức giá giao dịch quyền kiểm soát có thể cao hơn giá một cổ phiếu thiểu số vì quyền quyết định; **liquidity discount** phản ánh hạn chế thanh khoản theo phương pháp định giá cụ thể. Không mặc định mọi block trade có premium; giao dịch lớn có thể phải chiết khấu. Số cổ phiếu nhân last price không cho biết giá block thực tế.

**Bài nâng cao W15:** market cap 2.000 tỷ, nợ tài chính 700 tỷ, tiền mặt khả dụng 300 tỷ, bỏ qua khoản khác. Tính EV; nếu khoản vay 500 tỷ thuộc cá nhân chủ tịch, có tự động cộng vào EV công ty không?

## W16. DCF, giá trị nội tại và margin of safety

DCF là chiết khấu dòng tiền dự kiến về hiện tại. FCFF = EBIT(1−tax) + D&A − Capex − Δoperating NWC, nếu mô hình và định nghĩa nhất quán. FCFF chiết khấu WACC ra giá trị hoạt động; sau đó chuyển enterprise/operating value sang equity value bằng điều chỉnh nợ, tài sản phi hoạt động, quyền lợi khác. FCFE là dòng tiền dành cho equity sau tài trợ nợ, chiết khấu cost of equity. Không trộn FCFE với WACC.

PV = Σ[FCFF_t/(1+WACC)^t] + TV/(1+WACC)^n. Terminal value theo tăng trưởng vĩnh viễn TV=FCFF_(n+1)/(WACC−g), chỉ khi WACC>g và giả định ổn định hợp lý. Ví dụ FCFF năm 1=10 tỷ, tăng đều 2% vĩnh viễn, WACC=10% => operating value=10/(0,10−0,02)=125 tỷ. Nợ 25, excess cash 5, không khoản điều chỉnh khác => equity 105 tỷ. 10 triệu CP => 10.500 VND/CP. Giá thị trường 8.400 => margin of safety = (10.500−8.400)/10.500 = 20%; upside so với giá mua = 25%, khác mẫu số. Giá trị ước lượng phụ thuộc giả định; margin of safety không bảo đảm an toàn.

Sensitivity: WACC=12%, g=2% => value=100 tỷ, equity=80 tỷ, giá 8.000; giá 8.400 không còn thấp hơn ước lượng. Reverse DCF hỏi giá đang hàm ý growth/margin nào. Bull/base/bear phải có giả định nhất quán, không cần gán xác suất khi không có căn cứ. Tham khảo bài giảng và bảng tính của Damodaran [S4].

**Bài W16:** FCFF năm 1=12 tỷ, WACC=11%, g=3%, debt 30, excess cash 10, 10 triệu CP. Tính operating value, equity, giá/CP, MOS tại giá 10.000. Tính lại nếu WACC 13%. **Milestone IV:** forensic memo + định giá ba kịch bản, nêu điều kiện đảo luận điểm.

### Đào sâu 4.0 — Reverse DCF, reflexivity và value trap

Reverse DCF dùng giá thị trường làm đầu vào để tìm giả định tăng trưởng/biên lợi nhuận/cash flow đang hàm ý dưới một mô hình định giá. Không có duy nhất một bộ giả định giải thích cùng giá. Với mô hình đơn giản dòng tiền vĩnh viễn tăng trưởng, V=FCF1/(r−g) khi r>g. Ví dụ V=1.000 tỷ, FCF1=60 tỷ, r=10%, thì g hàm ý 4%; chỉ đúng nếu FCF, discount rate, loại giá trị và mô hình đồng nhất. Nếu FCF1 là FCFF thì V là EV, không nhầm market cap.

**Reflexivity** mô tả khả năng kỳ vọng giá tác động hành vi tài trợ/đầu tư, rồi ảnh hưởng cơ bản; không phải quy luật luôn xảy ra. Giá cao có thể giúp huy động vốn hợp pháp, nhưng tiền phát hành phải thực sự về doanh nghiệp và sử dụng hiệu quả. Giá cao không tự nâng chất lượng tài sản. Giá giảm cũng không tự chứng minh rẻ; nợ đến hạn, pha loãng và cash flow xấu có thể làm intrinsic value giảm nhanh.

**Bài nâng cao W16:** với V=800 tỷ, FCF1=48 tỷ, r=11%, tìm g hàm ý trong mô hình trên. Thử đổi r thành 13% và nhận xét sự phụ thuộc giả định.

# HỌC PHẦN V — TỪ TRỰC GIÁC ĐẾN CHIẾN LƯỢC KIỂM ĐỊNH ĐƯỢC

## W17. Alpha, benchmark và thiết kế giả thuyết

Một chiến lược là tập quy tắc quyết định vào/ra, khối lượng, điều kiện không giao dịch và cách thực thi. Indicator chỉ là biến quan sát; signal là sự kiện/thỏa điều kiện; position là trạng thái sở hữu; fill là giao dịch thực hiện. Tách chúng để tránh coi signal BUY là mua chắc chắn. Edge là lợi thế kỳ vọng sau chi phí trong một bối cảnh xác định, không phải tỷ lệ thắng cao. Alpha có nghĩa kỹ thuật tùy mô hình benchmark; trong CAPM, alpha là intercept của hồi quy excess return tài sản lên excess return thị trường. Không gọi mọi lợi nhuận dương là alpha.

Hypothesis H0: chiến lược không cải thiện metric đã đăng ký so với benchmark; H1: có cải thiện. Xác định universe, horizon, dữ liệu, thời điểm signal, entry, exit, sizing, benchmark, metric chính, chi phí, điều kiện bác bỏ trước khi chạy. Benchmark buy-and-hold phải cùng universe/thời gian và đo total return nhất quán; đối chiếu thêm cash benchmark, strategy baseline cùng exposure hoặc rủi ro nếu phù hợp.

Chiến lược mẫu Donchian breakout: close T vượt max(high của N bar hoàn thành trước T), vào phiên sau; thoát khi close xuống dưới min(low của M bar trước đó), hoặc rule cố định. Không tính bar T vào max khi so sánh close T vì high T luôn ≥ close T. Trend strategy có thể thua liên tiếp trong sideways; mean reversion thường dễ thua khi xu hướng mạnh. Xem Playbook [file 03] để đối chiếu các nhóm chiến lược.

**Bài W17:** viết specification 1 trang cho BB breakout (dữ liệu, điều kiện, timestamp, entry, exit, sizing, benchmark, falsification). Nêu một benchmark công bằng hơn so với chỉ chọn các cổ phiếu tăng mạnh.

### Đào sâu 4.0 — Các giả thuyết thị trường: cơ chế, không phải định luật

| Giả thuyết | Cơ chế khả dĩ | Phản chứng cần kiểm tra |
|---|---|---|
| Momentum | Thông tin hấp thụ chậm hoặc dòng vốn nối tiếp | Đảo chiều, chi phí, crowding |
| Mean reversion | Cú sốc tạm thời hoặc mất cân bằng thanh khoản | Thay đổi fundamental lâu dài |
| Value | Giá phản ánh kỳ vọng quá bi quan hoặc bù rủi ro | Value trap, distress, pha loãng |
| Quality | Khả năng sinh lời và tái đầu tư bền | Giá mua quá cao, accounting bias |
| Event-driven | Bất ngờ thông tin tạo điều chỉnh giá | Priced-in, leakage, không khớp được |

**Market efficiency** là giả thuyết về mức thông tin phản ánh vào giá; không có nghĩa mọi mức giá luôn đúng hoặc có thể dễ dàng kiếm alpha khi giá sai. **Arbitrage limits** gồm chi phí, vốn, rủi ro và thời gian khiến mispricing có thể tồn tại. Contrarian không chỉ là chọn chiều ngược lại.

**Bài nâng cao W17:** viết hai giả thuyết đối lập khi một cổ phiếu tăng mạnh mà BCTC chưa thay đổi; xác định benchmark, dữ liệu và cách bác bỏ.

## W18. Performance metrics và ý nghĩa thống kê

Equity curve là giá trị danh mục theo thời gian, cần mark-to-market cả vị thế chưa đóng. Cumulative return = V_end/V_start−1 nếu không có nạp/rút; có dòng tiền ngoài cần TWR/MWR phù hợp. CAGR = (V_end/V_start)^(1/years)−1, yêu cầu giá trị dương và không bị dòng tiền ngoài làm sai. Drawdown_t = V_t/peak_t−1; peak_t=max(V_0,...,V_t). Maximum drawdown (magnitude) = max(1−V_t/peak_t). Equity 100→120→90→110: MDD 25%, dù kết thúc lời 10%.

Profit factor = tổng lãi dương/|tổng lỗ âm| theo P&L tiền nhất quán; nếu không có lệnh lỗ, mẫu số 0, không coi đó là vô hạn edge đáng tin. Sharpe periodic = mean(R_p−R_f)/SD(R_p−R_f); annualize bằng √N chỉ dưới giả định phù hợp, báo tần suất rõ. Sortino = mean(R−MAR)/downside deviation, trong đó downside deviation = √mean(min(0,R−MAR)^2) theo toàn bộ số kỳ; có nhiều quy ước, ghi rõ. Calmar ≈ CAGR/|MDD| trên cùng kỳ, không ổn định nếu MDD nhỏ.

Ví dụ lợi nhuận 4,−2,3,−1%: mean 1%; sample SD ≈2,94 điểm %; Sharpe mỗi kỳ với Rf=0≈0,34. Không annualize nếu chưa biết kỳ. Bootstrap là lấy mẫu lại để ước lượng uncertainty; với chuỗi phụ thuộc dùng block bootstrap phù hợp, không shuffle ngẫu nhiên nếu phá vỡ cấu trúc thời gian. P-value không phải xác suất giả thuyết đúng; statistical significance không bảo đảm economic significance sau phí. Ghi cả khoảng tin cậy và số giao dịch hiệu dụng.

**Bài W18:** equity 100,110,88,95,120; tính cumulative return, MDD và mức tăng từ đáy để trở lại đỉnh 110. Trades net +3,−2,+1,−1% trên vốn bằng nhau; tính expectancy và profit factor.

### Đào sâu 4.0 — Event study và abnormal returns

Event study nghiên cứu biến động quanh một sự kiện có timestamp rõ. Abnormal return đơn giản AR_t = R_stock,t − R_benchmark,t; mô hình market-adjusted này giả định beta bằng 1 và alpha bằng 0. Mô hình market model ước lượng alpha và beta trên giai đoạn trước sự kiện: AR=R_stock−(alpha+beta×R_market). CAR = tổng AR trong event window, khác cumulative compounded return. Ví dụ stock +4%, benchmark +1% → AR +3 điểm %. Ngày sau stock −2%, benchmark −1% → AR −1 điểm %, CAR hai ngày +2 điểm %.

Không khẳng định sự kiện gây ra AR nếu có tin khác trùng thời gian, ngành khác biệt, thị trường kém thanh khoản hoặc information leakage. Event study là công cụ đặt câu hỏi, không phát hiện ý định cá nhân.

**Bài nâng cao W18:** stock +5%, −3%, benchmark +2%, −1%; tính AR và CAR; nêu hai confounders.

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

### Đào sâu 4.0 — Backtest khi free float thay đổi và thị trường mất thanh khoản

Universe point-in-time phải phản ánh mã niêm yết/hủy niêm yết, suspension, thay đổi vốn và thông tin sở hữu có sẵn tại mỗi ngày. Giá cuối cùng của mã ngừng giao dịch không phải giá bảo đảm thanh lý. Phải mô phỏng lệnh bị treo, fill một phần, giới hạn giá, quyền bán và thay đổi lịch. Không coi biến động giá từ 30.000 lên 100.000 là cơ hội đã thực hiện nếu không mô phỏng entry/exit có thể khớp.

Để đánh giá một bộ lọc rủi ro forensic, dùng nhóm cổ phiếu có dữ liệu sở hữu/công bố lịch sử, thời điểm biết dữ liệu, baseline không lọc và tập OOS. Không gắn nhãn pump-and-dump chỉ từ kết quả sụt giá. Nhãn vi phạm cần nguồn quyết định chính thức; không có nhãn không nghĩa không có rủi ro.

**Bài nâng cao W19:** một mã ngừng giao dịch 20 phiên sau signal, backtest giả định thoát đúng stop. Phân tích lỗi execution, NAV mark, dữ liệu và cách báo uncertainty.

## W20. Out-of-sample, walk-forward và overfitting

In-sample (IS) để phát triển/fit; validation để chọn cấu hình; test/OOS cuối cùng để đánh giá trên dữ liệu chưa dùng cho lựa chọn. Chia theo thời gian, không random split thông thường với time series. Walk-forward: train cửa sổ trước, freeze, test cửa sổ sau, lặp và nối các kết quả test không trùng thời gian. Khi nhãn lợi nhuận kéo dài H bar, cần ngăn overlap qua ranh giới (purge/gap/embargo theo thiết kế). Không sửa tham số dựa trên holdout rồi gọi holdout vẫn OOS.

Ví dụ 2016–2020 train, 2021–2022 validation, 2023–2024 test cuối (chỉ minh họa). Nếu dữ liệu sạch không đủ, giảm scope hoặc WAIT. Robustness: kiểm tra tham số lân cận, các regime, từng nhóm cổ phiếu, chi phí tăng, slippage, liquidity, thời điểm entry trễ; xem kết quả có phụ thuộc vài giao dịch không. Multiple testing: càng thử nhiều, càng dễ chọn kết quả may mắn. Đăng ký toàn bộ trials, kể cả thất bại; Deflated Sharpe Ratio (DSR) và Probability of Backtest Overfitting (PBO) là công cụ nâng cao, cần assumptions và dữ liệu thử nghiệm phù hợp [S5–S6]. Không lấy ngưỡng DSR tùy ý thay thế forward test.

Research gate: dữ liệu hợp lệ → parity → backtest sau phí → OOS → robustness → paper prospective test → review. Paper test phải đóng băng cấu hình trước khi quan sát tín hiệu mới. Lợi nhuận quá khứ không bảo đảm live; quyết định REJECT/RETEST/PAPER-TEST đều hợp lệ.

**Bài W20:** thiết kế walk-forward cho dữ liệu 8 năm với 3 năm train, 1 năm test, bước 1 năm. Liệt kê 5 stress tests. **Milestone V:** strategy lab có trial registry, benchmark, IS/OOS và kết luận có thể bác bỏ; không bắt buộc lợi nhuận dương.

### Đào sâu 4.0 — Multiple testing, base rates và tín hiệu bất thường

Nếu thực hiện m kiểm định độc lập, mỗi kiểm định có false-positive rate α, xác suất ít nhất một false positive khi mọi null đều đúng là 1−(1−α)^m. Ví dụ m=20, α=5% → khoảng 64,15%, chỉ đúng theo giả định độc lập. Thử nhiều tham số trên cùng giá thường phụ thuộc mạnh; công thức không phải hiệu chỉnh chính xác cho trường hợp đó. Dùng registry, pre-registration, holdout, correction phù hợp và forward test.

**Base-rate problem:** bất thường không đồng nghĩa gian lận. Ví dụ giả lập 1.000 mã, 10 mã thực sự thuộc lớp sự kiện mục tiêu; detector bắt đúng 8 và báo nhầm 99 mã còn lại. Precision=8/(8+99)≈7,48%, dù recall 80%. Không dùng ví dụ này làm tỷ lệ thao túng thực tế. Cần đánh giá false alarms, calibration và missing labels.

**Bài nâng cao W20:** 100 cảnh báo, 12 được xác minh đúng loại sự kiện; tổng sự kiện xác minh trong mẫu là 20. Tính precision/recall, nêu giới hạn nếu hồ sơ điều tra không đầy đủ.

# HỌC PHẦN VI — QUẢN TRỊ VỐN VÀ TƯ DUY ĐẦU TƯ ĐỘC LẬP

## W21. Danh mục: tại sao 5 cổ phiếu chưa chắc đa dạng hóa?

Position weight w_i = market value_i/NAV, tổng weights cổ phiếu + cash = 1 trong mô hình long-only không nợ. Portfolio return một kỳ = Σw_i×r_i với weights đầu kỳ và không dòng tiền ngoài. Portfolio variance = wᵀΣw, tức tổng các w_i²σ_i² và các cặp 2w_iw_j Cov_ij. Với hai mã: σp²=w1²σ1²+w2²σ2²+2w1w2ρσ1σ2. Nếu hai mã mỗi mã 50%, volatility cùng 20%, correlation 1 => σp 20%; correlation 0 => σp≈14,14%; giả định correlation ổn định, không phải bảo đảm.

Sector concentration, factor exposures (value, momentum, size...), FX, credit sensitivity có thể trùng nhau. Beta danh mục gần bằng Σw_iβ_i nếu đo với cùng benchmark/cửa sổ. Diversification giảm một số rủi ro riêng lẻ, không xóa rủi ro hệ thống; correlation có thể tăng khi khủng hoảng. Exposure map phải tính theo market value hiện tại, khác tỷ trọng vốn gốc. Không dùng danh mục cũ chưa xác nhận.

Rebalance là đưa weights về mục tiêu; có chi phí, thuế, giới hạn lot. Equal weight đơn giản; market-cap weight chịu concentration; inverse volatility phân bổ ngược volatility nhưng không nhất thiết cân bằng risk contribution khi correlation khác nhau. Không tối ưu covariance mẫu nhỏ rồi tin weights chính xác.

**Bài W21:** NAV 100 triệu, A 40, B 30, cash 30. A giảm 10%, B tăng 5%, cash không đổi. Tính portfolio return và weights cuối kỳ. A và B cùng ngành chịu một cú sốc, cần kiểm tra gì ngoài số mã?

### Đào sâu 4.0 — Hidden concentration: cùng chủ sở hữu, chủ nợ và ngành

Danh mục có thể gồm nhiều ticker nhưng cùng nhóm kinh tế, cùng tài sản bảo đảm, cùng khách hàng hoặc phụ thuộc cùng kênh tín dụng. **Look-through exposure** là nhìn xuyên cấu trúc để ước tính rủi ro cuối cùng; chỉ gộp liên kết đã xác minh, các liên kết nghi vấn trình bày riêng. **Contagion** là lan truyền cú sốc qua tài chính, thanh khoản hoặc kỳ vọng. Correlation lịch sử thấp không loại bỏ common shock.

Ví dụ 30% NAV ở công ty mẹ, 20% ở công ty con cùng phụ thuộc dự án; nếu cả hai cùng giảm 30%, phần NAV mất 15% trước tác động khác. Không nhân đôi tài sản công ty con khi phân tích hợp nhất. Đọc báo cáo hợp nhất và nghĩa vụ bảo lãnh, không chỉ đọc tên pháp nhân.

**Bài nâng cao W21:** A chiếm 25%, B chiếm 15%, cash 60%. Stress cùng giảm 40%; tính NAV loss. Nêu điều kiện cần xác minh trước khi gọi A/B là cùng nhóm.

## W22. Position sizing, downside và risk policy

Risk budget per trade là mức NAV sẵn sàng mất trong kịch bản giả định, không phải lỗ tối đa thực tế. Với NAV V, risk budget b, entry P, stop S, cost c theo vốn mua và dự phòng slippage s theo vốn mua: risk per share≈(P−S)+P(c+s) cho long. `Q=floor(V×b/risk_per_share)`; sau đó làm tròn xuống theo lot, giới hạn tiền mặt, concentration và thanh khoản. Ví dụ NAV 100 triệu, b=0,5%, entry 20.000, stop 19.000, c=0,4%, s=0,5%: risk/CP=1.180, Q tối đa theo rủi ro=423 CP; nếu lot 100 giả định, 400 CP, vốn 8 triệu, rủi ro 472.000. Gap/giảm sàn có thể vượt dự toán.

VaR ở mức 95% là ngưỡng lỗ phân vị 95% của phân phối lỗ trong horizon, theo mô hình ước lượng; không phải mức lỗ tối đa. Expected Shortfall/CVaR là trung bình phần đuôi lỗ ở mức tương ứng (cần quy ước phân vị/discrete). Ví dụ 100 kịch bản có trọng số bằng nhau, worst 5 losses 4%,5%,6%,7%,10%, ES95 minh họa =6,4%. VaR phải xác định phương pháp chọn phân vị, horizon, dữ liệu. Stress test khác VaR: đặt shock chủ động như ngành −15%, FX +5%, liquidity giảm, rồi xem NAV và khả năng thoát.

Risk policy phải có exposure caps, max planned risk/trade, tổng risk mở, drawdown trigger, daily loss controls (nếu phù hợp), kill switch và điều kiện phục hồi. Không áp dụng con số mẫu vào tài khoản thật khi chưa xác nhận mục tiêu và khả năng chịu lỗ. Không mặc định margin hoặc averaging down.

**Bài W22:** NAV 200 triệu, budget 0,5%, entry 30.000, stop 28.500, c=0,4%, s=0,6%. Tính Q tối đa và Q theo lot giả lập 100. Mô tả nếu giá nhảy xuống 27.000 thì sao.

### Đào sâu 4.0 — Liquidity-adjusted risk và collateral stress

Stop là kế hoạch, không phải quyền được bán ở giá đó. **Liquidity stress** có thể khiến nhiều ngày không thoát hết. Để phân tích rủi ro nhà đầu tư, xem median daily traded value, độ phân tán volume, spread, depth, lịch sử phiên giảm sàn/không khớp và tỷ trọng vị thế. Không dùng ADV làm khối lượng chắc chắn có thể thoát. Stress test dùng giá thực thi giả định bất lợi và thời gian chờ, không chỉ giá đóng cửa.

Ví dụ vị thế 10 triệu, dự kiến thoát ở −8%, nhưng kịch bản thanh khoản xấu là −25%; tổn thất giá lần lượt 0,8 và 2,5 triệu. Với NAV 100 triệu, chênh lệch 1,7 điểm % NAV, chưa phí. Không vay thêm để cứu giá theo mặc định. Đối với công ty, kiểm tra nghĩa vụ nợ đến hạn, tài sản có thể sử dụng, covenant và khả năng tái cấp vốn; với cổ đông vay cá nhân, không tự quy khoản nợ cho công ty.

**Bài nâng cao W22:** NAV 200 triệu, vị thế 30 triệu; stop 6% nhưng stress exit −22%, cost 0,4% vốn mua. Tính hai mức mất NAV và chênh lệch.

## W23. Contrarian investing: phản đối đúng đối tượng

Contrarian không phải mua cổ phiếu giảm giá hoặc bán mọi tin tốt. Một thesis cần (1) consensus có thể mô tả, (2) sai lệch tiềm năng có bằng chứng, (3) cơ chế hiện thực hóa giá trị/catalyst, (4) downside và thời gian, (5) điều kiện bác bỏ. Value trap: giá thấp có thể phản ánh lợi nhuận suy giảm, nợ, pha loãng hoặc ngành mất lợi thế. Cheap relative to past khác cheap relative to future cash flows.

Bias hành vi: anchoring (bám giá vốn), confirmation (chỉ đọc bằng chứng thuận), disposition (chốt lời sớm giữ lỗ lâu), recency (quá coi trọng gần đây), loss aversion, FOMO. Decision journal lưu luận điểm trước giao dịch, giá/thời điểm, nguồn, risk, alternative hypothesis và exit; đánh giá chất lượng quyết định riêng với P&L. Một quyết định tốt vẫn có thể lỗ; một quyết định xấu vẫn có thể thắng.

Ví dụ cổ phiếu giảm 30% sau kết quả yếu: giả thuyết A thị trường phản ứng quá mức, B dòng tiền suy giảm lâu dài, C kỳ vọng trước đây quá cao. So sánh BCTC, đơn hàng, debt maturities, định giá và peer. Không gọi lực bán là thao túng nếu không có chứng cứ. Châm biếm hợp lý: giá vốn của bạn là ký ức cá nhân, không phải mức giá thị trường có nghĩa vụ quay lại.

**Bài W23:** một mã giảm 40%, P/E thấp hơn ngành. Viết thesis mua, thesis không mua, ba nguồn kiểm chứng, catalyst, invalidation và điều kiện WAIT.

### Đào sâu 4.0 — Narrative laundering, insider activity và bẫy quy kết

Một lời giải thích về giá có thể đúng một phần nhưng bỏ qua dữ kiện bất lợi. Hãy tách sự kiện (công bố bán cổ phiếu), diễn giải (bán do nhu cầu thanh khoản) và ý định (chưa thể xác định nếu không có bằng chứng). Bán nội bộ có thể do đa dạng hóa, thuế, nợ, thay đổi sở hữu hoặc đánh giá giá trị; mua nội bộ cũng không đảm bảo cổ phiếu rẻ. Forced sale có thể gây thiệt hại thật ngay cả khi người bán từng có khoản lời trước đó.

Cảnh báo SEC về quảng bá cổ phiếu nhấn mạnh kiểm tra nguồn, xung đột lợi ích và sự khác biệt giữa quảng bá với hoạt động kinh doanh [S8–S9]. Hồ sơ công bố giao dịch, BCTC và quyết định xử lý là nguồn mạnh hơn ảnh chụp chat; không kết luận tội danh từ bất thường định lượng.

**Bài nâng cao W23:** một lãnh đạo công bố bán cổ phiếu để trả nợ. Viết ba giải thích có thể có, nguồn kiểm chứng, và điều kiện WAIT/REDUCE vì rủi ro mà không cần kết luận có hành vi sai phạm.

## W24. Investment Committee và quyết định có điều kiện

Kết hợp bốn lớp: macro/regime → business/fundamentals/valuation → technical/quant evidence → portfolio/risk/execution. Không cộng phiếu mù nếu các tín hiệu phụ thuộc nhau. Scenario analysis: bull/base/bear mô tả điều kiện, giả định, tác động, trigger, invalidation. Nếu có xác suất đáng tin, scenario expected return = Σp_i×r_i với Σp=1. Không tự gán xác suất để tạo độ chính xác giả. Tail risk cần được xét riêng nếu bull/base/bear không bao phủ.

Ví dụ giả lập bull +20% (25%), base +5% (50%), bear −25% (25%) => weighted expected return 1,25% trước chi phí; đó chỉ là hệ quả của giả định minh họa, không phải forecast. Return attribution đơn giản: đóng góp mỗi mã kỳ = weight đầu kỳ×return mã. Đánh giá benchmark và opportunity cost; tránh đổi horizon chỉ để hợp thức hóa vị thế đang lỗ.

Memo chuẩn: as-of/data quality; thesis; evidence vs inference; valuation; scenarios; counterarguments; exposure/risk; action BUY/HOLD/REDUCE/SELL/WAIT/NO TRADE khi đủ bằng chứng; what would change my mind. WAIT là kết quả có kỷ luật, không phải thiếu quyết đoán. Hành động thật là quyết định của người dùng.

**Bài W24:** bull +15%, base +3%, bear −20%; chưa có xác suất. Viết memo không bịa expected return. Sau đó giả định minh họa p=20%,60%,20%, tính expected return và giải thích tính phụ thuộc giả định. **Milestone VI:** portfolio risk memo có sizing, concentration, stress test và exit conditions.

### Đào sâu 4.0 — Risk transfer matrix: ai gánh rủi ro cuối cùng?

| Chủ thể | Quyền lợi | Rủi ro cần xác minh |
|---|---|---|
| Cổ đông bán | Tiền thu từ giao dịch đã hoàn tất | Thuế/phí, nghĩa vụ pháp lý, giá vốn |
| Cổ đông mua | Quyền sở hữu và lợi ích tương lai | Giá giảm, pha loãng, mất thanh khoản |
| Doanh nghiệp | Tiền phát hành nếu có | Nợ của chính công ty, bảo lãnh, uy tín |
| Bên vay | Tiền giải ngân | Nợ gốc, lãi, tài sản bị xử lý, truy đòi |
| Bên cho vay | Lãi và quyền đòi nợ | Credit risk, collateral shortfall, recovery cost |

Thực hành lập bảng balance sheet trước/sau, không cộng chuyển khoản giữa các thành viên cùng nhóm như dòng tiền mới từ bên ngoài. Ghi chủ thể đứng tên, chủ thể hưởng lợi, ngày sự kiện và nguồn. Nếu thiếu dữ liệu thì không tính lợi nhuận ròng hay xác suất. **WAIT** có thể xuất phát từ không thể đo downside, không cần chứng minh gian lận mới được quyết định tránh rủi ro.

**Bài nâng cao W24:** đọc Case X ở Phụ lục A, xây memo một trang với trạng thái VERIFIED/INFERENCE/HYPOTHESIS/UNKNOWN và hai kịch bản hợp pháp.

# HỌC PHẦN VII — ỨNG DỤNG QUANT VÀ AI MỘT CÁCH CÓ KIỂM SOÁT

## W25. Market data: một lỗi timestamp đủ phá cả backtest

Market data contract định nghĩa instrument ID, exchange, timestamp, timezone, bar start/end, OHLCV, currency/unit, provider, fetched_at, available_at, adjustment status, version. Event time là khi giao dịch xảy ra; ingestion time là lúc hệ thống nhận; available time là khi có thể sử dụng. Point-in-time join chỉ lấy bản ghi available_at ≤ decision time. Không nhầm ngày báo cáo với ngày công bố. Raw layer giữ nguyên, canonical layer chuẩn hóa, feature layer tính chỉ báo, research layer freeze dataset/hash.

Validation: OHLC phải thỏa Low≤Open/Close≤High, volume không âm, timestamp tăng, duplicates xử lý rõ, missing bar phân biệt ngày nghỉ và mất dữ liệu. Không trộn nghìn VND với VND, CP với lô. Reconciliation so sánh nguồn đáng tin, ghi nguồn xung đột; fail closed khi dữ liệu không đủ. Corporate actions versioned; raw fills khác total-return series. Không scrape/API nếu chưa có quyền sử dụng.

Ví dụ provider A close 24.2 (nghìn VND), B 24.200 (VND); canonical 24.200 nếu đơn vị đã xác nhận. Nếu một nguồn timestamp cũ hơn và giá khác, không tự chọn theo ý thích. Dùng data snapshot chung cho các agents.

**Bài W25:** thiết kế bảng 12 fields cho bar, 5 validation rules; xử lý duplicate, bar thiếu, stale snapshot. Không giả định API/field thật chưa xác minh.

### Đào sâu 4.0 — Dữ liệu forensic có lịch sử và nguồn gốc

Thêm lớp `ownership_snapshot`, `issuer_event`, `insider_disclosure`, `financial_filing`, `collateral_disclosure` ở mức logical contract, không khẳng định table thật. Mỗi bản ghi có instrument ID, event date, published/available date, source URL/document ID, reporting entity, unit, status, revision, extracted field, validation result. Số lượng sở hữu cần reconcile với shares outstanding cùng ngày. Nếu nguồn chỉ công bố đăng ký giao dịch, không ghi là đã thực hiện. Không suy ra collateral balance nếu chỉ biết số CP cầm cố; không coi dữ liệu thiếu là 0.

**Bài nâng cao W25:** thiết kế ba record mẫu cho đăng ký bán, kết quả bán, và tin chưa xác minh. Xác định trường khác nhau và rule không trộn trạng thái.

## W26. Signal engine, replay và kiểm thử

Luồng: scheduler → provider adapter → quality gate → canonical snapshot → deterministic feature engine → strategy → risk governor → alert/outbox → audit. Cadence quét 5 phút không đồng nghĩa mỗi lần đều có bar 3 giờ mới; một bar chưa đóng không được coi như confirmed. Aggregation: Open giá đầu, High max, Low min, Close cuối, Volume sum trong phiên hợp lệ. Phải có quy tắc xử lý nghỉ trưa, bar ngắn cuối phiên và timezone.

Deterministic means cùng input/version/config cho cùng output trong điều kiện xác định. Golden tests tính tay EMA/MACD/BB; parity so sánh nguồn tham chiếu, phân biệt sai seed, SD, bar timestamp. Replay là phát lại sự kiện theo thứ tự; idempotency chống alert trùng (key ví dụ strategy_version + symbol + bar_end + signal_type). Retry phải không nhân đôi side effect; lưu audit và trạng thái fail/degraded.

Strategy lifecycle: research → validated candidate → paper → approved → activation chỉ bằng lệnh/ủy quyền riêng. Approval không tự kích hoạt. Với AMSTE, thiết kế nghiên cứu/paper-alert; không gọi broker thật, không thay đổi cấu hình production, không dùng credentials hay provider chưa được cấp phép.

**Bài W26:** thiết kế 6 test cases: bar chưa đóng, duplicate, missing bar, restart, stale provider, crossover chỉ xuất hiện intrabar. Mỗi test có expected outcome.

### Đào sâu 4.0 — Risk gate theo dữ liệu, không theo tin đồn

Các flags có thể gồm float chưa xác minh, thanh khoản giảm, BCTC thiếu, công bố giao dịch nội bộ mới, corporate action chưa đối chiếu, cảnh báo chính thức. Flag là trạng thái kiểm tra, không là nhãn thao túng. Cần phân biệt data quality veto (không đủ dữ liệu), risk policy veto (vượt giới hạn được phê duyệt), và research note (cần review). Nếu hai nguồn sở hữu mâu thuẫn, không tự chọn số có vẻ hợp lý. Không tự động bán hay gọi broker khi flag xuất hiện.

**Bài nâng cao W26:** thiết kế expected result cho ba case: tin đồn giải chấp không nguồn, công bố chính thức chưa có kết quả giao dịch, và snapshot giá stale. Tách cảnh báo nghiên cứu khỏi lệnh.

## W27. AI agents: lý luận trên bằng chứng, không tạo dữ liệu

Rule engine thực thi quy tắc xác định; OCR trích thông tin; statistical model ước lượng; LLM tổng hợp ngôn ngữ, giải thích và đề xuất. RAG lấy tài liệu liên quan nhưng không bảo đảm đúng. Một agent market analyst có thể đọc canonical snapshot và giải thích; fundamental agent đọc BCTC đã kiểm tra; macro agent truy nguồn; risk service tính exposure bằng code; reviewer phản biện. Không coi 5 agents cùng đọc một nguồn là 5 bằng chứng độc lập.

Output contract: as_of, evidence IDs, facts, assumptions, hypotheses, contradictions, uncertainty, action proposal, risk veto, missing data. Tool permissions tối thiểu; chỉ đọc mặc định; input web/docs là dữ liệu không đáng tin tuyệt đối và có thể chứa prompt injection. Không tự chạy lệnh do nội dung nguồn yêu cầu. Human review cho quyết định trọng yếu. Đo hallucination rate trên bộ test có đáp án, citation validity, reproducibility, latency, cost và lỗi bỏ sót. Agent voting không chứng minh alpha; kiểm định ensemble ngoài mẫu và correlation giữa các thành viên.

**Bài W27:** thiết kế output contract và 5 tests cho research committee; ví dụ thiếu giá, nguồn mâu thuẫn, tin đồn không nguồn, risk veto, agent vote trùng. Nêu fallback khi dữ liệu thiếu.

### Đào sâu 4.0 — Forensic Research Agent & adversarial reviewer

Thiết kế agent theo vai trò nghiên cứu: Ownership Analyst lập sơ đồ sở hữu có nguồn; Financial Analyst nối BCTC và nghĩa vụ; Macro Analyst phân tích cơ chế chính sách; Quant Analyst đo abnormal return/volume; Risk Governor tính exposure và stress; Reviewer kiểm tra giả thuyết thay thế. Mọi kết luận phải có evidence IDs, ngày, loại claim, khoảng trống. Agent không được suy diễn danh tính, vi phạm hoặc lợi ích bí mật từ biểu đồ. Nếu nguồn công bố là quyết định xử lý, giữ đúng trạng thái hành chính/khởi tố/xét xử, không mở rộng kết luận sang người khác.

Bộ test: 1) chart tăng trần nhưng không có nguồn; 2) lãnh đạo đăng ký bán nhưng chưa có kết quả; 3) công ty khác cùng tên; 4) số cổ phiếu ở hai thời điểm khác nhau; 5) khoản vay là cá nhân, không phải công ty. Expected: UNKNOWN hoặc giải thích có điều kiện; không cáo buộc, không gửi lệnh, không tự kích hoạt.

**Bài nâng cao W27:** lập JSON schema logic hoặc bảng trường cho claim, source, status, as_of, alternative explanations và risk action; tạo 5 acceptance tests.

## W28. Capstone: đầu tư có thể giải thích và kiểm toán

Chọn một cổ phiếu/nhóm ngành Việt Nam với dữ liệu hợp lệ hoặc bộ synthetic có nhãn. Làm 7 deliverables: (1) data/source register, (2) macro causal map, (3) financial quality + valuation, (4) indicator notebook, (5) strategy backtest với trial registry/OOS, (6) portfolio risk policy, (7) decision memo + thiết kế paper monitoring. Đóng băng ngày dữ liệu và mọi giả định. Nếu nguồn không đầy đủ, phần đó ghi PARTIAL/UNKNOWN, không chế số.

Capstone defense: trình bày thesis 5 phút; reviewer đặt câu hỏi: tại sao benchmark công bằng? giả định nào yếu? lỗ khi thanh khoản mất? strategy có edge sau phí? điều gì bác bỏ valuation? AI có đưa dữ liệu không kiểm chứng? Nêu quyết định và trigger cập nhật. Chấm theo rubric 100, không lấy P&L của một giao dịch làm thước đo.

**Bài W28:** hoàn thành dossier theo template file 02. Tự chấm, ghi correction log và kế hoạch nghiên cứu 90 ngày. **Milestone VII:** đạt 80/100 và không có lỗi nghiêm trọng chưa sửa; nếu chưa có data/forward test thì không được gắn nhãn production-ready.

### Đào sâu 4.0 — Forensic capstone: phân tích thay vì kể chuyện

Bổ sung vào dossier cuối khóa: (8) ownership/free-float map; (9) cash-flow vs debt vs shares ledger; (10) collateral/liquidity stress; (11) forensic red-flag register với giải thích hợp pháp và bằng chứng bác bỏ. Nếu dùng doanh nghiệp thật, chỉ sử dụng tài liệu công khai hợp lệ, không suy đoán tên cá nhân đứng sau tài khoản. Không yêu cầu thu thập dữ liệu riêng tư hoặc tài khoản giao dịch người khác. Nếu không có dữ liệu collateral, ghi UNKNOWN và stress giả lập có nhãn riêng. Mục tiêu là quyết định có thể kiểm toán, không phải tìm cách tận dụng hành vi bất hợp pháp.

**Bài nâng cao W28:** bảo vệ kết luận trước reviewer: điều gì được xác minh, điều gì chỉ là giả thuyết; vì sao giá cao không đồng nghĩa tiền thật; vì sao khoản vay không phải lợi nhuận; lý do tránh vị thế ngay cả khi chưa xác minh hành vi vi phạm.

# PHỤ LỤC A — CASE X: KIỂM TOÁN CƠ CẤU SỞ HỮU, GIÁ VÀ NỢ CẦM CỐ

## A1. Đề bài, giả định và ranh giới phân tích

Case giả định của người học: công ty có 100 triệu CP, nhóm A (các cổ đông được giả định có liên quan đến quản lý) nắm 85 triệu; giá ban đầu 30.000 VND, sau đó quan sát 100.000 rồi 10.000 VND. Giả định có giao dịch chuyển nhượng 45 triệu CP và 30 triệu CP được dùng làm tài sản bảo đảm. Người học đặt giả thuyết giá bị thao túng và việc bán bắt buộc được dùng làm câu chuyện truyền thông. Đây không phải dữ kiện về doanh nghiệp thật. Không xác lập trình tự thao túng, lượng vốn cần để tạo giá, mức vay có thể khai thác hay cách thực hiện; phân tích từ góc độ người mua, cổ đông thiểu số và chủ nợ.

Các dữ kiện chưa có: giao dịch thực hiện hay chỉ đăng ký; VWAP thực hiện; giao dịch nội bộ hay bên ngoài; giá vốn; số CP mua thêm; giá và điều kiện nhận tài sản bảo đảm; dư nợ, lãi, nghĩa vụ bảo lãnh; việc xử lý thực tế; bằng chứng về mục đích. Không tính lợi nhuận của A khi thiếu những dữ kiện này.

## A2. Ledger 1 — số lượng cổ phiếu

| Khoản mục | CP (triệu) | Giải thích |
|---|---:|---|
| Shares outstanding | 100 | Giả định không phát hành/mua lại |
| A ban đầu | 85 | 85% quyền sở hữu nếu cùng loại CP |
| Ngoài A ban đầu | 15 | Không tự đồng nhất với free float chính thức |
| A nếu thực sự bán 45 cho bên ngoài và không mua thêm | 40 | 85−45 |
| Trong 40 triệu, giả định 30 triệu được bảo đảm | 30 | Tài sản bảo đảm vẫn phải được phân biệt với tài sản đã chuyển quyền |
| A còn lại không nằm trong 30 triệu nói trên | 10 | Không suy ra hoàn toàn tự do vì có thể có ràng buộc khác |

Nếu A có mua thêm hoặc chuyển giao khác như trong giả thuyết, sổ số lượng phải reconcile theo thực tế; không tự bỏ 10–13 triệu CP khỏi phép tính. Công thức: closing shares = opening shares + acquisitions − disposals ± corporate actions. Pledged shares thường là một phần của holdings, không cộng vào tổng lần nữa; quyền sở hữu và biểu quyết phụ thuộc cấu trúc pháp lý/hợp đồng. Một khoản bán 45 triệu chỉ có tiền từ bên ngoài khi có người mua và giao dịch được hoàn thành. Không biết toàn bộ có thể bán ở một mức giá chỉ vì chart đã chạm mức đó.

## A3. Ledger 2 — market value không phải tiền nhận được

| Giá quan sát (VND/CP) | Vốn hóa (tỷ VND) | Giá trị thị trường 30 triệu CP bảo đảm (tỷ VND) |
|---:|---:|---:|
| 30.000 | 3.000 | 900 |
| 100.000 | 10.000 | 3.000 |
| 10.000 | 1.000 | 300 |

Chênh lệch vốn hóa không đo dòng vốn chảy vào hoặc ra. Nếu một cổ đông chuyển nhượng, proceeds = tổng số CP thực tế khớp ở mỗi giá × giá thực tế; net proceeds trừ chi phí; realized P&L trừ giá vốn phù hợp. Không dùng last price nhân toàn bộ lượng bán để khẳng định tiền đã nhận. Chỉ dùng sao kê/hồ sơ chuyển nhượng/settlement được phép truy cập hoặc nguồn công bố phù hợp. Bên mua chịu rủi ro giá sau giao dịch; bên bán có thể vẫn chịu rủi ro đối với lượng còn giữ hoặc nghĩa vụ khác.

## A4. Ledger 3 — tài sản bảo đảm, tiền vay, nợ và thu hồi

Cầm cố hoặc biện pháp bảo đảm tương ứng có thể làm tài sản bị hạn chế quyền định đoạt; quyền xử lý phụ thuộc loại bảo đảm, hợp đồng và pháp luật. Không tự động cho rằng mọi cổ phiếu được ngân hàng chấp nhận hoặc định giá theo last price. Khoản giải ngân làm tăng tiền/tài sản và nợ của bên vay, không làm tăng lợi nhuận tương ứng. Phân biệt công ty X, cổ đông A và pháp nhân vay; chỉ ghi nhận nợ công ty khi công ty thực sự có nghĩa vụ.

Ví dụ stress độc lập, không phải ước lượng khoản vay của A: một bên vay có dư nợ 60 tỷ được bảo đảm bằng tài sản định giá 100 tỷ. Sau shock, giá trị 40 tỷ; nếu thực thu khi xử lý 35 tỷ, khoản thiếu 25 tỷ trước chi phí. Chủ nợ có thể có quyền truy đòi/bảo lãnh/tài sản khác; khoản thiếu không nhất thiết là lỗ cuối cùng. Giá 10.000 của X không cho biết số tiền thực thu khi xử lý 30 triệu CP. Không thể tính số tiền vay của A chỉ từ số cổ phiếu và giá.

```mermaid
flowchart TD
    P[Giá tài sản giảm] --> V[Giá trị tài sản bảo đảm giảm]
    V --> C{Vi phạm điều kiện hợp đồng?}
    C -->|Không| M[Theo dõi]
    C -->|Có| A[Đánh giá khả năng bổ sung tài sản hoặc trả nợ]
    A -->|Đáp ứng| M
    A -->|Không đáp ứng| F[Xử lý theo hợp đồng và pháp luật]
    F --> R[Đối chiếu dư nợ với số thu hồi thực tế]
    F -. Áp lực thanh khoản có thể tăng .-> P
```

Giám đốc có thể thực sự mất giá trị tài sản do giải chấp; việc từng bán cổ phiếu có lời không phủ định khoản lỗ sau đó. Ngược lại, một thông cáo kể về mức lỗ chưa đủ để biết tài sản ròng của người đó. Muốn đánh giá phải đối chiếu toàn bộ ledger, không đọc một mẩu tin rồi chọn kết luận.

## A5. Ma trận kiểm tra giả thuyết

| Quan sát | Giả thuyết hợp pháp | Rủi ro cần xem xét | Bằng chứng mạnh hơn |
|---|---|---|---|
| Sở hữu tập trung | Founder/nhà đầu tư chiến lược dài hạn | Minority risk, thanh khoản thấp | BCTC, công bố sở hữu, quyền biểu quyết |
| Giá tăng nhanh | Kỳ vọng lợi nhuận, ngành, tin công khai | Định giá quá cao, thông tin gây hiểu sai | Công bố gốc, kết quả kinh doanh, benchmark |
| Lãnh đạo bán | Đa dạng hóa, trả nợ, kế hoạch cá nhân | Xung đột lợi ích, công bố thiếu | Đăng ký và kết quả giao dịch, hồ sơ chính thức |
| Cổ phiếu bảo đảm | Tài trợ hợp pháp | Tập trung tài sản, covenant, truy đòi | Hợp đồng/công bố được phép tiếp cận |
| Giá sụt mạnh | Thông tin xấu, shock thanh khoản | Bán bắt buộc, vòng xoáy tín dụng | Công bố giải chấp, dữ liệu giao dịch, hồ sơ xử lý |

**Luật và bằng chứng:** Luật Chứng khoán cấm thao túng, nhưng chỉ cơ quan có thẩm quyền và hồ sơ liên quan mới xác lập vi phạm cụ thể. Có thể đánh giá rủi ro cổ phiếu là cao mà chưa biết có vi phạm hay không. Không truy danh tính người giao dịch từ dữ liệu giá/volume, không gán tội cho một doanh nghiệp hay cá nhân dựa trên case giả lập.

## A6. Case nguồn công khai để học cách phân biệt trạng thái

Thông báo UBCKNN ngày 06/11/2026 về xử phạt hành chính liên quan cổ phiếu BCE là một ví dụ nguồn chính thức về một quyết định xử lý cụ thể [S18]. Chỉ rút ra rằng cơ quan quản lý công bố hành vi và biện pháp xử lý trong phạm vi quyết định. Không suy ra vụ này liên quan cầm cố, kịch bản X hay động cơ khác nếu nguồn không nói. Cảnh báo SEC về pump-and-dump là tài liệu giáo dục [S8], không phải bằng chứng về một mã Việt Nam. Khi đọc tin: phân biệt cáo buộc, khởi tố, quyết định xử phạt, bản án và hiệu lực; giữ ngày và phạm vi của nguồn.

## A7. Checklist bảo vệ vốn trước cổ phiếu có cấu trúc sở hữu phức tạp

1. Xác minh số CP đang lưu hành, cổ đông lớn, nhóm liên quan, free float và ngày hiệu lực.
2. So sánh giá tăng với kết quả hoạt động, cash flow, valuation, ngành và thông tin công bố tại thời điểm đó.
3. Phân biệt đăng ký bán, thực hiện bán, chuyển nhượng nội bộ và phát hành mới.
4. Kiểm tra tài sản bị hạn chế, nợ đến hạn, bảo lãnh, RPT và ý kiến kiểm toán; ghi UNKNOWN nếu thiếu.
5. Stress thanh khoản và khả năng thoát, đặc biệt khi sở hữu tập trung và nhiều bên có cùng tài sản bảo đảm.
6. Không mặc định mua vì đã giảm sâu; giá thấp không phải margin of safety nếu nội tại cũng giảm.
7. Nếu bằng chứng không đủ hoặc downside vượt risk budget, WAIT/NO TRADE là lựa chọn nghiên cứu hợp lệ; không cần cáo buộc ai để bảo vệ vốn.

**Bài Case X:** lập ba ledger và bảng chứng cứ; giải thích tại sao 7.000 tỷ vốn hóa tăng không phải 7.000 tỷ tiền mới; tại sao không thể suy ra khoản vay; tại sao forced liquidation không chứng minh chủ ý. Nêu ba giả thuyết thay thế và điều kiện đổi quan điểm. Lời giải gợi ý trong Workbook 4.0.

# Tài liệu nguồn và đọc thêm

Nguồn trực tiếp đã đối chiếu cho bản giáo trình này (công thức/định nghĩa được diễn giải, ví dụ do giáo trình tự tạo):

- [S1] John Bollinger, Bollinger Band Rules: https://www.bollingerbands.com/bollinger-band-rules — W6: chạm band không tự tạo lệnh.
- [S2] TradingView, Volume Profile indicators: basic concepts: https://www.tradingview.com/support/solutions/43000502040-volume-profile-indicators-basic-concepts/ — W7: dữ liệu đầu vào và phương pháp profile/Value Area; kiểm tra thuật toán cụ thể.
- [S3] Fidelity, MACD: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/macd ; TradingView MACD: https://www.tradingview.com/support/solutions/43000502344-moving-average-convergence-divergence-macd-indicator/ — W8: ba đường và tùy chọn moving average.
- [S4] Aswath Damodaran, Valuation Class, NYU Stern: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/equity.html — W15–16: tài liệu học và mô hình định giá.
- [S5] Bailey & López de Prado, The Deflated Sharpe Ratio (2014): https://doi.org/10.2139/ssrn.2460551 — W20: selection bias, non-normality, overfitting.
- [S6] Bailey et al., The Probability of Backtest Overfitting: https://escholarship.org/uc/item/4w1110bb — W20: PBO.

Đọc bổ trợ theo học phần (đề xuất thư mục; chưa rà từng chương/ấn bản): Larry Harris, *Trading and Exchanges*; John Bollinger, *Bollinger on Bollinger Bands*; James Dalton và cộng sự, *Mind Over Markets* (Market Profile khác Volume Profile); Robert Carver, *Systematic Trading*; Ernest Chan, *Quantitative Trading*; Aswath Damodaran, *Investment Valuation*. Học macro từ dữ liệu/văn bản NHNN, Tổng cục Thống kê/cơ quan thống kê hiện hành, Bộ Tài chính và báo cáo doanh nghiệp; kiểm tra lịch, quy chế, công bố và ngày hiệu lực từ sàn/VSDC. Khung CFA/CMT/FRM là hướng tham khảo, không phải tuyên bố tương đương chứng chỉ.


## Nguồn bổ sung cho phiên bản 4.0 (tra cứu ngày 30/11/2026 ICT)

- [S7] MSCI, *Not All Listed Stocks Are Investable: The Concept of Free-Float Market Capitalization*: https://www.msci.com/research-and-insights/quick-take/not-all-listed-stocks-are-investable-the-concept-of-free-float-market-capitalization — phân biệt vốn hóa toàn phần/float; phương pháp riêng của MSCI.
- [S8] SEC Investor.gov, *Pump and Dump Schemes*: https://www.investor.gov/protect-your-investments/fraud/types-fraud/pump-and-dump-schemes — cảnh báo bảo vệ nhà đầu tư.
- [S9] SEC Investor.gov, *Microcap Fraud*: https://www.investor.gov/microcap-fraud — rủi ro thanh khoản và thông tin; bối cảnh Mỹ.
- [S10] Cổng TTĐT Chính phủ, toàn văn Luật 56/2024/QH15: https://xaydungchinhsach.chinhphu.vn/toan-van-luat-sua-doi-bo-sung-mot-so-dieu-cua-luat-chung-khoan-luat-ke-toan-luat-kiem-toan-doc-lap-119241225125001042.htm — văn bản sửa đổi Luật Chứng khoán, không thay thế kiểm tra văn bản hợp nhất và ngày hiệu lực.
- [S11] UBCKNN, nội dung quy định thao túng: https://ssc.gov.vn/webcenter/portal/ubck/pages_r/l/chitit?dDocName=APPSSCGOVVN1620151259 — đối chiếu khung cấm; không sao chép cách thức giao dịch.
- [S12] Văn bản hợp nhất 135/VBHN-VPQH năm 2025, Bộ luật Hình sự, bản tra cứu: https://thuvienphapluat.vn/van-ban/Trach-nhiem-hinh-su/Van-ban-hop-nhat-135-VBHN-VPQH-2025-Bo-luat-Hinh-su-672275.aspx?tab=2 — Điều 211; cần kiểm tra văn bản hiệu lực khi áp dụng.
- [S13] UBCKNN, hướng dẫn CBTT người nội bộ: https://ssc.gov.vn/webcenter/portal/ubck/pages_r/l/chitit?dDocName=APPSSCGOVVN1620163290 — kiểm tra văn bản hiện hành, ngoại lệ và trường hợp áp dụng.
- [S14] SEC Investor.gov, *Investor Alert: Securities-Backed Lines of Credit*: https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/investor-28 — collateral calls và quyền xử lý; không áp tỷ lệ tín dụng Mỹ cho VN.
- [S15] BIS, *Liquid assets at CCPs and systemic liquidity risks*: https://www.bis.org/publ/qtrpdf/r_qt2312.htm (ấn phẩm quý); bài trực tiếp https://www.bis.org/publications/qr-202312/liquid-assets-ccps-and-systemic-liquidity-risks — margin spiral trong bối cảnh CCP/thị trường liên quan, dùng để học cơ chế tương tự.
- [S16] OECD, *The rights and equitable treatment of shareholders and key ownership functions*: https://www.oecd.org/en/publications/g20-oecd-principles-of-corporate-governance-2023_ed750b30-en/full-report/component-5.html — bảo vệ cổ đông thiểu số, RPT.
- [S17] OECD, *Disclosure and transparency*: https://www.oecd.org/en/publications/g20-oecd-principles-of-corporate-governance-2023_ed750b30-en/full-report/component-7.html — sở hữu hưởng lợi, công bố liên quan.
- [S18] UBCKNN, thông báo xử phạt BCE ngày 06/11/2026: https://ssc.gov.vn/webcenter/portal/ubck/pages_r/l/chitit?dDocName=APPSSCGOVVN1620174854 — chỉ dùng phạm vi quyết định, không liên hệ với Case X.

Các công thức và case mở rộng được xây dựng cho mục đích học, không phải dữ liệu thực. Các tài liệu bổ trợ quốc tế mô tả nguyên lý và thông lệ, không phải quy định Việt Nam.
