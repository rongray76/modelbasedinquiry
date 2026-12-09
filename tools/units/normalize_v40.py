"""Turn extracted v4.0 unit JSON (extract_docx.py) into a unit spec for unit.js.
usage: python3 normalize_v40.py units/slug.json units/slug.drafts.json units/slug.spec.json
The drafts file holds Claude-written text for parts the v4.0 template didn't ask for,
plus front-page fields: {title, footer, byline, focusLine, glance:{...}, s1:{Bacc,Bid}}
"""
import json, re, sys

src, drafts_path, out_path = sys.argv[1:4]
d = json.load(open(src))
dr = json.load(open(drafts_path))
S = d['slots']

def ptext(b):
    return ''.join(r['t'] for r in b.get('p', []))

def unwrap(bl):
    out = []
    for b in bl:
        if 'table' in b and len(b['table']) == 1 and len(b['table'][0]) == 1:
            out += unwrap(b['table'][0][0]['b'])
        else:
            out.append(b)
    return out

def clean(bl):
    # drop leading/trailing empty and placeholder blocks
    return [b for b in bl if not ('p' in b and not ptext(b).strip())]

def slot(k):
    return clean(unwrap(S.get(k, [])))

NOT = [{'p': [{'t': 'Not included in the original unit.', 'i': 1}]}]

# ---------- Part A step 2 ----------
def a2():
    t = S['s1A2'][0]['table']
    vals = [clean(unwrap(r[-1]['b'])) for r in t]
    while len(vals) < 3: vals.append([])
    return {'prev': vals[0], 'target': vals[1], 'next': vals[2]}

# ---------- Part F ----------
def ftable():
    rows = []
    if 'table' in (S.get('s1F2') or [{}])[0]:
        t = S['s1F2'][0]['table']
        for r in t[1:]:
            idea = clean(unwrap(r[0]['b']))
            task = clean(unwrap(r[1]['b'])) if len(r) > 1 else []
            letter = None
            if idea and 'p' in idea[0]:
                m = re.match(r'^\s*(Social Justice Ideas?|Science Ideas?)\s*([A-Z])\s*[:.\-]\s*', ptext(idea[0]), re.I)
                if m:
                    letter = m.group(2) if m.group(1).lower().startswith('science') else 'SJ ' + m.group(2)
                    # strip prefix from the first runs
                    cut = m.end(); runs = []
                    for rr in idea[0]['p']:
                        if cut >= len(rr['t']): cut -= len(rr['t']); continue
                        rr = dict(rr); rr['t'] = rr['t'][cut:]; cut = 0; runs.append(rr)
                    idea[0] = {**idea[0], 'p': runs}
            rows.append({'letter': letter, 'idea': idea, 'task': task})
    # merge with Step 1 list: keep the fuller wording, add ideas Step 2 left out
    import difflib
    def nt(bl): return re.sub(r'\s+', ' ', ' '.join(ptext(b) for b in bl if 'p' in b)).strip()
    f1 = {}
    for b in clean(unwrap(S.get('s1F1', []))):
        if 'p' not in b: continue
        t = ptext(b).strip()
        m = re.match(r'^\s*(Social Justice Ideas?|Science Ideas?)\s*([A-Z])\s*[:.\-]\s*(.*)$', t, re.I)
        if m:
            key = m.group(2) if m.group(1).lower().startswith('science') else 'SJ ' + m.group(2)
            f1[key] = m.group(3).strip()
    seen = set()
    for r in rows:
        k = r['letter']; seen.add(k)
        if k in f1 and f1[k]:
            a, b = nt(r['idea']).lower(), f1[k].lower()
            if difflib.SequenceMatcher(None, a, b).ratio() < 0.75 and b not in a:
                r['idea'] = [{'p': [{'t': nt(r['idea']).rstrip(':') + ': ', 'b': 1}, {'t': f1[k]}]}]
    for k, t in f1.items():
        if k not in seen:
            rows.append({'letter': k, 'idea': [{'p': [{'t': t}]}], 'task': [{'p': [{'t': 'No task listed for this idea in Part F of the original unit.', 'i': 1}]}]})
    return rows

# ---------- Stage 3 tasks ----------
LABELS = [
    ('launch', r'^Launch task'), ('main', r'^Main task'), ('tools', r'^Tools'),
    ('summary', r'^Adding to the summary table'), ('hyp', r'^Revision of the Initial Hypotheses'),
    ('models', r'^Facilitate the revision'),
]
def is_label(b):
    if 'p' not in b or 'li' in b: return False
    t = ptext(b).strip()
    return t.endswith(':') and len(t) < 90

def sections(blocks):
    secs, cur = [], None
    for b in blocks:
        if is_label(b):
            cur = {'label': ptext(b).strip().rstrip(':').strip(), 'b': []}
            secs.append(cur)
        else:
            if cur is None:
                cur = {'label': '', 'b': []}; secs.append(cur)
            cur['b'].append(b)
    for s in secs: s['b'] = clean(unwrap(s['b']))
    return secs

def split_launch(bl):
    intro, instr, cur = [], [], None
    for b in bl:
        t = ptext(b).strip() if 'p' in b else ''
        if 'li' not in b and re.match(r'^Introduction or highlighting', t, re.I):
            cur = intro
            if 'social justice' in t.lower():
                intro.append({'p': [{'t': 'Social justice idea to reason with:', 'b': 1}]})
            continue
        if 'li' not in b and re.match(r'^Provide instructions', t, re.I):
            cur = instr; continue
        (cur if cur is not None else intro).append(b)
    return intro, instr

def left_fields(bl):
    f = {'num': None, 'label': None, 'title': [], 'days': [], 'dci': [], 'sep': [], 'ccc': [], 'mid': False}
    key = None
    for b in bl:
        if 'p' in b and 'li' not in b:
            t = ptext(b).strip()
            m = re.match(r'^Task\s*#?\s*(\d+)\s*:?\s*(.*)$', t, re.I)
            if m:
                f['num'] = m.group(1); rest = m.group(2).strip()
                if rest: f['label'] = rest
                key = 'title'; continue
            if re.match(r'^Mid-?Unit', t, re.I): f['mid'] = True; key = None; continue
            m = re.match(r'^Days?\s*(\(s\))?\s*:?\s*(.*)$', t, re.I)
            if m: f['days'] = [{'p': [{'t': m.group(2).strip()}]}] if m.group(2).strip() else []; key = 'days'; continue
            m = re.match(r'^(DCI|SEP|CCC)s?\s*:?\s*(.*)$', t)
            if m:
                key = m.group(1).lower()
                if m.group(2).strip(): f[key].append({'p': [{'t': m.group(2).strip()}]})
                continue
            if not t: continue
        if key: f[key] += clean(unwrap([b]))
    return f

def tasks():
    t = S['s3A'][0]['table']
    out = []
    for r in t[1:]:
        lf = left_fields(r[0]['b'])
        secs = sections(r[1]['b'])
        task = {'mid': lf['mid'], 'num': lf['num'], 'label': lf['label'], 'title': lf['title'], 'days': lf['days'],
                'dci': lf['dci'], 'sep': lf['sep'], 'ccc': lf['ccc'], 'extra': []}
        for s in secs:
            k = next((k for k, rx in LABELS if re.match(rx, s['label'], re.I)), None)
            if k == 'launch':
                task['intro'], task['instr'] = split_launch(s['b'])
            elif k:
                task[k] = task.get(k, []) + s['b']
            elif s['b']:
                task['extra'].append({'label': s['label'] or 'Notes', 'b': s['b']})
        if task['mid']:
            for k in ('hyp', 'models'): task[k] = task.get(k) or NOT
        else:
            if not task.get('instr') and task.get('intro'):
                pass
            for k in ('intro', 'main', 'summary'):
                if not task.get(k): task[k] = NOT
        out.append(task)
    return out

def summary():
    t = S['s3B'][0]['table']
    rows = []
    for r in t[1:]:
        cells = [clean(unwrap(c['b'])) for c in r]
        while len(cells) < 3: cells.append([])
        rows.append({'task': cells[0], 'learned': cells[1], 'helps': cells[2]})
    return rows

def flag(v, note=None):
    o = {'flag': True, 'b': v}
    if note: o['note'] = note
    return o

def dv(k):
    """Draft value: drafts file entries prefixed with '!' are Claude's (flagged)."""
    v = k
    if isinstance(v, str) and v.startswith('!'): return flag(v[1:])
    if isinstance(v, dict) and v.get('draft'): return flag(v['b'], v.get('note'))
    return v

g = {k: dv(v) for k, v in dr['glance'].items()}
s1 = {
    'A1': slot('s1A1'), 'A2': a2(), 'A3': slot('s1A3'), 'A4': slot('s1A4'),
    'Bacc': dv(dr['s1']['Bacc']), 'Bid': dv(dr['s1']['Bid']),
    'B1': slot('s1B1'), 'B2': slot('s1B2'),
    'C1': slot('s1C1'), 'C2': slot('s1C2'), 'C3': slot('s1C3'), 'D': slot('s1D'),
    'E': slot('s1E'), 'F': ftable(),
}
for k in ('s1E',):
    for b in s1['E']:
        if 'img' in b: b['alt'] = 'Example final model of the phenomenon, drawn by the unit authors'
for b in slot('s5E'):
    if 'img' in b: b['alt'] = 'Rubric for the final evidence-based explanation'
spec = {
    'kind': 'full', 'slug': d['slug'],
    'title': dr['title'], 'footer': dr['footer'], 'byline': dr['byline'], 'focusLine': dr['focusLine'],
    'authorsPlain': d['meta'].get('Unit Author(s):', ''), 'adapted': dr.get('adapted'),
    'glance': g, 's1': s1,
    's2': {k: slot('s2' + k) for k in 'ABC'},
    's3': {'tasks': tasks(), 'summary': summary(), 'note': dr.get('s3note')},
    's4': {k: slot('s4' + k) for k in 'ABC'},
    's5': {k: slot('s5' + k) for k in 'ABCDE'},
}
for k in ('s5',):
    for b in spec['s5']['E']:
        if 'img' in b: b['alt'] = 'Rubric for the final evidence-based explanation'
for sk in ('s2', 's4', 's5'):
    for k, v in spec[sk].items():
        if not v: spec[sk][k] = NOT
for k in ('A1', 'A3', 'A4', 'B1', 'C1', 'C2', 'C3', 'D', 'E'):
    if not s1[k]: s1[k] = NOT
mi = dr.get('mid_insert')
if mi:
    pos = next(k for k, t in enumerate(spec['s3']['tasks']) if t.get('num') == str(mi['after'])) + 1
    tb = lambda x: [{'p': [{'t': l[2:]}], 'li': 0} if l.startswith('- ') else {'p': [{'t': l}]} for l in x.split('\n')]
    spec['s3']['tasks'].insert(pos, {'mid': True, 'days': [{'p': [{'t': mi['days']}]}], 'hyp': tb(mi['hyp']), 'models': tb(mi['models']), 'extra': []})
json.dump(spec, open(out_path, 'w'), indent=1, ensure_ascii=False)
print('ok', out_path, 'tasks', len(spec['s3']['tasks']), 'summary', len(spec['s3']['summary']), 'F', len(s1['F']))
