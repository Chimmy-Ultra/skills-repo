# Build brief: "肉類市場與瘦肉豬" study deck (Claude Slides artifact)

You are building a study slide deck for Chimmy. He is a physics master's student and a futures trader (2 years). He reads the deck alone, on a computer, to understand one commodity completely: "徹底理解一個商品，感受她的美". He is asleep while you work, so do not ask questions. Take the most reasonable reading, and list any open decision at the end of your report.

## What to deliver
A NEW Claude Slides artifact (do not touch the existing natural-gas deck, slug f9040367-…). Title: 「瘦肉豬期貨」. Language of every slide: Traditional Chinese (Taiwan usage). English appears only as the original term in parentheses and in speaker notes.

## Inputs (all under /home/claude/hogs-deck/)
- `content/deck.md` — the verified text for every slide, in order. Each slide has: 頁標題, 內文, 圖 (the visual that should carry the idea), 術語, 來源. USE THE 內文 SENTENCES AS WRITTEN. You may fix typography and split a paragraph into two for layout, but never shorten, merge or rewrite sentences. Chimmy's hard rule: 句子禁止壓縮 (no compressed, telegraphic or headline-style text on slides).
- `content/outline.md` — cover text, the outline slide, the two part names, and each chapter's question.
- `img/*.png` — illustrations made by Gemini (ink + watercolor natural-history style on cream paper). `img/README.md` says what each file shows and where it is meant to go.
- `data/*.csv` + `data/README.md` — verified data for charts (if present). Draw data charts only from these files. Never invent or estimate a data point.
- `ref/` — material from the previous deck: `LESSONS.md` (read it first), `natgas-deck.css`, `svgcards.py`, `charts.py`, `glossary.py`, `nav.py`. Reuse ideas and helpers, not the blueprint look.

## How Slides artifacts work (read before writing)
1. Call `mcp__claude-artifacts__list_types`, then `mcp__claude-artifacts__create_from_type` for the Slides type with the title. The result carries the type's SKILL.md: follow it. Then read `artifact-type/reference/format.md`, `layout.md`, `diagrams.md`, `images.md`, `fonts.md`, `deck-files.md` with `mcp__claude-artifacts__read_file` on the new artifact.
2. A deck = `project/deck.json` + `project/deck.css` + one `project/slides/<id>.html` per slide (exactly one `<section id>` each, `<aside>` speaker notes as the last child). Publish with `mcp__claude-artifacts__publish_files` (`mode: "patch"`, `base_version` = the version the last call returned; one publish at a time). Images: `mcp__claude-artifacts__upload_asset`, then `<img src="/_blob/<id>">`.
3. Rules that bit us last time: no scripts; no `<text>` inside `<svg>` (fonts never load there) so every label is a `<p>` pinned over the drawing; svg `width`/`height` must equal its `viewBox`; each svg ≤ 52 KB; at most 24 `position:absolute` children per `<div>`; at most 200 elements per slide; no font-size under 24px; text wraps only at spaces, and Chinese has no spaces, so check every text box for overflow in the preview.
4. Preview locally before every publish: copy `/tmp/preview.sh` and the folder it uses (`ls -d /tmp/pv.*`) and point `ROOT` and `build.py`'s `root` at `/home/claude/hogs-deck/project`. It renders slides to PNG (4 per sheet in `/tmp/pv_N.png`) and prints overflow warnings. LOOK at every sheet with the Read tool. The preview has no network: uploaded `/_blob/` images and Google Fonts do not load there, so also install fonts locally if you can (`fc-list | grep -i noto`), and temporarily point `<img>` at local files for the preview if you need to judge a layout with its picture.

## Design direction
- Mood: a quiet, literary natural-history book, not an engineering report. Chimmy's taste: 少女心、喜歡文學、不喜歡很理工的視覺; he likes calm covers with a lot of empty space; he dislikes flat-vector and isometric styles, AI photorealism, and cute cartoon styles for study material.
- Colors (hex, tune if contrast fails): paper `#F6F0E4`, second paper tone `#EDE4D3`, ink `#2B2622`, soft ink for body `#4A423B`, accent terracotta `#B25E4C`, sage `#71866A`, ochre `#C2953D`. Body text ≥ 4.5:1 contrast.
- Type: headings `LXGW WenKai TC` (Google Fonts), body `Noto Sans TC` (400/500/700), numbers and English in the same faces. Body 30–34px, line-height about 1.7 for Chinese. Font stacks: headings `'LXGW WenKai TC','Noto Serif TC','Noto Serif CJK TC',serif`; body `'Noto Sans TC','Noto Sans CJK TC',sans-serif`. The sandbox has Noto Sans CJK TC and Noto Serif CJK TC installed, so the local preview shows the body face correctly and the heading in Noto Serif. To preview WenKai too, try downloading the TTF from the lxgw/LxgwWenkaiTC GitHub releases into ~/.fonts (GitHub is reachable; most other sites are not). Leave some slack in heading boxes because the two heading faces differ a little in width. If WenKai is not accepted by the Slides type, use `Noto Serif TC` for headings.
- Every content slide: title at the same place; one idea; the 內文 on one side (about 45–55% of the width); a visual on the other side that carries the idea. More picture than text. No slide that is only text.
- Visuals, in order of preference: (1) a drawn SVG diagram that explains the mechanism (timeline, cycle, flow, stacked bar, balance) with pinned `<p>` labels; (2) a data chart from `data/`; (3) one of the Gemini illustrations. Use each illustration at most once, except the cover art.
- Formulas (if any): typeset with `/tmp/mj/tex2svg.js` as in `ref/svgcards.py`.
- Cover: the title 「瘦肉豬期貨」, one short subtitle line, `img/cover.png`, lots of empty space. Do NOT write how many chapters the deck has, and no "study deck" label.
- Outline slide (slide 2): short. Part names, chapter names, one question per chapter. Nothing else.
- Chapter openers: chapter number, name, its one question, and a small illustration if one exists.
- No recap slides, no "where you are" map, no "why this matters" boxes: he found the last deck too long-winded. One closing slide that ties the chain together (animal clock → supply lag → cycle and seasons → index and contract → reports → who trades) is enough.
- Footer on content slides: chapter name on the left, page number on the right, 24px, quiet. Charts carry a short source line (e.g. 「資料來源：USDA NASS」).

## Speaker notes
Each slide's `<aside>` is a term list for that slide, nothing else. First line 「專有名詞」, then one term per line, separated with `<br>` (plain newlines collapse in the notes panel). Line format: `English term  /IPA/  part of speech  中文`. Take the terms from the slide's 術語 field. A slide with no English term gets no `<aside>`.

## Process
1. Read `ref/LESSONS.md`, `content/outline.md`, `content/deck.md`, `img/README.md`, `data/README.md`.
2. Create the artifact, read the type's instructions and references.
3. Write generators in `gen/` (Python) that build `project/` from the content files, so the deck can be rebuilt. Keep `project/deck.css` small and class-based.
4. Build the cover, outline and chapter 1 first; preview; fix; publish. Then the rest chapter by chapter.
5. Before the final publish: render every slide, read every sheet, fix overflow and overlap, and check that (a) every sentence of 內文 is on its slide unshortened, (b) every number on a slide matches `content/deck.md`, (c) no slide is text-only, (d) every `<aside>` uses `<br>`.
6. Final report (short): artifact URL and slug, slide count, which visuals are diagrams / charts / illustrations, anything you could not do, and decisions left for Chimmy.

Do not commit or push anything to git. Do not send files to the user. Do not modify anything outside /home/claude/hogs-deck and /tmp.

## Scope of this first pass
`content/deck.md` currently holds chapters 1 to 3 only. Build now: cover, outline (all 11 chapters listed), part divider(s) if you use them, chapter openers and content slides for chapters 1 to 3, and the closing slide left out until the rest exists. Chapters 4 to 11 will be appended to `content/deck.md` in the same format in a few hours, and you will be asked to continue, so make the generators data-driven: adding chapters must not need a redesign. Publish what you have at the end of this pass and report the artifact slug, URL and the last published version id.
