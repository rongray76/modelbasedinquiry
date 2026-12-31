import json,re,subprocess,glob
from common import runs
norm=lambda s: re.sub(r'[\W_]+','',s).lower()
def walk(v,k=None):
    if isinstance(v,str):
        if k not in('img','link','fullLink','slug','kind','authorsPlain','alt','t'): 
            for l in v.split('\n'): yield ''.join(r['t'] for r in runs(re.sub(r'^\s*[-*] ','',l)))
    elif isinstance(v,list):
        for x in v: yield from walk(x,k)
    elif isinstance(v,dict):
        if 'p' in v: yield ''.join(r['t'] for r in v['p'])
        else:
            for a,b in v.items(): yield from walk(b,a)
for f in sorted(glob.glob('*.spec.json')):
    s=json.load(open(f)); pdf=f.replace('.spec.json','.pdf')
    pages=[]
    import pymupdf
    d=pymupdf.open(pdf); words=norm(' '.join(p.get_text() for p in d)); layout=norm(subprocess.run(['pdftotext','-raw',pdf,'-'],capture_output=True,text=True).stdout)
    miss=[]; n=0
    for t in walk(s):
        for sent in re.split(r'(?<=[.?!:]) ',t):
            q=norm(sent)
            if len(q)<12: continue
            n+=1
            # allow a page or column break inside: accept if both halves appear
            h=len(q)//2
            if q in words or q in layout: continue
            if any((q[:i] in words and q[i:] in words) for i in range(6,len(q)-6)): continue
            miss.append(sent)
    print(f,n,'checked; missing',len(miss),miss[:4])
