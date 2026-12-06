# 第 4 章（新版）

這一章的顏色：`\ca{}` 是期貨價格，`\cb{}` 是選擇權給的東西（到期 VIX 平方的期望，也叫遠期變異數），`\cc{}` 是 VIX 自己的變異數，也就是兩者之間的缺口。`\cx{}` 是被抵銷的項。

## ch4｜VIX 期貨的價格

問題：期貨到期時結算在 VIX。到期之前，它該值多少？
終點：
   tex: \ca{F_t} = \sqrt{\cb{E_t\left[\mathrm{VIX}_T^2\right]} - \cc{\mathrm{Var}_t\left(\mathrm{VIX}_T\right)}}
   標：
   - `\ca{F_t}`｜今天的期貨價格
   - `\cb{E_t[\mathrm{VIX}_T^2]}`｜選擇權今天就算得出來的
   - `\cc{\mathrm{Var}_t(\mathrm{VIX}_T)}`｜VIX 自己會動多少

### c4-1｜先看圖：現貨綁不住期貨

類型：圖解

文：
- 黃金期貨被現貨綁住。買現貨、存起來、賣期貨，這個套利讓期貨價格等於現貨加上持有成本。
- VIX 沒有這個套利，因為現貨買不到。
- 2024 年 8 月 5 日收盤，現貨 VIX 是 38.57。16 天後到期的近月期貨結算在 32.10，44 天後到期的次月期貨結算在 30.39。
- 所以期貨的價格要從別的地方來。這一章從期貨每天的損益開始推。

圖：上下兩塊，不用資料檔。
- 上半：左右對照。左邊「黃金」：兩個方塊「現貨」和「期貨」，中間一條實線箭頭，標「買現貨、存起來、賣期貨」。右邊「VIX」：兩個方塊「現貨」和「期貨」，中間的箭頭畫成斷掉的，`\cc` 的顏色，標「現貨買不到」。
- 下半：三根長條，2024 年 8 月 5 日的現貨 38.57（墨色）、近月期貨 32.10、次月期貨 30.39（都用 `\ca` 的顏色）。每根長條上標數值。

術語：
- cost of carry｜持有成本

來源：Cboe 結算價；Cboe VIX 歷史資料

### c4-2｜從期貨一天的損益開始

類型：推導

行：
1. 動作：寫下持有一口期貨一天的損益
   tex: \text{損益} = F_{t+1} - F_t
   為什麼：期貨每天結算。進場的時候不用付錢，所以這個部位今天的價格是 0。
2. 動作：價格是 0 的部位，風險中性的期望損益也是 0
   tex: E_t\left[F_{t+1} - F_t\right] = 0 \quad\Longrightarrow\quad \ca{F_t} = E_t\left[F_{t+1}\right]
   為什麼：一樣東西今天的價格，是它未來報酬的風險中性期望再折現。下標 $t$ 的意思是用今天知道的資訊去算。
3. 動作：同一條式子明天也成立，代進去
   tex: F_{t+1} = E_{t+1}\left[F_{t+2}\right] \quad\Longrightarrow\quad \ca{F_t} = E_t\!\left[E_{t+1}\left[F_{t+2}\right]\right] = E_t\left[F_{t+2}\right]
   為什麼：今天對「明天的預期」再取預期，得到的就是今天的預期。

白話：今天的期貨價格，是市場對明天期貨價格的預期。明天的價格又是對後天的預期。

圖：`data/v2/c4_fan.json`。橫軸是天數（0 到 60），縱軸是期貨價格。24 條路徑用淺灰細線，全部從第 0 天的 20 出發。一條水平線在 20，`\ca` 的顏色加粗，標「每一天，所有路徑的平均都是 20」。第 0 天的起點畫一個實心點，標「今天的價格」。

術語：
- martingale｜鞅（期望值不變的過程）

### c4-3｜一路代到到期日

類型：推導

手上有：
   tex: \ca{F_t} = E_t\left[F_{t+2}\right]

行：
1. 動作：一天一天代下去，直到到期日 $T$
   tex: \ca{F_t} = E_t\left[F_T\right]
2. 動作：到期那天，期貨結算在 VIX
   tex: F_T = \mathrm{VIX}_T
   為什麼：實際的結算值是到期日早上，用 S&P 500 選擇權的開盤價算出來的特別開盤報價。

得到：
   tex: \ca{F_t} = E^{\mathbb Q}_t\left[\mathrm{VIX}_T\right]

白話：期貨價格是市場對到期那天 VIX 的風險中性預期。右上角的 Q 是風險中性測度的記號，之後的期望都是這一種。

圖：和上一頁同一張圖。在第 60 天的右端，把 24 條路徑的終點畫成 24 個小圓點，`\cb` 的顏色。右端加一個括號，標「到期那天的 VIX：有高有低」。水平線的右端標「它們的平均：20」。

術語：
- special opening quotation｜特別開盤報價

來源：Carr 與 Wu〈A Tale of Two Indices〉，Journal of Derivatives，2006

### c4-4｜到期那天的 VIX 量的是哪 30 天

類型：推導

手上有：
   tex: \sigma^2 = \frac{1}{T}\,E\!\left[\int_0^T\sigma_u^2\,du\right]

行：
1. 動作：把第 3 章的定義搬到到期日 $T$，期間換成之後的 30 天
   tex: \mathrm{VIX}_T^2 = \frac{1}{\bar\tau}\,E_T\!\left[\int_T^{T+\bar\tau}\sigma_u^2\,du\right], \qquad \bar\tau = \frac{30}{365}
   為什麼：VIX 的平方是未來 30 天的變異數價格。這裡先不寫乘 100 的單位換算。
2. 動作：今天對兩邊取期望
   tex: \cb{E_t\left[\mathrm{VIX}_T^2\right]} = \frac{1}{\bar\tau}\,E_t\!\left[\int_T^{T+\bar\tau}\sigma_u^2\,du\right]
   為什麼：和上一頁一樣，預期的預期就是預期。
3. 動作：這一段積分寫成兩段相減
   tex: \int_T^{T+\bar\tau}\sigma_u^2\,du = \int_t^{T+\bar\tau}\sigma_u^2\,du - \int_t^{T}\sigma_u^2\,du
   為什麼：兩段都從今天開始。第 3 章的公式給出每一串選擇權的隱含變異數，乘上它的時間長度，就是那一段的預期累積變異數。

得到：
   tex: \cb{E_t\left[\mathrm{VIX}_T^2\right]} = \frac{(T+\bar\tau-t)\,\sigma^2_{t,\,T+\bar\tau} - (T-t)\,\sigma^2_{t,\,T}}{\bar\tau}

白話：長的那一串選擇權減掉短的那一串，剩下的就是到期日之後那 30 天的變異數。這個量叫遠期變異數。它今天就算得出來，不需要模型。

圖：一條時間軸，示意圖，不用資料。三個刻度：「今天」「期貨到期」「到期後 30 天」。時間軸上方畫兩條橫條。上面那條從「今天」到「到期後 30 天」，淺灰，標「長的那一串選擇權」。下面那條從「今天」到「期貨到期」，淺灰，標「短的那一串選擇權」。時間軸下方，從「期貨到期」到「到期後 30 天」畫一條 `\cb` 顏色的粗橫條，標「相減剩下的：到期那天的 VIX 量的這 30 天」。

術語：
- forward variance｜遠期變異數

### c4-5｜期貨要的是一次方，選擇權給的是平方

類型：推導

手上有：
   tex: \ca{F_t} = E_t\left[\mathrm{VIX}_T\right] \qquad\qquad \cb{E_t\left[\mathrm{VIX}_T^2\right]}

行：
1. 動作：寫下到期 VIX 的變異數的定義
   tex: \cc{\mathrm{Var}_t\left(\mathrm{VIX}_T\right)} = \cb{E_t\left[\mathrm{VIX}_T^2\right]} - \left(\ca{E_t\left[\mathrm{VIX}_T\right]}\right)^2
   為什麼：任何一個隨機變數的變異數，都是平方的期望減掉期望的平方。
2. 動作：右邊第二項就是期貨價格的平方
   tex: \cc{\mathrm{Var}_t\left(\mathrm{VIX}_T\right)} = \cb{E_t\left[\mathrm{VIX}_T^2\right]} - \ca{F_t^{\,2}}
3. 動作：移項，開根號
   tex: \ca{F_t} = \sqrt{\cb{E_t\left[\mathrm{VIX}_T^2\right]} - \cc{\mathrm{Var}_t\left(\mathrm{VIX}_T\right)}}

白話：期貨價格一定比「遠期變異數開根號」低。低多少，由 VIX 自己會動多少決定。VIX 選擇權交易的就是這個量。

圖：`data/v2/c4_jensen_pic.json`。橫軸是 VIX 的平方（0 到 1000），縱軸是 VIX。畫根號曲線，墨色。曲線上兩個點：（100，10）和（900，30），用一條直線（弦）連起來，淺灰。在橫軸 500 的地方畫一條垂直的細線。它和曲線的交點（22.36）畫一個 `\cb` 顏色的點，標「先平均再開根號：22.36」。它和弦的交點（20）畫一個 `\ca` 顏色的點，標「先開根號再平均：20。這是期貨價格」。兩個點之間的垂直距離用 `\cc` 顏色的粗線段，標「缺口」。圖下小字：「例子：一半機會 VIX 是 10，一半機會是 30」。

術語：
- Jensen's inequality｜Jensen 不等式
- vol of vol｜波動率的波動率

來源：Carr 與 Wu（2006）

### c4-6｜缺口的近似：把根號展開

類型：推導

手上有：
   tex: \ca{F_t} = E\left[\sqrt{x}\right], \qquad x = \mathrm{VIX}_T^2, \qquad m = \cb{E[x]}

行：
1. 動作：根號在 $m$ 附近做 Taylor 展開到二階
   tex: \sqrt{x} \approx \sqrt{m} + \frac{x-m}{2\sqrt{m}} - \frac{(x-m)^2}{8\,m^{3/2}}
   為什麼：根號的一階導數是 $1/(2√x)$。二階導數的大小是 $1/(4x√x)$，符號是負的，展開時還要再乘 ½。
2. 動作：兩邊取期望
   tex: E\left[\sqrt{x}\right] \approx \sqrt{m} + \frac{\cx{E[x-m]}}{2\sqrt{m}} - \frac{\cc{E\left[(x-m)^2\right]}}{8\,m^{3/2}}
   為什麼：$m$ 是 $x$ 的期望，所以中間那一項的期望是 0。最後一項的分子是 $x$ 的變異數。

得到：
   tex: \ca{F_t} \approx \cb{\sqrt{m}} - \frac{\cc{\mathrm{Var}\left(\mathrm{VIX}_T^2\right)}}{8\,m^{3/2}}

白話：第一項是遠期變異數開根號。第二項叫凸性修正。Lin 在 2007 年替 VIX 期貨定價，用的就是這個近似。

圖：`data/v2/c4_taylor.json`。橫軸是 VIX 的平方（0 到 1600），縱軸是 VIX。畫根號曲線（`sqrt`，墨色粗線）和二階展開的拋物線（`second_order`，`\cc` 的顏色，虛線）。在橫軸 400 的地方畫一條垂直的細線，標「展開的中心 $m$」。中心附近標「這裡兩條線貼在一起」。右側標「離中心遠的地方，拋物線彎得太多」。

術語：
- convexity correction｜凸性修正

來源：Lin〈Pricing VIX Futures〉，Journal of Futures Markets，2007

### c4-7｜這個近似什麼時候會壞

類型：圖解

文：
- 例子：到期的 VIX 是對數常態分布，期望值是 20，三個月後到期。精確的期貨價格是 20。
- VIX 自己的年化波動率是 30% 的時候，二階近似給 19.99。60% 的時候給 19.79。
- 100% 的時候給 17.80。140% 的時候給 6.07。
- VIX 自己的波動越大，分布越寬，落在離中心很遠的機會越多。上一頁的拋物線在那裡彎得太多，所以近似失準。
- 第 6 到 8 章那篇論文解決的就是這件事。它不展開，直接把平方根的期望算出來。

圖：`data/c4_jensen.json` 的 `rows`。橫軸是 VIX 自己的年化波動率（30%、60%、100%、140%），縱軸是價格。三條線：遠期變異數開根號（`sqrt_E_X2`，`\cb` 的顏色）、精確的期貨價格（`exact`，`\ca` 的顏色，水平線）、二階近似（`second_order`，灰色虛線）。每個點標數值。

術語：
- lognormal｜對數常態
