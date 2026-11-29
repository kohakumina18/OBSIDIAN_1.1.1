# WORKBOOK & ANSWER KEY — ACADEMY 4.0

Không đọc đáp án trước khi làm bài trong `01_Giao_trinh.md`. Mọi ví dụ đều giả lập. Tự chấm phần tính toán và sử dụng rubric cho phần lập luận mở. Đáp án mở chỉ là phương án mẫu, không phải duy nhất.

## Học phần I

### W1 — Execution

450 CP: 100×25.000 + 200×25.050 + 150×25.100 = 11.275.000 VND. VWAP = 11.275.000/450 = 25.055,56. Spread = 25.000−24.950 = 50 VND. Không còn dư lệnh. Nếu mua 800: 600 khớp (100+200+300), 200 chờ tại 25.100 nếu lệnh còn hiệu lực. Chart price là giao dịch đã khớp, không bảo đảm có bên đối ứng tại đó.

### W2 — Expectancy

Gross = 0,45×6%−0,55×4% = 0,5%; net = 0,5%−0,4% = 0,1%. Break-even = (4+0,4)/(6+4)=44%. Loss = 12.000.000×(0,06+0,004)=768.000 VND; loss/NAV = 0,96%. Tăng win rate chỉ cải thiện expectancy nếu các yếu tố còn lại giữ nguyên; thực tế average win/loss, costs và số lượng giao dịch có thể đổi.

### W3 — Statistics

Mean = 0%. Sample SD = √[(16+0+16)/2] = 4 điểm %. Compounded return = (0,96×1×1,04)−1 = −0,16%. Giảm 25% cần tăng 0,25/0,75 = 33,33%. Volatility đo mức phân tán theo cả chiều lên và xuống, không chỉ khoản lỗ.

### W4 — Costs

Gross = 1.000×(20.500−20.000)=500.000 VND. Cost = 20.000.000×0,004=80.000. Net=420.000 (2,1% vốn mua). Cần biết giới hạn giá, thanh khoản/khối lượng bên mua, thời điểm và quyền bán, thứ tự khớp, chi phí, ít nhất 3 yếu tố. Không giả định stop tự khớp khi không có bid.

## Học phần II

### W5 — Moving averages

SMA3 tại bar 3=(20+22+24)/3=22; bar 4=(22+24+23)/3=23. EMA3 α=0,5; seed 20; bar 2=21; bar 3=22,5; bar 4=22,75. EMA pha trộn quan sát mới và trạng thái quá khứ nên thay đổi không tức thời theo giá.

### W6 — Bollinger Bands

Mean=11, variance population=(4+1+0+1+4)/5=2; SD=1,4142. Upper=13,8284; lower=8,1716; %B=(13−8,1716)/5,6568≈0,8536; BW≈51,43%. Squeeze chỉ đo bands hẹp tương đối; chưa biết hướng phá vỡ. Band walk: giá giữ sát biên trong trend; mean reversion: giá lệch khỏi mean rồi quay lại, không đảm bảo xảy ra.

### W7 — Volume Profile

Tổng volume=1.200, POC=102 (500 CP). Weighted sum = 100×100+101×300+102×500+103×200+104×100=122.300. VWAP=101,9167. VA mục tiêu 840: POC 500, thêm 101 (300)=800, thêm 103 (200)=1.000; VAL=101, VAH=103 theo phương pháp minh họa cho phép vượt mục tiêu. Thay bin có thể gộp volume, POC/VWAP dựa trên bin đại diện có thể khác; VWAP từ tick chính xác không thay đổi khi chỉ thay hình ảnh. Không có dữ liệu tương lai hay danh tính bên mua/bán trong POC.

### W8 — MACD

EMA5=50+(53−50)/3=51. EMA10=50+3×2/11≈50,54545. MACD≈0,45455. Signal=0+(2/9)×0,45455≈0,10101. Histogram≈0,35354. Trước đó MACD=0, signal=0; theo định nghĩa <= rồi >, có bullish crossover. Nếu nền tảng dùng strict < thì điều kiện khác; phải khóa rule. Kiểm tra BB-only/BB+MACD trên OOS, cùng execution, cost, exposure; đối chiếu số tín hiệu, return distribution và confidence intervals.

## Học phần III

### W9 — Time value

FV=50.000.000×1,06^3=59.550.800 VND. Real return một năm=1,06/1,04−1≈1,923%. Transmission có thể đứt nếu ngân hàng không mở tín dụng vì rủi ro, hoặc doanh nghiệp không vay do cầu yếu.

### W10 — Credit and banking

NIM=(100−60)/1.000=4%. EBIT mới=80×0,75=60; interest=20×1,5=30; coverage=2× (cũ 4×). Người vay chịu chi phí cao; người gửi tiền có thể nhận lợi suất cao hơn; ngân hàng hưởng/thiệt tùy repricing, funding mix và chất lượng tín dụng.

### W11 — FX

Net USD payable=200.000−80.000=120.000 USD. VND mất giá 1.000 VND/USD làm nghĩa vụ ròng tăng 120 triệu VND theo giả định. Dầu tăng: doanh thu upstream có thể tăng; chi phí vận tải/nguyên liệu tăng; tỷ giá/lạm phát và chính sách có thể bị ảnh hưởng. Kiểm tra hợp đồng, hedge, tồn kho, truyền dẫn giá.

### W12 — News

AR=4%−2,5%=1,5 điểm %. Các giả thuyết thay thế: tin khác cùng ngày; ngành có catalyst riêng; kỳ vọng đã phản ánh trước công bố. Đối chiếu công bố chính thức/BCTC và dữ liệu giao dịch/benchmark theo timestamp. Nếu phản ứng biến mất sau khi điều chỉnh yếu tố ngành hoặc có tin khác giải thích tốt hơn, hạ độ tin cậy thesis.

## Học phần IV

### W13 — Accounting

Gross profit=120−75=45; EBIT=45−20=25; NI=25−5−4=16. Bán chịu làm tăng receivables; CFO còn phụ thuộc thời điểm chi tiền, công nợ đầu kỳ, tồn kho, thuế và các khoản khác. Không thể suy ra chính xác CFO từ doanh thu bán chịu.

### W14 — Earnings quality

CFO/NI=40/100=40%; FCF đơn giản=40−65=−25. Phải thu tăng có thể do tăng trưởng bán hàng, kéo dài tín dụng, khách chậm trả hoặc khác biệt thời điểm ghi nhận. Kiểm tra revenue growth, aging, bad debt provision, subsequent cash receipts nếu có, chính sách tín dụng và peer.

### W15 — Ratios

Operating margin=75/500=15%; NOPAT=75×0,8=60; ROIC=60/400=15%. EV=600+200−50=750; EV/EBITDA=7,5×. Cần thống nhất đơn vị, kỳ báo cáo và điều chỉnh EV nếu có quyền lợi khác.

### W16 — DCF

Operating value=12/(0,11−0,03)=150 tỷ. Equity=150−30+10=130 tỷ; giá=13.000/CP; MOS=(13.000−10.000)/13.000≈23,08%. WACC=13%: operating value=12/0,10=120 tỷ; equity=100 tỷ; giá=10.000; MOS=0. Định giá nhạy với assumptions.

## Học phần V

### W17 — Strategy specification mẫu

H1: BB breakout có net expectancy OOS cao hơn baseline cùng universe. Universe point-in-time, daily data; BB20,2 dùng close, population SD đã xác minh; signal close T vượt upper với close trước không vượt; entry earliest T+1 eligible; exit sau 10 phiên nếu có thể bán hoặc rule khác khóa trước; equal notional giới hạn theo risk/liquidity; chi phí thật theo thời kỳ; benchmark đơn giản breakout hoặc buy-and-hold total return cùng universe và khoảng thời gian. Falsification: net improvement không có bằng chứng OOS hoặc vi phạm risk budget. Không tối ưu trên test cuối.

### W18 — Metrics

Cumulative=120/100−1=20%; MDD=(110−88)/110=20%; cần hồi 110/88−1=25%. Expectancy net=(3−2+1−1)/4=0,25%; PF=(3+1)/(2+1)=1,333 nếu vốn mỗi giao dịch bằng nhau. PF không đánh giá chuỗi thua/volatility.

### W19 — Audit

Survivorship: phải có universe lịch sử; same-close execution: cần thời điểm tín hiệu thực sự có thể biết, chuyển entry sang mốc eligible sau đó; fees=0: tính explicit/implicit costs; corporate actions: lưu raw và adjusted/total return phù hợp; chọn Sharpe toàn mẫu: tách train/validation/test, ghi tất cả trials; OOS thiếu: freeze và test chưa sử dụng. Không biết mức sai lệch P&L khi chưa chạy lại. Timeline: close T hoàn thành → tính signal → lệnh được phép sau T → fill theo model → mark-to-market → log. Không nhìn trước.

### W20 — Walk-forward

Train 1–3, test 4; train 2–4, test 5; train 3–5, test 6; train 4–6, test 7; train 5–7, test 8. Nếu dùng năm 8 làm holdout cuối độc lập thì không dùng kết quả đó để chọn mô hình. Purge/gap theo horizon label; stress chi phí, delayed entry, tham số lân cận, regime, sector/liquidity, loại vài giao dịch cực trị; kiểm tra forward paper sau freeze.

## Học phần VI

### W21 — Portfolio

A=36 triệu, B=31,5, cash=30, NAV=97,5 triệu. Return=−2,5%. Weights cuối: A=36/97,5≈36,92%; B≈32,31%; cash≈30,77%. Xét correlation trong stress, sector/factor exposures, liquidity, downside và rủi ro chung thay vì đếm số mã.

### W22 — Sizing

Budget=200.000.000×0,005=1.000.000. Risk/CP=(30.000−28.500)+30.000×(0,004+0,006)=1.800. Q=floor(1.000.000/1.800)=555; lot giả định 100 => 500 CP. Nếu khớp thoát 27.000, lỗ giá 1.500.000, cost 60.000 (0,4% vốn mua), tổng 1.560.000=0,78% NAV, giả định không chi phí khác. Không cộng dự phòng slippage 0,6% lần nữa vì mức khớp thực tế đã phản ánh giá bất lợi. Kịch bản gap vượt budget.

### W23 — Thesis

Mua: giá giảm quá mức so với khả năng sinh tiền dài hạn; không mua: lợi nhuận mang tính chu kỳ, nợ và pha loãng khiến P/E trailing đánh lừa. Kiểm chứng BCTC/thuyết minh, công bố doanh nghiệp, dữ liệu ngành/peer. Catalyst có thể là phục hồi cash conversion đã xác minh; invalidation nếu nợ quá hạn/lợi nhuận bền vững suy giảm hoặc valuation sau stress không còn hấp dẫn. WAIT nếu chưa đủ bằng chứng.

### W24 — Scenarios

Khi chưa có xác suất, trình bày range −20% đến +15% theo giả định, base +3%, không tính expected return. Với p minh họa: 0,2×15+0,6×3−0,2×20=+0,8%. Không suy ra xác suất thực; kiểm tra thêm tail scenarios, costs và portfolio concentration.

## Học phần VII

### W25 — Data contract mẫu

Fields: instrument_id, exchange, bar_start, bar_end, timezone, open, high, low, close, volume, unit, provider; bổ sung fetched_at, available_at, adjustment, version, quality status. Không gọi đây là schema provider thật. Rules: high≥max(open,close), low≤min(open,close), volume≥0, unique instrument/bar_end/version, valid session; thêm units/freshness. Duplicate: quarantine/reconcile version; missing: distinguish closed session vs provider failure; stale: block confirmed signal.

### W26 — Test suite mẫu

| Case | Expected |
|---|---|
| Bar chưa đóng | Không phát confirmed signal |
| Duplicate bar | Không nhân đôi feature/alert |
| Missing bar | Báo gap; không tự forward-fill thiếu kiểm soát |
| Restart | Khôi phục state; alert key không trùng |
| Stale provider | Degraded/blocked; log source/time |
| Intrabar crossover biến mất | Không phát confirmed crossover theo bar-close rule |

### W27 — Agent evaluation

Contract: snapshot ID, as-of, evidence list, facts, inference, hypotheses, contradictions, uncertainty, proposed action, risk veto, missing data. Test: thiếu giá → UNKNOWN/WAIT; nguồn mâu thuẫn → reconciliation, không chọn tùy ý; tin đồn → nhãn unverified; risk veto → block; vote trùng input → không coi độc lập. AI không đặt lệnh; code tính risk và ghi audit.

### W28 — Capstone

Không có đáp án định lượng cố định. Dùng checklist: dữ liệu freeze và lineage; valuation assumptions; indicators parity; strategy specification; benchmark + costs + OOS; downside/sizing/liquidity; counterarguments; decision/invalidation; AMSTE paper-only. Không có dữ liệu sạch thì báo PARTIAL; không có forward test thì không tuyên bố validated live.

# Worksheet — Decision Journal (copy mỗi lần)

| Trường | Điền |
|---|---|
| Ngày/giờ + horizon | |
| Mã/universe + nguồn/timestamp | |
| Thesis (1–3 câu) | |
| VERIFIED / INFERENCE / HYPOTHESIS / UNKNOWN | |
| Bull/Base/Bear + trigger | |
| Benchmark, entry/exit, chi phí | |
| NAV, exposure, planned risk, stressed risk | |
| Điều gì bác bỏ thesis? | |
| Action / WAIT / NO TRADE | |
| Review sau quyết định: kết quả và chất lượng quy trình | |

# Worksheet — Correction Log

| Ngày | Khái niệm | Tôi hiểu sai gì? | Giải thích đúng | Bài retest mới | Kết quả | Trạng thái |
|---|---|---|---|---|---|---|
| | | | | | | |

# Milestone scorecard

| Milestone | Giải thích /20 | Toán /25 | Ứng dụng /35 | Phản chứng /20 | Tổng | Lỗi nghiêm trọng đã sửa? | Pass? |
|---|---:|---:|---:|---:|---:|---|---|
| W4 | | | | | | | |
| W8 | | | | | | | |
| W12 | | | | | | | |
| W16 | | | | | | | |
| W20 | | | | | | | |
| W24 | | | | | | | |
| W28 | | | | | | | |

# Foundation retest sau W4 (không có đáp án ngay)

1. Ask 18.100 (100), 18.150 (300), 18.200 (200); bid 18.050 (300), 18.000 (200). Mua LO 500 @18.200: fills, VWAP, spread; mua 750: residual; bán LO 400 @18.000: fills và VWAP.
2. Win rate 48%, win +5,5%, loss −4%, cost 0,45%. Tính net/gross/BE win rate. Giải thích risk của 5 lệnh thua liên tiếp.
3. NAV 90 triệu, vị thế 18 triệu, stop 5%, cost 0,4%; so sánh loss nếu thoát ở −5% và −9%. Giải thích vì sao stop không phải maximum loss.
4. Nêu khác biệt giữa giá raw và total-return series; giải thích timeline signal/fill; đưa một ví dụ look-ahead.

Chấm lại theo 100 điểm: execution 30, expectancy 30, risk 20, timeline/giải thích 20. Đạt 80 và không sai chiều khớp/dấu expectancy; nếu chưa đạt, sửa lỗi rồi kiểm tra với số khác. Đây là gate sau giảng dạy, không phải điều kiện trước W1.


# ĐÁP ÁN ĐÀO SÂU 4.0 — 28 tuần

Chỉ mở sau khi tự giải. Các đáp án định tính là mẫu lập luận, không phải cách duy nhất đúng. Các số liệu đều giả lập.

| Tuần | Lời giải / tiêu chí |
|---|---|
| W1 | Vốn hóa 80 triệu × 25.000 = 2.000 tỷ; sở hữu chiến lược 75%; float giả định 20 triệu, giá trị 500 tỷ. Không biết giá bán thực tế cho toàn bộ lượng CP. |
| W2 | Sau vay tiền 140, nợ 40; sau mua tài sản 120, tiền 20, NAV 100 triệu. Sau shock: 90+20−40=70 triệu. Bên vay mất 30 triệu vốn ròng; chủ nợ chịu credit risk nếu nghĩa vụ không được thanh toán. |
| W3 | Cả hai mean 0%. A có biến động và lỗ 6% từ đỉnh tại bước cuối; B không biến động trong mẫu. Return ghép lãi A = 1,02³×0,94−1 ≈ −0,246448%; B=0%. |
| W4 | Giả thuyết hợp pháp: bất ngờ thông tin, nhu cầu tái cân bằng, thanh khoản mỏng. Giả thuyết cần kiểm chứng: cung cầu không phản ánh giao dịch độc lập thực sự. Nguồn: công bố, dữ liệu theo phiên, sự kiện ngành, kết luận cơ quan quản lý nếu có; chart không đủ. |
| W5 | Cùng O=100, H=110, L=90, C=102 có thể đi 100→110→90→102 hoặc 100→90→110→102; volume giống vẫn không cho biết thứ tự. |
| W6 | BB dùng SD mức giá, phụ thuộc trend; return volatility đo thay đổi tương đối. Confounders: regime, chi phí, thay đổi volatility, selection bias. |
| W7 | POC=20.000; VWAP=(1.000×20.000+500×24.000)/1.500≈21.333,33. Không chỉ báo nào bắt buộc giá quay đến 24.000. |
| W8 | Histogram=−0,5−(−0,8)=+0,3. MACD vẫn âm; EMA nhanh dưới EMA chậm theo cấu hình chuẩn; không đủ chứng minh trend dài hạn. |
| W9 | PV 1 năm: 100/1,08≈92,59 và 100/1,12≈89,29 triệu; PV 5 năm: 100/1,08^5≈68,06 và 100/1,12^5≈56,74 triệu. Giữ nguyên cash flow, horizon và giả định discount rate. |
| W10 | LTV thô 30/60=50%; sau shock 30/36≈83,33%; thiếu 30−24=6 tỷ trước chi phí. Cần điều khoản định giá, ngưỡng bổ sung tài sản, quyền truy đòi/bảo lãnh. |
| W11 | Giá trị tăng 1 triệu×2.000=2 tỷ, net buy bằng 0 theo đề. Cần số chứng chỉ lưu hành, creation/redemption, dữ liệu quỹ và ngày. |
| W12 | Ví dụ: doanh nghiệp vay lãi thả nổi có thể hưởng lợi; người gửi tiền có thể chịu giảm lãi; ngân hàng phụ thuộc NIM và funding. Kiểm tra tốc độ truyền dẫn, nhu cầu tín dụng, lạm phát/FX và rủi ro tín dụng. |
| W13 | 40/120=33,33%, giảm 6,67 điểm % tỷ lệ sở hữu. Giá trị kinh tế phụ thuộc giá phát hành, quyền mua, tiền mới và hiệu quả vốn. |
| W14 | CFO/net income=20%. Có thể do tăng bán chịu, mùa vụ, thu hồi chậm hoặc chất lượng doanh thu yếu. Đọc thuyết minh, aging, khách hàng liên quan, dòng tiền kỳ sau. Không kết luận thất thoát 80 tỷ. |
| W15 | EV đơn giản=2.000+700−300=2.400 tỷ. Nợ cá nhân không tự động là nợ công ty; kiểm tra bảo lãnh/nghĩa vụ thực tế. |
| W16 | g=11%−48/800=5%; nếu r=13%, g=7% khi giữ V, FCF1. Không phải dự báo; g là giả định hàm ý trong mô hình. |
| W17 | Ví dụ H1 giá phản ánh kỳ vọng lợi nhuận mới; H2 shock thanh khoản tạm thời. Đăng ký event, đo forward returns so benchmark, đọc công bố và earnings revisions; kiểm tra reversal. Không suy ra thao túng. |
| W18 | AR +3 và −2 điểm %, CAR +1 điểm %. Confounders: tin ngành, tin doanh nghiệp khác cùng ngày, biến động FX/thị trường. |
| W19 | Stop chưa chắc thực thi trong suspension; lưu pending order, không tạo fill giả. NAV đánh dấu theo chính sách minh bạch, stress giá không thanh lý được; báo gap và kiểm tra quy định sau khi giao dịch lại. |
| W20 | Precision=12/100=12%; recall=12/20=60%. Chỉ đúng trên nhãn xác minh được; trường hợp chưa điều tra có thể là unknown, không chắc negative. |
| W21 | Loss NAV=0,25×40%+0,15×40%=16%, giả định cash không đổi. Cần sơ đồ sở hữu, báo cáo hợp nhất và liên kết nghĩa vụ có nguồn. |
| W22 | Planned loss=30 triệu×6,4%=1,92 triệu=0,96% NAV. Stress loss=30 triệu×22,4%=6,72 triệu=3,36% NAV. Chênh 4,8 triệu=2,4 điểm % NAV. |
| W23 | Đa dạng hóa, trả nợ hợp pháp, thay đổi sở hữu là giả thuyết thay thế. Xác minh công bố trước/sau, nghĩa vụ nợ nếu công khai, BCTC và thanh khoản. WAIT/REDUCE dựa trên risk budget, không cần gán ý định. |
| W24 | Case X: giá và sở hữu là giả định, không VERIFIED về đời thật. Ba ledger phân biệt CP, tiền đã nhận, nợ. Dữ liệu thiếu: executed VWAP, giá vốn, dư nợ, điều khoản, quyền truy đòi. |
| W25 | Ba status: planned/disclosed transaction, completed transaction, unverified claim. Có event date, available_at, quantity, actual vs planned, source ID, revision; tin không nguồn không được đưa vào confirmed holdings. |
| W26 | Tin đồn: research note/UNKNOWN, không tự bán. Công bố chưa có kết quả: theo dõi planned, không giảm holdings giả định. Stale snapshot: data veto, không phát confirmed signal. |
| W27 | Claim ID, subject/instrument, event/available_at, source IDs, status, extracted value/unit, alternatives, gaps, risk action. Tests: tin không nguồn, planned vs executed, trùng tên, snapshots khác ngày, nợ cá nhân vs công ty; không kết luận vượt nguồn. |
| W28 | Rubric: 20 cơ chế; 25 công thức/ledger; 35 evidence, research và stress; 20 phản chứng/rủi ro. Không bắt buộc kết luận mua hoặc chiến lược có lãi. |

## Forensic Case X — Mẫu sổ phân tích có thể copy

### Ledger 1: Shares

| As-of | Subject | Opening shares | Confirmed acquisition | Confirmed disposal | Closing shares | Encumbered shares (subset) | Source/status |
|---|---|---:|---:|---:|---:|---:|---|
| Giả lập | A | 85 triệu | 0 (giả định đơn giản) | 45 triệu | 40 triệu | 30 triệu | SYNTHETIC |

Nếu có mua thêm hoặc chuyển nhượng nội bộ, phải cập nhật từ chứng từ; không dùng hàng trên như dữ kiện về một vụ thật. Nếu người đứng tên khác chủ hưởng lợi, không cộng trùng.

### Ledger 2: Cash

| Chủ thể | Sự kiện | Cash in | Cash out | Nguồn giá và lượng thực hiện | Trạng thái |
|---|---|---:|---:|---|---|
| A | Chuyển nhượng thứ cấp | UNKNOWN | UNKNOWN | Chưa biết giá khớp và phí | UNKNOWN |
| X | Phát hành mới | Không có trong đề | Không xác định | Đề không nêu phát hành | N/A |
| Bên vay | Giải ngân | UNKNOWN | UNKNOWN | Chưa có hợp đồng/kết quả | UNKNOWN |

### Ledger 3: Debt and collateral

| Bên vay | Chủ tài sản | Số CP bảo đảm | Giá trị tham chiếu | Dư nợ | Điều khoản xử lý | Actual recovery | Trạng thái |
|---|---|---:|---:|---:|---|---:|---|
| UNKNOWN | A (giả định) | 30 triệu | 3.000 tỷ ở 100.000; 300 tỷ ở 10.000 | UNKNOWN | UNKNOWN | UNKNOWN | SYNTHETIC |

Không suy ra lợi nhuận ròng, loan amount hoặc loss của ngân hàng từ bảng trên. Khoản vay có nghĩa vụ trả; giá trị thị trường của collateral khác số thu hồi thực tế. Nếu đủ số liệu, đối chiếu tài sản ròng theo chủ thể và thời điểm; không cộng tiền vay như lãi. Tham khảo Case X trong giáo trình.

### Evidence & Counterfactual Register

| Claim | Nguồn | Date/available_at | Fact/Inference/Hypothesis/Unknown | Alternative explanation | What changes my mind | Risk response |
|---|---|---|---|---|---|---|
| | | | | | | |

### Risk review bổ sung (chọn 1 case/phase)

- Liệt kê 3 sự kiện đã xác minh hoặc ghi rõ SYNTHETIC.
- Tính một chỉ số có đơn vị và cơ sở đúng.
- Liệt kê hai giải thích khác, một điều kiện bác bỏ và ba dữ kiện thiếu.
- Nêu downside, khả năng thoát và lý do WAIT nếu chưa có bằng chứng.

Không chấm điểm theo việc người học có phát hiện được “thế lực ngầm” hay không. Chấm theo chất lượng nguồn, logic và khả năng không vượt quá bằng chứng.
