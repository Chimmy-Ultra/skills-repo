# Lessons from the natural gas deck (for the future study-deck skill)

Collected while Chimmy reviewed the deck on 2 December 2026. To be turned into a skill after his full read-through and discussion.

## What went wrong
- The purpose and the weighting set at planning ("after reading, you can say what a spread or a storage report is pricing"; Storage + Curve = 35%) were lost when the conversation was compacted. Chapters 7–9 were built from a fact checklist, not from the purpose.
- The switch from book to slides kept one template per chapter (opener + about 5 slides). Weights flattened: Storage + Curve ended at 22% of content slides.
- Slides stated verifiable facts but rarely said what they mean for the price. The deck read as a catalogue.
- Chapter 1 did not start from zero: nothing on how gas forms, where it sits, how a well is drilled, or how gas reaches users. He said he finished it without knowing what natural gas is.
- No outline, no chapter recaps, no "where you are" marker.
- The central claim was stated once (c1-moving) and never returned to. When asked, I gave two different main lines in a row.
- No end-to-end read before delivery; only overflow checks. The lecture-audit (student agent) skill was not used.
- Data: Databento ohlcv-1d bars are UTC-day bars. Sunday-evening sessions are separate rows and the close is the last trade before 00:00 UTC, not the settlement. Earlier statistics used them unadjusted; fixed by dropping Sunday rows and using EIA settlements (RNGC1/RNGC2, to April 2024) for event-level numbers.

## What he asked for
- More pictures than text on slides; real photos first, blueprint drawings otherwise.
- Formulas in LaTeX. Slides run no scripts, so TeX is typeset with MathJax at build time and embedded as vector SVG (gen/tex2svg.js; width/height must equal the viewBox). He does not need to edit formulas in the editor.
- Step-card explanations in the style of his SVG skill (SVG1 level) work on slides; SVG2–SVG4 do not (no scripts; embeds are capped at 16 KB).
- Fonts: Inter body + LaTeX formulas look professional; Space Grotesk headings look less so (pending his decision).
- Keep old versions until he approves a replacement.

## Process to adopt
1. Write a BRIEF file first: purpose, one concrete central claim, 5–10 learning outcomes written as exam questions with real data, chapter list with a slide budget by weight. Get his OK. Every build script reads it.
2. Chapter 1 starts from zero (what it is, where it comes from, how it is produced, how it reaches users).
3. Every content slide: one idea, a visual, and a "Why this matters" line tied to the central claim, or a label saying it is background.
4. Core outcomes get multi-slide worked examples with real data.
5. Outline after the cover; recap with a "where you are" map after each chapter.
6. Before delivery: render every slide, check weights against the budget, check every slide has its "why", and run the lecture-audit student read against the outcome questions.

## SVG demo: step cards on a slide (approved 2 December 2026)
Slide 11, "One futures contract, step by step" (`project/slides/c1-contract.html`; copy in `examples/step-card-contract.html`; generator `gen/c1contract.py`). He approved it to replace the table version. It is the SVG1 pattern from his SVG skill, adapted to Slides:
- One goal line under the title.
- Numbered step cards in a row. Each card: number + bold title, one or more LaTeX formulas, then one to three short sentences that say what the line means. New symbols are defined on first use (F, V, Δ, D₁).
- A mini-diagram with a real, dated example under the cards (here: the life of the February 2022 contract, with its final settlement and the value of one contract).
- Text in English (the deck's language), not Traditional Chinese.

How it is built:
- Write TeX, run `node gen/tex2svg.js` (MathJax 3, `mathjax-full`), which returns one `<svg>` per formula: glyphs as paths, `aria-label` = the formula in words, `width`/`height` equal to the `viewBox` (a Slides rule), a `scale()` group inside. Prefix the MathJax ids per formula so several formulas on one slide do not share ids.
- No `<text>` inside an svg (fonts never load there); labels are `<p>` pinned over it, at most 24 pinned children per `<div>`; each svg ≤ 52 KB.
- What does not carry over from the chat version: KaTeX (no scripts), tapping a card to ask about that step, sliders (SVG2), live numerics (SVG3) and three.js (SVG4). A small `<x-embed>` (≤ 16 KB, no network) is the only way to add interaction.

### Correction (3 December 2026)
He looked at the approved step-card slide and asked "where is the SVG?". Typeset formulas inside text cards do not count. In his SVG style, each step needs a drawing that carries the explanation: the even daily flow of one month, the straight value line with the point marked, the slope triangle for ΔF → ΔV, the calendar that counts back business days past the weekend. Labels are `<p>` pinned on the drawing. Draft: `project/slides/c1-contract-svg.html` (copy in `examples/svg-step-cards-contract.html`, generator `gen/c1contract_svg.py`), waiting for his OK.
