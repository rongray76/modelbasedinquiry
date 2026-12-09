"""Turn an older MBI unit PDF into numbered logical lines with light markup, plus images.
usage: python3 pdf2lines.py in.pdf outdir slug
Writes outdir/slug.lines.json  (list of items) and outdir/slug.lines.txt (numbered, for reading)
item: {"k":"p","t":markup,"li":level|None,"b":bool(all bold),"pg":n}
      {"k":"table","rows":[[cell_markup...]],"pg":n}
      {"k":"img","img":path,"w":pt,"h":pt,"pg":n}
markup: **bold**, [text](url)
"""
import sys, os, json, re
import pymupdf as fitz

src, outdir, slug = sys.argv[1:4]
doc = fitz.open(src)
os.makedirs(os.path.join(outdir, slug), exist_ok=True)
BUL = {'●': 0, '•': 0, '○': 1, '◦': 1, '■': 2, '▪': 2, '': 0, '': 1, '': 2, '➢': 1, '-': None, '–': None}
FOOT = re.compile(r'^(modelbasedinquiry\.com|www\.modelbasedinquiry\.com|Version \d+(\.\d+)*|\d+)$')

items = []
imgn = 0
prev = None

def inside(r, R, pad=1):
    return r.x0 >= R.x0 - pad and r.y0 >= R.y0 - pad and r.x1 <= R.x1 + pad and r.y1 <= R.y1 + pad

def span_markup(spans, links):
    out = ''
    cur_link, buf = None, ''
    def flush():
        nonlocal buf, out, cur_link
        if not buf: return
        if cur_link: out += f'[{buf.strip()}]({cur_link})' + (' ' if buf.endswith(' ') else '')
        else: out += buf
        buf = ''
    for s in spans:
        t = s['text'].replace('​', '').replace(' ', ' ')
        if not t: continue
        r = fitz.Rect(s['bbox']); c = fitz.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        lk = next((l['uri'] for l in links if l['from'].contains(c)), None)
        bold = bool(s['flags'] & 16) and t.strip()
        piece = f'**{t.strip()}**' + (' ' if t.endswith(' ') else '') if bold else t
        if bold and t.startswith(' '): piece = ' ' + piece
        if lk != cur_link: flush(); cur_link = lk
        buf += piece
    flush()
    out = re.sub(r'\*\*\s*\*\*', ' ', out)
    out = out.replace('****', '')
    return re.sub(r'\s+', ' ', out).strip()

for pno, page in enumerate(doc):
    links = [l for l in page.get_links() if l.get('uri')]
    W = page.rect.width; H = page.rect.height
    # tables with 2+ columns
    tabs = []
    try:
        for t in page.find_tables().tables:
            if t.col_count >= 2 and t.row_count >= 1:
                tabs.append(t)
    except Exception:
        pass
    tab_rects = [fitz.Rect(t.bbox) for t in tabs]
    lines = []
    d = page.get_text('dict')
    for b in d['blocks']:
        if b['type'] == 1:
            r = fitz.Rect(b['bbox'])
            if r.width < 60 or r.height < 40: continue  # bullets/icons
            imgn += 1
            pix = None
            ext = b.get('ext', 'png')
            fn = f'{slug}/{imgn:02d}.{ext}'
            open(os.path.join(outdir, fn), 'wb').write(b['image'])
            lines.append({'y': r.y0, 'x': r.x0, 'img': fn, 'w': r.width, 'h': r.height})
            continue
        for ln in b['lines']:
            r = fitz.Rect(ln['bbox'])
            if any(inside(r, T, 2) for T in tab_rects): continue
            spans = [s for s in ln['spans'] if s['text'].strip() or s['text']]
            txt = ''.join(s['text'] for s in spans).strip()
            if not txt: continue
            if r.y0 > H - 70 and FOOT.match(txt): continue
            if r.y1 < 60 and FOOT.match(txt): continue
            if FOOT.match(txt) and (r.y0 > H - 80 or r.y1 < 70): continue
            lines.append({'y': r.y0, 'y1': r.y1, 'x': r.x0, 'x1': r.x1, 'spans': spans, 'txt': txt, 'size': max(s['size'] for s in spans)})
    for T, t in zip(tab_rects, tabs):
        rows = []
        for row in t.extract():
            rows.append([re.sub(r'\s+', ' ', (c or '')).strip() for c in row])
        lines.append({'y': T.y0, 'x': T.x0, 'table': rows})
    # attach glyph-only lines (bullet markers) to their text line
    G = set('●•○◦■▪➢')
    glyphs = [l for l in lines if 'txt' in l and l['txt'] in G]
    for g in glyphs:
        cands = [t for t in lines if 'txt' in t and t is not g and t['txt'] not in G and abs((t['y'] + t['y1']) / 2 - (g['y'] + g['y1']) / 2) < 5 and 0 < t['x'] - g['x'] < 45]
        if cands:
            t = min(cands, key=lambda t: t['x'] - g['x'])
            t['spans'] = [{'text': g['txt'] + ' ', 'flags': 0, 'bbox': (0, 0, 0, 0), 'size': 0}] + t['spans']
            t['txt'] = g['txt'] + ' ' + t['txt']; t['x'] = g['x']
            lines.remove(g)
    lines.sort(key=lambda l: (round(l['y']), l['x']))
    # merge spans on same baseline (pymupdf splits lines at tabs)
    merged = []
    for l in lines:
        if merged and 'spans' in l and 'spans' in merged[-1] and abs(l['y'] - merged[-1]['y']) < 2.5 and l['x'] >= merged[-1]['x1'] - 1:
            m = merged[-1]; m['spans'] += [{'text': ' ', 'flags': 0, 'bbox': (0, 0, 0, 0), 'size': 0}] + l['spans']; m['txt'] += ' ' + l['txt']; m['x1'] = l['x1']; m['y1'] = max(m['y1'], l['y1'])
        else:
            merged.append(l)
    # paragraphs
    for l in merged:
        if 'img' in l:
            items.append({'k': 'img', 'img': l['img'], 'w': round(l['w']), 'h': round(l['h']), 'pg': pno + 1}); prev = None; continue
        if 'table' in l:
            items.append({'k': 'table', 'rows': l['table'], 'pg': pno + 1}); prev = None; continue
        txt = l['txt']
        first = txt[0]
        bullet = first in BUL and (len(txt) > 1 and txt[1] in ' ​ \t' or first in '●○■▪•◦')
        spans = l['spans']
        if bullet:
            # strip glyph from spans
            s0 = dict(spans[0]); s0['text'] = s0['text'].lstrip()[1:].lstrip('​  \t'); spans = [s0] + spans[1:]
            if not s0['text'].strip() and len(spans) > 1: spans = spans[1:]
        mk = span_markup(spans, links)
        if not mk: continue
        level = BUL.get(first) if bullet else None
        gap = (l['y'] - prev['y1']) if prev and prev['pg'] == pno else 99
        if prev is not None and not bullet and l['txt'][:1].islower() and not prev['ended'] and items and items[-1]['k'] == 'p' and (prev['pg'] != pno or gap < l['size'] * 0.9):
            cont_any = True
        else:
            cont_any = False
        cont = cont_any or (prev is not None and not bullet and gap < l['size'] * 0.9 and not prev['ended'] and ((prev['gx'] is not None and l['x'] > prev['gx'] + 3) or (prev['gx'] is None and abs(l['x'] - prev['x']) < 14)))
        if cont:
            it = items[-1]; it['t'] = (it['t'] + ' ' + mk).replace('** **', ' ')
            it['allb'] = it['allb'] and all((s['flags'] & 16) or not s['text'].strip() for s in l['spans'])
            prev['y1'] = l['y1']; prev['pg'] = pno; prev['ended'] = l['x1'] < W - 140 and re.search(r'[.:?!)]$', txt) is not None
            continue
        if bullet and level is None: level = 0
        it = {'k': 'p', 't': mk, 'li': level if bullet else None, 'x': round(l['x']), 'pg': pno + 1,
              'allb': all((s['flags'] & 16) or not s['text'].strip() for s in l['spans'])}
        items.append(it)
        xtext = l['x'] if not bullet else l['x'] + 18
        prev = {'pg': pno, 'y': l['y'], 'y1': l['y1'], 'x': l['x'], 'gx': l['x'] if bullet else None, 'xtext': None, 'ended': l['x1'] < W - 140 and re.search(r'[.:?!)]$', txt) is not None}

# bullet levels from x when glyph is ambiguous: normalize per run using x positions
for it in items:
    if it.get('t'):
        it['t'] = re.sub(r'\*\*(\s*)\*\*', r'\1', it['t'])
json.dump(items, open(os.path.join(outdir, slug + '.lines.json'), 'w'), indent=0, ensure_ascii=False)
with open(os.path.join(outdir, slug + '.lines.txt'), 'w') as f:
    for i, it in enumerate(items):
        if it['k'] == 'p':
            f.write(f"{i:4d} {'  ' * (it['li'] or 0) + ('- ' if it['li'] is not None else '')}{it['t']}\n")
        elif it['k'] == 'img':
            f.write(f"{i:4d} <IMG {it['img']} {it['w']}x{it['h']} p{it['pg']}>\n")
        else:
            f.write(f"{i:4d} <TABLE p{it['pg']}>\n")
            for r in it['rows']: f.write('       | ' + ' | '.join(r) + '\n')
print(slug, len(items), 'items', imgn, 'imgs')
