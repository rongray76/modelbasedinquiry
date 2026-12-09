import json, re, subprocess, sys
def norm(s): return re.sub(r'[^a-z0-9]+', '', s.lower())
for slug in sys.argv[1:]:
    it = json.load(open(f'legacy/{slug}.lines.json'))
    import zipfile
    x = zipfile.ZipFile(f'out/{slug}.docx').read('word/document.xml').decode()
    new = norm(' '.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', x)).replace('&amp;','&').replace('&apos;',"'").replace('&quot;','"').replace('&lt;','<').replace('&gt;','>'))
    miss = []
    for i, x in enumerate(it):
        if x['k'] == 'p':
            t = re.sub(r'\]\([^)]*\)', ']', x['t']).replace('**', '')
            t = re.sub(r'[\[\]]', '', t)
            k = norm(t)[:45]
            if len(k) > 12 and k not in new: miss.append((i, t[:90]))
        elif x['k'] == 'table':
            for r in x['rows']:
                for c in r:
                    k = norm(c)[:30]
                    if len(k) > 12 and k not in new: miss.append((i, 'CELL ' + c[:80]))
    print('=====', slug, len(miss), 'not found')
    for m in miss: print('  ', m[0], m[1])
