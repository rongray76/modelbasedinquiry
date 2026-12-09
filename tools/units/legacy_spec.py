"""Build a unit spec for unit.js from an older unit's numbered lines and a mapping file.
usage: python3 legacy_spec.py maps/slug.py
Mapping values:
  'L12-21 L30'   item ranges from legacy/slug.lines.json (paragraphs, bullets, images, tables)
  '!text'        Claude's draft (flagged), with light markup (**bold**, - bullets)
  plain 'text'   literal text (not flagged), same markup
  [v1, v2, ...]  pieces joined in one box; '!' pieces are flagged inside the box
  ('T187', ...)  for s3.summary: a table item turned into summary rows
"""
import json, re, sys, runpy, os

M = runpy.run_path(sys.argv[1])['U']
slug = M['slug']
items = json.load(open(f'legacy/{slug}.lines.json'))

def runs_of(markup):
    out = []
    pos = 0
    for m in re.finditer(r'\[((?:[^\[\]]|\[[^\]]*\])+?)\]\((https?://[^)\s]+|mailto:[^)\s]+)\)', markup):
        if m.start() > pos: out += bold_runs(markup[pos:m.start()])
        for r in bold_runs(m.group(1)):
            r['link'] = m.group(2); out.append(r)
        pos = m.end()
    if pos < len(markup): out += bold_runs(markup[pos:])
    # merge
    res = []
    for r in out:
        if not r['t']: continue
        if res and {k: v for k, v in res[-1].items() if k != 't'} == {k: v for k, v in r.items() if k != 't'}:
            res[-1]['t'] += r['t']
        else: res.append(r)
    return res

def bold_runs(s):
    out = []
    parts = re.split(r'(\*\*.+?\*\*)', s)
    for p in parts:
        if not p: continue
        if p.startswith('**') and p.endswith('**') and len(p) > 4: out.append({'t': p[2:-2], 'b': 1})
        else: out.append({'t': p.replace('**', '')})
    return out

def cell_blocks(c):
    if not c: return []
    if '●' in c:
        parts = [p.strip() for p in c.split('●')]
        out = [{'p': runs_of(parts[0])}] if parts[0] else []
        out += [{'p': runs_of(p), 'li': 0} for p in parts[1:] if p]
        return out
    return [{'p': runs_of(c)}]

def item_blocks(i):
    it = items[i]
    if it['k'] == 'p':
        b = {'p': runs_of(it['t'])}
        if it['li'] is not None: b['li'] = it['li']
        return [b]
    if it['k'] == 'img':
        return [{'img': it['img'], 'w': it['w'], 'h': it['h']}]
    if it['k'] == 'table':
        rows = [[{'b': cell_blocks(c)} for c in r] for r in it['rows']]
        return [{'table': rows, 'head': True}]
    return []

def merged_table_rows(idxs):
    rows = []
    for k, i in enumerate(idxs):
        tr = [list(r) for r in items[i]['rows']]
        for j, r in enumerate(tr):
            c0 = (r[0] or '').strip()
            c1 = (r[1] if len(r) > 1 else '').strip()
            newrow = (k == 0 and j == 0) or not rows or (c0 != '' and not c0[0].islower()) or (c0 == '' and c1 != '' and c1[0].isupper())
            if j == 0 and k > 0 and re.match(r'^(Time|Activity|Task)$', (r[0] or '').strip()):
                newrow = True
            if newrow:
                rows.append(r); continue
            prev = rows[-1]
            off = len(prev) - len(r)
            for c, txt in enumerate(r):
                if not txt: continue
                tgt = c + off if off >= 0 else min(c, len(prev) - 1)
                prev[tgt] = (prev[tgt] + ' ' + txt).strip() if prev[tgt] else txt
    return rows

def ranges(spec):
    out = []
    idx = []
    for tok in spec.split():
        m = re.match(r'^L(\d+)(?:-(\d+))?$', tok)
        if not m: raise ValueError('bad range ' + tok)
        a = int(m.group(1)); b = int(m.group(2) or a)
        idx += list(range(a, b + 1))
    k = 0
    while k < len(idx):
        i = idx[k]
        if items[i]['k'] == 'table':
            grp = [i]
            while k + 1 < len(idx) and items[idx[k + 1]]['k'] == 'table' and idx[k + 1] == grp[-1] + 1:
                k += 1; grp.append(idx[k])
            rows = merged_table_rows(grp)
            tb = {'table': [[{'b': cell_blocks(c)} for c in r] for r in rows], 'head': True}
            if rows and (rows[0][0] or '').strip() == 'Time' and len(rows[0]) == 5: tb['grid'] = [7, 12, 14, 14, 11]
            out.append(tb)
        else:
            out += item_blocks(i)
        k += 1
    lis = [b['li'] for b in out if 'li' in b]
    if lis and min(lis) > 0:
        d = min(lis)
        for b in out:
            if 'li' in b: b['li'] -= d
    return out

def text_blocks(s):
    out = []
    for line in s.split('\n'):
        if not line.strip(): continue
        m = re.match(r'^(\s*)[-*] (.*)$', line)
        if m: out.append({'p': runs_of(m.group(2)), 'li': len(m.group(1)) // 2})
        else: out.append({'p': runs_of(line)})
    return out

def is_range(s):
    return isinstance(s, str) and re.match(r'^(L\d+(-\d+)?\s*)+$', s.strip())

def val(v, img_alt=None):
    if v is None: return []
    if isinstance(v, list):
        bl = []
        for p in v:
            if isinstance(p, str) and p.startswith('!'):
                bl.append({'flagged': text_blocks(p[1:])})
            else: bl += val(p)['b'] if isinstance(val(p), dict) else val(p)
        return bl
    if isinstance(v, str) and v.startswith('!'):
        return {'flag': True, 'b': text_blocks(v[1:])}
    if isinstance(v, dict) and 'draft' in v:
        return {'flag': True, 'b': text_blocks(v['draft']), 'note': v.get('note')}
    if is_range(v):
        bl = ranges(v)
        if img_alt:
            for b in bl:
                if 'img' in b: b['alt'] = img_alt
        return bl
    if isinstance(v, str): return text_blocks(v)
    raise ValueError(repr(v)[:80])

NOT = 'Not included in the original unit.'
def summary_rows(v):
    if isinstance(v, list): return [{'task': val(r[0]), 'learned': val(r[1]), 'helps': val(r[2])} for r in v]
    m = re.match(r'^T(\d+)(?:\s+T(\d+))*', v)
    rows = []
    for tok in v.split():
        it = items[int(tok[1:])]
        for r in it['rows']:
            if re.match(r'^(Activity|Task|Activities)\b', r[0] or '', re.I): continue
            if not any(r): continue
            r = r + [''] * (3 - len(r))
            mid = [c for c in r[1:-1] if c]
            if not (r[0] or '').strip() and rows:
                # continuation row from a page break
                for key, txt in (('learned', ' '.join(mid)), ('helps', r[-1])):
                    if txt: rows[-1][key] += cell_blocks(txt)
                continue
            rows.append({'task': cell_blocks(r[0]), 'learned': [b for c in mid for b in cell_blocks(c)], 'helps': cell_blocks(r[-1])})
    return rows

s1 = M['s1']
SUMIMG = M['s3'].get('summary_imgs', {})
spec = {
    'kind': 'full', 'slug': slug, 'title': M['title'], 'footer': M['footer'], 'byline': M['byline'],
    'focusLine': M['focusLine'], 'authorsPlain': M['glance']['authors'],
    'adapted': M.get('adapted', f"Originally written on MBI template version {M.get('version', '2')}; moved to the version 4.1 template in December 2026."),
    'glance': {k: val(v) for k, v in M['glance'].items()},
    's1': {
        'A1': val(s1['A1']), 'A2': {k: val(s1['A2'][k]) for k in ('prev', 'target', 'next')},
        'A3': val(s1['A3']), 'A4': val(s1['A4']),
        'Bacc': val(s1['Bacc']), 'Bid': val(s1['Bid']), 'B1': val(s1['B1']), 'B2': val(s1.get('B2', NOT)),
        'C1': val(s1['C1']), 'C2': val(s1['C2']), 'C3': val(s1['C3']), 'D': val(s1['D']),
        'E': val(s1['E'], 'Example final model of the phenomenon, drawn by the unit authors'),
        'F': [{'letter': f.get('letter'), 'idea': val(f['idea']), 'task': val(f['task'])} for f in s1['F']],
    },
    's2': {k: val(M['s2'].get(k, NOT)) for k in 'ABC'},
    's3': {'tasks': [], 'summary': summary_rows(M['s3']['summary']), 'note': M['s3'].get('note')},
    's4': {k: val(M['s4'].get(k, NOT)) for k in 'ABC'},
    's5': {k: val(M['s5'].get(k, NOT), 'Rubric for the final evidence-based explanation' if k == 'E' else None) for k in 'ABCDE'},
    'extras': {sk: [{'label': lab, 'b': val(v)} for lab, v in lst] for sk, lst in M.get('extras', {}).items()},
}
def head(i):
    t = items[i]['t']
    m = re.match(r'^\*\*\s*Days?\s*([\d\s,\-–and&]+?)\s*:?\s*\*\*\s*:?\s*', t)
    days = m.group(1).strip() if m else ''
    rest = t[m.end():] if m else t
    return days, rest.strip()
HYP = ("- Bring back the Initial Hypotheses List from Day 1.\n"
       "- Ask: Now that we have learned about {t}, which of our hypotheses have evidence behind them, which should we change, and which should we cross out?\n"
       "- Mark the changes on the public record in a new color so students can see how their thinking has moved.")
MODELS = ("- Groups review the Summary Table so far.\n- {n}\n- Each group shares one change and the evidence behind it.\n"
          "- Ask: What can we explain now? What do we still need to figure out? Use the answers to launch the next task.")
mi = M['s3'].get('mid_insert')
if mi:
    pos = next(k for k, t in enumerate(M['s3']['tasks']) if t.get('num') == mi['after']) + 1
    M['s3']['tasks'].insert(pos, dict(mid=True, days=mi['days'], hyp=HYP.format(t=mi['topics']), models=MODELS.format(n=mi['note'])))
if M['s3'].get('hyp_topics'):
    for t in M['s3']['tasks']:
        if t.get('mid') and t.get('hyp') == NOT: t['hyp'] = HYP.format(t=M['s3']['hyp_topics'])
spec['s3']['note'] = None
spec['extras'] = {}
for ri, rng in SUMIMG.items():
    spec['s3']['summary'][ri]['task'] += val(rng)
for ri, adds in M['s3'].get('summary_add', {}).items():
    for key, rng in (adds if isinstance(adds, list) else [adds]):
        bl = val(rng)
        last = spec['s3']['summary'][ri][key][-1]
        if bl and 'p' in bl[0] and 'p' in last: last['p'] += [{'t': ' '}] + bl[0]['p']
        else: spec['s3']['summary'][ri][key] += bl
for t in M['s3']['tasks']:
    if 'head' in t:
        d, rest = head(t['head'])
        t.setdefault('days', d)
        if not t.get('mid'): t.setdefault('title', rest)
        del t['head']
    o = {k: (val(v) if k not in ('num', 'mid', 'label') else v) for k, v in t.items() if k != 'extra'}
    o['extra'] = [{'label': lab, 'b': val(v)} for lab, v in t.get('extra', [])]
    if not t.get('mid'):
        for k in ('intro', 'main', 'summary'):
            if not o.get(k): o[k] = val(NOT)
    spec['s3']['tasks'].append(o)
os.makedirs('legacy', exist_ok=True)
json.dump(spec, open(f'legacy/{slug}.spec.json', 'w'), indent=1, ensure_ascii=False)
print('ok', slug, 'tasks', len(spec['s3']['tasks']), 'summary rows', len(spec['s3']['summary']))
