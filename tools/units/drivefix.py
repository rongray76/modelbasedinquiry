"""Remove references to Google Drive/Docs items that are no longer linked (Ron, Dec 9, 2026).
usage: python3 drivefix.py spec.json [more.json ...]   (edits in place)

- Drive-linked text is removed (except task titles, which name activities; there only the link goes).
- A paragraph left with nothing but a label ("Slides:") is dropped.
- Teacher notes pointing to the Drive-only primer, and a few sentences that only made sense with the
  document, are removed. Empty task sections are dropped.
"""
import json, re, sys

G = re.compile(r'https?://(drive|docs)\.google\.com', re.I)
DROP_PARAS = [
    r'^Revised Version \(better for the unit\):?$',   # Blue People family tree (Drive-only copy)
    r'^Attached lab activity\?$',                     # Brinicles (appendix dropped)
    r'^Use revising models slides:?$',                # Lyme and Cookies mid-unit revision
    r'^\[?Teacher note: Consider using the\s+Selecting, Sequencing, and Connecting Primer[^\]]*\]?$',  # primer not available
]
DROP_TEXT = [
    (r'draw or use the emperor penguin and environment templates in Google Drive to', 'draw the emperor penguin and its environment to'),  # Penguins Stage 4
    r'\s*The link above is to an activity template that relies on the following activity:',  # Twins Part F
    (r'In any case, this activity models', 'This activity models'),  # Twins Part F, follows the removed sentence
    r'\s*\[Teacher note: Consider using the\s+Selecting, Sequencing, and Connecting Primer[^\]]*\]',
]

def ptext(p): return ''.join(r['t'] for r in p)

def fix_para(b, keep_text):
    runs = [dict(r) for r in b['p']]
    # whole-paragraph text edits first (they may span the linked text)
    t = ptext(runs)
    for rx in DROP_TEXT:
        repl = ''
        if isinstance(rx, tuple): rx, repl = rx
        if re.search(rx, t):
            # rebuild runs: keep formatting of runs that survive untouched
            out, pos = [], 0
            m = re.search(rx, t)
            a, z = m.start(), m.end()
            for r in runs:
                s, e = pos, pos + len(r['t']); pos = e
                keep = r['t'][:max(0, a - s)] if s < a else ''
                if s <= a < e or (a == e and s < a): keep += repl; repl = ''
                keep += r['t'][max(0, z - s):] if e > z else ''
                if s >= a and e <= z: keep = ''
                if keep: rr = dict(r); rr['t'] = keep; out.append(rr)
            runs = out; t = ptext(runs)
    kept = []
    for r in runs:
        r['t'] = G.sub('', r['t']) if not r.get('link') else r['t']
        if r.get('link') and G.search(r['link']):
            if keep_text and not (re.match(r'^\S+$', r['t'].strip()) and re.search(r'[/.?=]', r['t'])):
                del r['link']
            else: continue
        kept.append(r)
    runs = kept
    # tidy empty brackets (also across runs) and doubled spaces left behind
    for i in range(len(runs) - 1):
        if runs[i]['t'].rstrip().endswith('(') and runs[i + 1]['t'].lstrip().startswith(')'):
            runs[i]['t'] = runs[i]['t'].rstrip()[:-1]; runs[i + 1]['t'] = runs[i + 1]['t'].lstrip()[1:]
    for r in runs: r['t'] = re.sub(r'\(\s*\)', '', r['t'])
    for i in range(len(runs)):
        runs[i]['t'] = re.sub(r'  +', ' ', runs[i]['t'])
        if i and runs[i - 1]['t'].endswith(' ') and runs[i]['t'].startswith(' '): runs[i]['t'] = runs[i]['t'][1:]
    runs = [r for r in runs if r['t']]
    if runs:
        runs[-1]['t'] = runs[-1]['t'].rstrip()
    t = ptext(runs).strip()
    if any(re.match(rx, t) for rx in DROP_PARAS): return None
    if not re.sub(r'[\s:;,.()\-]', '', t): return None
    # a bare label like "Slides:" whose document was removed
    if had_drive(b) and not keep_text and re.match(r'^[^:]{1,40}:\s*$', t): return None
    return {**b, 'p': runs}

def had_drive(b):
    return any(r.get('link') and G.search(r['link']) for r in b['p']) or any(G.search(r['t']) for r in b['p'])

def fix_blocks(bl, keep_text=False):
    out = []
    for b in bl:
        if 'p' in b:
            nb = fix_para(b, keep_text)
            if nb: out.append(nb)
        elif 'table' in b:
            for row in b['table']:
                for c in row: c['b'] = fix_blocks(c['b'], keep_text)
            out.append(b)
        elif 'flagged' in b:
            b['flagged'] = fix_blocks(b['flagged'], keep_text); out.append(b)
        else:
            out.append(b)
    return out

def walk(v, key=''):
    if isinstance(v, list):
        if v and all(isinstance(x, dict) for x in v) and any(k in v[0] for k in ('p', 'img', 'table', 'flagged')):
            return fix_blocks(v, keep_text=(key in ('title', 'label', 'task')))
        return [walk(x, key) for x in v]
    if isinstance(v, dict):
        if 'flag' in v and 'b' in v:
            v['b'] = walk(v['b'], key); return v
        for k in list(v): v[k] = walk(v[k], k)
        if 'extra' in v and isinstance(v['extra'], list):
            v['extra'] = [e for e in v['extra'] if (e['b'] if isinstance(e['b'], list) else e['b'].get('b'))]
        return v
    return v

for f in sys.argv[1:]:
    s = json.load(open(f))
    s = walk(s)
    json.dump(s, open(f, 'w'), indent=1, ensure_ascii=False)
    print('fixed', f)
