"""Extract a v4.0 MBI unit (.docx) into unit JSON for unit.js.

usage: python3 extract_docx.py in.docx out_dir slug
Writes out_dir/slug.json and images to out_dir/slug/.
"""
import sys, os, json, re, copy
import docx
from docx.oxml.ns import qn

src, outdir, slug = sys.argv[1:4]
D = docx.Document(src)
part = D.part
imgdir = os.path.join(outdir, slug)
os.makedirs(imgdir, exist_ok=True)

# numbering: numId -> {ilvl: fmt}
NUMFMT = {}
try:
    nxml = part.numbering_part.element
    absfmt = {}
    for an in nxml.findall(qn('w:abstractNum')):
        aid = an.get(qn('w:abstractNumId'))
        absfmt[aid] = {lv.get(qn('w:ilvl')): (lv.find(qn('w:numFmt')).get(qn('w:val')) if lv.find(qn('w:numFmt')) is not None else 'bullet') for lv in an.findall(qn('w:lvl'))}
    for n in nxml.findall(qn('w:num')):
        NUMFMT[n.get(qn('w:numId'))] = absfmt.get(n.find(qn('w:abstractNumId')).get(qn('w:val')), {})
except Exception:
    pass

def text(el):
    return ''.join(x.text or '' for x in el.iter(qn('w:t')))

IMGN = [0]
def image(drawing):
    blip = drawing.find('.//' + qn('a:blip'))
    if blip is None:
        return None
    rid = blip.get(qn('r:embed'))
    ip = part.related_parts[rid]
    ext = os.path.splitext(ip.partname)[1].lower()
    IMGN[0] += 1
    fn = f'{IMGN[0]:02d}{ext}'
    open(os.path.join(imgdir, fn), 'wb').write(ip.blob)
    ext_el = drawing.find('.//' + qn('wp:extent'))
    cx, cy = int(ext_el.get('cx')), int(ext_el.get('cy'))
    return {'img': f'{slug}/{fn}', 'w': round(cx / 12700), 'h': round(cy / 12700)}  # points

def run_props(r):
    rp = r.find(qn('w:rPr'))
    o = {}
    if rp is not None:
        def on(tag):
            e = rp.find(qn(tag))
            return e is not None and e.get(qn('w:val')) not in ('0', 'false')
        if on('w:b'): o['b'] = 1
        if on('w:i'): o['i'] = 1
        if on('w:u') and rp.find(qn('w:u')).get(qn('w:val')) != 'none': o['u'] = 1
        va = rp.find(qn('w:vertAlign'))
        if va is not None and va.get(qn('w:val')) in ('superscript', 'subscript'):
            o['va'] = va.get(qn('w:val'))[:3]
        sh = rp.find(qn('w:highlight'))
        if sh is not None and sh.get(qn('w:val')) not in ('none',):
            o['hl'] = sh.get(qn('w:val'))
    return o

def para(p):
    """Return (blocks) for a paragraph: text block and/or images."""
    runs, out = [], []
    def add_run(r, link=None):
        for d in r.findall('.//' + qn('w:drawing')):
            im = image(d)
            if im: out.append(('img', im))
        t = ''
        for c in r.iterchildren():
            tg = c.tag.split('}')[1]
            if tg == 't': t += c.text or ''
            elif tg == 'tab': t += ' '
            elif tg in ('br', 'cr'): t += '\n'
        if not t: return
        o = run_props(r)
        if link: o['link'] = link; o.pop('u', None)
        o['t'] = t
        if runs and {k: v for k, v in runs[-1].items() if k != 't'} == {k: v for k, v in o.items() if k != 't'}:
            runs[-1]['t'] += t
        else:
            runs.append(o)
    for c in p.iterchildren():
        tg = c.tag.split('}')[1]
        if tg == 'r': add_run(c)
        elif tg == 'hyperlink':
            rid = c.get(qn('r:id'))
            link = part.rels[rid].target_ref if rid in part.rels else None
            if link is None and c.get(qn('w:anchor')): link = None
            for r in c.findall(qn('w:r')): add_run(r, link)
        elif tg in ('ins', 'smartTag', 'sdt'):
            for r in c.iter(qn('w:r')): add_run(r)
    # clean zero-width chars
    for r in runs: r['t'] = r['t'].replace('​', '').replace(' ', ' ')
    runs = [r for r in runs if r['t']]
    blocks = []
    if runs and ''.join(r['t'] for r in runs).strip():
        b = {'p': runs}
        np_ = p.find('.//' + qn('w:numPr'))
        if np_ is not None and np_.find(qn('w:numId')) is not None:
            nid = np_.find(qn('w:numId')).get(qn('w:val'))
            lv = np_.find(qn('w:ilvl')).get(qn('w:val')) if np_.find(qn('w:ilvl')) is not None else '0'
            if nid != '0':
                fmt = NUMFMT.get(nid, {}).get(lv, 'bullet')
                b['li'] = int(lv)
                if fmt != 'bullet': b['num'] = fmt
        jc = p.find('.//' + qn('w:jc'))
        if jc is not None and jc.get(qn('w:val')) == 'center': b['c'] = 1
        blocks.append(b)
    for _, im in out: blocks.append(im)
    return blocks

def blocks_of(container):
    out = []
    for c in container.iterchildren():
        tg = c.tag.split('}')[1]
        if tg == 'p': out += para(c)
        elif tg == 'tbl': out.append(table(c))
        elif tg == 'sdt':
            sc = c.find(qn('w:sdtContent'))
            if sc is not None: out += blocks_of(sc)
    return out

def cell_fill(tc):
    sh = tc.find('.//' + qn('w:tcPr') + '/' + qn('w:shd'))
    if sh is not None and sh.get(qn('w:fill')) not in (None, 'auto', 'FFFFFF', 'ffffff'):
        return sh.get(qn('w:fill')).upper()
    return None

def table(tbl):
    rows = []
    for tr in tbl.findall(qn('w:tr')):
        row = []
        for tc in tr.findall(qn('w:tc')):
            span = tc.find('.//' + qn('w:gridSpan'))
            cell = {'b': blocks_of(tc)}
            if span is not None: cell['span'] = int(span.get(qn('w:val')))
            f = cell_fill(tc)
            if f: cell['fill'] = f
            row.append(cell)
        rows.append(row)
    grid = [int(float(g.get(qn('w:w')))) for g in tbl.findall(qn('w:tblGrid') + '/' + qn('w:gridCol'))]
    return {'table': rows, 'grid': grid}

def unwrap(blocks):
    """An answer box is a 1x1 table: return its inner blocks."""
    if len(blocks) == 1 and 'table' in blocks[0] and len(blocks[0]['table']) == 1 and len(blocks[0]['table'][0]) == 1:
        return blocks[0]['table'][0][0]['b']
    return blocks

def trim(bl):
    return bl

# ---------- walk the body ----------
body = list(D.element.body.iterchildren())
slots = {}
stage = 0
last = ''
SLOTRULES = [
    (1, r'^STEP 1\.? ?Based on the science', 'A1'), (1, r'^STEP 2\.? ?Identify the DCI grade', 'A2'),
    (1, r'^STEP 3\.? ?Summarize', 'A3'), (1, r'^STEP 4\.? ?Identify the relevant', 'A4'),
    (1, r'^STEP 1:? ?Center', 'B1'), (1, r'^STEP 2 ?\(OPTIONAL\)', 'B2'),
    (1, r'^STEP 1\.? ?Describe a scientifically', 'C1'), (1, r'^STEP 2\.? ?List resources', 'C2'),
    (1, r'^STEP 3\.? ?Develop a driving', 'C3'), (1, r'^Provide a target written', 'D'),
    (1, r'^Construct an example final model', 'E'), (1, r'^STEP 1\.? ?From your target', 'F1'),
    (1, r'^STEP 2\.? ?For each science idea', 'F2'),
    (2, r'^PART A', 'A'), (2, r'^PART B', 'B'), (2, r'^PART C', 'C'),
    (3, r'^PART A', 'A'), (3, r'^PART B', 'B'),
    (4, r'^Provide a description', 'A'), (4, r'^Describe how you will facilitate a consensus', 'B'), (4, r'^Describe how you will facilitate the construction', 'C'),
    (5, r'^Describe how you will facilitate and scaffold the writing', 'A'), (5, r'^PART B', 'B'),
    (5, r'^Describe how you will facilitate and scaffold the peer', 'C'), (5, r'^Describe how you will facilitate the students', 'D'),
    (5, r'^PART E', 'E'),
]
cur = None
meta = {}
for el in body:
    tg = el.tag.split('}')[1]
    if tg == 'p':
        t = text(el).strip()
        m = re.match(r'^STAGE (\d)', t)
        if m: stage = int(m.group(1)); cur = None; continue
        for st, rx, key in SLOTRULES:
            if st == stage and re.match(rx, t, re.I):
                cur = f's{st}{key}'
        if cur and t and stage == 3 and cur == 's3A' and t.startswith('*Include'):
            slots.setdefault('s3A_note', t)
        # images directly in body after a prompt (rare)
        if cur and el.findall('.//' + qn('w:drawing')):
            slots.setdefault(cur, []).extend([b for b in para(el) if 'img' in b])
    elif tg == 'tbl':
        if stage == 0:
            for tr in el.findall(qn('w:tr')):
                tcs = tr.findall(qn('w:tc'))
                k = text(tcs[0]).strip()
                v = '\n'.join(text(p).strip() for p in tcs[-1].findall('.//' + qn('w:p')) if text(p).strip())
                meta[k] = v
            continue
        if cur:
            slots.setdefault(cur, []).append(table(el))

out = {'slug': slug, 'source': os.path.basename(src), 'meta': meta, 'slots': slots}
json.dump(out, open(os.path.join(outdir, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
print(slug, sorted(slots), 'imgs', IMGN[0])
