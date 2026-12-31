"""Rebuild the three year maps (PDF + page 1 thumbnail) for /template/plan-your-year/.

Edit the pages in src/<course>/, then run:  python3 tools/year-maps/build.py
Fonts (not committed): in tools/year-maps/fonts/static/ run
  npm pack @fontsource/fraunces @fontsource/public-sans
and unpack them into fraunces/ and public-sans/. Needs google-chrome and pdftoppm.
"""
import glob, os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
def font(k, w, s): return "file://" + os.path.join(HERE, "fonts", "static", k, "package", "files", f"{k}-latin-{w}-{s}.woff2")
CSS = "".join(f"@font-face{{font-family:'{n}';src:url('{font(k, w, s)}');font-weight:{w};font-style:{s}}}"
              for n, k in [("Fraunces", "fraunces"), ("Public Sans", "public-sans")]
              for w in (400, 500, 600, 700, 800) for s in ("normal", "italic"))
CSS += "@page{size:8.5in 11in;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{margin:0}.pg{width:816px;height:1056px;overflow:hidden;break-after:page}.pg:last-child{break-after:auto}"
for key, name in [("biology", "Biology"), ("chemistry", "Chemistry"), ("earth-space", "Earth and Space Science")]:
    pages = "".join(f'<div class="pg">{open(f, encoding="utf-8").read()}</div>' for f in sorted(glob.glob(os.path.join(HERE, "src", key, "*.html"))))
    pdf = os.path.join(ROOT, "assets/files/guides", f"mbi-year-map-{key}.pdf")
    with tempfile.TemporaryDirectory() as d:
        h = os.path.join(d, "m.html")
        open(h, "w", encoding="utf-8").write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>High School {name} Year Map | Model-Based Inquiry</title><style>{CSS}</style><body>{pages}</body></html>')
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=4000", f"--print-to-pdf={pdf}", "file://" + h], check=True, stderr=subprocess.DEVNULL)
    out = os.path.join(ROOT, "assets/img/year-maps", key)
    subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", "1", "-scale-to-x", "420", "-scale-to-y", "-1", pdf, out], check=True)
