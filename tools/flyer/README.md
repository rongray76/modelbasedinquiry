# Professional learning flyer

Source for `assets/files/guides/mbi-professional-learning-flyer.pdf` (US Letter, one page) and the homepage thumbnail `assets/img/pd-flyer.jpg`.

To rebuild: get the fonts with `npm pack @fontsource-variable/fraunces @fontsource/public-sans`, unpack each into `fonts/` here (folder names as in the `@font-face` rules), then run `python3 render.py` from this folder (needs Playwright and Chrome). Make the thumbnail with `pdftoppm -r 120 -png -singlefile` and resize to 680x880.

Photos in `img/` are Wikimedia Commons: Grand Staircase (Bryce Amphitheater) by Jonathan Zander (CC BY-SA 2.5), emperor penguin chicks by Fguerraz (CC BY-SA 3.0), Hindenburg by Sam Shere (public domain in the US, not renewed). Credits are printed on the flyer.
