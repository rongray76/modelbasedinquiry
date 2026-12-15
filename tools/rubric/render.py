import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=(sys.argv[1] if len(sys.argv)>1 else None))
    pg=b.new_page(viewport={"width":1056,"height":816})
    pg.goto("file://" + __import__("pathlib").Path(__file__).with_name("rubric.html").resolve().as_posix() + ""); pg.wait_for_timeout(500)
    print(pg.evaluate("[document.querySelector('.page').scrollHeight, document.querySelector('.foot').getBoundingClientRect().bottom, document.querySelector('.credit').getBoundingClientRect().top]"))
    pg.pdf(path="mbi-rubric.pdf",width="11in",height="8.5in",print_background=True,margin={"top":"0","bottom":"0","left":"0","right":"0"})
    b.close()
