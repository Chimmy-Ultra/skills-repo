# Part 2 of the VIX deck (chapters 6 to 12 and the closing slide)

Everything in BUILD_BRIEF.md still applies. This file lists only what is new.

## Input
- `content/part2.md`: 7 chapter openers (ch6 to ch12), 33 content slides (c6-1 … c12-2), and one closing slide (id `closing`). Same format as part 1.
- Data for charts: `data/README.md`, section "Part 2 files". Use the keys named in part2.md.
- Three pictures from Chimmy's own research. Upload them with upload_asset and show each one on a white card with `object-fit: contain`, as large as the slide allows. Do not redraw them and do not translate the English labels inside them:
  - `img/zhu_vix_compare.png` → c8-5
  - `img/nov_fig2_holiday_by_rank.png` → c11-3
  - `img/nov_fig1_example_curves.png` → c11-4

## Order
Append after c5-6: ch6, c6-1 … c6-3, ch7, c7-1 … c7-5, ch8, c8-1 … c8-5, ch9, c9-1 … c9-4, ch10, c10-1 … c10-6, ch11, c11-1 … c11-8, ch12, c12-1, c12-2, closing. Add the seven sections to deck.json. The outline slide already names these chapters; check that its chapter titles match the `## chN｜` titles in part2.md and fix the outline if they differ.

## Things that are different from part 1
- Tables: c6-2, c8-2, c9-3 and c12-1 contain tables written in Markdown. Build them as HTML tables (text 24px or larger, header row in the heading colour, thin rules, no zebra stripes). c12-1 is a full-width table and is the whole slide.
- Slides with both a 文 list and a picture or chart (c8-5, c11-3, c11-4): text on the left in a narrower column (about 36%), picture on the right. If the text does not fit, move part of it to a 「（續）」 slide; never shrink the picture below half the slide width.
- c11-1 calendar strip: 30 cells in one row or two rows of 15. Three fills: trading day, weekend, holiday (accent colour). Weekday letter above each cell, date (月/日) below at 24px if it fits, otherwise only under the first cell, the last cell and the three holiday cells.
- c12-2: one horizontal log-scale axis with three markers. No other chart elements.
- closing: two rows of four boxes joined by arrows, chapter reference under each box. No body text, no notes.
- Long formulas (c6-2 step 1, c7-3 step 1, c7-4 step 3, c11-5 step 2 and step 3): if a formula is wider than its column, break it into two lines at a `+` or `,` with an aligned environment. Never scale a formula below the size used in part 1.

## One wording fix in part 1
`content/part1.md` c3-5 step 3 now reads 「說明：內插的對象是總變異數 Tσ²。」 Rebuild that slide so it matches.

## Report
Same as part 1: slide count, the published version, the list of slides you split, anything you could not do, and the folder with the final preview sheets.
