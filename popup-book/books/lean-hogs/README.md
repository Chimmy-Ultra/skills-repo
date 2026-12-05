# 瘦肉豬期貨（Slides deck）

Artifact: https://claude.ai/artifact/6GAUjVMm1Cd4yfgR4N4k3v

47 slides: cover, outline, 11 chapters (one opener and three slides each) and one closing slide.

Who wrote the text: chapters 1–3 and 7–11 by Antigravity (Gemini 4 Carbon, High); chapters 4–6 by the regular Gemini chat (Gemini 4 Neon, High). Every number was then checked against its source; the edits are the difference between `partN.gemini-original.md` and `partN.md`.

- `slides/content/deck.md` — the text on the slides (one `##` per chapter, three `###` slides per chapter). `partN.gemini-original.md` is what Gemini wrote; `partN.md` is the checked version.
- `slides/facts/` — fact sheets with source URL, quoted wording and date for every number (chapters 4–9), and the prompts given to Gemini.
- `slides/data/` — small CSVs behind the charts; `README.md` says which slide uses which file.
- `slides/gen/` — generators (`build.py` rebuilds `project/`; `visuals.py` has one function per slide; `images.py` prepares pictures; `assets.json` maps pictures to uploaded blobs).
- `slides/gen_sources.py` — expands fact ids (F7-1 …) into full source lines.
- `art/` — illustrations generated with Gemini (ink and watercolour, no text).
