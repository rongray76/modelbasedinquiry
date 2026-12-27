"""Site search index, written by build.py to assets/search/index.json.

Each entry ("doc") is one thing a teacher might be looking for:
  - a page, split into sections at each <h2> and each collapsible <details>, so a
    result can jump to the right spot (#id, or #go=<heading text> when the heading has no id;
    assets/search.js opens and scrolls to it);
  - each phenomenon card (links to the card's pop-up, /units-phenomena/phenomena-ideas/#<id>);
  - each example unit card (links to the PDF; keywords from assets/search/unit-keywords.json,
    made by tools/pdf_keywords.py);
  - each classroom material and poster (from TEMPLATES and POSTERS in components.py).
Cards are left out of their page's own text so they don't show up twice.

Compact keys, to keep the file small:
  k kind, t title, u url, p where it lives, d description, g tags, w extra keywords,
  x extra links [[label, url]], s sections [[heading, anchor, subheadings, text]].
"""
import html, json, os, re
from html.parser import HTMLParser

import components

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"script", "style", "svg", "template", "iframe", "button", "noscript", "select", "textarea", "nav"}
BLOCK = {"p", "div", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "td", "th", "table", "section",
         "article", "header", "footer", "aside", "blockquote", "figure", "figcaption", "details", "summary",
         "dd", "dt", "dl", "pre", "br", "hr", "form", "label"}
CARD_CLASSES = ("phen-card", "unit-card", "tpl-card")


class Node:
    __slots__ = ("tag", "attrs", "kids", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.kids, self.parent = tag, attrs, [], parent

    def cls(self):
        return (self.attrs.get("class") or "").split()

    def has(self, c):
        return c in self.cls()

    def find_all(self, pred):
        out = []
        for k in self.kids:
            if isinstance(k, Node):
                if pred(k):
                    out.append(k)
                out.extend(k.find_all(pred))
        return out

    def find(self, pred):
        r = self.find_all(pred)
        return r[0] if r else None


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v or "") for k, v in attrs}, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, {k: (v or "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def parse(body):
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    tb = TreeBuilder()
    tb.feed(body)
    tb.close()
    return tb.root


def skipped(n):
    return (n.tag in SKIP or n.attrs.get("aria-hidden") == "true" or n.attrs.get("hidden") is not None
            or any(n.has(c) for c in CARD_CLASSES))


def text(n, keep_cards=False):
    out = []

    def walk(x):
        if isinstance(x, str):
            out.append(x)
            return
        if x.tag in SKIP or x.attrs.get("aria-hidden") == "true":
            return
        if not keep_cards and x is not n and any(x.has(c) for c in CARD_CLASSES):
            return
        if x.tag in BLOCK:
            out.append(" ")
        for k in x.kids:
            walk(k)
        if x.tag in BLOCK:
            out.append(" ")
    walk(n)
    return clean(" ".join(out))


def clean(s):
    s = html.unescape(s).replace("⁠", "").replace("­", "")
    return re.sub(r"\s+", " ", s).strip()


def anchor(n, heading):
    if n.attrs.get("id"):
        return "#" + n.attrs["id"]
    return "#go=" + heading if heading else ""


def sections(root):
    """Split a page body into [heading, anchor, subheadings, text] at h2s and <details>."""
    secs = []
    state = {"h": "", "a": "", "sub": [], "txt": []}

    def flush():
        t = clean(" ".join(state["txt"]))
        sub = clean(" · ".join(state["sub"]))
        if t or state["h"]:
            secs.append([state["h"], state["a"], sub, t])
        state["sub"], state["txt"] = [], []

    def walk(x):
        if isinstance(x, str):
            state["txt"].append(x)
            return
        if skipped(x):
            return
        if x.tag == "h2":
            flush()
            h = text(x)
            state["h"], state["a"] = h, anchor(x, h)
            return
        if x.tag in ("h3", "h4"):
            state["sub"].append(text(x))
            state["txt"].append(" ")
            return
        if x.tag == "details":
            summ = x.find(lambda k: k.tag == "summary")
            if summ is not None:
                outer_h, outer_a = state["h"], state["a"]
                flush()
                h = text(summ)
                state["h"], state["a"] = h, anchor(x, h)
                for k in x.kids:
                    if k is not summ:
                        walk(k)
                flush()
                state["h"], state["a"] = outer_h, outer_a
                return
        if x.tag in BLOCK:
            state["txt"].append(" ")
        for k in x.kids:
            walk(k)
        if x.tag in BLOCK:
            state["txt"].append(" ")
    walk(root)
    flush()
    return [s for s in secs if s[3] or s[2]]


def first(n, pred):
    r = n.find(pred)
    return text(r, keep_cards=True) if r is not None else ""


class Index:
    def __init__(self, root_dir):
        self.root_dir = root_dir
        self.docs = []
        path = os.path.join(root_dir, "assets", "search", "unit-keywords.json")
        self.unit_kw = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}

    def add_page(self, path, title, where, desc, body, kind="page", tags=None):
        root = parse(body)
        url = f"/{path}/" if path else "/"
        self.docs.append({"k": kind, "t": title, "u": url, "p": where, "d": desc, "g": tags or [], "s": sections(root)})
        if path == "units-phenomena/phenomena-ideas":
            self.add_phenomena(root, url)
        if path == "units-phenomena/example-units":
            self.add_units(root)

    def add_phenomena(self, root, url):
        for c in root.find_all(lambda n: n.tag == "article" and n.has("phen-card")):
            dcis = c.find_all(lambda n: n.has("uc-dci"))
            tags = []
            for d in dcis:
                tags.append(text(d, keep_cards=True))
                if d.attrs.get("title"):
                    tags.append(d.attrs["title"])
            disc = {"life": "Life science", "earth": "Earth and space science", "phys": "Physical science"}
            tags.append(disc.get(c.attrs.get("data-disc"), ""))
            if c.attrs.get("data-justice"):
                tags.append("Social justice")
            detail = c.find(lambda n: n.has("pc-detail"))
            dtext = ""
            if detail is not None:
                parts = [text(k, keep_cards=True) if isinstance(k, Node) else clean(k) for k in detail.kids
                         if not (isinstance(k, Node) and (k.has("pc-dq") or k.has("pc-credit")))]
                dtext = clean(" ".join(parts))
            self.docs.append({"k": "phenomenon", "t": first(c, lambda n: n.tag == "h3"), "u": f"{url}#{c.attrs.get('id', '')}",
                              "p": "Phenomena ideas", "d": first(c, lambda n: n.has("pc-q")),
                              "g": [t for t in tags if t], "s": [["", "", "", dtext]] if dtext else []})

    def add_units(self, root):
        for c in root.find_all(lambda n: n.tag == "article" and n.has("unit-card")):
            a = c.find(lambda n: n.tag == "a" and n.attrs.get("href"))
            if a is None:
                continue
            href = a.attrs["href"]
            tags = [first(c, lambda n: n.has("gb"))]
            d = c.find(lambda n: n.has("uc-dci"))
            if d is not None:
                tags += [text(d, keep_cards=True), re.sub(r"^NGSS\s+", "", d.attrs.get("title", ""))]
            if c.attrs.get("data-pe"):
                tags += ["NGSS"] + c.attrs["data-pe"].split()
            if c.attrs.get("data-az"):
                tags += ["Arizona"] + c.attrs["data-az"].split()
            if c.attrs.get("data-teks"):
                tags += ["Texas TEKS"] + c.attrs["data-teks"].split()
            extra = []
            ann = c.find(lambda n: n.has("uc-annot"))
            if ann is not None:
                extra.append(["Annotated walkthrough", ann.attrs.get("href", "")])
            doc = {"k": "unit", "t": first(c, lambda n: n.tag == "h3"), "u": href, "p": "Example units",
                   "d": first(c, lambda n: n.has("uc-q")), "g": [t for t in tags if t]}
            if self.unit_kw.get(href):
                doc["w"] = self.unit_kw[href]
            if extra:
                doc["x"] = extra
            self.docs.append(doc)

    def add_materials(self):
        groups = {g: name for g, name, _ in components.TEMPLATE_GROUPS}
        for pdf, docx, _thumb, title, blurb, grp, home, stages in components.TEMPLATES:
            x = [["Word", f"/assets/files/{docx}"]] if docx else []
            label = components.SUPPORT_LABELS.get(home)
            if label:
                x.append([label, f"/support/{home}/"])
            doc = {"k": "material", "t": title, "u": f"/assets/files/{pdf}",
                   "p": f"Classroom materials · {groups.get(grp, '')}", "d": clean(blurb),
                   "g": [groups.get(grp, ""), "Stage " + ", ".join(str(s) for s in stages), "printable handout template"]}
            es = components.SPANISH.get(pdf)
            if es:
                x.append(["Español", f"/assets/files/{es[1]}"])
                doc["g"].append(f"Spanish español {es[0]}")
            if x:
                doc["x"] = x
            self.docs.append(doc)
        for slug, title, blurb in components.POSTERS:
            self.docs.append({"k": "poster", "t": clean(title), "u": f"/assets/files/posters/mbi-poster-{slug}.pdf",
                              "p": "Classroom materials · Posters", "d": clean(blurb), "g": ["Poster", "printable"]})

    def write(self):
        self.add_materials()
        out = os.path.join(self.root_dir, "assets", "search", "index.json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        docs = []
        for d in self.docs:
            d = {k: v for k, v in d.items() if v}
            docs.append(d)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(docs, fh, ensure_ascii=False, separators=(",", ":"))
        return len(docs), os.path.getsize(out)
