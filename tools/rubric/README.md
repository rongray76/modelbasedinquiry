# MBI explanation rubric

Source for `assets/files/guides/mbi-rubric.pdf` (one landscape letter page) and its thumbnail
`assets/img/classroom-materials/mbi-rubric.png` (770x595). Same look as the Good explanations handouts.

To rebuild:
1. In this folder, `npm pack @fontsource/fraunces @fontsource/public-sans`, unpack each tarball, and rename the
   `package` folders to `fontsource-fraunces` and `fontsource-public-sans`. Don't commit them.
2. Edit `rubric.html`, then `python3 render.py [path-to-chrome]` (Playwright). It writes `mbi-rubric.pdf` here.
3. Copy the PDF over `assets/files/guides/mbi-rubric.pdf` (same name), and make the thumbnail with
   `pdftoppm -r 100 -png -singlefile mbi-rubric.pdf th` resized to 770x595.

The four criteria and level descriptions are also used in the Grading MBI Work guide, the peer review guide,
and the Stage 5 Part E pages of the unit PDFs. Change them together.
