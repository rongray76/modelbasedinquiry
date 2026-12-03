# modelbasedinquiry.com

Website for Model-Based Inquiry (MBI), a framework for designing NGSS-aligned science units around student modeling and explanation. Live at https://www.modelbasedinquiry.com.

## How the site is built

- `content/` holds every page body. Each page has an `.html` file (the content) and a `.json` file (its title). The home page is `content/index.html`.
- `templates/layout.html` holds the shared header, menu, and footer.
- `assets/style.css` holds the design. `assets/img/` holds the images.
- `build.py` wraps each content file in the layout and writes the finished pages, keeping the same addresses as the old Google Site (for example `/about-mbi/faq/`).

To change a page, edit its file in `content/`, then run:

```
python3 build.py
```

Diagrams (stage chips, the stage flow charts, the unit diagrams, the question-mark help badges, and the grade-level legend) are drawn in HTML and CSS by `components.py`, not stored as images. Pages place them with markers like `<!--mbi:stage-flow 3-->` or `<!--mbi:help /support/explanation/-->`; the full list is at the top of `components.py`. To change the steps in a stage, edit `STAGES` there and every diagram updates.

To add a page, add an `.html` and `.json` pair in `content/` and list it in `SECTIONS` in `build.py`.

`tools/convert.py` is the one-time script that copied the pages from the old Google Site. It isn't needed for normal edits.

## Design

- Colors come from the MBI logo, one per stage: 1 blue, 2 magenta, 3 purple, 4 yellow, 5 green.
- Fonts: Fraunces (headings) and Public Sans (body), from Google Fonts.

## Preview and launch

`build.py` has a `PREVIEW` switch near the top.

- `PREVIEW = True` (current): the site runs at https://rongray76.github.io/modelbasedinquiry/ as a private preview. Search engines are told not to index it, and there is no `CNAME` file, so modelbasedinquiry.com still shows the old Google Site.
- At launch: set `PREVIEW = False`, run `python3 build.py` (this writes the `CNAME` file), commit and push, then point the Squarespace DNS records to GitHub.

## Hosting

GitHub Pages, deployed from the `main` branch. After launch, the `CNAME` file sets the custom domain. The domain is registered at Squarespace.
