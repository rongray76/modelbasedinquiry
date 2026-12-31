"""Bring the site pages that quote the three units into line with their specs."""
import json, os, re, html, shutil, sys
from PIL import Image
sys.path.insert(0,'/home/claude/specs')
from common import runs, para
R='/home/claude/modelbasedinquiry/'; C=R+'content/'; S='/home/claude/specs/'
L=lambda n: json.load(open(S+n+'.spec.json'))
gs,pg,lb,ps=L('ms-grand-staircase'),L('elem-penguin-adaptations'),L('hs-little-boy'),L('elem-penguin-adaptations-short')
esc=lambda t: html.escape(t,quote=False)
def rh(rs):
    o=''
    for r in rs:
        t=esc(r['t'])
        if r.get('b'): t=f'<strong>{t}</strong>'
        if r.get('i'): t=f'<em>{t}</em>'
        if r.get('link'):
            u=r['link'].replace('https://www.modelbasedinquiry.com','')
            t=f'<a href="{html.escape(u)}">{t}</a>' if u.startswith('/') else f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{t}</a>'
        o+=t
    return o
def H(v):
    bl=para(v) if isinstance(v,str) else v
    o='';dep=-1
    for b in bl:
        if 'p' in b and 'li' in b:
            d=b['li']
            if d>dep:
                while dep<d: o+='<ul>'; dep+=1
            else:
                o+='</li>'
                while dep>d: o+='</ul></li>'; dep-=1
            o+='<li>'+rh(b['p'])
        else:
            if dep>=0: o+='</li>'+'</ul></li>'*dep+'</ul>\n'; dep=-1
            if 'p' in b: o+='<p>'+rh(b['p'])+'</p>\n'
            elif 'table' in b:
                o+='<div class="table-wrap"><table>'+''.join('<tr>'+''.join(('<th>' if i==0 else '<td>')+H(c['b']).replace('<p>','').replace('</p>','').strip()+('</th>' if i==0 else '</td>') for c in r)+'</tr>' for i,r in enumerate(b['table']))+'</table></div>\n'
    if dep>=0: o+='</li>'+'</ul></li>'*dep+'</ul>\n'
    return o.strip()
D=C+'template/stage-descriptions/'
MS='Middle School (Grades 6-8)'; ES='Elementary School (Grades 3-5)'
class Pg:
    def __init__(s,p): s.p=p; s.t=open(p,encoding='utf-8').read()
    def put(s,marker,label,body,upto=None):
        i=s.t.index(marker); j=s.t.index(f'<summary>{label}</summary>',i)
        # must fall before the next heading that starts another part/step
        nxt=re.search(r'<h[24][ >]|Step 2 \(Optional\)',s.t[i+len(marker):]); assert nxt is None or j<i+len(marker)+nxt.start(),(marker,label)
        a=s.t.index('<div class="collapse-body">',j)+len('<div class="collapse-body">'); b=s.t.index('</div></details>',a)
        s.t=s.t[:a]+'\n'+body+'\n'+s.t[b:]
    def rep(s,a,b,n=1): assert s.t.count(a)==n,(s.p,s.t.count(a),a[:80]); s.t=s.t.replace(a,b)
    def save(s): open(s.p,'w',encoding='utf-8').write(s.t)
units=((MS,gs),(ES,pg))
# Stage 1
p=Pg(D+'planning-for-engagement-with-important-science-ideas.html'); I='template-stage-descriptions-planning-for-engagement-with-important-science-ideas'
first=re.search(r'<h4>Step 1: Identif[^<]*</h4>',p.t).group(0)
def prog(u):
    a=u['s1']['A2']; return '\n'.join(f'<p><strong>{n}:</strong></p>\n'+H(a[k]) for n,k in (('Previous Grade Band (if applicable)','prev'),('Target Grade Band','target'),('Next Grade Band (if applicable)','next')))
for lab,u in units:
    s=u['s1']
    p.put(first,lab,H(s['A1'])); p.put('<h4>Step 2: Identifying Disciplinary Core Idea Progression</h4>',lab,prog(u))
    p.put('<h4>Step 3: Summarizing Disciplinary Core Ideas</h4>',lab,H(s['A3']))
    p.put('<h4>Step 4: Identify the Relevant Performance Expectations</h4>',lab,H(s['A4']))
    p.put("<h4>Step 1: Center Students' Community, Cultural, and Individual Resources</h4>",lab,H(s['B1']))
    p.put('<h4>Step 1: Describe a Scientifically Rich, Complex Phenomenon</h4>',lab,H(s['C1']))
    p.put('<h4>Step 2: List Resources</h4>',lab,H(s['C2']))
    p.put('<h4>Step 3: Develop a Driving Question</h4>',lab,'<p><strong>'+esc(s['C3'])+'</strong></p>')
    p.put('id="h.l10dfx55yk4s"',lab,H(s['D'].replace('See the example in Stage 5, Part B.','See the example in [Stage 5, Part B](https://www.modelbasedinquiry.com/template/stage-descriptions/establishing-credibility/#h.my7asmrhb6go).')))
    img='grand-staircase-final-model.jpg' if u is gs else 'penguin-final-model.png'
    e=s['E'][0]
    im=Image.open(S+e['img']).convert('RGB'); im.thumbnail((1500,1500))
    out=R+f'assets/img/{I}/'+img
    im.save(out,quality=88) if img.endswith('jpg') else im.quantize(128).save(out,optimize=True)
    p.put('id="h.rfb61oyn751k"',lab,f'<figure class="img"><img src="/assets/img/{I}/{img}" alt="{html.escape(e["alt"])}" loading="lazy"></figure>\n'+H(s['E'][1:2]))
    F=s['F']; let=lambda k:chr(65+k)
    p.put('<h4>Step 1: Identify Science Ideas</h4>',lab,'\n'.join(f'<p><strong>Science Idea {let(k)}</strong>: {esc(r["idea"])}</p>' for k,r in enumerate(F)))
    p.put('<h4>Step 2: Provide an Activity for Each Science Idea</h4>',lab,'\n'.join(f'<p><strong>Science Idea {let(k)}</strong>: {esc(r["idea"])}</p>\n<ul><li>{esc(r["task"])}</li></ul>' for k,r in enumerate(F)))
p.save()
# Stage 2
p=Pg(D+'eliciting-ideas-about-the-phenomenon.html')
a0=re.search(r'id="h\.i1m3h8nqyxsp"',p.t).group(0)
for lab,u in units:
    p.put(a0,lab,H(u['s2']['A'])); p.put('id="h.qso6n9b6196u"',lab,H(u['s2']['B'])); p.put('id="h.dcdcfm5ub3tw"',lab,H(u['s2']['C']))
p.save()
# Stage 3 tables
p=Pg(D+'negotiating-ideas-and-evidence-through-tasks.html')
def rows(u,keep):
    o=''; pdf='/assets/files/units/'+u['slug']+'.pdf'
    for t in u['s3']['tasks']:
        if t.get('mid'):
            o+=f'''    <tr>
      <td>
        <div class="task-title">Mid-Unit Model Revision</div>
        <p><strong>Day:</strong> {t["days"]}</p>
      </td>
      <td>
        <span class="section-label">Hypotheses Review:</span>
        {H(t["hyp"])}
        <span class="section-label">Model Revision:</span>
        {H(t["models"])}
      </td>
    </tr>
'''; continue
        if t['num'] not in keep: continue
        d='Days' if '-' in t['days'] else 'Day'
        o+=f'''    <tr>
      <td>
        <div class="task-title">Task #{t["num"]}: {esc(t["title"])}</div>
        <p><strong>{d}:</strong> {t["days"].replace("-","–")}</p>
        <p><strong>DCI:</strong> {esc(t["dci"])}</p>
        <p><strong>SEP:</strong> {esc(t["sep"])}</p>
        <p><strong>CCC:</strong> {esc(t["ccc"])}</p>
      </td>
      <td>
        <span class="section-label">Launch Task:</span>
        {H(t["intro"]+chr(10)+t["instr"])}
        <span class="section-label">Main Task:</span>
        {H(t["main"])}
''' + ''.join(f'        <span class="section-label">{x["label"]}:</span>\n        {H(x["b"])}\n' for x in t.get('extra',[])) + f'''        <span class="section-label">Summary Table:</span>
        {H(t["summary"])}
      </td>
    </tr>
'''
    return o
def body(cls,new,after=''):
    i=p.t.index(f'<table class="{cls}">'); a=p.t.index('<tbody>',i)+7; b=p.t.index('</tbody>',a)
    e=p.t.index('</table>',b)+8
    p.t=p.t[:a]+'\n'+new+'  '+p.t[b:e]+after+p.t[e:]
def link(u,n,w): return f'\n<p>These are {n} of the {w} tasks in this unit. <a href="/assets/files/units/{u["slug"]}.pdf" target="_blank" rel="noopener">See all {w} in the example unit</a>.</p>'
body('geology-table',rows(gs,(1,3,5)),link(gs,'three','six')); body('penguin-table',rows(pg,(1,2,5)),link(pg,'three','eight'))
def srows(u): return ''.join(f'    <tr>\n      <td><div class="task-title">{esc(r["task"])}</div></td>\n      <td>{esc(r["learned"])}</td>\n      <td>{esc(r["helps"])}</td>\n    </tr>\n' for r in u['s3']['summary'])
body('grand-table',srows(gs)); body('penguin-summary-table',srows(pg)); p.save()
# Stage 4, 5 (elementary has its own block; middle school shares one with high school)
p=Pg(D+'building-consensus.html'); a0=re.search(r'id="h\.s2rtqa9yt0sh"',p.t).group(0)
p.put(a0,MS,H(gs['s4']['A'])); p.put(a0,ES,H(pg['s4']['A'])); p.put('id="h.o7gqeqfa4dgg"',ES,H(pg['s4']['B'])); p.put('id="h.o8t8o3o0iwgx"',ES,H(pg['s4']['C'])); p.save()
p=Pg(D+'establishing-credibility.html'); a0=re.search(r'id="h\.3sy3bpkt13f9"',p.t).group(0)
p.put(a0,ES,H(pg['s5']['A'])); p.put('id="h.my7asmrhb6go"',MS,H(gs['s5']['B'])); p.put('id="h.my7asmrhb6go"',ES,H(pg['s5']['B'])); p.save()
# components, grade-level page, short list, homepage
p=Pg(R+'components.py'); p.rep('With the extreme weather conditions in Antarctica, how do emperor penguins survive?',pg['glance']['dq']); p.save()
p=Pg(C+'about-mbi/adaptations-by-grade-level.html'); p.rep('Remarkable Adaptations of the Emperor Penguin (Grades 3-5)','Remarkable Adaptations: Emperor Penguins (Grade 3)'); p.save()
p=Pg(C+'template/mbi-template.html'); p.rep('>Penguin Adaptations</a> (LS4, elementary)','>Emperor Penguins</a> (LS4 and LS2, grade 3)'); p.save()
p=Pg(C+'index.html'); p.rep('15 example units','16 example units',2); p.save()
# Driving question makeover
p=Pg(C+'template/driving-question-makeover.html')
p.rep('[[1|Why]] are there different rock layers [[2|across the canyons of the Grand Staircase]], [[3|and what can they tell us about the deep history of the Colorado Plateau]]?','[[1|Why]] can we see [[2|so many different rock layers, from the bottom of the Grand Canyon to the top of Bryce Canyon]], [[3|and what do those layers tell us about the deep history of the Colorado Plateau]]?')
p.rep('There are different layers because each formed in a different environment at a different time, and... We can tell the order because...','We can see so many layers because each formed in a different environment, and then the land was... We know this because...')
p.rep('Students need ideas about deposition, geologic time, and how we read evidence in rock.','Students need ideas about deposition, geologic time, uplift, and erosion, and how we read evidence in rock.')
p.rep('Moving from one canyon to the staircase of canyons from Bryce to Zion to the Grand Canyon gives students','Moving from one canyon to the whole climb from the Grand Canyon to Bryce gives students')
p.rep('[[1|Why]] can [[3|emperor penguins survive Antarctic winters that drop to −50°C]]?','[[1|Why]] can [[3|emperor penguins survive a winter on the Antarctic ice when most other animals can’t]]?')
p.rep('They survive because their feathers and fat keep heat in, and huddling... We know this because...','They survive because their feathers trap air and slow down heat loss, and huddling... Other animals can’t because... We know this because...')
p.rep('Emperor penguins keeping their eggs warm through the Antarctic winter, the coldest on Earth, is an event students can picture and wonder about.','Emperor penguins living through a winter that most animals couldn’t is an event students can picture and wonder about, and it asks them to compare.')
p.save()
# Example units page
AZ=json.load(open(R+'tools/standards/arizona-2018.json')); TX=json.load(open(R+'tools/standards/texas-teks.json'))
az=lambda k:('Chemistry (Plus). ' if k.startswith('HS+C') else 'Grade '+k[0]+'. ')+AZ[k]
def tx(k):
    s=TX[k]['se'].split(' Source:')[0].rstrip('; and').rstrip(';').rstrip('.').strip(); s=re.sub(r'; and$','',s)
    return ('Chemistry. ' if k.startswith('C.') else 'Grade '+k[0]+'. ')+s[0].upper()+s[1:]+'.'
NG={'3-LS4-3':'Construct an argument with evidence that in a particular habitat some organisms can survive well, some survive less well, and some cannot survive at all.','3-LS2-1':'Construct an argument that some animals form groups that help members survive.','HS-PS1-8':'Develop models to illustrate the changes in the composition of the nucleus of the atom and the energy released during the processes of fission, fusion, and radioactive decay.'}
def card(ng,a,t,slug,grade,gb,img,dcit,dci,h3,q,disc):
    line=lambda n,l,ks,f:f'<p class="uc-pe" data-set="{n}"><span class="uc-pe-lab">{l}</span>'+''.join(f'<span class="pe" title="{html.escape(k+": "+f(k))}">{k}</span>' for k in ks)+'</p>'
    return (f'<article class="unit-card" data-az="{" ".join(a)}" data-teks="{" ".join(t)}" data-pe="{" ".join(ng)}" data-grade="{grade}" data-disc="{disc}" data-legacy="0"><a href="/assets/files/units/{slug}.pdf" target="_blank" rel="noopener"><div class="uc-img"><img src="/assets/img/units/{img}" alt="" loading="lazy"></div><div class="uc-body"><div class="uc-tags"><span class="gb {grade}">{gb}</span><span class="uc-dci" title="{dcit}">{dci}</span></div><h3>{h3}</h3><p class="uc-q">{q}</p>'
      +line('ngss','NGSS',ng,NG.get)+line('az','Arizona',a,az)+line('teks','TEKS',t,tx)+'<span class="uc-open">Open the unit <span aria-hidden="true">&#8599;</span></span></div></a></article>')
f=C+'units-phenomena/example-units.html'; t=open(f,encoding='utf-8').read().split('\n')
penc=card(['3-LS4-3','3-LS2-1'],['3.L1U1.5','3.L1U1.6'],['3.12A','3.13A','5.13A','5.13B'],'elem-penguin-adaptations','es','Elementary','penguins.jpg','NGSS LS4: Biological Evolution','Evolution','Emperor penguins',pg['glance']['dq'],'life')
lbc=card(['HS-PS1-8'],['HS+C.P1U1.1','HS+C.P1U3.8'],['C.14A','C.14B'],'hs-little-boy','hs','High school','little-boy.jpg','NGSS PS1: Matter and Its Interactions','Matter','The science of Little Boy',lb['glance']['dq'],'phys')
k=[i for i,x in enumerate(t) if x.startswith('<article class="unit-card"') and 'elem-penguin-adaptations.pdf' in x]; assert len(k)==1; t[k[0]]=penc
k=[i for i,x in enumerate(t) if x.startswith('<article class="unit-card"') and 'hs-tanker-implosion' in x]; assert len(k)==1; t.insert(k[0],lbc)
t='\n'.join(t)
m=re.search(r'var SETS=(\{.*?\});?\n',t); sets=json.loads(m.group(1).rstrip(';'))
def add(s,new):
    d=sets[s]['text']; d.update(new)
used={'ngss':'pe','az':'az','teks':'teks'}
add('ngss',NG); add('az',{x:az(x) for x in ('HS+C.P1U1.1','HS+C.P1U3.8')}); add('teks',{x:tx(x) for x in ('5.13A','C.14A','C.14B')})
allc={s:set(' '.join(re.findall(rf'data-{a}="([^"]*)" data-|data-{a}="([^"]*)"',t) and [q for pr in re.findall(rf'class="unit-card"[^>]*data-{a}="([^"]*)"',t) for q in [pr]]).split()) for s,a in used.items()}
for s in sets:
    drop=[x for x in sets[s]['text'] if x not in allc[s]]; print(s,'dropped',drop,'missing',allc[s]-set(sets[s]['text']))
    for x in drop: del sets[s]['text'][x]
o={'K':0,'1':1,'2':2,'3':3,'4':4,'5':5,'M':6,'H':9}
if True: sets['ngss']['text']=dict(sorted(sets['ngss']['text'].items(),key=lambda kv:(o[kv[0][0]],kv[0])))
t=t[:m.start(1)]+json.dumps(sets,ensure_ascii=False)+(';' if m.group(0).rstrip().endswith(';') else '')+'\n'+t[m.end():]
open(f,'w',encoding='utf-8').write(t)
im=Image.open('/home/claude/fig/lm/ppt/media/image-1-1.jpeg').convert('RGB'); im.crop((60,20,1716,1124)).resize((768,512),Image.LANCZOS).save(R+'assets/img/units/little-boy.jpg',quality=85)
for x in (gs,pg,ps,lb): shutil.copy(S+x['slug']+'.pdf',R+'assets/files/units/')
