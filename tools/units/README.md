# Example units on the v4.1 template

Builds the example unit PDFs in `assets/files/units/` on the MBI Unit Template version 4.1 (full) and
Short Version 2.0. Built December 2026.

- `unit.js` renders a unit spec (JSON) as a Word file in the v4.1 layout. Add `--final` to hide the
  yellow "DRAFT FOR REVIEW" marking on parts Claude drafted; without it you get review copies.
- Four units came from their original Word files (v4.0): Lyme, Penguins, Cookies, Grand Staircase.
  `extract_docx.py` pulls the answers out, and `normalize_v40.py` maps them onto v4.1 with the drafted
  parts in `drafts/<slug>.drafts.json`.
- The three short examples are hand-entered specs in `drafts/*-short.spec.json`.
- The ten older units came from their original PDFs (still in the repo history: check out `assets/files/units/` at commit 703427c).
  `pdf2lines.py` turns a PDF into numbered paragraphs, and `maps/<slug>.py` says which paragraphs go in
  which part. Values starting with `!` are Claude's drafts.
  `legacy_spec.py maps/<slug>.py` builds the spec. `coverage.py` checks that every original paragraph made it.
- Fonts: Public Sans and Fraunces must be installed (see `tools/template/README.md`). PDFs are made with
  `soffice --headless --convert-to pdf`.

Ron accepted all drafts on Dec 9, 2026, so the site PDFs are built with `--final`. Ron's other Dec 9 calls: no "From the original unit" sections (`legacy_spec.py` empties `extras`), no Brinicles appendix, a mid-unit model revision in every unit (`mid_insert`), and no links to Google Drive/Docs items (`noDrive()` in `unit.js` keeps the link text and drops bare Google addresses). Other outside links stay.

After building a spec, run `python3 drivefix.py spec.json` (Ron, Dec 9): it removes references to Google Drive items that are no longer linked ("Slides: ..." lines, the Selecting/Sequencing primer teacher note, and a few sentences listed in the script), keeping activity names in task titles and Part F.

To change a part: edit the text in the map or drafts file, rebuild
the spec, run `node unit.js spec.json out.docx --final`, convert to PDF, and replace the file in
`assets/files/units/` with the same name.

## Units that follow a full (ready-to-teach) unit

Grand Staircase, Emperor penguins (full and short), and Little Boy are written from the full units (teacher guide, student
packet, slides) in `full/`: `grand_staircase.py`, `penguins.py`, `little_boy.py`, plus `common.py` and the three model images.
Run `python3 <name>.py` there to write the spec, then `node ../unit.js <slug>.spec.json out.docx --final` (copy
`tools/template/mbi-mark.png` beside `unit.js` first) and convert to PDF. When a full unit changes, update its script.
`full/sync.py` is the one-time script (Dec 31, 2026) that carried the same text into the Template guide pages and unit cards;
it is a record and won't rerun as is. The older drafts for these units in `drafts/` are no longer used.

Short versions of Grand Staircase and Little Boy are in `full/shorts.py` (penguins' is in `penguins.py`). These specs set
`breakStage3`, which starts the task table on page 2: LibreOffice silently dropped table rows when it split across pages.
After any rebuild run `full/verify.py` beside the specs and PDFs; it reports spec text that is missing from a PDF.
