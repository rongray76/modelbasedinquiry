"""Add Arizona and Texas TEKS standards to the Example Units page alongside NGSS."""
import json, re, sys

PATH = sys.argv[1]
AZ_ALL = json.load(open("/home/claude/az/az.json"))
TEKS_ALL = json.load(open("/home/claude/teks/teks.json"))

AZ = {
    "elem-penguin-adaptations.pdf": ["3.L1U1.5", "3.L1U1.6"],
    "elem-too-hot-to-touch.pdf": ["3.P4U1.3", "3.E1U1.4", "4.P4U1.1"],
    "ms-bald-eagle-diet.pdf": ["6.L2U1.13", "6.L2U1.14"],
    "ms-polar-bear.pdf": ["6.L2U1.13", "6.L2U1.14", "6.L2U3.11"],
    "ms-twins.pdf": ["8.L3U1.9"],
    "ms-grand-staircase.pdf": ["8.E1U1.6"],
    "ms-reasons-for-the-seasons.pdf": ["6.E2U1.10"],
    "ms-bark-beetle-climate-change.pdf": ["6.E1U1.6", "6.L2U1.13", "6.L2U3.11"],
    "ms-baking-cookies.pdf": ["6.E1U1.6", "8.P4U1.3"],
    "hs-lyme-disease.pdf": ["HS.L2U1.19", "HS.L2U3.18", "HS+B.L2U1.1", "HS+B.L4U1.2"],
    "hs-new-zealand-sea-star.pdf": ["HS.L1U1.22", "HS.L3U1.24", "HS+B.L1U1.9", "HS+B.L4U1.14"],
    "hs-kentucky-blue-people.pdf": ["HS.L3U1.24", "HS+B.L3U1.10", "HS+B.L3U1.11"],
    "hs-unbreakable-bones.pdf": ["HS.L3U1.25", "HS+B.L3U1.11"],
    "hs-tanker-implosion.pdf": ["HS+C.P1U1.3", "HS+C.P1U1.4"],
    "hs-brinicles.pdf": ["HS+C.P1U1.4"],
}
TEKS = {
    "elem-penguin-adaptations.pdf": ["3.12A", "3.13A", "5.13B"],
    "elem-too-hot-to-touch.pdf": ["4.8B", "5.8C"],
    "ms-bald-eagle-diet.pdf": ["6.12A", "6.12B", "8.12A"],
    "ms-polar-bear.pdf": ["6.12A", "6.12B", "7.12A", "8.11B", "8.12A"],
    "ms-twins.pdf": ["7.13C", "8.13B"],
    "ms-grand-staircase.pdf": ["6.10C", "7.10A"],
    "ms-reasons-for-the-seasons.pdf": ["6.9A"],
    "ms-bark-beetle-climate-change.pdf": ["6.12A", "8.11B"],
    "ms-baking-cookies.pdf": ["7.8A", "7.8B", "7.8C"],
    "hs-lyme-disease.pdf": ["B.13A", "B.13D", "ENV.5C", "ENV.8D"],
    "hs-new-zealand-sea-star.pdf": ["B.6A", "B.8A", "B.10B"],
    "hs-kentucky-blue-people.pdf": ["B.7A", "B.8A", "B.8B"],
    "hs-unbreakable-bones.pdf": ["B.7B", "B.7C", "B.8B"],
    "hs-tanker-implosion.pdf": ["C.7D", "C.10A", "C.10B"],
    "hs-brinicles.pdf": ["C.7D", "C.11A"],
}
COURSE = {"B": "Biology", "C": "Chemistry", "ENV": "Environmental Systems"}

def teks_text(c):
    se = TEKS_ALL[c]["se"]
    se = re.split(r" (?:August 20\d\d Update|Source:)", se)[0].strip()
    se = re.sub(r"(;| and|; and|; or)$", "", se).strip().rstrip(";").strip()
    se = re.sub(r"(;| and)$", "", se).strip()
    se = se[0].upper() + se[1:]
    if not se.endswith("."):
        se += "."
    g = c.split(".")[0]
    return (COURSE.get(g, "Grade " + g) + ". " + se)

def az_text(c):
    s = AZ_ALL[c].strip()
    if not s.endswith("."):
        s += "."
    g = c.split(".")[0]
    lab = {"HS": "High school (Essential)", "HS+B": "Biology (Plus)", "HS+C": "Chemistry (Plus)"}.get(g, "Grade " + g)
    return lab + ". " + s

for d in (AZ, TEKS):
    assert len(d) == 15
for v in AZ.values():
    for c in v: assert c in AZ_ALL, c
for v in TEKS.values():
    for c in v: assert c in TEKS_ALL, c

AZT = {c: az_text(c) for v in AZ.values() for c in v}
TXT = {c: teks_text(c) for v in TEKS.values() for c in v}

def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")

html = open(PATH, encoding="utf-8").read()
assert "data-az=" not in html

# NGSS statements already in the page script
PE = json.loads(re.search(r"var PE=(\{.*?\});", html).group(1))

# 1. Cards
n = 0
def card(m):
    global n
    art = m.group(0)
    href = re.search(r'href="/assets/files/units/([^"]+)"', art).group(1)
    az, tx = AZ[href], TEKS[href]
    n += 1
    art = art.replace('<article class="unit-card"', f'<article class="unit-card" data-az="{" ".join(az)}" data-teks="{" ".join(tx)}"', 1)
    art = art.replace('<p class="uc-pe">', '<p class="uc-pe" data-set="ngss">', 1)
    def line(set_, lab, codes, txt):
        chips = "".join(f'<span class="pe" title="{esc(c + ": " + txt[c])}">{c}</span>' for c in codes)
        return f'<p class="uc-pe" data-set="{set_}"><span class="uc-pe-lab">{lab}</span>{chips}</p>'
    extra = line("az", "Arizona", az, AZT) + line("teks", "TEKS", tx, TXT)
    art = re.sub(r'(<p class="uc-pe" data-set="ngss">.*?</p>)', lambda mm: mm.group(1) + extra, art, count=1)
    return art
html = re.sub(r'<article class="unit-card".*?</article>', card, html, flags=re.S)
assert n == 15

# 2. Filter bar: standards switch + one code box
old_group = re.search(r'<div class="uf-group uf-ngss">.*?</div>\n', html, re.S).group(0)
new_group = ('<div class="uf-group uf-std" role="group" aria-label="Standards"><span class="uf-label">Standards</span>'
             '<button type="button" data-std="ngss" aria-pressed="true">NGSS</button>'
             '<button type="button" data-std="az" aria-pressed="false">Arizona</button>'
             '<button type="button" data-std="teks" aria-pressed="false">Texas TEKS</button>'
             '<input id="uf-pe" type="search" list="uf-pe-list" placeholder="Code, e.g. MS-LS2-1" autocomplete="off" spellcheck="false" '
             'aria-label="Standard code" aria-describedby="uf-pe-help"><datalist id="uf-pe-list"></datalist>'
             '<span id="uf-pe-help" class="sr-only">Type a full standard code, or part of one.</span></div>\n')
html = html.replace(old_group, new_group, 1)

# 3. Note
old_note = re.search(r' The NGSS codes on each card are .*?</p>', html).group(0)
html = html.replace(old_note,
    ' Each card lists the standards the unit targets. NGSS codes come from the unit\'s own Stage 1 plan. '
    'Arizona and Texas (TEKS) matches were made by the MBI team from the unit\'s content, using the content standards only, '
    'within the unit\'s grade band (Arizona high school includes the Biology and Chemistry "Plus" standards). '
    'To find units for a standard, choose a set and type its code or part of one, like <em>LS2</em>, <em>6.L2</em>, or <em>7.8</em>.</p>', 1)

# 4. Script
SETS = {
    "ngss": {"name": "NGSS", "ph": "Code, e.g. MS-LS2-1", "attr": "pe", "text": PE},
    "az": {"name": "Arizona", "ph": "Code, e.g. 6.L2U1.13", "attr": "az", "text": AZT},
    "teks": {"name": "TEKS", "ph": "Code, e.g. 7.8A or B.13D", "attr": "teks", "text": TXT},
}
old_js = html[html.index("<script>"):html.index("</script>") + len("</script>")]
new_js = """<script>
(function(){
  var bar=document.querySelector('.unit-filters'); if(!bar) return; bar.hidden=false;
  var SETS=""" + json.dumps(SETS, ensure_ascii=False) + """;
  var st={grade:'all',disc:'all',std:'ngss',code:''};
  var cards=[].slice.call(document.querySelectorAll('.unit-card')), groups=[].slice.call(document.querySelectorAll('.unit-group'));
  var count=bar.querySelector('.uf-count'), empty=document.querySelector('.uf-empty'), lead=empty.querySelector('.uf-empty-lead');
  var box=document.getElementById('uf-pe'), list=document.getElementById('uf-pe-list'), def=document.querySelector('.uf-pe-def');
  function norm(s){
    s=(s||'').toUpperCase().replace(/[\\u2010-\\u2015]/g,'-');
    if(st.std==='ngss'){
      s=s.replace(/[\\s_.]+/g,'-').replace(/[^A-Z0-9-]/g,'').replace(/-+/g,'-').replace(/^-|-$/g,'');
      var m=s.replace(/-/g,'').match(/^(K|[1-5]|3-?5|MS|HS)(LS|PS|ESS|ETS)(\\d)(\\d{1,2})$/);
      if(m&&!/-/.test(s)) s=(m[1]==='35'?'3-5':m[1])+'-'+m[2]+m[3]+'-'+m[4];
      return s;
    }
    s=s.replace(/\\s+/g,'');
    if(st.std==='teks') s=s.replace(/^(BIOLOGY|BIO)\\.?/,'B.').replace(/^(CHEMISTRY|CHEM)\\.?/,'C.').replace(/^(ES|ENVSYS)\\./,'ENV.').replace(/\\((\\w)\\)/g,'$1');
    return s;
  }
  function has(c,code){ return (c.dataset[SETS[st.std].attr]||'').split(' ').some(function(p){ return p.indexOf(code)>-1; }); }
  function fillList(){
    var T=SETS[st.std].text; list.innerHTML='';
    Object.keys(T).forEach(function(k){ var o=document.createElement('option'); o.value=k; var t=T[k]; o.label=t.length>90?t.slice(0,90)+'\\u2026':t; list.appendChild(o); });
    box.placeholder=SETS[st.std].ph;
    document.body.setAttribute('data-std',st.std);
  }
  function apply(){
    var n=0, code=st.code, T=SETS[st.std].text;
    cards.forEach(function(c){
      var ok=(st.grade==='all'||c.dataset.grade===st.grade)&&(st.disc==='all'||c.dataset.disc===st.disc)&&(!code||has(c,code));
      c.hidden=!ok; if(ok) n++;
      c.querySelectorAll('.uc-pe[data-set="'+st.std+'"] .pe').forEach(function(s){ s.classList.toggle('on',!!code&&s.textContent.indexOf(code)>-1); });
    });
    groups.forEach(function(g){ g.hidden=!g.querySelector('.unit-card:not([hidden])'); });
    count.textContent='Showing '+n+' of '+cards.length+' units';
    empty.hidden=n>0;
    lead.textContent=code?'No example unit targets '+SETS[st.std].name+' '+code+' yet.':'No units match those filters yet.';
    if(T[code]){ def.textContent=''; var b=document.createElement('b'); b.textContent=code; def.appendChild(b); def.appendChild(document.createTextNode(' '+T[code])); def.hidden=false; } else { def.hidden=true; }
  }
  function setURL(){
    try{ var u=new URL(location.href); ['ngss','az','teks'].forEach(function(k){u.searchParams.delete(k);}); if(st.code) u.searchParams.set(st.std,st.code); history.replaceState(null,'',u); }catch(e){}
  }
  function setStd(s){
    st.std=s; bar.querySelectorAll('button[data-std]').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.std===s);});
    fillList();
  }
  bar.addEventListener('click',function(ev){
    var b=ev.target.closest('button[data-f]');
    if(b){ st[b.dataset.f]=b.dataset.v; bar.querySelectorAll('button[data-f="'+b.dataset.f+'"]').forEach(function(x){x.setAttribute('aria-pressed',x===b);}); apply(); return; }
    var s=ev.target.closest('button[data-std]');
    if(s&&s.dataset.std!==st.std){ setStd(s.dataset.std); box.value=''; st.code=''; apply(); setURL(); if(window.gtag) gtag('event','standards_set',{set:st.std}); }
  });
  box.addEventListener('input',function(){ st.code=norm(box.value); apply(); setURL(); });
  box.addEventListener('change',function(){
    st.code=norm(box.value); if(SETS[st.std].text[st.code]) box.value=st.code; apply(); setURL();
    if(st.code&&window.gtag) gtag('event','standards_filter',{set:st.std,code:st.code});
  });
  try{ var q=new URL(location.href).searchParams; ['ngss','az','teks'].forEach(function(k){ if(q.get(k)){ setStd(k); st.code=norm(q.get(k)); box.value=st.code; } }); }catch(e){}
  if(!st.code) setStd(st.std);
  apply();
})();
</script>"""
html = html.replace(old_js, new_js, 1)
open(PATH, "w", encoding="utf-8").write(html)
print("ok", len(AZT), "AZ codes,", len(TXT), "TEKS codes")
for c in ["5.13B", "B.13D", "ENV.8D", "7.8A"]:
    print(c, TXT[c][:140])
for c in ["HS+B.L3U1.10", "3.L1U1.5"]:
    print(c, AZT[c][:140])
