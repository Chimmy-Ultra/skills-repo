# 第 6 章（新版）

這一章的顏色：`\ca{}` 是瞬間變異數和連續擴散的部分，`\cb{}` 是跳躍的部分，`\cc{}` 是 VIX。`\cx{}` 是被抵銷的項。

## ch6｜你報告的那篇：Zhu 與 Lian（2011）

問題：這篇論文用什麼模型？在這個模型裡，VIX 和變異數是什麼關係？
終點：
   tex: \cc{\mathrm{VIX}_t^2} = a\,\ca{V_t} + b
   標：
   - `\cc{\mathrm{VIX}_t^2}`｜今天的 VIX 的平方
   - `\ca{V_t}`｜今天的瞬間變異數
   - `a,\ b`｜由模型參數決定的兩個常數

### c6-1｜這篇論文在解什麼

類型：圖解

文：
- 論文是 Zhu 與 Lian 的〈An Analytical Formula for VIX Futures and Its Applications〉，登在 Journal of Futures Markets。你 2026 年 6 月 1 日在期貨與選擇權的課上報告過它。
- 它要算的量和第 4 章一樣：期貨價格是到期 VIX 的風險中性期望。
- 第 4 章最後看到，二階近似在 VIX 自己波動大的時候會失準。
- 這篇論文在一個有隨機波動率和跳躍的模型裡，把期貨價格精確地算出來。
- 這一章先講模型。下一章推公式。再下一章看資料。

圖：一條由左到右的流程，六個方塊用箭頭相連，不用資料。「S&P 500 怎麼動（模型）」→「VIX 平方是變異數的一次式」→「期貨價格是平方根的期望」→「平方根寫成積分」→「期望變成動差生成函數」→「一條一維積分」。前兩個方塊用 `\ca` 的邊框，下面標「第 6 章」。後四個用 `\cc` 的邊框，下面標「第 7 章」。

術語：
- stochastic volatility｜隨機波動率
- closed-form formula｜閉式公式

來源：Zhu 與 Lian，Journal of Futures Markets 第 32 卷第 2 期，2012（線上版 2011）

### c6-2｜模型的第一條：股價

類型：推導

行：
1. 動作：先寫沒有跳躍的部分
   tex: dS_t = S_t\,r\,dt + S_t\sqrt{\ca{V_t}}\,dW^S_t
   為什麼：這和 Black–Scholes 一樣，只是固定的波動率換成會動的 $√V$。$V$ 叫瞬間變異數。
2. 動作：加上跳躍
   tex: +\; \cb{S_{t^-}\left(e^{Z^S} - 1\right)dN_t}
   為什麼：$N$ 是 Poisson 過程，平均每年跳 $λ$ 次。每跳一次，股價就乘上一個隨機的倍數。指數上的 $Z$ 是那一次跳躍的對數報酬。
3. 動作：把跳躍的平均漂移扣掉
   tex: -\; \cb{S_t\,\bar\mu\,\lambda\,dt}
   為什麼：$μ̄$ 是一次跳躍的平均報酬率。扣掉之後，股價的期望報酬率才會剛好等於利率。這是風險中性測度的要求。

得到：
   tex: dS_t = S_t\,r\,dt + S_t\sqrt{\ca{V_t}}\,dW^S_t + \cb{S_{t^-}\left(e^{Z^S}-1\right)dN_t - S_t\,\bar\mu\,\lambda\,dt}

白話：股價平常是連續地動，波動率自己也在變。偶爾會跳空一次。

圖：`data/v2/c6_path.json` 的 `S`。橫軸是交易日（0 到 252），縱軸是股價。畫股價路徑，墨色。在 `jump_days` 的三個日子各畫一條垂直的虛線，`\cb` 的顏色，其中一條標「跳空」。圖下小字：「示意的模擬路徑。跳躍的次數和大小故意放大」。

術語：
- Poisson process｜Poisson 過程
- jump diffusion｜跳躍擴散

來源：Duffie、Pan、Singleton，Econometrica，2000

### c6-3｜模型的第二條：變異數

類型：推導

行：
1. 動作：變異數被拉回一個長期水準
   tex: d\ca{V_t} = \kappa\left(\theta - \ca{V_t}\right)dt
   為什麼：這是第 5 章的那股拉力，現在用在變異數上。
2. 動作：加上隨機的部分
   tex: +\; \sigma_V\sqrt{\ca{V_t}}\,dW^V_t
   為什麼：$σ_V$ 是波動率的波動率。它乘著 $√V$，所以變異數越低，自己的擺動就越小，不會掉到負的。
3. 動作：加上跳躍
   tex: +\; \cb{Z^V\,dN_t}
   為什麼：這裡的 $N$ 和股價那一條是同一個，所以股價和變異數同時跳。跳的幅度 $Z$ 服從平均為 $μ_V$ 的指數分布，所以變異數只會往上跳。

得到：
   tex: d\ca{V_t} = \kappa\left(\theta - \ca{V_t}\right)dt + \sigma_V\sqrt{\ca{V_t}}\,dW^V_t + \cb{Z^V\,dN_t}

白話：股價跳空的同一刻，變異數往上跳一級，之後慢慢退回去。

圖：`data/v2/c6_path.json` 的 `V`。和上一頁同樣的橫軸。畫變異數路徑，`\ca` 的顏色。一條水平虛線在 `theta`（0.0444），標「長期水準」。在 `jump_days` 的三個日子畫和上一頁一樣的垂直虛線，`\cb` 的顏色，其中一條標「和股價同一天跳」。

術語：
- vol of vol｜波動率的波動率
- leverage effect｜槓桿效應（股價跌時波動率上升）

### c6-4｜四個由簡到繁的模型

類型：圖解

文：
- 把跳躍的參數設成 0，大模型就退化成小模型。論文比較的就是這四個。
- SV 是 Heston 模型，沒有任何跳躍。
- SVJ 只有股價會跳。SVVJ 只有變異數會跳。
- SVJJ 是上兩頁寫的完整模型，股價和變異數同時跳。

圖：一張表，占右邊的大部分。
| 模型 | 股價的跳躍 | 變異數的跳躍 |
|---|---|---|
| SV（Heston） | 沒有 | 沒有 |
| SVJ | 有 | 沒有 |
| SVVJ | 沒有 | 有 |
| SVJJ | 有 | 有，和股價同時跳 |

### c6-5｜VIX 的平方：連續的部分加上跳躍的部分

類型：推導

手上有：
   tex: \cc{\mathrm{VIX}_t^2} = \frac{1}{\bar\tau}\,E_t\!\left[\int_t^{t+\bar\tau}\sigma_u^2\,du\right]

行：
1. 動作：把第 4 章的定義用在這個模型上
   tex: \cc{\mathrm{VIX}_t^2} = \ca{\frac{1}{\bar\tau}\,E_t\!\left[\int_t^{t+\bar\tau}V_s\,ds\right]} + \cb{\lambda\,c}
   為什麼：第一項是連續擴散累積的變異數。第二項是跳躍的貢獻：每年跳 $λ$ 次，每一次貢獻 $c$。
2. 動作：寫出一次跳躍的貢獻
   tex: \cb{c} = 2\,E\!\left[\left(e^{Z^S} - 1\right) - Z^S\right] = 2\left[\bar\mu - \left(\mu_S + \rho_J\,\mu_V\right)\right]
   為什麼：這就是第 2 章最後那一條：價格跳一步的時候，複製組合拿到的是「報酬率減掉對數報酬」的兩倍。這裡把它用在一次跳躍上，再取平均。
3. 動作：第一項需要未來每一刻變異數的期望
   tex: E_t\left[\ca{V_s}\right] = \theta^* + \left(\ca{V_t} - \theta^*\right)e^{-\kappa(s-t)}, \qquad \theta^* = \theta + \frac{\cb{\lambda\,\mu_V}}{\kappa}
   為什麼：這是第 5 章解過的那一條。變異數的跳躍平均每年把它往上推 $λμ_V$，效果等於把長期水準從 $θ$ 墊高到 $θ*$。

白話：VIX 的平方有兩個來源。一個是平常連續的波動，一個是預期會發生的跳空。

圖：示意圖，不用資料。一根直立的長條代表 VIX 的平方，分成上下兩段。下面那一段比較長，`\ca` 的顏色，標「連續的部分：未來 30 天變異數的平均」。上面那一段比較短，`\cb` 的顏色，標「跳躍的部分：每年跳幾次，乘上每次的貢獻」。

術語：
- instantaneous variance｜瞬間變異數

來源：Zhu 與 Lian（2011）式 (5)、(6)

### c6-6｜對 30 天取平均，得到一次式

類型：推導

手上有：
   tex: E_t\left[\ca{V_s}\right] = \theta^* + \left(\ca{V_t} - \theta^*\right)e^{-\kappa(s-t)}

行：
1. 動作：從今天積到 30 天後
   tex: \int_t^{t+\bar\tau}E_t\left[\ca{V_s}\right]ds = \theta^*\,\bar\tau + \left(\ca{V_t} - \theta^*\right)\frac{1 - e^{-\kappa\bar\tau}}{\kappa}
   為什麼：常數積分得到常數乘上時間。指數積分得到括號後面那個分數。
2. 動作：除以 $τ̄$，把出現的那個比值叫做 $a$
   tex: \frac{1}{\bar\tau}\int_t^{t+\bar\tau}E_t\left[\ca{V_s}\right]ds = \theta^*(1 - a) + a\,\ca{V_t}, \qquad a = \frac{1 - e^{-\kappa\bar\tau}}{\kappa\,\bar\tau}
3. 動作：加回跳躍那一項，常數合在一起叫做 $b$
   tex: b = \theta^*(1 - a) + \cb{\lambda\,c}

得到：
   tex: \cc{\mathrm{VIX}_t^2} = a\,\ca{V_t} + b

白話：VIX 的平方是瞬間變異數的一次式。用論文估出來的參數，$a$ 大約是 0.91。30 天很短，變異數還來不及回歸多少，所以 $a$ 接近 1。VIX 的報價要再乘上 100。

圖：`data/v2/c6_vix_of_v.json`。橫軸是瞬間變異數 $V$（0 到 0.25），縱軸是 VIX。畫 `VIX` 那條曲線，`\cc` 的顏色。曲線是往下彎的。標「VIX 的平方對 $V$ 是直線，VIX 本身對 $V$ 是一條根號曲線」。圖下小字：「參數取論文 Table II 的 SV 欄」。

術語：
- affine｜仿射（一次式）
