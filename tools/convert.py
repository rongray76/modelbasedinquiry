"""One-time converter: Google Sites pages -> clean content fragments.

Usage: python3 tools/convert.py
Fetches each page from the live Google Site, downloads its images right away
(Google's image links expire within minutes), and writes:
  content/<path>.html   cleaned body HTML
  content/<path>.json   page metadata (title, subtitle, source URL)
"""
import hashlib, json, os, re, subprocess, sys
from urllib.parse import unquote, urlparse
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.modelbasedinquiry.com"
PAGES = [
    "about-mbi/what-is-mbi", "about-mbi/stages-of-mbi", "about-mbi/adaptations-by-grade-level",
    "about-mbi/faq", "about-mbi/supporting-research", "about-mbi/additional-resources",
    "about-mbi/mbi-team",
    "template/mbi-template", "template/stage-descriptions",
    "template/stage-descriptions/planning-for-engagement-with-important-science-ideas",
    "template/stage-descriptions/eliciting-ideas-about-the-phenomenon",
    "template/stage-descriptions/negotiating-ideas-and-evidence-through-tasks",
    "template/stage-descriptions/building-consensus",
    "template/stage-descriptions/establishing-credibility",
    "template/designing-with-ai",
    "support",
    "support/assessing-mbi", "support/equity-social-justice", "support/explanation",
    "support/facilitating-productive-discussions", "support/identifying-science-ideas",
    "support/models-and-modeling", "support/peer-review", "support/phenomena-and-driving-questions",
    "support/public-records", "support/purposeful-tasks-and-lesson-outlines",
    "support/share-out-sessions", "support/student-ideas-as-resources",
    "support/unpacking-the-standards",
    "units-phenomena/example-units", "units-phenomena/phenomena-ideas",
    "books-articles", "professional-learning", "consulting",
]
IMG_HASHES = {}  # content hash -> saved path, to share duplicate images


def curl(url, out=None):
    cmd = ["curl", "-sS", "-L", "-m", "60", "-A", "Mozilla/5.0", url]
    if out:
        cmd += ["-o", out]
        subprocess.run(cmd, check=True)
        return None
    return subprocess.run(cmd, check=True, capture_output=True).stdout.decode("utf-8")


def fix_href(h):
    if not h:
        return h
    m = re.search(r"google\.com/url\?q=([^&]+)", h)
    if m:
        h = unquote(m.group(1))
    h = h.replace("http://www.modelbasedinquiry.com", "").replace("https://www.modelbasedinquiry.com", "")
    h = h.replace("https://modelbasedinquiry.com", "")
    h = h.replace("/units-and-phenomena/", "/units-phenomena/")
    if h.startswith("/"):
        path, _, frag = h.partition("#")
        path = path.split("?")[0]
        if path in ("/", "/home"):
            path = "/"
        elif not path.endswith("/"):
            path += "/"
        h = path + ("#" + frag if frag else "")
    return h


def save_image(url, slug, n):
    tmp = os.path.join(ROOT, "tools", ".img.tmp")
    curl(url, tmp)
    data = open(tmp, "rb").read()
    if data[:15].lower().startswith(b"<!doctype") or data[:5] == b"<html":
        print("   ! image failed", url[:80], file=sys.stderr)
        return None
    h = hashlib.sha1(data).hexdigest()[:12]
    if h in IMG_HASHES:
        return IMG_HASHES[h]
    ext = "png" if data[:4] == b"\x89PNG" else "gif" if data[:3] == b"GIF" else "webp" if data[8:12] == b"WEBP" else "jpg"
    rel = f"/assets/img/{slug}/{n:02d}.{ext}"
    os.makedirs(os.path.dirname(ROOT + rel), exist_ok=True)
    os.replace(tmp, ROOT + rel)
    IMG_HASHES[h] = rel
    return rel


class PageConverter:
    def __init__(self, path, soup):
        self.path = path
        self.slug = path.replace("/", "-")
        self.soup = soup
        self.img_n = 0
        self.title = None
        self.subtitle = None

    # ---- inline text ----
    def inline(self, node):
        out = []
        for c in node.children:
            if isinstance(c, NavigableString):
                out.append(esc(str(c)))
                continue
            if not isinstance(c, Tag):
                continue
            if c.name == "br":
                out.append("<br>")
            elif c.name == "a":
                if c.get("aria-label") == "Copy heading link":
                    continue
                href = fix_href(c.get("href"))
                inner = self.inline(c)
                if inner.strip():
                    ext = href and href.startswith("http")
                    out.append(f'<a href="{esc(href)}"' + (' target="_blank" rel="noopener"' if ext else "") + f">{inner}</a>")
            elif c.name == "span":
                st = c.get("style", "")
                inner = self.inline(c)
                if not inner:
                    continue
                if re.search(r"font-weight:\s*(700|bold)", st) and inner.strip():
                    inner = f"<strong>{inner}</strong>"
                if "font-style: italic" in st and inner.strip():
                    inner = f"<em>{inner}</em>"
                if "vertical-align: super" in st:
                    inner = f"<sup>{inner}</sup>"
                if "vertical-align: sub" in st:
                    inner = f"<sub>{inner}</sub>"
                out.append(inner)
            elif c.name in ("svg",) or c.get("aria-hidden") == "true":
                continue
            else:
                out.append(self.inline(c))
        s = "".join(out)
        s = s.replace("</strong><strong>", "").replace("</em><em>", "")
        return s

    # ---- blocks inside a text box ----
    def textbox(self, box):
        out = []
        pending_id = None
        for el in box.children:
            if not isinstance(el, Tag):
                continue
            if el.name == "div" and el.get("id", "").startswith("h.") and not el.get_text(strip=True):
                pending_id = el["id"]
                continue
            if el.name in ("h1", "h2", "h3", "h4", "h5", "h6"):
                level = {"h1": 2, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}[el.name]
                text = self.inline(el).strip()
                if not text:
                    continue
                attrs = f' id="{pending_id}"' if pending_id else ""
                if "text-align: center" in el.get("style", ""):
                    attrs += ' class="center"'
                out.append(f"<h{level}{attrs}>{text}</h{level}>")
                pending_id = None
            elif el.name == "p":
                text = self.inline(el).strip()
                if not text or text == "<br>":
                    continue
                cls = ' class="center"' if "text-align: center" in el.get("style", "") else ""
                out.append(f"<p{cls}>{text}</p>")
            elif el.name in ("ul", "ol"):
                out.append(self.list_block(el))
            elif el.name == "hr":
                out.append("<hr>")
            else:
                inner = self.textbox(el)
                if inner:
                    out.append(inner)
        return "\n".join(out)

    def list_block(self, lst):
        items = []
        for li in lst.find_all("li", recursive=False):
            m = re.search(r"margin-left:\s*([\d.]+)pt", li.get("style", ""))
            indent = float(m.group(1)) if m else 0
            parts = []
            for c in li.children:
                if isinstance(c, Tag) and c.name in ("ul", "ol"):
                    parts.append(self.list_block(c))
                elif isinstance(c, Tag):
                    parts.append(self.inline(c))
                else:
                    parts.append(esc(str(c)))
            txt = "".join(parts).strip()
            if txt:
                items.append((indent, txt))
        if not items:
            return ""
        base = min(i for i, _ in items)
        html = f"<{lst.name}>"
        for indent, txt in items:
            cls = ' class="sub-item"' if indent - base >= 18 else ""
            html += f"<li{cls}>{txt}</li>"
        return html + f"</{lst.name}>"

    # ---- a tile (one block in a column) ----
    def tile(self, t):
        if t.find(attrs={"aria-label": "Copy heading link"}) is None and not t.get_text(strip=True) and not t.find(["img", "iframe"]) and not t.find(attrs={"data-code": True}) and not t.find(attrs={"data-url": True}):
            return ""
        code = t.find(attrs={"data-code": True})
        if code:
            return f'<div class="embed-html">\n{code["data-code"]}\n</div>'
        ifr = t.find("iframe")
        if ifr:
            src = ifr.get("src") or ifr.get("data-src") or ""
            m = re.search(r"youtube\.com/embed/([\w-]+)", src)
            if m:
                return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{m.group(1)}" '
                        f'title="Video" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>')
            if "drive.google.com" in src or "docs.google.com" in src:
                src = src.split("?")[0]
                return f'<div class="doc-embed"><iframe src="{esc(src)}" title="Embedded document" loading="lazy"></iframe></div>'
            if "atari-embeds" in src:
                return ""  # html embeds are handled via data-code
            return f'<div class="doc-embed"><iframe src="{esc(src)}" loading="lazy"></iframe></div>'
        holder = t.find(class_="t3iYD")
        img = holder.find("img") if holder else None
        if img is None:
            box = t.find(class_="tyJCtd")
            if box:
                return self.textbox(box)
            img = t.find("img")
        if img and img.get("src"):
            self.img_n += 1
            rel = save_image(img["src"], self.slug, self.img_n)
            if not rel:
                return ""
            alt = img.get("alt") or img.get("aria-label") or ""
            tag = f'<img src="{rel}" alt="{esc(alt)}" loading="lazy">'
            a = img.find_parent("a")
            if a and a.get("href"):
                tag = f'<a href="{esc(fix_href(a["href"]))}">{tag}</a>'
            return f'<figure class="img">{tag}</figure>'
        btn = t.find("a", href=True)
        if btn and btn.get_text(strip=True):
            return f'<p class="btn-row"><a class="btn btn-small" href="{esc(fix_href(btn["href"]))}">{esc(btn.get_text(" ", strip=True))}</a></p>'
        return ""

    def column(self, col):
        parts = []
        # collapsibles
        for node in col.find_all(class_="vhaaFf"):
            node["data-collapsible"] = "1"
        seen = set()
        for t in col.find_all(class_="oKdM2c"):
            if id(t) in seen:
                continue
            coll = t.find_parent(attrs={"data-collapsible": "1"})
            if coll is not None and coll.find_parent(class_=lambda c: c and "JNdkSc" in c) is not None:
                if id(coll) in seen:
                    continue
                seen.add(id(coll))
                tiles = coll.find_all(class_="oKdM2c")
                for x in tiles:
                    seen.add(id(x))
                head = BeautifulSoup(self.tile(tiles[0]), "html.parser").get_text(" ", strip=True)
                body = "\n".join(filter(None, (self.tile(x) for x in tiles[1:])))
                parts.append(f'<details class="collapse"><summary>{esc(head)}</summary>\n<div class="collapse-body">\n{body}\n</div></details>')
                continue
            seen.add(id(t))
            h = self.tile(t)
            if h:
                parts.append(h)
        return "\n".join(parts)

    def convert(self):
        out = []
        for sec in self.soup.find_all("section"):
            text = sec.get_text(" ", strip=True)
            if "Copyright 2020" in text and "MBI" in text:
                continue  # site footer
            if "LB7kq" in (sec.get("class") or []):  # page title banner
                h1s = sec.find_all("h1")
                if h1s:
                    self.title = " ".join(h.get_text(" ", strip=True) for h in h1s)
                sub = sec.find(["h2", "h3", "p"])
                if sub and sub.get_text(strip=True) and sub.get_text(strip=True) != self.title:
                    self.subtitle = sub.get_text(" ", strip=True)
                continue
            row = sec.find(class_="LS81yb")
            if not row:
                continue
            cols = [c for c in row.find_all("div", recursive=False) if "JNdkSc" in (c.get("class") or [])]
            htmls = [h for h in (self.column(c) for c in cols) if h.strip()]
            if not htmls:
                continue
            band = " band" if any(k in (sec.get("class") or []) for k in ("qeLZfd", "lQAHbd")) else ""
            if len(htmls) == 1:
                out.append(f'<section class="block{band}">\n{htmls[0]}\n</section>')
            else:
                inner = "\n".join(f'<div class="col">\n{h}\n</div>' for h in htmls)
                out.append(f'<section class="block{band}"><div class="cols cols-{len(htmls)}">\n{inner}\n</div></section>')
        return "\n\n".join(out)


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def main(only=None):
    for path in PAGES:
        if only and path not in only:
            continue
        html = curl(f"{SITE}/{path}")
        soup = BeautifulSoup(html, "html.parser")
        pc = PageConverter(path, soup)
        body = pc.convert()
        title = pc.title or (soup.title.string.split("-")[-1].strip() if soup.title else path)
        dest = os.path.join(ROOT, "content", path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest + ".html", "w", encoding="utf-8").write(body + "\n")
        json.dump({"title": title, "subtitle": pc.subtitle, "source": f"{SITE}/{path}"},
                  open(dest + ".json", "w"), indent=1)
        print(f"{path}: '{title}', {len(body.split())} tokens, {pc.img_n} imgs")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
