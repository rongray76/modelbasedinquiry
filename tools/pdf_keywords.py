"""Pull search keywords out of the example unit PDFs.

Run:  python3 tools/pdf_keywords.py      (needs pdftotext, from poppler-utils)

Writes assets/search/unit-keywords.json, which build.py folds into the site search
so that a search like "photosynthesis" or "density" finds the units that teach it.
Words that show up in most units (template wording like "phenomenon" or "students")
are dropped, so only words that set a unit apart are kept.
Run it again after replacing or adding a unit PDF, then run build.py.
The search still works without it; units are then found by title and question only.
"""
import collections, json, os, re, subprocess, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNITS = os.path.join(ROOT, "assets", "files", "units")
OUT = os.path.join(ROOT, "assets", "search", "unit-keywords.json")

STOP = set("""about above after again against also although among another anyone anything around because been before
being below between both cannot could does doing done down during each either else enough even ever every first from
further have having here however into itself just last least less like made make many might more most much must near
need next none often once only other otherwise over own perhaps please quite rather really same several shall should
since some still such than that their them themselves then there these they thing things this those though through
thus together too toward under until upon very want well were what when where whether which while whom whose will
with within without would your yours yourself page pages http https www com org edu html pdf""".split())


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[a-z][a-z0-9]+", text)


def main():
    pdfs = sorted(f for f in os.listdir(UNITS) if f.endswith(".pdf") and not f.endswith("-short.pdf"))
    counts = {}
    for f in pdfs:
        txt = subprocess.run(["pdftotext", "-q", os.path.join(UNITS, f), "-"],
                             capture_output=True, text=True).stdout
        counts[f] = collections.Counter(w for w in words(txt) if len(w) >= 4 and w not in STOP)
    # How many units use each word; words in most units are template wording.
    df = collections.Counter(w for c in counts.values() for w in c)
    limit = max(3, int(len(pdfs) * 0.4))
    out = {}
    for f, c in counts.items():
        keep = [w for w, n in c.most_common() if n >= 2 and df[w] <= limit]
        out["/assets/files/units/" + f] = " ".join(keep[:400])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=0, sort_keys=True)
    print(f"Wrote keywords for {len(out)} units to {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
