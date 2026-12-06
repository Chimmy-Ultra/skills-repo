# VIX 期貨（Claude Slides deck）

- Deck：https://claude.ai/artifact/CUF7T9PfS2EESupERiiz2M （160 頁，2026-12-06）
- 這一份是數學推導為主的 deck：背景（第 0 章）、五站推導（第 1 到 5 章）、Zhu 與 Lian（2011）的精確公式（第 6 到 8 章）、Chimmy 和 Fable 的兩個定價模型（第 9 到 12 章）。

## 資料夾

| 路徑 | 內容 |
|---|---|
| `slides/content/v2/chN.md` | 每一章的內容，deck 就是從這些檔案排出來的 |
| `slides/content/old/` | 第一版的內容（一頁三步的寫法），已經不用 |
| `slides/data/`、`slides/data/v2/` | 圖用的數據，`data/README.md` 說明每個檔案 |
| `slides/verify/` | 每條公式的數值檢查（只留在這裡，不放進投影片） |
| `slides/gen/` | 排版的程式；`fxassets.json` 記錄每條公式對應的圖檔位址 |
| `slides/project/` | 發布到 deck 的檔案 |
| `slides/img/` | Chimmy 自己的三張研究圖 |
| `slides/BUILD_BRIEF*.md` | 給排版 agent 的說明 |

## 做這份 deck 學到的事

1. **推導要一行只做一個動作。** 第一版每頁三步、每步一條結果，Chimmy 說那是在解釋公式，不是帶他推導。第二版每一行旁邊標動作（展開、代入、抵銷、移項），變動的項上色，一頁兩三行。
2. **每一頁都要有圖，圖的顏色和式子裡上色的項對應。** 第一版只有式子和灰字，他說乾巴巴的。
3. **數值檢查不放進投影片。** 檢查留在 `verify/`。
4. **Slides 的一行文字裡只留得住顏色、粗體、斜體、底線。** `<sub>`、`<sup>`、行內的 `<svg>` 都會被丟掉，行內 `<svg>` 還會讓那一頁變成唯讀。行內的符號用 Unicode 加 `<i>`，下標用底線寫（σ_V）。
5. **公式不能內嵌成 `<svg>`。** 377 條 MathJax 公式內嵌之後，整份有 4.3 MB，檢視器讀到大約 2.2 MB 就停，後面的頁全部空白。公式改成上傳的 svg 圖檔、用 `<img>` 顯示之後，整份是 0.79 MB。圖檔裡的顏色要寫死，不能用 `currentColor`。
6. **本機預覽和真正的檢視器不一樣。** 上面第 4、5 點在本機預覽都看不出來，一定要到真正的檢視器裡看。
