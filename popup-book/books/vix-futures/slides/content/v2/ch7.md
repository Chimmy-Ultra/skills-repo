# 第 7 章（新版）

這一章的顏色：`\ca{}` 是變異數和連續擴散的部分，`\cb{}` 是跳躍的部分，`\cc{}` 是平方根和期貨價格。`\cx{}` 是被抵銷的項。

在這一章的文字裡，帶下標的符號直接寫成 σ_V、μ_V 這種樣子（底線後面是下標）。

## ch7｜精確公式怎麼來的

問題：平方根的期望沒有公式。要怎麼把它換成算得出來的東西？
終點：
   tex: \cc{F_t} = \frac{100}{2\sqrt{\pi}}\int_0^\infty\frac{1 - e^{-sb}\,\ca{f\left(-sa;\,\tau,\,V_t\right)}}{s^{3/2}}\,ds
   標：
   - `\cc{F_t}`｜期貨價格
   - `\ca{f}`｜變異數的動差生成函數，有公式
   - `s`｜積分的變數，是一個正的實數

### c7-1｜要算的東西，和它的麻煩

類型：推導

手上有：
   tex: \cc{F_t} = E_t\left[\mathrm{VIX}_T\right] \qquad\qquad \mathrm{VIX}_T^2 = a\,\ca{V_T} + b

行：
1. 動作：把到期的 VIX 用上一章的結果換掉
   tex: \cc{F_t} = 100\,E_t\left[\sqrt{a\,\ca{V_T} + b}\right]
   為什麼：VIX 的報價是百分比，所以前面乘 100。
2. 動作：看清楚麻煩在哪裡
   tex: E_t\left[\sqrt{a\,\ca{V_T} + b}\right] \;\ne\; \sqrt{a\,E_t\left[\ca{V_T}\right] + b}
   為什麼：到期變異數的期望很好算，第 6 章已經有公式。可是第 4 章說過，期望不能直接搬進根號裡面。

白話：要直接算平方根的期望，得知道到期變異數的整個機率分布。有跳躍的時候，這個分布沒有簡單的公式。可是「變異數的指數的期望」有公式。接下來三頁要把平方根換成指數。

圖：`data/v2/c7_density.json`。橫軸是三個月後的瞬間變異數（0 到 0.16）。左邊的縱軸是機率密度：畫 `density`，`\ca` 的顏色，曲線下方淡淡填色，標「三個月後的變異數可能落在哪裡」。右邊的縱軸是 VIX：畫 `payoff_vix`，`\cc` 的顏色，標「每一個變異數對應的 VIX」。圖下小字：「今天的 VIX 是 15.63，SV 參數」。

### c7-2｜一個可以代替平方根的積分

類型：推導

行：
1. 動作：先看這個積分，把它叫做 $I(x)$
   tex: I(x) = \int_0^\infty\frac{1 - e^{-sx}}{s^{3/2}}\,ds
   為什麼：$x$ 是任何一個正數，它只出現在指數裡。如果這個積分剛好和 $√x$ 成正比，就可以拿它來代替平方根。
2. 動作：換變數 $u = sx$
   tex: s = \frac{u}{x}, \qquad ds = \frac{du}{x}
3. 動作：代進去
   tex: I(x) = \int_0^\infty\frac{1 - e^{-u}}{(u/x)^{3/2}}\cdot\frac{du}{x} = \frac{x^{3/2}}{x}\int_0^\infty\frac{1 - e^{-u}}{u^{3/2}}\,du

得到：
   tex: I(x) = \cc{\sqrt{x}}\,\int_0^\infty\frac{1 - e^{-u}}{u^{3/2}}\,du

白話：$x$ 整個被提到積分的外面，變成 $√x$。剩下的積分裡沒有 $x$，它是一個常數。

圖：`data/v2/c7_identity.json`。橫軸是 $s$（0 到 12，線性刻度），縱軸是被積函數的值。兩條曲線：$x$ = 1（`x1`，墨色）和 $x$ = 4（`x4`，`\cc` 的顏色），曲線下方各自淡淡填色。標「$x$ 變成 4 倍，整塊面積變成 2 倍」。

### c7-3｜算出那個常數

類型：推導

手上有：
   tex: \int_0^\infty\left(1 - e^{-u}\right)u^{-3/2}\,du

行：
1. 動作：分部積分。括號那一項拿去微分，$u$ 的次方那一項拿去積分
   tex: = \left[-2\,u^{-1/2}\left(1 - e^{-u}\right)\right]_0^\infty + 2\int_0^\infty u^{-1/2}\,e^{-u}\,du
   為什麼：$u$ 的 −3/2 次方積分之後是 −2 乘上 $u$ 的 −1/2 次方。括號那一項微分之後是指數函數。
2. 動作：方括號那一項在兩端都是 0
   tex: \left[-2\,u^{-1/2}\left(1 - e^{-u}\right)\right]_0^\infty = 0
   為什麼：$u$ 很大的時候，$u$ 的 −1/2 次方趨近 0。$u$ 很小的時候，括號大約等於 $u$，乘起來是 $√u$，也趨近 0。
3. 動作：剩下的積分是 Gamma 函數在 ½ 的值
   tex: \int_0^\infty u^{-1/2}\,e^{-u}\,du = \Gamma\!\left(\tfrac12\right) = \sqrt{\pi}
   為什麼：令 $u = z²$，它就變成高斯積分：鐘形曲線底下的總面積。

得到：
   tex: \cc{\sqrt{x}} = \frac{1}{2\sqrt{\pi}}\int_0^\infty\frac{1 - e^{-sx}}{s^{3/2}}\,ds

白話：左邊是平方根。右邊沒有平方根，$x$ 只出現在指數裡。

圖：示意圖，不用資料。畫鐘形曲線（高度是 e 的 −z² 次方，$z$ 從 −3 到 3），曲線下方用 `\cc` 的顏色淡淡填滿，標「這塊面積是 √π」。

術語：
- integration by parts｜分部積分
- Gamma function｜Gamma 函數

來源：Zhu 與 Lian（2011）附錄

### c7-4｜取期望：平方根變成指數

類型：推導

手上有：
   tex: \cc{\sqrt{x}} = \frac{1}{2\sqrt{\pi}}\int_0^\infty\frac{1 - e^{-sx}}{s^{3/2}}\,ds

行：
1. 動作：$x$ 換成到期的 VIX 平方，兩邊取期望
   tex: E\left[\cc{\sqrt{a\,V_T + b}}\right] = \frac{1}{2\sqrt{\pi}}\int_0^\infty\frac{1 - E\left[e^{-s\left(a\,V_T + b\right)}\right]}{s^{3/2}}\,ds
   為什麼：期望和積分都是加總，所以順序可以交換。
2. 動作：指數拆成兩個相乘
   tex: E\left[e^{-s\left(a\,V_T + b\right)}\right] = e^{-sb}\,E\left[e^{-sa\,\ca{V_T}}\right]
   為什麼：$b$ 是常數，所以含 $b$ 的那一半可以移到期望的外面。
3. 動作：替剩下的期望取一個名字
   tex: \ca{f(\phi)} = E_t\left[e^{\phi\,\ca{V_T}}\right], \qquad \phi = -sa
   為什麼：這種「指數的期望」叫動差生成函數。

白話：原本要算平方根的期望。現在只要對每一個 $s$ 算一次指數的期望，再對 $s$ 積分。

圖：流程圖，不用資料。左邊一個方塊「平方根的期望」，`\cc` 的邊框，下面標「沒有公式」。中間一個箭頭，箭頭上標「上一頁的恆等式」。右邊一個方塊「指數的期望」，`\ca` 的邊框，下面標「有公式，接下來推」。

術語：
- moment generating function｜動差生成函數

### c7-5｜指數的期望滿足一條方程

類型：推導

行：
1. 動作：把今天的變異數和剩餘時間寫進來
   tex: \ca{f(\phi;\,\tau,\,V)} = E\left[e^{\phi V_T}\,\middle|\,V_t = V\right], \qquad \tau = T - t, \qquad f(\phi;\,0,\,V) = e^{\phi V}
   為什麼：剩餘時間是 0 的時候，到期的變異數就是今天的變異數，所以不用取期望。
2. 動作：$f$ 是一個期望值，所以它每一刻的期望變動是 0
   tex: -\frac{\partial f}{\partial\tau} + \ca{\kappa(\theta - V)\frac{\partial f}{\partial V} + \tfrac12\,\sigma_V^2\,V\,\frac{\partial^2 f}{\partial V^2}} + \cb{\lambda\left(E\left[f(V + Z^V)\right] - f\right)} = 0
   為什麼：這和第 4 章的「預期的預期就是預期」是同一件事。四項依序來自：時間過去、變異數的漂移、變異數的隨機擺動、跳躍。隨機擺動那一項是 Taylor 展開的二階項，和第 1 章一樣。跳躍那一項是「跳完的值減掉跳之前的值」乘上跳的頻率。
3. 動作：移項
   tex: \frac{\partial f}{\partial\tau} = \ca{\kappa(\theta - V)\frac{\partial f}{\partial V} + \tfrac12\,\sigma_V^2\,V\,\frac{\partial^2 f}{\partial V^2}} + \cb{\lambda\left(E\left[f(V + Z^V)\right] - f\right)}

白話：這是一條偏微分方程。右邊每一項的係數對變異數都是一次式，下一頁會用到這一點。

圖：示意圖，不用資料。中間一個方塊「$f$ 的變動」。三條箭頭從左邊指向它，各從一個小方塊出發：「漂移：被拉回長期水準」（`\ca`）、「隨機擺動：Taylor 的二階項」（`\ca`）、「跳躍：跳完減掉跳之前」（`\cb`）。

### c7-6｜猜一個指數形狀的解

類型：推導

行：
1. 動作：猜解的形狀
   tex: f = \exp\left[C(\tau) + D(\tau)\,V + A(\tau)\right]
   為什麼：起點就是這個形狀。方程的係數對變異數都是一次式，所以這個形狀會一直保持。$C$、$D$、$A$ 是三個只跟剩餘時間有關的函數。
2. 動作：把方程裡要用的導數各算出來
   tex: \frac{\partial f}{\partial\tau} = \left(C' + D'\,V + A'\right)f, \qquad \frac{\partial f}{\partial V} = D\,f, \qquad \frac{\partial^2 f}{\partial V^2} = D^2 f
3. 動作：算跳躍那一項
   tex: \cb{E\left[f(V + Z^V)\right]} = f\cdot E\left[e^{D\,Z^V}\right] = \frac{f}{1 - \mu_V\,D}
   為什麼：變異數多了 $Z$，$f$ 就多乘一個指數。$Z$ 服從平均為 μ_V 的指數分布，它的指數的期望是最後那個分數。

白話：每一項都是某個東西乘上 $f$。所以代回方程之後，$f$ 可以整個約掉。

圖：示意圖，不用資料。三個直排的小方塊，各寫一個詞：「$C$：長期水準的貢獻」「$D$：今天的變異數有多重要」「$A$：跳躍的貢獻」。右邊一個大括號把三個括在一起，指向「$f$ 的指數」。$A$ 那個方塊用 `\cb` 的邊框，其他用 `\ca`。

術語：
- exponential-affine｜指數仿射

來源：Duffie、Pan、Singleton（2000）

### c7-7｜代回去，比較係數

類型：推導

行：
1. 動作：全部代進方程，兩邊除以 $f$
   tex: C' + D'\,V + A' = \kappa(\theta - V)\,D + \tfrac12\,\sigma_V^2\,V\,D^2 + \cb{\lambda\left(\frac{1}{1 - \mu_V D} - 1\right)}
2. 動作：這條式子對每一個 $V$ 都要成立，所以兩邊含 $V$ 的項要相等
   tex: D' = -\kappa\,D + \tfrac12\,\sigma_V^2\,D^2
3. 動作：不含 $V$ 的項也要相等。來自長期水準的歸 $C$，來自跳躍的歸 $A$
   tex: C' = \kappa\,\theta\,D, \qquad \cb{A' = \lambda\left(\frac{1}{1 - \mu_V D} - 1\right)}
   為什麼：起點是剩餘時間為 0 的時候，$f$ 等於 e 的 $φV$ 次方。所以 $D$ 從 $φ$ 出發，$C$ 和 $A$ 從 0 出發。

白話：一條偏微分方程變成三條常微分方程。它們可以一條一條解：先解 $D$，再把 $D$ 代進另外兩條去積分。

圖：示意圖，不用資料。上面一個寬的方塊「一條偏微分方程」。往下三條箭頭，指向三個並排的方塊「$D$ 的方程」「$C$ 的方程」「$A$ 的方程」。從「$D$ 的方程」各畫一條箭頭到另外兩個，標「先解 $D$，再代進去」。

術語：
- Riccati equation｜Riccati 方程

### c7-8｜解 D：把它倒過來

類型：推導

手上有：
   tex: D' = -\kappa\,D + \tfrac12\,\sigma_V^2\,D^2, \qquad D(0) = \phi

行：
1. 動作：令 $y = 1/D$
   tex: y' = -\frac{D'}{D^2} = \frac{\kappa}{D} - \tfrac12\,\sigma_V^2 = \kappa\,y - \tfrac12\,\sigma_V^2
   為什麼：原本的方程有 $D$ 的平方，所以不是線性的。取倒數之後，平方項變成常數，方程就變成線性的。
2. 動作：解這條線性方程
   tex: y(\tau) = \frac{\sigma_V^2}{2\kappa} + \left(\frac{1}{\phi} - \frac{\sigma_V^2}{2\kappa}\right)e^{\kappa\tau}
   為什麼：第一項那個常數代進方程，兩邊都是 0，所以它是一個解。$y$ 偏離這個常數的量會以指數成長。起點是 $y(0) = 1/φ$。
3. 動作：通分，再倒回來
   tex: D(\phi,\tau) = \frac{1}{y(\tau)} = \frac{2\kappa\,\phi}{\sigma_V^2\,\phi + \left(2\kappa - \sigma_V^2\,\phi\right)e^{\kappa\tau}}

白話：$D$ 量的是今天的變異數對到期變異數的影響有多大。剩餘時間越長，$D$ 越接近 0，因為變異數會被拉回長期水準，今天的高低就越不重要。

圖：`data/v2/c7_D.json`。橫軸是剩餘時間（0 到 1.5 年），縱軸是 $D$。三條曲線，起點分別是 −5、−20、−50，全部往 0 靠近，`\ca` 的顏色由淺到深。一條水平的細線在 0。標「剩餘時間越長，今天的變異數越不重要」。

### c7-9｜解 C：分子是分母的導數

類型：推導

手上有：
   tex: C' = \kappa\,\theta\,D, \qquad D = \frac{2\kappa\,\phi}{\sigma_V^2\,\phi + \left(2\kappa - \sigma_V^2\,\phi\right)e^{\kappa\tau}}

行：
1. 動作：$D$ 的分子和分母同乘一個衰減的指數
   tex: D = \frac{2\kappa\,\phi\,e^{-\kappa\tau}}{\sigma_V^2\,\phi\,e^{-\kappa\tau} + 2\kappa - \sigma_V^2\,\phi}
2. 動作：把分母微分，和分子比較
   tex: \frac{d}{d\tau}\left[\sigma_V^2\,\phi\,e^{-\kappa\tau} + 2\kappa - \sigma_V^2\,\phi\right] = -\kappa\,\sigma_V^2\,\phi\,e^{-\kappa\tau} \quad\Longrightarrow\quad D = -\frac{2}{\sigma_V^2}\cdot\frac{(\text{分母})'}{\text{分母}}
   為什麼：分子剛好是分母的導數乘上一個常數。「導數除以自己」積分之後是對數。
3. 動作：從 0 積到 $τ$，再乘上 $κθ$
   tex: C(\phi,\tau) = -\frac{2\kappa\theta}{\sigma_V^2}\,\ln\!\left[1 + \frac{\sigma_V^2\,\phi}{2\kappa}\left(e^{-\kappa\tau} - 1\right)\right]
   為什麼：剩餘時間是 0 的時候，分母等於 $2κ$。所以對數裡面是「分母除以 $2κ$」。

白話：$C$ 收集的是長期水準的貢獻。式子最前面有 $θ$，就是這個意思。

圖：示意圖，不用資料。一個分數的圖解：上面一個方塊「分子」，下面一個方塊「分母」，中間一條橫線。從「分母」畫一條彎的箭頭到「分子」，標「微分，再乘一個常數」。右邊一個箭頭指向「積分之後是對數」。全部用 `\ca` 的顏色。

### c7-10｜解 A：同一招再用一次

類型：推導

手上有：
   tex: \cb{A' = \lambda\left(\frac{1}{1 - \mu_V D} - 1\right)}

行：
1. 動作：括號裡通分
   tex: \cb{A'} = \frac{\lambda\,\mu_V\,D}{1 - \mu_V\,D}
2. 動作：把上一頁第 1 行的 $D$ 代進去，上下同乘 $D$ 的分母
   tex: \cb{A'} = \frac{2\kappa\,\lambda\,\mu_V\,\phi\,e^{-\kappa\tau}}{\left(\sigma_V^2 - 2\kappa\mu_V\right)\phi\,e^{-\kappa\tau} + 2\kappa - \sigma_V^2\,\phi}
   為什麼：分子又是分母的導數乘上一個常數。這個常數是 $-2λμ_V$ 除以 $(σ_V² − 2κμ_V)$。
3. 動作：積分。剩餘時間是 0 的時候，分母等於 $2κ(1 − μ_V φ)$
   tex: \cb{A(\phi,\tau)} = \frac{2\mu_V\lambda}{2\mu_V\kappa - \sigma_V^2}\,\ln\!\left[1 + \frac{\phi\left(\sigma_V^2 - 2\mu_V\kappa\right)\left(e^{-\kappa\tau} - 1\right)}{2\kappa\left(1 - \mu_V\,\phi\right)}\right]

白話：$A$ 收集的是跳躍的貢獻。沒有跳躍的時候 $λ$ 是 0，$A$ 整個消失，模型退回 Heston。到這裡三個係數都有了，$f$ 是一條寫得出來的公式。

圖：示意圖，不用資料。三個並排的方塊「$D$」「$C$」「$A$」，每個方塊右上角一個打勾的小圓。下面一個括號把三個括在一起，指向一個寬的方塊「$f = exp(C + DV + A)$：有公式了」。$A$ 的方塊用 `\cb` 的邊框，其他用 `\ca`。

來源：Zhu 與 Lian（2011）式 (10)、(11)

### c7-11｜Proposition 1：全部接起來

類型：推導

手上有：
   tex: \cc{\sqrt{x}} = \frac{1}{2\sqrt{\pi}}\int_0^\infty\frac{1 - e^{-sx}}{s^{3/2}}\,ds \qquad\qquad \ca{f = \exp\left[C + D\,V + A\right]}

行：
1. 動作：回到這一章一開始要算的東西
   tex: \cc{F_t} = 100\,E_t\left[\sqrt{a\,V_T + b}\right]
2. 動作：平方根的期望換成第 4 頁的積分
   tex: \cc{F_t} = \frac{100}{2\sqrt{\pi}}\int_0^\infty\frac{1 - e^{-sb}\,\ca{f\left(-sa;\,\tau,\,V_t\right)}}{s^{3/2}}\,ds
3. 動作：今天的變異數從今天的 VIX 反推
   tex: \ca{V_t} = \frac{\mathrm{VIX}_t^2/100^2 - b}{a}
   為什麼：這是第 6 章那條一次式倒過來。

白話：輸入只有三樣：今天的 VIX、剩餘時間、模型的參數。公式是一條對 $s$ 的普通積分，裡面沒有 Taylor 近似。這就是論文的 Proposition 1。

圖：`data/zl_curves.json`。橫軸是到期天數（0 到 250），縱軸是期貨價格。兩條用公式算出來的曲線：今天的 VIX 是 15.63 的那一條往上走（`calm`，墨色），今天的 VIX 是 40 的那一條往下走（`stress`，`\cc` 的顏色）。兩條線的起點各標「VIX 15.63」「VIX 40」。圖下小字：「參數取論文 Table II 的 SV 欄」。

來源：Zhu 與 Lian（2011）式 (9)

### c7-12｜這條積分長什麼樣子

類型：圖解

文：
- 右邊是一個實際例子的被積函數：今天的 VIX 是 15.63，30 天後到期。
- $s$ 很小的地方，被積函數像 $1/√s$。$s$ 很大的地方，它不會超過 $s$ 的 −1.5 次方。兩端都積得出有限的值。
- 中間是一條平滑的曲線，沒有震盪。所以用一般的數值積分就能算得很準。
- 公式的誤差只來自數值積分。

圖：`data/v2/c7_integrand.json`。橫軸是 $s$（對數刻度，0.05 到 4000），縱軸是被積函數的值。畫 `integrand`，`\cc` 的顏色，曲線下方淡淡填色。左端標「像 $1/√s$」，右端標「掉得比 $1/s$ 快」。
