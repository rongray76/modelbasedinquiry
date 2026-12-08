import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page()
    pg.goto("file://" + __import__("os").path.abspath("flyer.html") + ""); pg.wait_for_timeout(800)
    print(pg.evaluate("[document.querySelector('.page').scrollHeight, document.querySelector('main').scrollHeight, document.querySelector('main').clientHeight, document.fonts.check('12px Fraunces'), document.fonts.check('12px \"Public Sans\"')]"))
    pg.pdf(path="../../assets/files/guides/mbi-professional-learning-flyer.pdf", width="8.5in", height="11in", print_background=True, prefer_css_page_size=True)
    b.close()
