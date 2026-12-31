"""Shared helpers for the three example-unit specs that follow a full unit."""
import json, os, re

SITE = "https://www.modelbasedinquiry.com"
CM = SITE + "/classroom-materials/"
HERE = os.path.dirname(os.path.abspath(__file__))


def task(num, title, days, dci, sep, ccc, intro, instr, main, summary, safety=None):
    t = dict(num=num, title=title, days=days, dci=dci, sep=sep, ccc=ccc,
             intro=intro, instr=instr, main=main, summary=summary)
    if safety:
        t["extra"] = [{"label": "Safety", "b": safety}]
    return t


def table(rows, grid):
    return {"table": [[{"b": textcell(c)} for c in r] for r in rows], "grid": grid, "head": True}


def textcell(c):
    return para(c)


def para(s):
    """A plain text value as blocks, so it can sit next to an image or table."""
    out = []
    for line in s.split("\n"):
        if not line.strip():
            continue
        m = re.match(r"^(\s*)[-*] (.*)$", line)
        out.append({"p": runs(m.group(2)), "li": len(m.group(1)) // 2} if m else {"p": runs(line)})
    return out


def runs(s):
    out, last = [], 0
    for m in re.finditer(r"\*\*(.+?)\*\*|\[(.+?)\]\((.+?)\)|_(.+?)_", s):
        if m.start() > last:
            out.append({"t": s[last:m.start()]})
        if m.group(1):
            out.append({"t": m.group(1), "b": 1})
        elif m.group(2):
            out.append({"t": m.group(2), "link": m.group(3)})
        else:
            out.append({"t": m.group(4), "i": 1})
        last = m.end()
    if last < len(s):
        out.append({"t": s[last:]})
    return out


def save(spec):
    txt = json.dumps(spec, ensure_ascii=False, indent=1)
    assert "\u2014" not in txt, "em dash in " + spec["slug"]
    bad = re.findall(r"[a-z]'[a-z]", txt)
    assert not bad, bad
    with open(os.path.join(HERE, spec["slug"] + ".spec.json"), "w", encoding="utf-8") as f:
        f.write(txt + "\n")
    print("wrote", spec["slug"])
