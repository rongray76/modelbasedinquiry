import os
from playwright.sync_api import sync_playwright
OUT = "../../assets/files/guides/mbi-classroom-walkthrough-guide.pdf"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 816, "height": 1056})
    pg.goto("file://" + os.path.abspath("guide.html")); pg.wait_for_timeout(800)
    # Each .body must fit its page: report content height vs. available height
    print(pg.evaluate("""[...document.querySelectorAll('.body')].map(b => [b.scrollHeight, b.clientHeight])"""),
          pg.evaluate("[document.querySelector('.cta').getBoundingClientRect().bottom, 1056 - 0.36*96]"), pg.evaluate("[document.fonts.check('12px Fraunces'), document.fonts.check('12px \"Public Sans\"')]"))
    pg.pdf(path=OUT, width="8.5in", height="11in", print_background=True, prefer_css_page_size=True)
    b.close()
print("wrote", OUT)
