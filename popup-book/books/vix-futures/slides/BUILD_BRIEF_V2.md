# VIX deck, version 2 of the derivation slides

Chimmy read part 1 and said three things:

1. Do not put the numeric checks on the slides.
2. "Did you lead me through the derivation? It looks like you only explained the formulas." He is right: each step showed a result and one sentence, and the algebra between two steps was missing.
3. "The slides are dry." Every slide was a title, three rows of formula and a line of grey text on beige, with no picture.

This brief changes the derivation slides, the chapter openers and the look. BUILD_BRIEF.md still applies wherever this file says nothing (text is never shortened, fonts 24px or larger, no `<text>` in svg, notes format, and so on).

## Scope of this job: one sample chapter

Rebuild chapter 1 only, from `content/v2/ch1.md`, and replace the old chapter 1 slides (ch1, c1-1, c1-2, c1-3) with the new ones (ch1, c1-1 … c1-7). Chimmy will look at this chapter before the other chapters are rewritten, so the point is to show the new look at full quality.

Also in this job:
- The `檢查：` lines are gone from `content/part1.md` and `content/part2.md`. Make sure no 「數值檢查」 line is left on any live slide (c2-2, c2-4 and others had one).
- Chapters 0 and 2 to 5 stay on the old content for now. Chapters 6 to 12 stay unpublished.
- Make the build read `content/v2/chN.md` when it exists and use it in place of that chapter in `part1.md` / `part2.md`. More v2 chapters will arrive one by one.
- Publish to the same deck (slug 5ce24dab-82bf-43ff-9947-8ce17866250a) when the previews are clean.

## New content grammar (v2 files)

Chapter header:
```
## ch1｜章名
問題：一句話
終點：
   tex: 這一章要到達的公式
   標：
   - `\cc{...}`｜這一塊的意思
```

Slide kinds:

**推導**
```
### c1-3｜頁標題
類型：推導
手上有：          (optional) the line carried over from the previous slide
   tex: ...
行：
1. 動作：這一行做了什麼（短）
   tex: ...
   為什麼：一兩句
得到：            (optional) the boxed result of this slide
   tex: ...
白話：一句話      (optional)
圖：figure description, with its data file
術語： / 來源：   as before
```

**圖解**: `文：` bullets and one `圖：`. The figure is the main thing on the slide.

Inline math in running text is written `$...$` and must be typeset with MathJax as inline SVG (not `<sub>`/`<sup>`/`<i>`, which the live viewer may drop). Please also convert inline symbols in the old chapters to inline SVG if that is cheap; if not, leave them and say so.

Colour macros inside `tex:` and `$...$` (define them once in the MathJax preamble):
- `\ca{…}` terracotta, `\cb{…}` ochre, `\cc{…}` sage: the same three colours the figures use. Each chapter file says what each colour means in that chapter.
- `\cx{…}` a term that cancels: muted grey with a strike-through (`\cancel`).
- Uncoloured math is ink.
The figure on a slide must use the same hex values for the same thing, so that the eye can match a coloured term in the formula with its mark in the picture.

## Layout

### 推導 slide
Two columns under the title.

Left column (about 56% of the width): the derivation, read top to bottom like a blackboard.
- 「手上有」: a quiet band at the top (faint tint, small label 「手上有」 in muted ink) with the carried formula at about 85% of the normal formula size.
- Each line: a large serif numeral; next to it the 動作 as a pill (rounded, 1.5px terracotta border, terracotta text, 24–26px); under the pill the formula at full size; under the formula the 為什麼 sentence (26–28px, secondary ink).
- 「得到」: a box with a terracotta tint (about 10%) and a 4px terracotta bar on the left, small label 「得到」, the formula at about 110%.
- 「白話」: a band with a sage tint, label 「白話」 in bold sage, the sentence at 28–30px in ink. It sits at the bottom of the left column.
- If the left column does not fit, split the slide after a line and repeat 「手上有」 with the last formula of the first half. Never shrink formulas below the size used on the other slides.

Right column (about 44%): the figure on a card (background #FFFBF2, 1px border in a warm grey, radius 14px, padding 28px). Optional one-line heading on top (26px), caption underneath (24px, muted). The card fills the column height. Labels inside the figure are HTML positioned over the svg, 24px or larger, and they may contain inline math.

Sources and terms: sources stay as one small line under the columns. Terms go in the notes only (as before).

### 圖解 slide
Text on the left (about 38%), figure card on the right (about 62%), as tall as the slide allows.

### Chapter opener
Full-bleed dark slide: background #2B2622, text #F7EFDC.
- Small label 「第 1 章」 in ochre, then the chapter title in the heading font, large.
- The question at 34–38px.
- Lower half: the 終點 formula, large (uncoloured parts in #F7EFDC; `\ca`/`\cb`/`\cc` in lighter versions of the three colours so they read on the dark ground), with the small label 「這一章要到達的式子」 above it.
- Under the formula, one legend chip per 標 entry: a small colour swatch, the symbol (inline math), and its meaning.
Check that MathJax paths take their fill from `currentColor` or an explicit fill so nothing renders ink-on-ink.

### Old-style slides
Unchanged for now, except that the check line is gone.

## Figures for chapter 1
Data is in `data/v2/` (`c1_curve.json`, `c1_returns.json`, `c1_parabola.json`, `c1_daily_var.json`) and `data/c1_dollar_gamma.json`. Each `圖：` paragraph in the chapter file says exactly what to draw and what to label. The figures on c1-1, c1-2 and c1-3 are the same curve drawn three times, each time with one more thing marked: keep the axes, colours and positions the same so the three slides read as one picture that grows.

Figure style: clean and precise, not cute. Lines 3px for the main curve, 2px for others. Colour only where it carries meaning. No gridlines unless they help to read a value. Axis labels in Chinese.

## Check before you publish
- Preview every chapter 1 slide and look at it: no overflow, no label on top of a curve, coloured terms match the figure colours, the dark opener is readable.
- Every sentence and every `tex:` line of `content/v2/ch1.md` is on its slide, unshortened.
- No 「數值檢查」 anywhere in the live deck.

## Report
The published version id, the slide count, the ids of the new slides in order, any slide you split, anything you could not do, and the paths of the preview images of the chapter 1 slides.

## Addendum for chapters 4 to 12

- **Inline text rule (final).** Text between `$…$` is plain Unicode and goes into the `<p>` as text; letters in `<i>`, except ln, log, exp and Δ Γ Θ Π Σ. From chapter 6 on, a subscript is written with a literal underscore (σ_V, μ_V, κ_S, θ_t, λ_1). Keep the underscore as typed. No svg, `<sub>`, `<sup>` or sized span inside a text element.
- **Opener without a formula.** A chapter header may have `一句話：` in place of `終點：`. Show that sentence large (44–52px, heading font) in the lower half of the dark opener, with no chips.
- **Picture slides.** c8-5, c11-6 and c11-7 show Chimmy's own research figures (urls in gen/assets.json). 圖解 layout: text left (about 34%), picture right on a white card, `object-fit: contain`, as large as the slide allows. Do not redraw or translate them.
- **Tables inside 圖 (c6-4, c8-2, c9-4, c12-1).** HTML tables, text 24px or larger, header row in the heading colour. c12-1 is a full-width table and is the whole slide under the title.
- **Splits.** Keep doing what you did in chapters 2 and 3: split after a line, repeat 手上有 with the carried formula, keep the figure on both halves.
- **Old chapter 4 and 5 slides** are replaced by content/v2/ch4.md and ch5.md, so the leftover `<sub>` problem there goes away. Chapter 0 has no formulas; convert any `<sub>`/`<sup>` left in c0-* to plain text.
- **Publishing rhythm.** Publish after every two chapters (4–5, 6–7, 8–9, 10–11, 12 + closing) so that Chimmy sees progress.
