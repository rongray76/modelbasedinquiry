# Unit template builders

Sources for the two Word templates in `assets/files/templates/`:

- `build.js` builds the full template (`mbi-unit-template.docx`, version 4.1).
- `short.js` builds the short version (`mbi-unit-template-short.docx`, version 2.0, two pages).
- `embed_fonts.py` embeds Public Sans and Fraunces in the .docx so it looks right on computers without those fonts.

Rules: never change the guide links (stage pages and the 19 `#h.` part anchors). Page numbers sit bottom right.

## Rebuild

1. Fonts (not committed): download `PublicSans[wght].ttf`, `PublicSans-Italic[wght].ttf` and
   `Fraunces[SOFT,WONK,opsz,wght].ttf` from github.com/google/fonts (`ofl/publicsans`, `ofl/fraunces`) and make
   static files in `tools/template/fonts/` with fontTools `varLib.instancer`: PublicSans-Regular (wght 400),
   PublicSans-Bold (700), PublicSans-Italic (400), PublicSans-BoldItalic (700), Fraunces-Bold
   (wght 620, opsz 48, SOFT 0, WONK 0). Name them family "Public Sans" / "Fraunces" with the matching style names.
2. `node build.js full.docx && python3 embed_fonts.py full.docx ../../assets/files/templates/mbi-unit-template.docx`
3. `node short.js short.docx && python3 embed_fonts.py short.docx ../../assets/files/templates/mbi-unit-template-short.docx`
4. Make the PDFs with LibreOffice (`soffice --headless --convert-to pdf`) with the fonts installed, and update the
   thumbnails in `assets/img/template-mbi-template/` (01.png 1239x1600, 02.jpg 612x789) and the file sizes on
   `content/template/mbi-template.html`.
