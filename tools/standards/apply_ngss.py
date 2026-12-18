"""Add NGSS performance expectations to the Example Units page: data-pe on each card,
a code line on each card, an NGSS filter in the filter bar, and the page script."""
import json, re, sys

PATH = sys.argv[1]

# Target PEs from each unit's Unit at a Glance and Stage 1 Part A Step 4 (they agree).
UNITS = {
    "hs-lyme-disease.pdf": ["HS-LS2-1", "HS-LS2-6", "HS-LS2-7"],
    "elem-penguin-adaptations.pdf": ["3-LS4-2"],
    "hs-new-zealand-sea-star.pdf": ["HS-LS2-6", "HS-LS3-2", "HS-LS4-2", "HS-LS4-4", "HS-LS4-5"],
    "ms-bald-eagle-diet.pdf": ["MS-LS2-1", "MS-LS2-2"],
    "ms-polar-bear.pdf": ["MS-LS2-1", "MS-LS2-2", "MS-LS2-3", "MS-LS2-4", "MS-LS2-5"],
    "ms-twins.pdf": ["MS-LS3-1", "MS-LS3-2"],
    "hs-kentucky-blue-people.pdf": ["HS-LS3-1", "HS-LS3-2"],
    "hs-unbreakable-bones.pdf": ["HS-LS3-1", "HS-LS3-2"],
    "ms-grand-staircase.pdf": ["MS-ESS1-4", "MS-ESS2-2"],
    "ms-reasons-for-the-seasons.pdf": ["MS-ESS1-1"],
    "ms-bark-beetle-climate-change.pdf": ["MS-ESS3-5"],
    "elem-too-hot-to-touch.pdf": ["4-PS3-2", "3-5-ETS1-2"],
    "ms-baking-cookies.pdf": ["MS-PS3-3", "MS-PS3-4"],
    "hs-brinicles.pdf": ["HS-PS1-3"],
    "hs-tanker-implosion.pdf": ["HS-PS1-3"],
}

# Official NGSS performance expectation statements (without clarification statements).
PE = {
    "3-LS4-2": "Use evidence to construct an explanation for how the variations in characteristics among individuals of the same species may provide advantages in surviving, finding mates, and reproducing.",
    "4-PS3-2": "Make observations to provide evidence that energy can be transferred from place to place by sound, light, heat, and electric currents.",
    "3-5-ETS1-2": "Generate and compare multiple possible solutions to a problem based on how well each is likely to meet the criteria and constraints of the problem.",
    "MS-LS2-1": "Analyze and interpret data to provide evidence for the effects of resource availability on organisms and populations of organisms in an ecosystem.",
    "MS-LS2-2": "Construct an explanation that predicts patterns of interactions among organisms across multiple ecosystems.",
    "MS-LS2-3": "Develop a model to describe the cycling of matter and flow of energy among living and nonliving parts of an ecosystem.",
    "MS-LS2-4": "Construct an argument supported by empirical evidence that changes to physical or biological components of an ecosystem affect populations.",
    "MS-LS2-5": "Evaluate competing design solutions for maintaining biodiversity and ecosystem services.",
    "MS-LS3-1": "Develop and use a model to describe why structural changes to genes (mutations) located on chromosomes may affect proteins and may result in harmful, beneficial, or neutral effects to the structure and function of the organism.",
    "MS-LS3-2": "Develop and use a model to describe why asexual reproduction results in offspring with identical genetic information and sexual reproduction results in offspring with genetic variation.",
    "MS-ESS1-1": "Develop and use a model of the Earth-sun-moon system to describe the cyclic patterns of lunar phases, eclipses of the sun and moon, and seasons.",
    "MS-ESS1-4": "Construct a scientific explanation based on evidence from rock strata for how the geologic time scale is used to organize Earth's 4.6-billion-year-old history.",
    "MS-ESS2-2": "Construct an explanation based on evidence for how geoscience processes have changed Earth's surface at varying time and spatial scales.",
    "MS-ESS3-5": "Ask questions to clarify evidence of the factors that have caused the rise in global temperatures over the past century.",
    "MS-PS3-3": "Apply scientific principles to design, construct, and test a device that either minimizes or maximizes thermal energy transfer.",
    "MS-PS3-4": "Plan an investigation to determine the relationships among the energy transferred, the type of matter, the mass, and the change in the average kinetic energy of the particles as measured by the temperature of the sample.",
    "HS-LS2-1": "Use mathematical and/or computational representations to support explanations of factors that affect carrying capacity of ecosystems at different scales.",
    "HS-LS2-6": "Evaluate claims, evidence, and reasoning that the complex interactions in ecosystems maintain relatively consistent numbers and types of organisms in stable conditions, but changing conditions may result in a new ecosystem.",
    "HS-LS2-7": "Design, evaluate, and refine a solution for reducing the impacts of human activities on the environment and biodiversity.",
    "HS-LS3-1": "Ask questions to clarify relationships about the role of DNA and chromosomes in coding the instructions for characteristic traits passed from parents to offspring.",
    "HS-LS3-2": "Make and defend a claim based on evidence that inheritable genetic variations may result from (1) new genetic combinations through meiosis, (2) viable errors occurring during replication, and/or (3) mutations caused by environmental factors.",
    "HS-LS4-2": "Construct an explanation based on evidence that the process of evolution primarily results from four factors: (1) the potential for a species to increase in number, (2) the heritable genetic variation of individuals in a species due to mutation and sexual reproduction, (3) competition for limited resources, and (4) the proliferation of those organisms that are better able to survive and reproduce in the environment.",
    "HS-LS4-4": "Construct an explanation based on evidence for how natural selection leads to adaptation of populations.",
    "HS-LS4-5": "Evaluate the evidence supporting claims that changes in environmental conditions may result in (1) increases in the number of individuals of some species, (2) the emergence of new species over time, and (3) the extinction of other species.",
    "HS-PS1-3": "Plan and conduct an investigation to gather evidence to compare the structure of substances at the bulk scale to infer the strength of electrical forces between particles.",
}
for codes in UNITS.values():
    for c in codes:
        assert c in PE, c

html = open(PATH, encoding="utf-8").read()
assert "data-pe=" not in html, "already applied"

def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")

# 1. Cards: data-pe on the article, a code line after the driving question.
n = 0
def card(m):
    global n
    art = m.group(0)
    href = re.search(r'href="/assets/files/units/([^"]+)"', art).group(1)
    codes = UNITS[href]
    n += 1
    art = art.replace('<article class="unit-card"', f'<article class="unit-card" data-pe="{" ".join(codes)}"', 1)
    chips = "".join(f'<span class="pe" title="{esc(c + ": " + PE[c])}">{c}</span>' for c in codes)
    line = f'<p class="uc-pe"><span class="uc-pe-lab">NGSS</span>{chips}</p>'
    art = re.sub(r'(<p class="uc-q">.*?</p>)', lambda mm: mm.group(1) + line, art, count=1)
    return art
html = re.sub(r'<article class="unit-card".*?</article>', card, html, flags=re.S)
assert n == len(UNITS), n

# 2. Filter bar: NGSS code box before the count.
used = sorted({c for v in UNITS.values() for c in v},
              key=lambda c: ({"K": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "M": 6, "H": 7}[c[0]], c))
opts = "".join(f'<option value="{c}">{esc(PE[c][:90] + ("…" if len(PE[c]) > 90 else ""))}</option>' for c in used)
group = ('<div class="uf-group uf-ngss"><label class="uf-label" for="uf-pe">NGSS</label>'
         '<input id="uf-pe" type="search" list="uf-pe-list" placeholder="Code, e.g. MS-LS2-1" autocomplete="off" spellcheck="false" '
         'aria-describedby="uf-pe-help">'
         f'<datalist id="uf-pe-list">{opts}</datalist>'
         '<span id="uf-pe-help" class="visually-hidden">Type a full performance expectation code, or part of one such as LS2 or MS-PS3.</span></div>\n')
html = html.replace('<p class="uf-count"', group + '<p class="uf-count"', 1)
html = html.replace('</section>\n\n<p class="uf-note">',
                    '</section>\n<p class="uf-pe-def" hidden></p>\n\n<p class="uf-note">', 1)

# Note on where the codes come from.
html = html.replace(
    'were added to the older units in December 2026.</p>',
    'were added to the older units in December 2026. The NGSS codes on each card are the performance expectations the unit names as its targets in Stage 1. To find units for one, type its code (or part of one, like <em>LS2</em>) in the NGSS box.</p>', 1)

# 3. Empty message gets a slot for the code.
html = html.replace('<p class="uf-empty" hidden>No units match those filters yet.',
                    '<p class="uf-empty" hidden><span class="uf-empty-lead">No units match those filters yet.</span>', 1)

# 4. Page script.
pe_js = json.dumps({c: PE[c] for c in used}, ensure_ascii=False)
old_js = html[html.index("<script>"):html.index("</script>") + len("</script>")]
new_js = """<script>
(function(){
  var bar=document.querySelector('.unit-filters'); if(!bar) return; bar.hidden=false;
  var PE=""" + pe_js + """;
  var st={grade:'all',disc:'all',pe:''};
  var cards=[].slice.call(document.querySelectorAll('.unit-card')), groups=[].slice.call(document.querySelectorAll('.unit-group'));
  var count=bar.querySelector('.uf-count'), empty=document.querySelector('.uf-empty'), lead=empty.querySelector('.uf-empty-lead');
  var box=document.getElementById('uf-pe'), def=document.querySelector('.uf-pe-def');
  // "ms ls2 1", "ms–ls2–1" and "msls21" all become MS-LS2-1; partial codes stay partial.
  function normPE(s){
    s=(s||'').toUpperCase().replace(/[\\u2010-\\u2015\\s_.]+/g,'-').replace(/[^A-Z0-9-]/g,'').replace(/-+/g,'-').replace(/^-|-$/g,'');
    var m=s.replace(/-/g,'').match(/^(K|[1-5]|3-?5|MS|HS)(LS|PS|ESS|ETS)(\\d)(\\d{1,2})$/);
    if(m&&!/-/.test(s)) s=(m[1]==='35'?'3-5':m[1])+'-'+m[2]+m[3]+'-'+m[4];
    return s;
  }
  function peMatch(c){
    if(!st.pe) return true;
    return (c.dataset.pe||'').split(' ').some(function(p){ return p.indexOf(st.pe)>-1; });
  }
  function apply(){
    var n=0;
    cards.forEach(function(c){
      var ok=(st.grade==='all'||c.dataset.grade===st.grade)&&(st.disc==='all'||c.dataset.disc===st.disc)&&peMatch(c);
      c.hidden=!ok; if(ok) n++;
      c.querySelectorAll('.uc-pe .pe').forEach(function(s){ s.classList.toggle('on',!!st.pe&&s.textContent.indexOf(st.pe)>-1); });
    });
    groups.forEach(function(g){ g.hidden=!g.querySelector('.unit-card:not([hidden])'); });
    count.textContent='Showing '+n+' of '+cards.length+' units';
    empty.hidden=n>0;
    lead.textContent=st.pe?'No example unit targets '+st.pe+' yet.':'No units match those filters yet.';
    if(PE[st.pe]){ def.innerHTML='<b>'+st.pe+'</b> '+PE[st.pe]; def.hidden=false; } else { def.hidden=true; }
  }
  bar.addEventListener('click',function(ev){
    var b=ev.target.closest('button[data-f]'); if(!b) return;
    st[b.dataset.f]=b.dataset.v;
    bar.querySelectorAll('button[data-f="'+b.dataset.f+'"]').forEach(function(x){x.setAttribute('aria-pressed',x===b);});
    apply();
  });
  function setURL(){
    try{ var u=new URL(location.href); if(st.pe) u.searchParams.set('ngss',st.pe); else u.searchParams.delete('ngss'); history.replaceState(null,'',u); }catch(e){}
  }
  box.addEventListener('input',function(){ st.pe=normPE(box.value); apply(); setURL(); });
  box.addEventListener('change',function(){
    st.pe=normPE(box.value); if(PE[st.pe]) box.value=st.pe; apply(); setURL();
    if(st.pe&&window.gtag) gtag('event','ngss_filter',{code:st.pe});
  });
  try{ var q=new URL(location.href).searchParams.get('ngss'); if(q){ st.pe=normPE(q); box.value=st.pe; } }catch(e){}
  apply();
})();
</script>"""
html = html.replace(old_js, new_js, 1)
open(PATH, "w", encoding="utf-8").write(html)
print("cards:", n, "codes:", len(used))
