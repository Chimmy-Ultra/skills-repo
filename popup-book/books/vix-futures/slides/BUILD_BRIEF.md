# Build brief: 「VIX 期貨」 derivation deck (Claude Slides artifact)

You are building a study deck for Chimmy. He is a physics master's student and a futures trader. He already knows VIX well. What he asked for: "我想要先欣賞這裡面所有的數學，所以想請你仔細帶我推導出來公式，有些直覺可以做圖來解釋", with the background first, and a large final part on a paper he presented in class and on two pricing formulas he developed with Fable.

## Purpose (do not lose this)
One line runs through the whole deck: **a VIX futures price is the expected value of a square root; the deck shows how each piece of that expectation is derived, and why the resulting curve has its shape.** Every derivation slide shows the steps one line at a time. Nothing is skipped and nothing is compressed.

## What to deliver
A NEW Claude Slides artifact. Title: 「VIX 期貨」. Do not touch his other decks (瘦肉豬期貨 slug 2a9bb0e3-…, the natural-gas deck f9040367-…). Slides type slug: `3e9dc3d6-8a10-4143-ac0b-5af4f2b03a61` (call `mcp__claude-artifacts__create_from_type` with it and the title; the result carries SKILL.md: follow it, and read `artifact-type/reference/format.md`, `layout.md`, `images.md`, `fonts.md`, `deck-files.md`, `viewer.md` with `mcp__claude-artifacts__read_file`).

Language: Traditional Chinese (Taiwan usage). English only for original terms in parentheses and in speaker notes.

## Inputs (all under /home/claude/vix-deck/)
- `content/part1.md` — cover, outline, chapters 0 to 5 (36 slides). `content/part2.md` (chapters 6 to 12 and the closing slide) will arrive later in the same format; you will be asked to continue. Make the generators data-driven so that adding chapters needs no redesign.
- `data/*.json` + `data/README.md` — the numbers behind every chart. Draw charts only from these files or from numbers written in the content file. Never invent or estimate a data point.
- Reference implementation from the previous deck: `/home/claude/hogs-deck/gen/` (`build.py`, `visuals.py`, `viz.py`, `content.py`, `deck.css`), `/home/claude/hogs-deck/BUILD_BRIEF.md` (rules that still hold), `/home/claude/hogs-deck/ref/LESSONS.md` (read the section "SVG demo: step cards on a slide": that pattern was approved by him), `/home/claude/hogs-deck/ref/svgcards.py` (how formulas were typeset), `/tmp/mj/tex2svg.js` (MathJax 3 → SVG; if missing, `npm i mathjax-full` in a scratch folder and rewrite it), `/tmp/pvh/` (local preview: `preview.sh`, `build.py`, `shot.js`; copy it to `/tmp/pvv/` and point it at `/home/claude/vix-deck/project`, output sheets `/tmp/pvv_N.png`).

## Hard rules for text
- Use every sentence in the content file as written. Do not shorten, merge, reorder or rewrite. His rule: 句子禁止壓縮.
- In running text, typeset simple symbols properly: `σ_I` → σ with subscript I, `K_0`, `S_T`, `t_{1/2}`, `VIX_T²`, and so on (HTML `<i>`, `<sub>`, `<sup>` are fine). Anything written between `$...$` in the content file is TeX: typeset it with MathJax as an inline SVG.
- Every `tex:` line is a display formula: MathJax → SVG (glyphs as paths, `width`/`height` equal to the `viewBox`, no `<text>`, unique id prefixes per formula, `aria-label` = the TeX source). Formula ink = the body ink colour. Size display formulas so that a normal symbol is about as tall as 34–38px body text; a long formula may shrink to fit the column but never so far that subscripts drop under about 20px tall. If a formula is too wide even then, break it over two lines at a `+` or `=` (tell me which ones you broke).

## Slide kinds
1. **Cover**: title, the subtitle, the small line. Quiet, a lot of empty space. No illustration.
2. **Outline**: the four-row table from the content file. Nothing else.
3. **Chapter opener**: 「第 N 章」, the chapter name, its question. Text only.
4. **推導 (derivation)**: title; under it the 「目標」 line; then the numbered steps in order. Each step = number + bold step title, the display formula, the 「說明」 sentence(s). Three steps per slide is normal; lay them out as three stacked rows (number and title at the left, formula in the middle or below the title, explanation under the formula) or as step cards, whichever reads better at 1920×1080. Keep the same layout for every derivation slide. A step that has a 「表」 shows the table in place of, or under, the formula. If the slide also has a 「圖」, put it in a right-hand column about 30–35% wide and keep the steps on the left. A 「檢查」 line goes at the bottom of the content area in smaller text (26px, soft ink), prefixed 「數值檢查：」. A 「文」 block on a derivation slide goes under the steps.
5. **敘述 (narrative)**: title; the 「文」 bullets as body paragraphs on the left (about 50% width); the 「圖」 on the right.
6. **圖表 (chart)**: title; the chart large (55–60% width); the 「文」 paragraphs beside it.
7. Footer on content slides: chapter name on the left, page number on the right. A 「來源」 line, when present, sits above the footer in small text, prefixed 「資料來源：」 (for literature use 「來源：」).

If the text of a slide does not fit at the minimum sizes (body 28px, formulas as above), split the slide into two with the same title plus 「（續）」, and tell me. Never cut text.

## Charts and diagrams
- Clean, quiet, no cute style (his rule for derivation figures). Thin lines, direct labels, a legend only when there are two or more series.
- No `<text>` inside `<svg>`: labels are `<p>` pinned over the drawing (at most 24 pinned children per `<div>`; group them if you need more). `svg` `width`/`height` must equal its `viewBox`; each svg ≤ 52 KB; at most 200 elements per slide; no font-size under 24px.
- No dual-axis charts. Mark schematic charts 「示意圖」 where the content file says so.
- Real-data charts (c5-3, c5-4, c5-6) are the most important visuals of part 1: make them large and readable. For c5-3 draw the 12 event paths as thin lines with low contrast and the median thick.

## Design
Same family as the 瘦肉豬期貨 deck so the series looks related: paper `#F7EFDC` background, a second paper tone for cards, ink `#2B2622`, soft ink `#4A423B`, terracotta accent, sage and ochre as secondary colours. Headings `LXGW WenKai TC` (Google Fonts, falls back to Noto Serif TC), body `Noto Sans TC`. Body text 30–32px with line-height about 1.7; never under 28px for body sentences and never under 24px anywhere. Title at the same place on every content slide. This deck has no illustrations; do not add any.

## Speaker notes
Each slide's `<aside>`: first line 「專有名詞」, then one term per line from the slide's 「術語」, written `English｜中文`, lines separated with `<br>`. A slide without 「術語」 gets no `<aside>`.

## Process
1. Read this brief, `content/part1.md`, `data/README.md`, the references above.
2. Create the artifact; read the type's instructions and reference pages.
3. Write generators in `/home/claude/vix-deck/gen/` that build `/home/claude/vix-deck/project/` from the content file (parse the content file; do not retype its text by hand).
4. Build cover, outline, chapter 0 and chapter 1 first; preview; LOOK at every sheet with the Read tool; fix; publish. Then chapters 2 to 5.
5. Before the final publish of this pass: render every slide and check that (a) every sentence and every formula of the content file is on its slide, unshortened; (b) every number matches the content file; (c) no overflow or overlap; (d) every formula rendered (no raw TeX left); (e) every `<aside>` uses `<br>`.
6. Report (short): artifact URL and slug, last version id, slide count, which slides you split or which formulas you broke over two lines, anything you could not do.

Do not commit or push to git. Do not send files to the user. Do not modify anything outside `/home/claude/vix-deck` and `/tmp`. Do not ask the user questions: take the most reasonable reading and list open decisions in your report.
