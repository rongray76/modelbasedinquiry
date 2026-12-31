"""Build the Model-Based Inquiry site.

Run:  python3 build.py

Page bodies live in content/ (one .html file per page, plus a .json file with
its title). The shared header and footer live in templates/layout.html.
This script wraps each page in the layout and writes it to <path>/index.html,
so the site keeps the same addresses as the old Google Site.
To edit a page, edit its file in content/ and run this script again.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import components  # noqa: E402
import search_index  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))

# ---- Launch switch ----
# PREVIEW = True: the site runs at https://rongray76.github.io/modelbasedinquiry/
#   (links get the /modelbasedinquiry prefix, search engines are told not to index it,
#   and no CNAME file is written, so modelbasedinquiry.com keeps showing the old Google Site).
# PREVIEW = False: the site is built for www.modelbasedinquiry.com (writes the CNAME file).
#   Set this to False at launch, run build.py, commit, then switch DNS at Squarespace.
PREVIEW = False
BASE = "/modelbasedinquiry" if PREVIEW else ""
DOMAIN = "www.modelbasedinquiry.com"
# Google Analytics (GA4). Same ID the old Google Site used, so history carries on.
# Added only to the live build (not the preview) and not to forwarding pages.
GA_ID = "G-4P6DL0D4KJ"
GA_TAG = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
          '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
          f"gtag('js',new Date());gtag('config','{GA_ID}');</script>")
LAYOUT = open(os.path.join(ROOT, "templates", "layout.html"), encoding="utf-8").read()
SITE_NAME = "Model-Based Inquiry"
SEARCH = search_index.Index(ROOT)
DEFAULT_DESC = ("Model-Based Inquiry (MBI) is a research-based framework for designing NGSS-aligned "
                "science units where students build, revise, and test models to explain real-world phenomena.")

# Site sections: (section name, section landing URL, [(path, short label), ...])
# Page addresses never change (the Word template and old emails link to them);
# only the menu grouping and labels do.
SECTIONS = [
    ("Learn MBI", "/about-mbi/what-is-mbi/", [
        ("about-mbi/what-is-mbi", "What is MBI?"),
        ("about-mbi/why-mbi", "Why MBI?"),
        ("about-mbi/what-teaching-looks-like", "What teaching looks like"),
        ("about-mbi/stages-of-mbi", "The five stages"),
        ("about-mbi/adaptations-by-grade-level", "MBI across grade levels"),
        ("about-mbi/faq", "FAQ"),
        ("teacher-educators", "For methods instructors"),
    ]),
    ("Plan a unit", "/template/mbi-template/", [
        ("template/mbi-template", "Unit template"),
        ("template/stage-descriptions", "Template guide"),
        ("template/stage-descriptions/planning-for-engagement-with-important-science-ideas", "1. Planning for engagement"),
        ("template/stage-descriptions/eliciting-ideas-about-the-phenomenon", "2. Eliciting ideas"),
        ("template/stage-descriptions/negotiating-ideas-and-evidence-through-tasks", "3. Negotiating ideas and evidence"),
        ("template/stage-descriptions/building-consensus", "4. Building consensus"),
        ("template/stage-descriptions/establishing-credibility", "5. Establishing credibility"),
        ("units-phenomena/phenomena-ideas", "Phenomena ideas"),
        ("template/designing-with-ai", "Designing with AI"),
        ("template/driving-question-makeover", "Driving question makeover"),
        ("template/plan-your-year", "Plan your year"),
    ]),
    ("Example units", "/units-phenomena/example-units/", [
        ("units-phenomena/example-units", "Example units"),
        ("units-phenomena/example-units/cookies-in-a-hot-car", "Annotated: Cookies in a hot car"),
    ]),
    ("Teaching resources", "/support/", [
        ("support", "Teaching guides"),
        ("classroom-materials", "Classroom materials"),
        ("support/unpacking-the-standards", "Unpacking the standards"),
        ("support/identifying-science-ideas", "Identifying science ideas"),
        ("support/phenomena-and-driving-questions", "Phenomena and driving questions"),
        ("support/purposeful-tasks-and-lesson-outlines", "Purposeful tasks and lesson outlines"),
        ("support/assessing-mbi", "Assessing and grading MBI work"),
        ("support/equity-social-justice", "Equity and social justice"),
        ("support/social-justice-connections", "Social justice connections"),
        ("support/models-and-modeling", "Models and modeling"),
        ("support/models-before-and-after", "Models before and after"),
        ("support/explanation", "Explanation"),
        ("support/public-records", "Public records"),
        ("support/facilitating-productive-discussions", "Facilitating productive discussions"),
        ("support/share-out-sessions", "Share-out sessions"),
        ("support/productive-uncertainty", "Productive uncertainty"),
        ("support/peer-review", "Peer review"),
        ("support/student-ideas-as-resources", "Student ideas as resources"),
    ]),
    ("Books & research", "/books-articles/", [
        ("books-articles", "Books and articles"),
        ("about-mbi/supporting-research", "Supporting research"),
        ("about-mbi/additional-resources", "Additional resources"),
    ]),
    ("Work with us", "/professional-learning/", [
        ("professional-learning", "Professional learning"),
        ("district-partnerships", "School and district partnerships"),
        ("funding", "Paying for professional learning"),
        ("presentations", "Presentations"),
        ("about-mbi/mbi-team", "MBI team"),
        ("contact", "Contact us"),
    ]),
    ("En español", "/es/", [
        ("es", "En español"),
    ]),
    ("About this site", "/using-these-materials/", [
        ("using-these-materials", "Using these materials"),
        ("privacy", "Privacy"),
    ]),
]

GUIDE_SUB = "Examples for filling out each section of the MBI unit template, by grade band."

STAGES = {
    "template/stage-descriptions/planning-for-engagement-with-important-science-ideas": 1,
    "template/stage-descriptions/eliciting-ideas-about-the-phenomenon": 2,
    "template/stage-descriptions/negotiating-ideas-and-evidence-through-tasks": 3,
    "template/stage-descriptions/building-consensus": 4,
    "template/stage-descriptions/establishing-credibility": 5,
}

# Old addresses that should forward to a new page
REDIRECTS = {
    "home": "/",
    "units-and-phenomena/example-units": "/units-phenomena/example-units/",
    "units-and-phenomena/phenomena-ideas": "/units-phenomena/phenomena-ideas/",
    "units-phenomena": "/units-phenomena/example-units/",
    "about-mbi": "/about-mbi/what-is-mbi/",
    "template": "/template/mbi-template/",
    "consulting": "/district-partnerships/",
    "support/grading-mbi-work": "/support/assessing-mbi/",
}


def esc(s):
    return html.escape(s or "", quote=True)


def clean_title(t):
    return re.sub(r"\s+([?!:])", r"\1", (t or "").strip())


GLOBE = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.5 5 12.5 0 18M12 3c-5 5.5-5 12.5 0 18"/></g></svg>')
# Language link at the top right of every page, above the menu.
LANG_LINK = f'<a href="/es/" lang="es" hreflang="es">{GLOBE}Español</a>'
LANG_LINK_ES = f'<a href="/" lang="en" hreflang="en">{GLOBE}English</a>'


def render(main, title, description=DEFAULT_DESC, body_class="", lang_link=LANG_LINK):
    return (LAYOUT.replace("{{langlink}}", lang_link).replace("{{main}}", main)
            .replace("{{title}}", esc(title))
            .replace("{{description}}", esc(description))
            .replace("{{body_class}}", body_class))


def with_base(text):
    """Prefix root-relative links with BASE and mark preview pages noindex."""
    if not BASE and not PREVIEW:
        if GA_ID and 'http-equiv="refresh"' not in text:
            text = text.replace("<head>", "<head>\n" + GA_TAG, 1)
        return text
    text = re.sub(r"""((?:href|src|action)=["'])/(?!/)""", lambda m: m.group(1) + BASE + "/", text)
    text = re.sub(r'(url=|location\.replace\(")/(?!/)', lambda m: m.group(1) + BASE + "/", text)
    if PREVIEW:
        text = text.replace("<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    return text


def write(path, text):
    text = with_base(text)
    out = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(text)


def first_paragraph(body):
    m = re.search(r"<p[^>]*>(.*?)</p>", body, re.S)
    if not m:
        return DEFAULT_DESC
    text = re.sub(r"<[^>]+>", "", m.group(1))
    text = html.unescape(text).strip()
    return (text[:155].rsplit(" ", 1)[0] + "...") if len(text) > 158 else text


# Pages that are built and keep their section, but are left out of the side menu.
# They are reached by links from other pages instead.
HIDE_FROM_MENU = {"funding"}  # linked from Professional learning > What it costs


def section_nav(path, pages, section_name):
    items = []
    for p, label in pages:
        if p in HIDE_FROM_MENU:
            continue
        cur = ' aria-current="page"' if p == path else ""
        stage = STAGES.get(p)
        cls = f' class="nav-stage s{stage}"' if stage else ""
        items.append(f'<li{cls}><a href="/{p}/"{cur}>{esc(label)}</a></li>')
    return (f'<nav class="side-nav" aria-label="{esc(section_name)} pages">'
            f'<p class="side-title">{esc(section_name)}</p><ul>{"".join(items)}</ul></nav>')


def prev_next(path):
    order = [p for _, _, pages in SECTIONS for p, _ in pages]
    labels = {p: l for _, _, pages in SECTIONS for p, l in pages}
    if path not in STAGES:
        return ""
    stage_paths = list(STAGES)
    i = stage_paths.index(path)
    links = []
    if i > 0:
        p = stage_paths[i - 1]
        links.append(f'<a class="pn prev" href="/{p}/"><span>Previous stage</span>{esc(labels[p])}</a>')
    if i < len(stage_paths) - 1:
        p = stage_paths[i + 1]
        links.append(f'<a class="pn next" href="/{p}/"><span>Next stage</span>{esc(labels[p])}</a>')
    return f'<nav class="prev-next" aria-label="Stages">{"".join(links)}</nav>'


def add_doc_links(body):
    """Put an 'Open PDF' link under each embedded document (files live in assets/files/)."""
    def rep(m):
        href = m.group(1).split("#")[0]
        return (m.group(0) + f'\n<p class="doc-open"><a href="{href}" target="_blank" rel="noopener">'
                'Open PDF <span aria-hidden="true">&#8599;</span></a></p>')
    return re.sub(r'<div class="doc-embed"><iframe src="([^"]+)"[^>]*></iframe></div>', rep, body)


def build_page(path, section_name, section_url, pages):
    meta = json.load(open(os.path.join(ROOT, "content", path + ".json")))
    body = open(os.path.join(ROOT, "content", path + ".html"), encoding="utf-8").read()
    body = components.expand(body)
    body = add_doc_links(body)
    desc = first_paragraph(body)
    title = clean_title(meta.get("title"))
    stage = STAGES.get(path)
    if stage:
        title = re.sub(r"^Stage \d+:\s*", "", title)
    kicker = f'Template guide · Stage {stage}' if stage else section_name
    subtitle = meta.get("subtitle")
    if path == "template/stage-descriptions":
        title, subtitle = "Template guide", GUIDE_SUB
    elif stage:
        subtitle = "Examples for this part of the MBI unit template, by grade band."
    sub = f'<p class="page-sub">{esc(subtitle)}</p>' if subtitle else ""
    # Search index: the page's own content (before the shared guide/tool boxes are added).
    kind = "stage" if stage else ("guide" if path.startswith("support/") else "page")
    label = dict(pages).get(path, "")
    SEARCH.add_page(path, title, kicker, desc if stage else (subtitle or desc), body, kind,
                    [label] if label and label != title else [])
    sep = '<span aria-hidden="true">/</span>'
    crumbs = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">{"Inicio" if meta.get("lang") == "es" else "Home"}</a>{sep}'
              f'<a href="{section_url}">{esc(section_name)}</a>'
              + (f'{sep}<a href="/template/stage-descriptions/">Template guide</a>' if stage else "")
              + '</nav>')
    if stage:
        body = (components.guide_top(stage) + "\n" + components.guide_units() + "\n"
                + components.guide_enhance(body, stage)
                + "\n" + components.guide_tools(stage))
    hero = (f'<header class="page-hero{f" stage-hero s{stage}" if stage else ""}"><div class="wrap">{crumbs}'
            f'<p class="eyebrow">{esc(kicker)}</p><h1>{esc(title)}</h1>{sub}</div></header>')
    nav = section_nav(path, pages, section_name) if len(pages) > 1 else ""
    layout_cls = "page-layout" if nav else "page-layout no-side"
    if path.startswith("support/"):
        slug = path.split("/", 1)[1]
        body = components.support_top(slug, body) + "\n" + body + "\n" + components.support_bottom(slug)
    main = (f'{hero}\n<div class="wrap {layout_cls}">{nav}\n<article class="prose">\n{body}\n{prev_next(path)}\n</article></div>')
    body_class = f"inner stage-{stage}" if stage else "inner"
    page = render(main, f"{title} | {SITE_NAME}", desc, body_class,
                  LANG_LINK_ES if meta.get("lang") == "es" else LANG_LINK)
    if meta.get("lang"):  # page content in another language (the shared header and footer stay in English)
        page = page.replace('<main id="main">', f'<main id="main" lang="{meta["lang"]}">', 1)
    write(path, page)


def redirect_page(target):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title>'
            f'<link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}">'
            f'<script>location.replace("{target}"+location.hash)</script></head>'
            f'<body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>')


def main():
    home = open(os.path.join(ROOT, "content", "index.html"), encoding="utf-8").read()
    home = components.expand(home)
    write("", render(home, "Model-Based Inquiry | Designing science units around models and explanation", DEFAULT_DESC, "home"))
    n = 1
    for name, url, pages in SECTIONS:
        for path, _ in pages:
            build_page(path, name, url, pages)
            n += 1
    srch = open(os.path.join(ROOT, "content", "search.html"), encoding="utf-8").read()
    srch_hero = ('<header class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>'
                 '<p class="eyebrow">Search</p><h1>Search the site</h1></div></header>')
    write("search", render(f'{srch_hero}\n<div class="wrap page-layout no-side"><article class="prose">\n{srch}\n</article></div>',
                           f"Search | {SITE_NAME}", "Search Model-Based Inquiry units, phenomena, teaching guides, and classroom materials.",
                           "inner search-page").replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1))
    for old, new in REDIRECTS.items():
        write(old, redirect_page(new))
    nf = ('<header class="page-hero"><div class="wrap"><p class="eyebrow">Page not found</p>'
          '<h1>We couldn\'t find that page</h1><p class="page-sub">It may have moved when the site was redesigned. '
          'Try the menu above, or start from the <a href="/">home page</a>.</p></div></header>')
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(with_base(render(nf, f"Page not found | {SITE_NAME}")))
    cname = os.path.join(ROOT, "CNAME")
    if PREVIEW:
        if os.path.exists(cname):
            os.remove(cname)
    else:
        open(cname, "w").write(DOMAIN + "\n")
    print("Mode:", "PREVIEW at rongray76.github.io/modelbasedinquiry/" if PREVIEW else f"LIVE for {DOMAIN}")
    ndocs, size = SEARCH.write()
    print(f"Built {n} pages and {len(REDIRECTS)} redirects. Search index: {ndocs} entries, {size // 1024} KB.")


if __name__ == "__main__":
    main()
