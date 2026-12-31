"""Reusable graphics for the MBI site, drawn in HTML and CSS instead of images.

Page files in content/ use them with markers such as:
    <!--mbi:stage-chips-->            all five stages as linked chips
    <!--mbi:stage-chip 3-->           one stage chip
    <!--mbi:flow-overview-->          the full five-stage flow diagram
    <!--mbi:stage-flow 2-->           one stage's flow, with the stages before and after it
    <!--mbi:traditional-unit-->       traditional unit diagram
    <!--mbi:mbi-unit-->               MBI unit diagram
    <!--mbi:task-compare-->           traditional vs MBI task structure
    <!--mbi:help /support/explanation/-->   question-mark badge linking to a support page
    <!--mbi:help-->                   the same badge, not linked (for the "click this icon" note)
    <!--mbi:grade-legend-->           HS / MS / ES / legacy legend for example units
    <!--mbi:events-->                 all presentations as full cards (Presentations page)
    <!--mbi:events-strip-->           compact "See us at..." strip with cards (no longer on the homepage)
    <!--mbi:events-line-->            one-line "See us at..." banner (homepage)
    <!--mbi:event-note bio-->         one-line note linking a book to its session (Books page)
    <!--mbi:guide-link 3-->           "Planning this stage?" link from the stage overview to the Template guide
build.py expands the markers when it builds each page.
"""
import html
import os
import re

STAGE_PATH = "/template/stage-descriptions/"
STAGES = {
    1: ("Planning for Engagement with Important Science Ideas", "planning-for-engagement-with-important-science-ideas",
        ["Unpack the standards", "Teaching for equity and social justice",
         "Identify the anchoring phenomenon and driving question",
         "Provide a target written explanation and final model", "Identify important science ideas"]),
    2: ("Eliciting Ideas About the Phenomenon", "eliciting-ideas-about-the-phenomenon",
        ["Introduce the phenomenon", "Develop initial models"]),
    3: ("Negotiating Ideas and Evidence Through Tasks", "negotiating-ideas-and-evidence-through-tasks",
        ["Introduce new ideas", "Investigate and test", "Model revision"]),
    4: ("Building Consensus", "building-consensus",
        ["Finalize group models", "Share and reach agreement", "Construct final criteria"]),
    5: ("Establishing Credibility", "establishing-credibility",
        ["Write evidence-based explanations", "Peer review explanations", "Finalize evidence-based explanations"]),
}
SUPPORT_LABELS = {
    "assessing-mbi": "Assessing and grading", "explanation": "Explanation",
    "identifying-science-ideas": "Identifying science ideas", "models-and-modeling": "Models and modeling",
    "peer-review": "Peer review", "phenomena-and-driving-questions": "Phenomena and driving questions",
    "public-records": "Public records", "purposeful-tasks-and-lesson-outlines": "Purposeful tasks and lesson outlines",
    "unpacking-the-standards": "Unpacking the standards", "share-out-sessions": "Share-out sessions",
    "student-ideas-as-resources": "Student ideas as resources",
    "facilitating-productive-discussions": "Facilitating productive discussions",
    "equity-social-justice": "Equity and social justice",
    "social-justice-connections": "Social justice connections",
    "productive-uncertainty": "Productive uncertainty",
}

e = html.escape


def stage_url(n):
    return STAGE_PATH + STAGES[n][1] + "/"


def stage_chip(n, link=True):
    name = STAGES[n][0]
    inner = (f'<span class="chip-num">{n}</span>'
             f'<span class="chip-text"><span class="chip-kicker">Stage {n}</span>{e(name)}</span>')
    if link:
        return f'<a class="stage-chip s{n}" href="{stage_url(n)}">{inner}</a>'
    return f'<div class="stage-chip s{n}">{inner}</div>'


def stage_chips():
    return '<div class="stage-chips">' + "".join(stage_chip(n) for n in STAGES) + "</div>"


def flow_panel(n, compact=False):
    name, _, steps = STAGES[n]
    phase = "Teacher planning" if n == 1 else "With students"
    lis = "".join(f"<li>{e(s)}</li>" for s in steps)
    loop = ""
    if n == 3:
        loop = ('<p class="flow-loop"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">'
                '<path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
                'd="M20 12a8 8 0 1 1-2.6-5.9M20 4v4h-4"/></svg>'
                'Repeats: each model revision can lead back to new ideas and more investigation.</p>')
    return (f'<div class="flow-panel s{n}"><div class="flow-head"><a href="{stage_url(n)}">'
            f'<span class="flow-num">{n}</span><span><span class="flow-phase">{phase}</span>{e(name)}</span></a></div>'
            f'<ol class="flow-steps">{lis}</ol>{loop}</div>')


DOWN = '<div class="flow-arrow" aria-hidden="true"></div>'


def flow_overview():
    parts = []
    for n in STAGES:
        if n > 1:
            parts.append(DOWN)
        parts.append(flow_panel(n))
    return ('<figure class="mbi-flow" aria-label="The five stages of MBI and the steps in each">'
            + "".join(parts) + "</figure>")


def stage_pill(n, label):
    return (f'<a class="flow-pill s{n}" href="{stage_url(n)}"><span>{label}</span>'
            f'<b>{n}</b> {e(STAGES[n][0])}</a>')


def stage_flow(n):
    parts = []
    if n > 1:
        parts += [stage_pill(n - 1, "From"), DOWN]
    parts.append(flow_panel(n))
    if n < 5:
        parts += [DOWN, stage_pill(n + 1, "Then")]
    return f'<figure class="mbi-flow single" aria-label="Steps in stage {n}">' + "".join(parts) + "</figure>"


def traditional_unit():
    bars = "".join('<span class="tu-bar">Activity</span>' for _ in range(6))
    return ('<figure class="unit-diagram trad" aria-label="A traditional unit: six separate activities followed by a summative assessment">'
            f'<div class="tu-row">{bars}<span class="tu-bar tu-test">Summative assessment</span></div>'
            '<figcaption>Topics and activities, then a test</figcaption></figure>')


def mbi_unit():
    threads = ["An engaging phenomenon that anchors instruction",
               "Keeping track of student ideas with public records",
               "Sensemaking through modeling and other practices"]
    tasks = "".join('<span class="mu-task"></span>' for _ in range(6))
    th = "".join(f'<span class="mu-thread">{e(t)}</span>' for t in threads)
    return ('<figure class="unit-diagram mbi" aria-label="An MBI unit: planning in stage 1, then stages 2 to 5 with students, '
            'with tasks in stage 3 tied together by a phenomenon, public records, and modeling">'
            f'<a class="mu-s1" href="{stage_url(1)}"><b>1</b> Planning for engagement with important science ideas</a>'
            '<div class="mu-mid">'
            f'<a class="mu-side s2" href="{stage_url(2)}"><b>2</b><span>Eliciting ideas</span></a>'
            f'<div class="mu-tasks"><div class="mu-task-bars">{tasks}</div><div class="mu-threads">{th}</div>'
            f'<a class="mu-s3" href="{stage_url(3)}"><b>3</b> Negotiating ideas and evidence through tasks</a></div>'
            f'<a class="mu-side s4" href="{stage_url(4)}"><b>4</b><span>Building consensus</span></a>'
            f'<a class="mu-side s5" href="{stage_url(5)}"><b>5</b><span>Establishing credibility</span></a>'
            '</div><figcaption>Every task builds toward explaining one phenomenon</figcaption></figure>')


def task_compare():
    return ('<figure class="task-compare">'
            '<div class="tc-row"><p class="tc-label">Traditional</p>'
            '<div class="tc-track"><span class="tc-seg wide">Activity</span>'
            '<span class="tc-seg concept">Intro concept to explain data</span></div>'
            '<p class="tc-product"><b>Product</b> = Concept</p></div>'
            '<div class="tc-row mbi"><p class="tc-label">MBI</p>'
            '<div class="tc-track"><span class="tc-seg concept">Intro concept to reason with</span>'
            '<span class="tc-seg wide concept">Activity</span><span class="tc-seg concept">Collective thinking</span></div>'
            '<p class="tc-product"><b>Product</b> = How the idea builds toward an explanation of the phenomenon</p></div>'
            '</figure>')


def help_badge(href=None):
    q = '<span class="hb-q" aria-hidden="true">?</span>'
    if not href:
        return f'<span class="help-badge static">{q}</span>'
    slug = href.strip("/").split("/")[-1].split("#")[0]
    label = SUPPORT_LABELS.get(slug, "More detail")
    return (f'<a class="help-badge" href="{e(href)}" title="More on {e(label.lower())}">{q}'
            f'<span class="hb-label">{e(label)}</span></a>')


def grade_legend():
    items = [("hs", "HS", "High school units"), ("ms", "MS", "Middle school units"),
             ("es", "ES", "Elementary school units"), ("legacy", "Legacy", "Uses the legacy MBI template")]
    lis = "".join(f'<li><span class="gb {c}">{t}</span>{e(l)}</li>' for c, t, l in items)
    return f'<ul class="grade-legend">{lis}</ul>'


def expand(text):
    def rep(m):
        name, arg = m.group(1), (m.group(2) or "").strip()
        if name == "stage-chips":
            return stage_chips()
        if name == "stage-chip":
            return stage_chip(int(arg))
        if name == "flow-overview":
            return flow_overview()
        if name == "stage-flow":
            return stage_flow(int(arg))
        if name == "traditional-unit":
            return traditional_unit()
        if name == "mbi-unit":
            return mbi_unit()
        if name == "task-compare":
            return task_compare()
        if name == "help":
            return help_badge(arg or None)
        if name == "guide-units":
            return guide_units(full=(arg == "full"))
        if name == "grade-legend":
            return grade_legend()
        if name == "support-hub":
            return support_hub()
        if name == "model-bridge":
            return model_bridge()
        if name == "guide-link":
            return guide_link(int(arg))
        if name == "contact-form":
            return contact_form()
        if name == "price-table":
            return price_table()
        if name == "doing-business":
            return doing_business()
        if name == "spanish-cards":
            return spanish_cards()
        if name == "updates":
            return updates_box()
        if name == "events":
            return events_full()
        if name == "events-strip":
            return events_strip()
        if name == "events-line":
            return events_line()
        if name == "event-note":
            return event_note(arg)
        if name == "work-chooser":
            return work_chooser(arg)
        if name == "year-cards":
            return year_cards()
        if name == "year-gaps":
            return year_gaps()
        if name == "posters":
            return posters(arg)
        if name == "templates":
            return templates_section(arg)
        raise ValueError(f"Unknown component: {name}")
    return re.sub(r"<!--mbi:([\w-]+)(\s[^>]*?)?-->", rep, text)


# ---------------- Workshop or partnership? (Professional learning + School and district partnerships) ----------------
WORK_OPTIONS = [
    ("pl", "/professional-learning/", "Workshops", "Half day to 5 days, on-site",
     "Choose a workshop if you want to:",
     ["Introduce MBI to a group of teachers",
      "Try MBI before making a longer commitment",
      "Build specific skills, like teaching our published units or designing your own",
      "Fit professional learning into one or a few dates"],
     "See workshop options"),
    ("dp", "/district-partnerships/", "School and district partnerships", "Multi-year, flexible",
     "Choose a partnership if you want to:",
     ["Build coherence across the grades in your school, or across your district",
      "Design units, or a full yearlong course, around your own students and community",
      "Grow your own teacher-leaders and coaches",
      "Get ongoing coaching and support, not a one-time event"],
     "See the partnership pathway"),
]


def work_chooser(here):
    """Side-by-side cards that help visitors pick a workshop or a school or district partnership.
    `here` is "pl" or "dp": that card is marked as the current page."""
    cards = []
    for key, url, title, kicker, lead, items, cta in WORK_OPTIONS:
        lis = "".join(f"<li>{e(i)}</li>" for i in items)
        if key == here:
            foot = '<p class="wc-here">You are here</p>'
            cls = " wc-current"
        else:
            foot = f'<a class="btn btn-primary btn-small wc-go" href="{url}">{e(cta)} <span aria-hidden="true">&rarr;</span></a>'
            cls = ""
        cards.append(f'<div class="wc-card wc-{key}{cls}"><p class="wc-k">{e(kicker)}</p>'
                     f'<h3>{e(title)}</h3><p class="wc-lead">{e(lead)}</p><ul>{lis}</ul>{foot}</div>')
    return ('<section class="block wc" aria-labelledby="which-fits">'
            '<h2 id="which-fits">Workshop or partnership?</h2>'
            '<p>We work with schools and districts in two ways. Pick the one that fits what you are looking for.</p>'
            f'<div class="wc-grid">{"".join(cards)}</div>'
            '<p class="wc-note"><b>Not sure?</b> Many schools and districts start with a workshop, and a workshop can be the first step of a partnership. '
            '<a href="mailto:contact@modelbasedinquiry.com?subject=Workshop%20or%20partnership%3F">Email us</a> and we will help you decide.</p>'
            '</section>')


# ---------------- Plan your year (/template/plan-your-year/) ----------------
# One row per book. "gaps": (standard, what it asks for, possible phenomenon, id of its card on Phenomena ideas).
# A gap links to its phenomenon card only once that card is on the page, so nothing breaks in the meantime.
YEAR_MAPS = [
    {"key": "biology", "course": "Biology", "days": "About 65 days", "covers": "19 of 24 life science standards",
     "units": ["General Sherman", "Whale plumes", "Skin cancer", "Lampsilis mussel"],
     "pdf": "mbi-year-map-biology.pdf", "book": "/books-articles/#h.ybwfi7uy9ig6", "cta": "See the book",
     "gaps": [
         ("HS-LS1-3", "Feedback and homeostasis", "Why did Gabriela Andersen-Schiess stagger and nearly collapse in the heat at the end of the 1984 Olympic marathon?", "olympic-marathon"),
         ("HS-LS2-7", "Solutions to human impacts", "Why did toxic algae in Lake Erie make Toledo\u2019s tap water unsafe to drink in 2014, and how could we prevent it?", "toledo-water"),
         ("HS-LS2-8", "Group behavior and survival", "Why do vampire bats share blood meals with hungry neighbors?", "vampire-bats"),
         ("HS-LS4-1", "Evidence for common ancestry", "Why did Tiktaalik, a 375-million-year-old fish, have wrists?", "tiktaalik"),
         ("HS-LS4-6", "Testing a solution for biodiversity", "Why are LA\u2019s mountain lions at risk of dying out, and could a freeway crossing save them?", "la-mountain-lions")]},
    {"key": "chemistry", "course": "Chemistry", "days": "About 70 days", "covers": "10 of the 13 physical science standards that fit a chemistry course",
     "units": ["Brinicles", "Pteropods", "The Hindenburg", "The Radium Girls"],
     "pdf": "mbi-year-map-chemistry.pdf", "book": "/books-articles/#h.jw3cmvp2vtd0", "cta": "See the book",
     "gaps": [
         ("HS-PS2-6", "Molecular structure of designed materials", "Why did a cold rubber O-ring fail and destroy the space shuttle Challenger in 1986?", "challenger-o-ring"),
         ("HS-PS3-3", "Designing a device that converts energy", "How does a hand warmer stay hot for hours with no battery or flame, and could we design a better one?", "hand-warmer"),
         ("HS-PS3-4", "How thermal energy spreads out", "How could red-hot stones boil acorn mush in a Miwok basket without burning the basket?", "stone-boiling")]},
    {"key": "earth-space", "course": "Earth and space science", "days": "About 65 days", "covers": "17 of 19 Earth and space science standards",
     "units": ["Worlds Apart", "The Great Sumatran Tsunami", "That Dam River!", "Newtok, Alaska"],
     "pdf": "mbi-year-map-earth-space.pdf", "book": "/books-articles/#h.mfihyc5qe538", "cta": "Pre-order the book",
     "gaps": [
         ("HS-ESS2-6", "How carbon cycles", "Why does carbon dioxide in the air over Hawaii fall every summer, yet climb higher every year?", "hawaii-carbon-dioxide"),
         ("HS-ESS2-7", "How Earth and life changed together", "Why do 2.5-billion-year-old rocks in Western Australia have stripes of rust, if the air back then had almost no oxygen?", "rust-stripes")]},
]


def year_cards():
    """One card per year map, plus physics as coming soon."""
    out = []
    for m in YEAR_MAPS:
        pdf = f"/assets/files/guides/{m['pdf']}"
        units = "".join(f"<li>{e(u)}</li>" for u in m["units"]).replace("Lampsilis", "<em>Lampsilis</em>").replace("Hindenburg", "<em>Hindenburg</em>")
        out.append(
            f'<article class="ym-card ym-{m["key"]}" id="{m["key"]}">'
            f'<a class="ym-thumb" href="{pdf}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="/assets/img/year-maps/{m["key"]}.png" alt="" loading="lazy"></a>'
            f'<div class="ym-body"><h3>{e(m["course"])}</h3><p class="ym-days">{e(m["days"])}</p>'
            f'<p class="ym-cov">Four units address {e(m["covers"])}.</p><ol class="ym-units">{units}</ol>'
            f'<div class="ym-act"><a class="btn btn-primary btn-sm" href="{pdf}" target="_blank" rel="noopener" aria-label="Download the {e(m["course"])} year map, PDF">Download the map (PDF)</a>'
            f'<a class="ym-book" href="{m["book"]}">{e(m["cta"])}</a></div></div></article>')
    out.append('<article class="ym-card ym-physics" id="physics"><div class="ym-thumb ym-soon" aria-hidden="true"><b>Physics</b><span>Coming soon</span></div>'
               '<div class="ym-body"><h3>Physics</h3><p class="ym-days">Coming soon</p>'
               '<p class="ym-cov">We are writing the physics book now. Its map will follow.</p>'
               '<div class="ym-act"><a class="ym-book" href="/books-articles/#physics">See what&rsquo;s planned</a></div></div></article>')
    return f'<div class="ym-grid">{"".join(out)}</div>'


def year_gaps():
    """What each book leaves out, with a phenomenon a teacher could build a unit around."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "units-phenomena", "phenomena-ideas.html"), encoding="utf-8") as fh:
        live = set(re.findall(r'<article class="phen-card" id="([^"]+)"', fh.read()))
    out = []
    for m in YEAR_MAPS:
        rows = []
        for code, what, q, pid in m["gaps"]:
            link = (f' <a href="/units-phenomena/phenomena-ideas/#{pid}">Read about it</a>' if pid in live else "")
            text = e(q).replace("Tiktaalik", "<em>Tiktaalik</em>").replace("Challenger", "<em>Challenger</em>")
            rows.append(f'<li><p class="yg-std"><b>{code}</b> {e(what)}</p><p class="yg-q">{text}{link}</p></li>')
        out.append(f'<div class="yg-col ym-{m["key"]}"><h3>{e(m["course"])}</h3><ul>{"".join(rows)}</ul></div>')
    return f'<div class="yg">{"".join(out)}</div>'


# ---------------- Teaching guides (the /support/ pages, under "Teaching resources") ----------------
# (slug, title, group, one-line description, stages that use it)
SUPPORT = [
    ("unpacking-the-standards", "Unpacking the Standards", "plan", "Clarify what students need to know and be able to do.", [1]),
    ("identifying-science-ideas", "Identifying Science Ideas", "plan", "Focus your unit on the key disciplinary ideas students need.", [1]),
    ("phenomena-and-driving-questions", "Phenomena and Driving Questions", "plan", "Select a compelling phenomenon and craft a driving question.", [1]),
    ("purposeful-tasks-and-lesson-outlines", "Purposeful Tasks and Lesson Outlines", "plan", "Sequence tasks so students build and revise ideas over time.", [3]),
    ("assessing-mbi", "Assessing and Grading MBI Work", "plan", "What to look for while you teach, what to grade, and how to turn rubric scores into fair grades.", [2, 3, 4, 5]),
    ("equity-social-justice", "Equity and Social Justice", "plan", "Design for inclusive, justice-oriented learning throughout a unit.", [1, 2, 3, 4, 5]),
    ("social-justice-connections", "Social Justice Connections", "plan", "Add a social justice connection to a unit, stage by stage.", [1, 2, 3, 4, 5]),
    ("models-and-modeling", "Models and Modeling", "teach", "Introduce and support student modeling from first draft to final model.", [1, 2, 4]),
    ("models-before-and-after", "Models Before and After", "teach", "Slide between one group's first and revised models to see what changed and why.", [2, 3, 4]),
    ("explanation", "Explanation", "teach", "Guide students in constructing evidence-based explanations.", [1, 5]),
    ("public-records", "Public Records", "teach", "Make student thinking visible to support collective knowledge-building.", [2, 3, 4]),
    ("facilitating-productive-discussions", "Facilitating Productive Discussions", "teach", "Talk moves and discussion types for sensemaking and consensus.", [2, 3, 4]),
    ("share-out-sessions", "Share-Out Sessions", "teach", "Ways for groups to share models and learn from each other.", [2, 4]),
    ("productive-uncertainty", "Productive Uncertainty", "teach", "Plan for, name, and work with what students don't know yet, at every stage of a unit.", [1, 2, 3, 4, 5]),
    ("peer-review", "Peer Review", "teach", "Help students give and receive meaningful feedback on explanations.", [5]),
    ("student-ideas-as-resources", "Student Ideas as Resources", "teach", "Position students’ ideas as resources for sensemaking.", []),
]
SUPPORT_GROUPS = {"plan": ("Planning and design", "Build a strong foundation for your unit before you teach it."),
                  "teach": ("In the classroom", "Support students as they develop and refine their ideas in class.")}


def stage_dots(stages):
    if not stages:
        return '<span class="sd-label">Throughout the unit</span>'
    dots = "".join(f'<a class="sd s{n}" href="{stage_url(n)}" title="Stage {n}: {e(STAGES[n][0])}">{n}</a>' for n in stages)
    word = "Stage" if len(stages) == 1 else "Stages"
    return f'<span class="sd-label">{word}</span>{dots}'


def support_hub():
    out = []
    for g, (gname, gdesc) in SUPPORT_GROUPS.items():
        cards = []
        for slug, title, grp, desc, stages in SUPPORT:
            if grp != g:
                continue
            cards.append(f'<article class="sup-card"><h3><a href="/support/{slug}/">{e(title)}</a></h3>'
                         f'<p>{e(desc)}</p><div class="sup-stages">{stage_dots(stages)}</div></article>')
        out.append(f'<section class="sup-group"><h2>{gname}</h2><p class="sup-gdesc">{gdesc}</p>'
                   f'<div class="sup-grid">{"".join(cards)}</div></section>')
    return "".join(out)


def support_info(slug):
    for row in SUPPORT:
        if row[0] == slug:
            return row
    return None


def support_top(slug, body):
    row = support_info(slug)
    heads = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body)
    toc = ""
    if len(heads) >= 3:
        clean = lambda t: re.sub("<[^>]+>", "", re.sub(r'<span class="(?:ap-num|phase-num)[^"]*">.*?</span>', "", t))
        items = "".join(f'<li><a href="#{hid}">{clean(t)}</a></li>' for hid, t in heads)
        toc = f'<nav class="page-toc" aria-label="On this page"><p>On this page</p><ul>{items}</ul></nav>'
    dots = stage_dots(row[4]) if row and row[4] else '<span class="sup-throughout">Throughout the unit</span>'
    used = f'<div class="sup-used"><span class="sup-used-k">Used in MBI</span>{dots}</div>' if row else ""
    return f'<div class="sup-top">{used}{toc}</div>'


# Hand-picked "Related guides" for a guide (otherwise chosen by shared stages)
SUPPORT_RELATED = {"assessing-mbi": ["explanation", "peer-review", "models-and-modeling"]}


def support_bottom(slug):
    row = support_info(slug)
    if not row:
        return ""
    _, title, grp, _, stages = row
    def score(r):
        return (len(set(r[4]) & set(stages)) + (1 if r[2] == grp else 0))
    pick = SUPPORT_RELATED.get(slug)
    if pick:
        rel = [support_info(x) for x in pick if support_info(x)]
    else:
        rel = sorted((r for r in SUPPORT if r[0] != slug), key=lambda r: -score(r))[:3]
    rel_html = "".join(f'<li><a href="/support/{r[0]}/"><b>{e(r[1])}</b><span>{e(r[3])}</span></a></li>' for r in rel)
    st = ""
    if stages:
        chips = "".join(f'<a class="flow-pill s{n}" href="{stage_url(n)}"><b>{n}</b> {e(STAGES[n][0])}</a>' for n in stages)
        st = f'<div class="sup-where"><h2>Where this shows up</h2><p>The Template guide points to this guide at these stages.</p><div class="sup-where-chips">{chips}</div></div>'
    mats = [t for t in TEMPLATES if t[6] == slug]
    mat = ""
    if mats:
        lis = "".join(f'<li><a href="/assets/files/{t[0]}" target="_blank" rel="noopener"><b>{e(t[3])}</b>'
                      f'<span>{e(t[4])}</span></a>{spanish_guide_link(t[0])}</li>' for t in mats)
        mat = (f'<div class="sup-related sup-mats"><h2>Classroom materials for this guide</h2><ul>{lis}</ul>'
               f'<a class="text-link" href="{MATERIALS}">All classroom materials <span aria-hidden="true">&rarr;</span></a></div>')
    return (f'<aside class="sup-bottom">{st}{mat}<div class="sup-related"><h2>Related guides</h2><ul>{rel_html}</ul>'
            f'<a class="text-link" href="/support/">All teaching guides <span aria-hidden="true">&rarr;</span></a></div></aside>')


def model_bridge():
    return ('<figure class="model-bridge" aria-label="A scientific model links a real-world phenomenon with abstract science ideas">'
            '<div class="mb-node mb-phen">Real-world phenomenon</div><div class="mb-link" aria-hidden="true"></div>'
            '<div class="mb-node mb-model">Scientific model</div><div class="mb-link" aria-hidden="true"></div>'
            '<div class="mb-node mb-ideas">Abstract science ideas</div></figure>')


# ---------------- Template guide <-> stage overview ----------------
OVERVIEW = "/about-mbi/stages-of-mbi/"


def guide_link(n):
    """On the stage overview: point teachers who are planning to the worked examples."""
    return (f'<a class="guide-link s{n}" href="{stage_url(n)}"><span class="gl-k">Planning this stage?</span>'
            f'<span>See examples in the Template guide&nbsp;<span aria-hidden="true">&rarr;</span></span></a>')


def guide_top(n):
    """Top of each Template guide page: a way back to the plain-language overview."""
    return (f'<div class="guide-top s{n}"><span>New to this stage? Read the '
            f'<a href="{OVERVIEW}#stage-{n}">overview of Stage {n}</a> first, with a short video.'
            + (' Need an anchoring phenomenon? <a href="/units-phenomena/phenomena-ideas/">Browse phenomena ideas</a>.' if n == 1 else '')
            + '</span><a href="/template/mbi-template/">Download the unit template</a></div>')


# The three units the Template guide's examples come from, one per grade band.
GUIDE_UNITS = [
    ("hs", "High school", "Lyme disease", "lyme.jpg", "/assets/files/units/hs-lyme-disease.pdf",
     "Why are cases of Lyme disease increasing in the US and being experienced differently among some racial and ethnic groups?"),
    ("ms", "Middle school", "The Grand Staircase", "grand-staircase.jpg", "/assets/files/units/ms-grand-staircase.pdf",
     "Why can we see so many different rock layers, from the bottom of the Grand Canyon to the top of Bryce Canyon, and what do those layers tell us about the deep history of the Colorado Plateau?"),
    ("es", "Elementary", "Emperor penguins", "penguins.jpg", "/assets/files/units/elem-penguin-adaptations.pdf",
     "Why can emperor penguins survive a winter on the Antarctic ice when most other animals can’t?"),
]

GUIDE_UNITS_JS = r"""<script>
document.addEventListener('DOMContentLoaded', function () {
  var KEY = 'mbi-guide-grade', GRADES = ['hs', 'ms', 'es'];
  var PAT = { hs: /^\s*High School/i, ms: /^\s*Middle School/i, es: /^\s*Elementary/i };
  function gradeOf(text) { for (var g in PAT) if (PAT[g].test(text || '')) return g; return null; }
  function track(name, params) { try { if (window.gtag) gtag('event', name, params || {}); } catch (e) {} }
  // Example blocks are tagged with data-gg (hs, ms, es) when the page is built.
  var blocks = [];
  document.querySelectorAll('.prose [data-gg]').forEach(function (el) {
    blocks.push({ el: el, det: el.querySelector('details.collapse'), g: el.getAttribute('data-gg') });
  });
  var pickers = document.querySelectorAll('[data-gg-pick]');
  if (!document.querySelector('.gu-strip')) return;
  function get() { try { var v = localStorage.getItem(KEY); return GRADES.indexOf(v) > -1 ? v : 'all'; } catch (e) { return 'all'; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var NAMES = { hs: 'high school', ms: 'middle school', es: 'elementary' };
  function apply(v) {
    document.documentElement.setAttribute('data-guide-grade', v);
    blocks.forEach(function (b) {
      var hide = v !== 'all' && b.g !== v;
      b.el.classList.toggle('gg-hide', hide);
      if (b.det) {
        if (v === b.g) { if (!b.det.open) { b.det.open = true; b.det.setAttribute('data-gg-auto', ''); } }
        else if (v === 'all' && b.det.hasAttribute('data-gg-auto')) { b.det.open = false; b.det.removeAttribute('data-gg-auto'); }
      }
    });
    pickers.forEach(function (p) { p.setAttribute('aria-pressed', p.getAttribute('data-gg-pick') === v ? 'true' : 'false'); });
    document.querySelectorAll('.gu-card').forEach(function (c) { c.classList.toggle('is-on', c.getAttribute('data-g') === v); });
    var st = document.querySelector('.gu-status');
    if (st) st.textContent = v === 'all' ? 'Showing examples for all three grade bands.' : 'Showing only the ' + NAMES[v] + ' examples, opened. Your choice carries to every stage.';
  }
  pickers.forEach(function (p) {
    p.addEventListener('click', function () {
      var v = p.getAttribute('data-gg-pick'); save(v); apply(v); track('guide_grade', { grade: v });
    });
  });
  // A link (from the Word template or this page) that points at a hidden grade band's example:
  // show all three for now, without changing the saved choice.
  function hashTarget() {
    var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    return t && t.closest('.gg-hide');
  }
  apply(get());
  if (hashTarget()) apply('all');
  // Opening examples above the landing spot pushes it down the page, so go back to it.
  if (location.hash) {
    var lt = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (lt) {
      var de = document.documentElement;
      var go = function () { var sb = de.style.scrollBehavior; de.style.scrollBehavior = 'auto'; lt.scrollIntoView({ block: 'start' }); de.style.scrollBehavior = sb; };
      go(); window.addEventListener('load', function () { go(); setTimeout(go, 60); setTimeout(go, 700); }, { once: true });
    }
  }
  // Briefly highlight the part a link lands on (most visitors arrive from a heading in the Word template).
  function land() {
    var t = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!t) return;
    var sec = t.closest('section') || t;
    var gp = document.querySelector('.guide-parts'), sc = gp && (gp.className.match(/\bs[1-5]\b/) || [])[0];
    sec.classList.remove('gg-landed'); void sec.offsetWidth; sec.classList.add('gg-landed');
    if (sc && !sec.classList.contains(sc)) { sec.classList.add(sc); sec.setAttribute('data-gg-sc', sc); }
    setTimeout(function () { sec.classList.remove('gg-landed'); var c = sec.getAttribute('data-gg-sc'); if (c) { sec.classList.remove(c); sec.removeAttribute('data-gg-sc'); } }, 2600);
  }
  land();
  window.addEventListener('hashchange', function () {
    if (hashTarget()) { apply('all'); var t = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (t) t.scrollIntoView(); }
    land();
  });
  // "Check your draft" ticks are remembered in this browser only.
  document.querySelectorAll('.guide-check').forEach(function (box) {
    var k = 'mbi-check-' + box.getAttribute('data-part');
    var saved = []; try { saved = JSON.parse(localStorage.getItem(k) || '[]'); } catch (e) {}
    box.querySelectorAll('input[type=checkbox]').forEach(function (cb, i) {
      cb.checked = saved.indexOf(i) > -1;
      cb.addEventListener('change', function () {
        var on = []; box.querySelectorAll('input[type=checkbox]').forEach(function (c, j) { if (c.checked) on.push(j); });
        try { localStorage.setItem(k, JSON.stringify(on)); } catch (e) {}
        if (cb.checked) track('guide_check', { part: box.getAttribute('data-part') });
      });
    });
  });
  // The floating switch appears once the strip at the top has scrolled away.
  var strip = document.querySelector('.gu-strip'), dock = document.querySelector('.gu-dock');
  if (strip && dock && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { dock.classList.toggle('show', !es[0].isIntersecting); }).observe(strip);
  }
});
</script>"""


def guide_units(full=False):
    """The three example units, which double as the grade-band switch on Template guide pages."""
    cards = ""
    for g, band, name, img, pdf, dq in GUIDE_UNITS:
        cards += (f'<div class="gu-card" data-g="{g}">'
                  f'<button type="button" class="gu-pick" data-gg-pick="{g}" aria-pressed="false">'
                  f'<span class="gu-img"><img src="/assets/img/units/{img}" alt="" loading="lazy"></span>'
                  f'<span class="gu-body"><span class="gb {g}">{e(band)}</span>'
                  f'<span class="gu-name">{e(name)}</span>'
                  + (f'<span class="gu-dq">{e(dq)}</span>' if full else '')
                  + f'<span class="gu-cta"><span class="gu-off">Show only these examples</span><span class="gu-on">&#10003; Showing these examples</span></span></span></button>'
                  f'<a class="gu-pdf" href="{pdf}" target="_blank" rel="noopener">Full unit (PDF) <span aria-hidden="true">&#8599;</span></a>'
                  '</div>')
    head = ("Meet the example units" if full else "Examples on this page")
    lead = ("Every example in the guide comes from one of these three units, so you can follow a single unit "
            "from Stage 1 to Stage 5. Pick your grade band to see only that unit&rsquo;s examples, already opened."
            if full else
            "Each section shows how one of these three units filled it out. Pick a grade band to see only that unit&rsquo;s examples, opened.")
    dock = ('<div class="gu-dock" role="group" aria-label="Show examples for"><span class="gu-dock-k">Examples</span>'
            + "".join(f'<button type="button" data-gg-pick="{g}" aria-pressed="false">{t}</button>'
                      for g, t in (("hs", "HS"), ("ms", "MS"), ("es", "ES"), ("all", "All")))
            + '</div>') if not full else ""
    return (f'<section class="gu-strip{" gu-full" if full else ""}" aria-labelledby="gu-h">'
            f'<div class="gu-head"><h2 id="gu-h">{head}</h2><p>{lead}</p></div>'
            f'<div class="gu-cards">{cards}</div>'
            '<div class="gu-foot"><p class="gu-status" aria-live="polite"></p>'
            '<button type="button" class="gu-all" data-gg-pick="all" aria-pressed="false">Show all three</button></div>'
            f'</section>{dock}{GUIDE_UNITS_JS}')


# Template guide parts, keyed by the section anchor the Word template links to (never change these ids).
# (letter, short label, "Check your draft" items, helpful tools as (label, href)).
# The check items restate the guide's own instructions and the teaching-tool pages; Ron to review.
AI = "/template/designing-with-ai/"
GUIDE_PARTS = {
    # Stage 1
    "h.klrwkic0xfal": ("A", "Unpack the standards", [
        "I named the DCIs and sub-DCIs from the NGSS chart for my grade band.",
        "I noted the progression: what students met in the grade band before and what comes next.",
        "My summary is in my own words and says why these are core ideas.",
        "I listed the performance expectations the unit works toward."],
        [("Unpacking the standards", "/support/unpacking-the-standards/")]),
    "h.c4iuky4w1i2a": ("B", "Equity approaches", [
        "I named specific community, cultural, and individual resources my students bring.",
        "I described how students' experiences will come into the unit, not just that they will.",
        "If I added a social justice connection, it is tied to the science and to something students could do."],
        [("Equity and social justice", "/support/equity-social-justice/"),
         ("Social justice connections", "/support/social-justice-connections/"),
         ("AI prompt: find a social justice connection", AI + "#social-justice-connection"),
         ("Model with the social side (PDF)", "/assets/files/templates/mbi-model-template-social-justice.pdf")]),
    "h.nij5owl4a984": ("C", "Anchoring phenomenon", [
        "My phenomenon is one specific event, with a time and place, not a general topic.",
        "Explaining it takes several science ideas from my DCIs, not just one.",
        "There is data or evidence students can work with, firsthand or secondhand.",
        "My resources list includes sources I can share with students.",
        "My driving question is about this phenomenon, isn't easy to answer, and asks why or how."],
        [("Phenomena ideas", "/units-phenomena/phenomena-ideas/"),
         ("AI prompt: find a phenomenon", AI + "#find-a-phenomenon"),
         ("AI prompt: refine your driving question", AI + "#refine-driving-question"),
         ("Driving question makeover", "/template/driving-question-makeover/")]),
    "h.l10dfx55yk4s": ("D", "Target explanation", [
        "It explains why or how the event happened, not just what happened.",
        "It shows how the science ideas work together to cause the event.",
        "It is written at a level my students could reach by the end of the unit.",
        "It answers my driving question."],
        [("Explanation", "/support/explanation/"),
         ("AI prompt: draft a target explanation", AI + "#target-explanation")]),
    "h.rfb61oyn751k": ("E", "Example model", [
        "It shows the system boundaries, the components, and the connections between them.",
        "It shows the unseen mechanisms at work, not only what can be observed.",
        "It has labels and text boxes.",
        "It lines up with my target explanation in Part D."],
        [("Models and modeling", "/support/models-and-modeling/"),
         ("Model templates", "/support/models-and-modeling/#model-templates")]),
    "h.lq8v0akjs6yw": ("F", "Science ideas", [
        "Every science idea comes from my target explanation and example model.",
        "Each idea has at least one task, reading, video, simulation, or investigation."],
        [("Identifying science ideas", "/support/identifying-science-ideas/")]),
    # Stage 2
    "h.i1m3h8nqyxsp": ("A", "Introduce the phenomenon", [
        "My introduction leaves students curious to find out the answer.",
        "I end by posing the driving question to frame the unit."],
        [("Phenomena and driving questions", "/support/phenomena-and-driving-questions/")]),
    "h.qso6n9b6196u": ("B", "Initial hypotheses", [
        "Students share ideas and experiences with this or a related phenomenon.",
        "Students' initial hypotheses go on a public record we will come back to."],
        [("Student ideas as resources", "/support/student-ideas-as-resources/"),
         ("Public records", "/support/public-records/")]),
    "h.dcdcfm5ub3tw": ("C", "Initial models", [
        "Each group picks an initial hypothesis to model.",
        "Groups talk about what goes in the model and why.",
        "I planned a share-out so groups learn from each other's models."],
        [("Models and modeling", "/support/models-and-modeling/"),
         ("Share-out sessions", "/support/share-out-sessions/"),
         ("Model templates", "/support/models-and-modeling/#model-templates"),
         ("Models before and after", "/support/models-before-and-after/")]),
    # Stage 3
    "h.kp8aw6lfrp3i": ("A", "Task outline", [
        "Each task names its target DCIs, SEPs, and CCCs.",
        "Each task has the science ideas to reason with, a launch, the main task, and a summary table update.",
        "I planned when groups will revisit and revise their models partway through."],
        [("Purposeful tasks and lesson outlines", "/support/purposeful-tasks-and-lesson-outlines/"),
         ("Model revision planner (PDF)", "/assets/files/templates/mbi-model-revision-planner.pdf"),
         ("Revising models", "/support/models-and-modeling/#h.6zvmzxddhdll")]),
    "h.kh1t05c0i7tn": ("B", "Summary table", [
        "There is a row for every task.",
        "Each box is in full sentences, two at most.",
        "Each row says how the task helps explain the phenomenon."],
        [("Public records", "/support/public-records/")]),
    # Stage 4
    "h.s2rtqa9yt0sh": ("A", "Final models", [
        "Groups revise their models using the final tasks and the evidence they collected.",
        "We revisit the Initial Hypotheses List one last time."],
        [("Models and modeling", "/support/models-and-modeling/"),
         ("Model revision planner (PDF)", "/assets/files/templates/mbi-model-revision-planner.pdf"),
         ("Model templates", "/support/models-and-modeling/#model-templates"),
         ("Models before and after", "/support/models-before-and-after/")]),
    "h.o7gqeqfa4dgg": ("B", "Consensus discussion", [
        "Groups share and critique each other's final models.",
        "I planned how to bring the groups' explanations together into one class consensus."],
        [("Facilitating productive discussions", "/support/facilitating-productive-discussions/"),
         ("Share-out sessions", "/support/share-out-sessions/")]),
    "h.o8t8o3o0iwgx": ("C", "Gotta Have Checklist", [
        "It lists the ideas and facts a complete explanation must have.",
        "Each item is tied to evidence from the tasks.",
        "The class builds it together."],
        [("Public records", "/support/public-records/")]),
    # Stage 5
    "h.3sy3bpkt13f9": ("A", "Final explanations", [
        "Each student writes their own explanation.",
        "I planned scaffolds that point students to the Gotta Have Checklist and Summary Table."],
        [("Explanation", "/support/explanation/")]),
    "h.my7asmrhb6go": ("B", "Example explanation", [
        "It is written at the level I expect from students at the end of the unit.",
        "It builds on my target explanation with specific evidence from the tasks."],
        [("Explanation", "/support/explanation/")]),
    "h.fqqckpxe9yxj": ("C", "Peer review", [
        "Students give feedback using specific criteria.",
        "I planned how to support students in giving useful feedback."],
        [("Peer review", "/support/peer-review/")]),
    "h.ue95mmrki1sq": ("D", "Revise", [
        "Students have time to read and reflect on the feedback they got.",
        "Students revise their explanations based on it."],
        [("Peer review", "/support/peer-review/")]),
    "h.tt8znqt3jpl7": ("E", "Rubric", [
        "My rubric fits the explanation I expect (Part B).",
        "Its criteria match the ideas and evidence on the Gotta Have Checklist."],
        [("Assessing and grading MBI work", "/support/assessing-mbi/")]),
}

_GRADE_PAT = (("hs", "High School"), ("ms", "Middle School"), ("es", "Elementary"))


def _grade(text):
    for g, w in _GRADE_PAT:
        if text.lstrip().startswith(w):
            return g
    return None


def guide_enhance(body, n):
    """Template guide stage pages: tag example blocks by grade band, add the Parts jump row,
    and close each part with a 'Check your draft' box. Ids and anchors are left untouched."""
    # Tag each banded example block with its grade band.
    out, pos = [], 0
    for m in re.finditer(r'<section class="block band">', body):
        rest = body[m.end():m.end() + 400]
        s = re.match(r'\s*<details class="collapse"><summary>([^<]*)', rest) or re.match(r'\s*<h2 id="h\.[^"]*">([^<]*)', rest)
        g = _grade(s.group(1)) if s else None
        if g:
            out.append(body[pos:m.start()] + f'<section class="block band" data-gg="{g}">')
            pos = m.end()
    body = "".join(out) + body[pos:]
    # Find the parts on this page, in order.
    heads = [(body.rfind('<section', 0, m.start()), m.group(1))
             for m in re.finditer(r'<h2 id="([^"]+)"', body) if m.group(1) in GUIDE_PARTS]
    if not heads:
        return body
    # Check boxes go just before the next part (or at the end of the page).
    for i in range(len(heads) - 1, -1, -1):
        pid = heads[i][1]
        letter, short, checks, tools = GUIDE_PARTS[pid]
        end = heads[i + 1][0] if i + 1 < len(heads) else len(body)
        if i + 1 == len(heads):
            # keep the "This concludes Stage N" note after the last box
            k = body.rfind('<section class="block"', heads[i][0])
            tail = body[k:] if k > -1 and "This concludes" in body[k:] else ""
            if tail:
                end = k
        lis = "".join(f'<li><label><input type="checkbox"><span>{e(c)}</span></label></li>' for c in checks)
        tl = "".join(f'<a href="{h}"' + (' target="_blank" rel="noopener"' if h.endswith(".pdf") else '') + f'>{e(t)}</a>'
                     for t, h in tools)
        box = (f'<aside class="guide-check s{n}" data-part="{pid}" aria-label="Check your draft: Part {letter}">'
               f'<p class="gc-k">Before you move on &middot; Part {letter}</p><h3>Check your draft</h3>'
               f'<ul class="gc-list">{lis}</ul>'
               + (f'<div class="gc-tools"><span>Helpful tools</span>{tl}</div>' if tools else '')
               + '</aside>\n')
        body = body[:end] + box + body[end:]
    # Load the few guide images up front, so a link deep into the page isn't pushed down as they arrive.
    body = body.replace(' loading="lazy"', '')
    chips = "".join(f'<a href="#{pid}"><b>{GUIDE_PARTS[pid][0]}</b>{e(GUIDE_PARTS[pid][1])}</a>' for _, pid in heads)
    nav = f'<nav class="guide-parts s{n}" aria-label="Parts on this page"><span class="gp-k">Parts</span>{chips}</nav>\n'
    return nav + body


def guide_tools(n):
    """Bottom of each Template guide page: every teaching guide tagged for this stage."""
    rows = [r for r in SUPPORT if n in r[4] or not r[4]]
    lis = "".join(f'<li><a href="/support/{r[0]}/"><b>{e(r[1])}</b><span>{e(r[3])}</span></a></li>' for r in rows)
    return (f'<aside class="sup-bottom guide-tools"><div class="sup-related"><h2>Teaching guides for Stage {n}</h2>'
            f'<ul>{lis}</ul><a class="text-link" href="/support/">All teaching guides <span aria-hidden="true">&rarr;</span></a>'
            f' <a class="text-link" href="{MATERIALS}">Classroom materials <span aria-hidden="true">&rarr;</span></a>'
            '</div></aside>')


# ---------------- Presentations and workshops ----------------
# One list drives the Presentations page, the homepage strip, and the notes on the Books page.
# "end" is the last day the event should count as upcoming (YYYY-MM-DD). After that day a
# small script in templates/layout.html moves it to "Past presentations" and hides the
# homepage card and Books page note. When the program is out, fill in "when" and "room".
CONFERENCES = {
    "nsta-bos27": {
        "name": "NSTA National Conference on Science Education",
        "short": "NSTA Boston",
        "dates": "March 17&ndash;20, 2027",
        "place": "Boston, Massachusetts",
        "end": "2027-03-20",
        "url": "https://www.nsta.org/national-conference-science-education-boston-2027",
        "ics": "/assets/files/events/nsta-boston-2027.ics",
    },
}

EVENTS = [
    {
        "id": "bio", "conf": "nsta-bos27", "kind": "Book session",
        "title": "Model-Based Inquiry in Biology",
        "short": "Four high school biology units, from General Sherman to the Lampsilis mussel.",
        "desc": "A tour of the book and its four units: General Sherman, Whale Plumes, Freja&rsquo;s Skin Cancer, and the Evolution of the Lampsilis Mussel. See how each unit moves students from first ideas about an anchoring phenomenon to an explanation the class has built and tested together.",
        "cover": "/assets/img/books/cover-biology.jpg", "book": "/books-articles/#h.ybwfi7uy9ig6",
        "presenters": "Ron Gray and Todd Campbell", "teacher": "Audrey Baird", "when": "", "room": "",
    },
    {
        "id": "chem", "conf": "nsta-bos27", "kind": "Book session",
        "title": "Model-Based Inquiry in Chemistry",
        "short": "Brinicles, the Hindenburg, pteropod shells, and the Radium Girls.",
        "desc": "A tour of the book and its four units: Brinicle Formation, The Hindenburg Disaster, Pteropod Shell Composition, and The Radium Girls. See how chemistry students construct, critique, and revise models to explain what happened and why.",
        "cover": "/assets/img/books/cover-chemistry.jpg", "book": "/books-articles/#h.jw3cmvp2vtd0",
        "presenters": "Todd Campbell and Ron Gray", "teacher": "Jennifer Askew", "when": "", "room": "",
    },
    {
        "id": "ess", "conf": "nsta-bos27", "kind": "Book session",
        "title": "Model-Based Inquiry in Earth and Space Sciences",
        "short": "The newest book: worlds apart, a tsunami, a dam, and a village on the move.",
        "desc": "A first look at the newest book in the series and its four units: Worlds Apart, The Great Sumatran Tsunami of &rsquo;04, That Dam River!, and The Dislocation of the Alaskan Village of Newtok. Units span Earth&rsquo;s place in the universe, Earth&rsquo;s systems, human activity, and global climate change.",
        "cover": "/assets/img/books/cover-earth-space.jpg", "book": "/books-articles/#h.mfihyc5qe538",
        "presenters": "Ron Gray and Todd Campbell", "teacher": "Audrey Baird", "when": "", "room": "",
    },
    {
        "id": "design", "conf": "nsta-bos27", "kind": "Workshop",
        "title": "Designing Your Own MBI Unit",
        "short": "Bring a topic you teach and start planning a unit of your own.",
        "desc": "A hands-on workshop for teachers who want to build their own model-based units. Bring a topic you teach. Using the MBI unit template, you will choose an anchoring phenomenon, shape a driving question, and draft the explanation you want students to reach. You will leave with a unit plan underway and the tools to finish it.",
        "presenters": "Ron Gray and Todd Campbell", "teacher": "Audrey Baird", "when": "", "room": "",
        "extra": "Open to all conference attendees. No sign-up needed, just come.",
        "links": [("/template/mbi-template/", "Unit template"),
                  ("/units-phenomena/phenomena-ideas/", "Phenomena ideas"),
                  ("/template/designing-with-ai/", "Designing with AI")],
    },
]

SOON = "Coming soon"


def _ev_visual(e, small=False):
    if e.get("cover"):
        return f'<img src="{e["cover"]}" alt="Cover of {e["title"]}" loading="lazy">'
    if e.get("placeholder"):
        return (f'<div class="cover-placeholder"><span>Model-Based Inquiry in</span>'
                f'<b>{e["placeholder"]}</b><em>New book</em></div>')
    stripes = "".join(f'<i class="s{i}"></i>' for i in range(1, 6))
    return f'<div class="ev-workshop-art" aria-hidden="true"><span class="ev-stripes">{stripes}</span><b>Design<br>your own</b></div>'


def _ev_card(e):
    c = CONFERENCES[e["conf"]]
    when = e["when"] or SOON
    room = e["room"] or SOON
    links = []
    if e.get("book"):
        links.append(f'<a class="btn btn-ghost btn-sm" href="{e["book"]}">About the book</a>')
    for href, label in e.get("links", []):
        links.append(f'<a class="btn btn-ghost btn-sm" href="{href}">{label}</a>')
    extra = f'<p class="ev-extra">{e["extra"]}</p>' if e.get("extra") else ""
    kind_cls = "ev-kind-w" if e["kind"] == "Workshop" else ""
    return (f'<article class="ev-card" id="{e["id"]}" data-event-end="{c["end"]}">'
            f'<div class="ev-visual">{_ev_visual(e)}</div>'
            f'<div class="ev-info"><p class="ev-kind {kind_cls}">{e["kind"]}</p>'
            f'<h3>{e["title"]}</h3>'
            f'<dl class="ev-meta"><div><dt>Conference</dt><dd>{c["short"]}, {c["dates"]}</dd></div>'
            f'<div><dt>Day and time</dt><dd class="{"" if e["when"] else "ev-soon"}">{when}</dd></div>'
            f'<div><dt>Room</dt><dd class="{"" if e["room"] else "ev-soon"}">{room}</dd></div>'
            f'<div><dt>Presenters</dt><dd>{e["presenters"]}, with high school science teacher {e["teacher"]}</dd></div></dl>'
            f'<p>{e["desc"]}</p>{extra}'
            f'<div class="actions">{"".join(links)}</div></div></article>')


def events_full():
    confs = []
    for key, c in CONFERENCES.items():
        cards = "".join(_ev_card(e) for e in EVENTS if e["conf"] == key)
        confs.append(
            f'<section class="block ev-conf" data-event-end="{c["end"]}">'
            f'<div class="ev-conf-head"><div><p class="eyebrow">{c["dates"]} &middot; {c["place"]}</p>'
            f'<h2 id="{key}">{c["name"]}</h2>'
            f'<p>Three book sessions, one for each book in the series, and a hands-on workshop on designing your own units. '
            f'Session days, times, and rooms will be posted here once NSTA releases the program.</p></div>'
            f'<div class="ev-conf-actions"><a class="btn btn-primary" href="{c["ics"]}" download>Save the dates</a>'
            f'<a class="btn btn-ghost" href="{c["url"]}" target="_blank" rel="noopener">Conference site <span aria-hidden="true">&#8599;</span></a></div></div>'
            f'<div class="ev-list ev-upcoming">{cards}</div></section>')
    return ("".join(confs)
            + '<p class="ev-none" hidden>No upcoming presentations are scheduled right now. '
              'Check back soon, or <a href="/professional-learning/">bring a workshop to your school</a>.</p>'
            + '<section class="block ev-past" hidden><h2 id="past">Past presentations</h2><div class="ev-list ev-past-list"></div></section>')


def events_strip():
    c = CONFERENCES["nsta-bos27"]
    cards = "".join(
        f'<a class="evs-card{" evs-w" if e["kind"] == "Workshop" else ""}" href="/presentations/#{e["id"]}" data-event-end="{c["end"]}">'
        f'<span class="evs-kind">{e["kind"]}</span><b>{e["title"].replace("Model-Based Inquiry in ", "MBI in ")}</b>'
        f'<span class="evs-short">{e["short"]}</span></a>'
        for e in EVENTS if e["conf"] == "nsta-bos27")
    return (f'<section class="events-strip" aria-labelledby="evs-h" data-event-end="{c["end"]}"><div class="wrap">'
            f'<div class="evs-head"><div><p class="eyebrow">{c["dates"]} &middot; Boston</p>'
            f'<h2 id="evs-h">See us at NSTA Boston</h2></div>'
            f'<a class="evs-all" href="/presentations/">All the details <span aria-hidden="true">&rarr;</span></a></div>'
            f'<div class="evs-grid">{cards}</div></div></section>')


def events_line():
    c = CONFERENCES["nsta-bos27"]
    n_books = sum(1 for e in EVENTS if e["conf"] == "nsta-bos27" and e["kind"] != "Workshop")
    n_ws = sum(1 for e in EVENTS if e["conf"] == "nsta-bos27" and e["kind"] == "Workshop")
    nums = {1: "one", 2: "two", 3: "three", 4: "four"}
    what = f'{nums.get(n_books, n_books)} book sessions'
    if n_ws:
        what += f' and {"a" if n_ws == 1 else nums.get(n_ws, n_ws)} unit design workshop{"s" if n_ws > 1 else ""}'
    return (f'<aside class="events-line" data-event-end="{c["end"]}" aria-label="Upcoming presentations"><div class="wrap">'
            f'<a href="/presentations/"><span class="evl-k">{c["short"]}</span>'
            f'<span class="evl-t">See us at {c["short"]}, {c["dates"]}: {what}.</span>'
            f'<span class="evl-go">Details <span aria-hidden="true">&rarr;</span></span></a></div></aside>')


def event_note(eid):
    e = next(x for x in EVENTS if x["id"] == eid)
    c = CONFERENCES[e["conf"]]
    return (f'<p class="ev-note" data-event-end="{c["end"]}"><span class="ev-note-k">{c["short"]}</span>'
            f'Hear about this book at {c["short"]}, {c["dates"]}. '
            f'<a href="/presentations/#{eid}">Session details</a></p>')


# ---------------- Classroom materials (/classroom-materials/) ----------------
# Printables for class. Not the unit template. Each row: (pdf, docx or None, thumbnail, title, blurb, group,
# home guide slug, stages). Files live in assets/files/; thumbnails are letter-page PNGs (770 x 595 or 595 x 770).
# To add one, add a row. Each guide page lists the rows whose home is that guide.
MATERIALS = "/classroom-materials/"
TEMPLATE_GROUPS = [
    ("launch", "Launching a unit", ""),
    ("model", "Modeling", '<a href="/assets/files/templates/mbi-model-templates-all.pdf" target="_blank" rel="noopener">'
     'Blank, before/during/after, and revision planner in one PDF</a>'),
    ("investigate", "Investigating", ""),
    ("talk", "Talking and sharing ideas", ""),
    ("explain", "Explaining", ""),
    ("assess", "Peer review and assessment", ""),
]
TEMPLATES = [
    ("templates/mbi-notice-and-wonder.pdf", "templates/mbi-notice-and-wonder.docx",
     "classroom-materials/mbi-notice-and-wonder.png", "Notice and wonder",
     "One page for the first look at the anchoring phenomenon: what students notice, what they wonder, the question they most want to figure out, a first idea about why, and what it reminds them of from their own lives.",
     "launch", "phenomena-and-driving-questions", [2]),
    ("templates/mbi-what-we-bring-placemat.pdf", "templates/mbi-what-we-bring-placemat.docx",
     "classroom-materials/mbi-what-we-bring-placemat.png", "What we bring placemat",
     "For groups of four, grades 6⁠–⁠12. Each student writes what they know, have experienced, and have heard about the phenomenon in their own corner, then the group compares and writes a first “We think... because...” in the center.",
     "launch", "public-records", [2]),
    ("templates/mbi-hypothesis-builder.pdf", "templates/mbi-hypothesis-builder.docx",
     "classroom-materials/mbi-hypothesis-builder.png", "Hypothesis builder",
     "Two pages for groups, grades 6⁠–⁠12: pool ideas, draft “We think... because...”, check that it explains why and not just what, then write a final version and what would change their minds.",
     "launch", "public-records", [2]),
    ("templates/mbi-hypothesis-strips.pdf", "templates/mbi-hypothesis-strips.docx",
     "classroom-materials/mbi-hypothesis-strips.png", "Hypothesis strips",
     "Two large strips per page, one per group, for posting on the class’s Initial Hypotheses List. Each has room for “We think... because...” and what would change the group’s minds.",
     "launch", "public-records", [2]),
    ("templates/mbi-model-template-blank.pdf", "templates/mbi-model-template-blank.docx",
     "support-models-and-modeling/templates/mbi-model-template-blank.png", "Blank model",
     "One open drawing space with a key and a self-check, plus lines for the written explanation. Gives students the most freedom.",
     "model", "models-and-modeling", [2, 3, 4]),
    ("templates/mbi-model-template-before-during-after.pdf", "templates/mbi-model-template-before-during-after.docx",
     "support-models-and-modeling/templates/mbi-model-template-before-during-after.png", "Before, during, and after",
     "Three panels for three moments in time, each with space to note what is happening. Good when the phenomenon is a change.",
     "model", "models-and-modeling", [2, 3, 4]),
    ("templates/mbi-model-revision-planner.pdf", "templates/mbi-model-revision-planner.docx",
     "support-models-and-modeling/templates/mbi-model-revision-planner.png", "Model revision planner",
     "A Keep / Change / Add organizer with revision questions, for groups to use before they redraw.",
     "model", "models-and-modeling", [3, 4]),
    ("templates/mbi-model-template-social-justice.pdf", "templates/mbi-model-template-social-justice.docx",
     "support-models-and-modeling/templates/mbi-model-template-social-justice.png", "Model with the social side",
     "Two pages for units with a social justice connection: a model with space for who is affected and how, then prompts for why and what could be done.",
     "model", "social-justice-connections", [2, 3, 4]),
    ("templates/mbi-summary-table.pdf", "templates/mbi-summary-table.docx",
     "classroom-materials/mbi-summary-table.png", "Summary table",
     "A running record for the whole unit: one row per activity, with what we learned and how it helps us explain the phenomenon.",
     "investigate", "purposeful-tasks-and-lesson-outlines", [3, 4]),
    ("templates/mbi-investigation-planner.pdf", "templates/mbi-investigation-planner.docx",
     "classroom-materials/mbi-investigation-planner.png", "Investigation planner",
     "Two pages for groups designing their own test: question, prediction from the model, what to change, measure, and keep the same, steps, data table, and a teacher check.",
     "investigate", "purposeful-tasks-and-lesson-outlines", [3]),
    ("templates/mbi-reading-video-simulation-guide.pdf", "templates/mbi-reading-video-simulation-guide.docx",
     "classroom-materials/mbi-reading-video-simulation-guide.png", "Reading, video, or simulation guide",
     "One page to use with any reading, video, simulation, or data set: what it is about, one idea that matters for the phenomenon, what surprised us, and what we wonder.",
     "investigate", "purposeful-tasks-and-lesson-outlines", [3]),
    ("templates/mbi-from-data-to-evidence.pdf", "templates/mbi-from-data-to-evidence.docx",
     "classroom-materials/mbi-from-data-to-evidence.png", "From data to evidence",
     "Four steps that take students from what they observed, to the pattern, to what it means for the phenomenon, with sentence starters.",
     "investigate", "explanation", [3, 4]),
    ("templates/mbi-back-to-our-model-exit-ticket.pdf", "templates/mbi-back-to-our-model-exit-ticket.docx",
     "classroom-materials/mbi-back-to-our-model-exit-ticket.png", "Back to our model exit ticket",
     "A half-page slip (two per sheet) for the end of any activity: what we did, how it connects to our model, what to add or change, and a question we have now.",
     "investigate", "models-and-modeling", [3, 4]),
    ("templates/mbi-talk-moves-table-tent.pdf", "templates/mbi-talk-moves-table-tent.docx",
     "classroom-materials/mbi-talk-moves-table-tent.png", "Talk moves table tent",
     "A tent card for each table, folded from one landscape page. One side has moves for sharing and building on ideas; the other has moves for evidence and the model.",
     "talk", "facilitating-productive-discussions", [2, 3, 4, 5]),
    ("templates/mbi-gallery-walk-feedback.pdf", "templates/mbi-gallery-walk-feedback.docx",
     "classroom-materials/mbi-gallery-walk-feedback.png", "Gallery walk feedback",
     "A visitor sheet for leaving a strength, a question, and a suggestion with a reason on three groups' models, plus a page for the presenting group to sort its feedback and decide what to change.",
     "talk", "share-out-sessions", [2, 3, 4]),
    ("templates/mbi-know-not-sure-yet.pdf", "templates/mbi-know-not-sure-yet.docx",
     "classroom-materials/mbi-know-not-sure-yet.png", "What we know and what we’re not sure about yet",
     "A landscape public record for the class: what we know, what we’re not sure about yet, and what would help us find out, plus questions saved for later and what changed our minds. Come back to it after each task.",
     "talk", "productive-uncertainty", [2, 3, 4]),
    ("guides/what-how-why-handout.pdf", None,
     "classroom-materials/what-how-why-handout.png", "What, How, and Why handout",
     "Two pages on the three levels of explanation, with what students typically do, language cues, and an example for each.",
     "explain", "explanation", [4, 5]),
    ("guides/mbi-good-explanation-elementary.pdf", None,
     "classroom-materials/mbi-good-explanation-elementary.png", "Good explanations, grades 3⁠–⁠5",
     "One page for students with a color-coded example about a hot playground slide, plus the four parts of an explanation with sentence starters.",
     "explain", "explanation", [4, 5]),
    ("guides/mbi-good-explanation-middle.pdf", None,
     "classroom-materials/mbi-good-explanation-middle.png", "Good explanations, grades 6⁠–⁠8",
     "One page for students with a three-paragraph example about cookies baking in a hot car, using evidence from the Cookies unit's tasks.",
     "explain", "explanation", [4, 5]),
    ("guides/mbi-good-explanation-high.pdf", None,
     "classroom-materials/mbi-good-explanation-high.png", "Good explanations, grades 9⁠–⁠12",
     "Front and back for students: a five-paragraph example about bark beetles near Flagstaff, plus the four parts with sentence starters and checks.",
     "explain", "explanation", [4, 5]),
    ("guides/mbi-rubric.pdf", None,
     "classroom-materials/mbi-rubric.png", "Explanation rubric",
     "One page for scoring final evidence-based explanations on four criteria, from Not yet to Advanced, with questions students can use to check their own work. Colors match the Good explanations handouts.",
     "assess", "assessing-mbi", [5]),
    ("guides/mbi-peer-review-guide.pdf", "guides/mbi-peer-review-guide.docx",
     "support/templates/mbi-peer-review-guide.png", "Peer review guide",
     "One reviewer per sheet: four questions that match the rubric, one helpful note for each, a wrap-up page, and a short section for the author.",
     "assess", "peer-review", [5]),
]


# Spanish versions, keyed by the English PDF: (Spanish title, Spanish PDF, Spanish Word file or None, stages, blurb).
# To add one, save it as <same name>-es and add a row; the card, site search, and the /es/ page pick it up.
# The /es/ card picture is assets/img/classroom-materials/es/<English PDF name>.png (page 1 of the Spanish PDF).
SPANISH = {
    "templates/mbi-notice-and-wonder.pdf": ("Observo y me pregunto", "templates/mbi-notice-and-wonder-es.pdf", "templates/mbi-notice-and-wonder-es.docx",
        "Etapa 2", "Una página para el primer encuentro con el fenómeno: lo que cada estudiante observa, lo que se pregunta y su primera idea sobre el porqué."),
    "templates/mbi-hypothesis-builder.pdf": ("Construyamos una hipótesis", "templates/mbi-hypothesis-builder-es.pdf", "templates/mbi-hypothesis-builder-es.docx",
        "Etapa 2", "Dos páginas para grupos, grados 6 a 12: de lo que ya saben y han vivido a una hipótesis con “Creemos que... porque...”."),
    "templates/mbi-model-template-blank.pdf": ("Nuestro modelo", "templates/mbi-model-template-blank-es.pdf", "templates/mbi-model-template-blank-es.docx",
        "Etapas 2 a 4", "Espacio abierto para dibujar el modelo del grupo, con clave, lista de revisión y líneas para la explicación escrita."),
    "templates/mbi-summary-table.pdf": ("Tabla de resumen", "templates/mbi-summary-table-es.pdf", "templates/mbi-summary-table-es.docx",
        "Etapas 3 y 4", "Un registro de toda la unidad: qué hicimos, qué aprendimos y cómo nos ayuda a explicar el fenómeno."),
    "templates/mbi-talk-moves-table-tent.pdf": ("Frases para conversar", "templates/mbi-talk-moves-table-tent-es.pdf", "templates/mbi-talk-moves-table-tent-es.docx",
        "Etapas 2 a 5", "Una tarjeta para doblar y poner en cada mesa, con frases para compartir ideas y hablar de la evidencia y el modelo."),
    "guides/mbi-good-explanation-elementary.pdf": ("Explicar bien es decir por qué, grados 3–5", "guides/mbi-good-explanation-elementary-es.pdf", None,
        "Etapas 4 y 5", "Las partes de una buena explicación, con un ejemplo sobre un tobogán caliente."),
    "guides/mbi-good-explanation-middle.pdf": ("Explicar bien es decir por qué, grados 6–8", "guides/mbi-good-explanation-middle-es.pdf", None,
        "Etapas 4 y 5", "Las partes de una buena explicación, con un ejemplo sobre galletas que se hornean en un auto."),
    "guides/mbi-good-explanation-high.pdf": ("Explicar bien es decir por qué, grados 9–12", "guides/mbi-good-explanation-high-es.pdf", None,
        "Etapas 4 y 5", "Frente y reverso, con un ejemplo sobre los escarabajos descortezadores cerca de Flagstaff."),
}


def spanish_cards():
    """Every Spanish sheet as a card, for the /es/ page."""
    cards = []
    for pdf, (title, es_pdf, es_docx, stages, blurb) in SPANISH.items():
        p = f"/assets/files/{es_pdf}"
        stem = pdf.rsplit("/", 1)[1][:-4]
        links = f'<a href="{p}" target="_blank" rel="noopener" aria-label="{e(title)}, PDF">PDF</a>'
        if es_docx:
            links += f' <a href="/assets/files/{es_docx}" download aria-label="{e(title)}, Word">Word</a>'
        cards.append(
            f'<article class="tpl-card"><a class="tpl-thumb" href="{p}" target="_blank" rel="noopener">'
            f'<img src="/assets/img/classroom-materials/es/{stem}.png" alt="Vista previa: {e(title)}" loading="lazy"></a>'
            f'<div class="tpl-body"><h3>{e(title)}</h3><p>{e(blurb)}</p><p class="tpl-home">{e(stages)}</p>'
            f'<p class="tpl-links">{links}</p></div></article>')
    return f'<div class="tpl-grid tpl-small">{"".join(cards)}</div>'


def spanish_links(pdf):
    """The "Español" row on a material card, or '' when there is no Spanish version."""
    if pdf not in SPANISH:
        return ""
    title, es_pdf, es_docx = SPANISH[pdf][:3]
    links = (f'<a href="/assets/files/{es_pdf}" hreflang="es" target="_blank" rel="noopener" '
             f'aria-label="{e(title)}, PDF en español">PDF</a>')
    if es_docx:
        links += (f' <a href="/assets/files/{es_docx}" hreflang="es" download '
                  f'aria-label="{e(title)}, Word en español">Word</a>')
    return f'<p class="tpl-links tpl-es" lang="es"><span>Español</span>{links}</p>'


def spanish_guide_link(pdf):
    """Small "Español (PDF)" link under a sheet in a teaching guide's materials box."""
    if pdf not in SPANISH:
        return ""
    title, es_pdf = SPANISH[pdf][:2]
    return (f'<a class="sup-es" lang="es" hreflang="es" href="/assets/files/{es_pdf}" target="_blank" rel="noopener" '
            f'aria-label="{e(title)}, PDF en español">Español (PDF)</a>')


def templates_section(arg=""):
    """Template cards grouped by TEMPLATE_GROUPS. arg: '' or 'all' for every group (with group headings),
    or one group key (no heading, so the page can give it its own)."""
    out = []
    single = arg not in ("", "all")
    for g, gname, extra in TEMPLATE_GROUPS:
        if arg not in ("", "all") and arg != g:
            continue
        cards = []
        for pdf, docx, thumb, title, blurb, grp, home, stages in TEMPLATES:
            if grp != g:
                continue
            p = f"/assets/files/{pdf}"
            links = f'<a href="{p}" target="_blank" rel="noopener">PDF</a>'
            if docx:
                links += f' <a href="/assets/files/{docx}" download title="Editable Word file">Word</a>'
            hl = SUPPORT_LABELS.get(home, "")
            more = f'<p class="tpl-home">More in <a href="/support/{home}/">{e(hl)}</a></p>' if hl else ""
            cards.append(
                f'<article class="tpl-card"><a class="tpl-thumb" href="{p}" target="_blank" rel="noopener">'
                f'<img src="/assets/img/{thumb}" alt="Preview of the {e(title.lower())} template" loading="lazy"></a>'
                f'<div class="tpl-body"><h3>{e(title)}</h3><p>{e(blurb)}</p>'
                f'<div class="tpl-stages">{stage_dots(stages)}</div>{more}'
                f'<p class="tpl-links">{links}</p>{spanish_links(pdf)}</div></article>')
        note = f'<p class="tpl-all">{extra}</p>' if extra else ""
        head = "" if single else f'<h3 class="tpl-group-h">{gname}</h3>'
        out.append(f'{head}<div class="tpl-grid tpl-small">{"".join(cards)}</div>{note}')
    return "".join(out)


# ---------------- Classroom posters (24 x 36 in PDFs in assets/files/posters/) ----------------
POSTERS = [
    ("good-model", "A good model shows what you can&#8217;t see",
     "An example model of cookies baking in a hot car, with six numbered parts of a good model: system, parts, connections, hidden causes, science ideas, and evidence."),
    ("good-explanation", "A good explanation answers why",
     "The What, How, and Why levels as a staircase, with sentence starters, and a why explanation marked up as story, science ideas, and evidence."),
    ("modeling-toolbox", "How do we draw our model?",
     "Six drawing tools with examples: arrows, zoom-in windows, before/during/after panels, labels, a key, and a system boundary."),
    ("models-never-finished", "Models are never finished",
     "First, revised, and final example models, with what made the group change each one. Revising is how science works."),
]


def posters(arg=""):
    """Poster cards. arg: 'all' or a comma list of poster slugs, e.g. <!--mbi:posters good-model,modeling-toolbox-->."""
    want = [p[0] for p in POSTERS] if arg in ("", "all") else [a.strip() for a in arg.split(",")]
    by = {p[0]: p for p in POSTERS}
    cards = []
    for slug in want:
        _, title, blurb = by[slug]
        pdf = f"/assets/files/posters/mbi-poster-{slug}.pdf"
        cards.append(
            f'<article class="tpl-card poster-card"><a class="tpl-thumb" href="{pdf}" target="_blank" rel="noopener">'
            f'<img src="/assets/img/posters/mbi-poster-{slug}.jpg" alt="Preview of the poster: {title}" loading="lazy" width="480" height="720"></a>'
            f'<div class="tpl-body"><h3>{title}</h3><p>{blurb}</p>'
            f'<p class="tpl-links"><a href="{pdf}" target="_blank" rel="noopener">Download PDF</a></p></div></article>')
    one = " poster-one" if len(cards) == 1 else ""
    return (f'<div class="tpl-grid poster-grid{one}">' + "".join(cards) + "</div>"
            '<p class="poster-print">Print at 24 x 36 in or 12 x 18 in (same shape). For other sizes, choose &#8220;fit to page.&#8221; '
            'All four posters use the same phenomenon, cookies baking in a hot car, so they work as a set. '
            'The models on them are examples drawn for the posters, not student work.</p>')


# ---------------- Inquiries, prices, and email updates (Dec 17, 2026) ----------------
# Google Form that receives inquiries and update sign-ups. Until "action" is filled in,
# the inquiry form opens a pre-filled email to contact@ and the updates box is hidden.
# To connect: paste the form's formResponse URL into "action" and each question's entry ID
# (from the form's "Get pre-filled link") into "entries".
GFORM = {
    # "MBI request" form in Ron's Google account (editor: docs.google.com/forms/d/13_dqE9rRsjSpDVbzZkrYC0CCVyroaRLEOeIaFnQebP0/edit);
    # responses go to the "MBI request (Responses)" sheet. Question titles must stay as they are.
    "action": "https://docs.google.com/forms/d/e/1FAIpQLSdpTHOIdrrfJPKG_qIudL0kbDCRbbhcNXUgnC5qgXdzn47OPQ/formResponse",
    "entries": {
        "type": "entry.1368192618",
        "name": "entry.770643524",
        "email": "entry.1365722198",
        "role": "entry.257403509",
        "org": "entry.1320259351",
        "state": "entry.1413032114",
        "interest": "entry.1056354342",
        "grades": "entry.1332840002",
        "size": "entry.956716633",
        "timeline": "entry.718193839",
        "funding": "entry.1841431067",
        "call": "entry.159780933",
        "times": "entry.1473732030",
        "updates": "entry.454688816",
        "message": "entry.283790674",
    },
}

# Kit (newsletter) sign-up form "Newsletter site" in the Model-Based Inquiry Kit account. Kit sends a confirmation email.
KIT_FORM = "https://app.kit.com/forms/10350063/subscriptions"

# Starting prices shown on the site (from the CSTL MBI cost sheet). Up to 15 participants, one facilitator.
PRICES = [
    ("Half-day workshop", "$2,000"),
    ("One-day workshop", "$4,000"),
    ("Two-day workshop", "$6,500"),
    ("Three-day workshop", "$9,000"),
    ("Five-day summer institute", "$14,125"),
    ("Coaching or technical assistance, half day", "$1,200"),
    ("Coaching or technical assistance, full day", "$1,700"),
]


def price_table():
    rows = "".join(f'<tr><td>{e(a)}</td><td><b>{e(b)}</b></td></tr>' for a, b in PRICES)
    return ('<div class="pr-wrap"><table class="pr-table"><thead><tr><th>Service</th><th>Starting at</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>'
            '<ul class="pr-notes"><li>Prices are for up to 15 participants with one facilitator, and include planning time and workshop materials.</li>'
            '<li>Groups of 16 to 30 add a second facilitator. For more than 30, we&rsquo;ll quote your group.</li>'
            '<li>Travel for in-person work is quoted separately. MBI books are $65 each if you&rsquo;d like them for participants.</li></ul></div>')


def doing_business():
    return ('<aside class="biz-box" aria-label="Doing business with us"><h3>Easy to buy from</h3><ul>'
            '<li>We accept <b>purchase orders</b>.</li>'
            '<li>We can provide a <b>W-9</b>.</li>'
            '<li>We take <b>credit card or online payment</b>.</li>'
            '<li>We send a <b>written proposal and quote</b>, and can describe the work for a board presentation or a '
            '<a href="/funding/">funding application</a>.</li></ul></aside>')


def _gf_attrs():
    ent = GFORM["entries"]
    return f'data-action="{e(GFORM["action"])}" ' + " ".join(f'data-e-{k}="{e(v)}"' for k, v in ent.items())


def contact_form():
    def opts(vals):
        return "".join(f'<option>{e(v)}</option>' for v in vals)
    def checks(name, vals):
        return "".join(f'<label class="ct-check"><input type="checkbox" name="{name}" value="{e(v)}"> {e(v)}</label>' for v in vals)
    return f'''<form class="ct-form" id="ct-form" novalidate {_gf_attrs()} data-kit="{e(KIT_FORM)}">
<input type="hidden" name="type" value="Inquiry">
<fieldset><legend>About you</legend>
<div class="ct-grid">
<label><span>Name <span class="ct-req">*</span></span><input name="name" autocomplete="name" required></label>
<label><span>Email <span class="ct-req">*</span></span><input name="email" type="email" autocomplete="email" required></label>
<label>Your role<select name="role"><option value="">Choose one</option>{opts(["Teacher", "Instructional coach", "Principal or school leader", "District leader or science coordinator", "Teacher educator", "Other"])}</select></label>
<label><span>School, district, or organization <span class="ct-req">*</span></span><input name="org" autocomplete="organization" required></label>
<label>State or country<input name="state"></label>
</div></fieldset>
<fieldset><legend>What you&rsquo;re interested in</legend>
<div class="ct-checks">{checks("interest", ["Workshop", "Coaching or technical assistance", "School or district partnership", "Conference session or keynote", "Something else"])}</div>
</fieldset>
<fieldset><legend>Your group</legend>
<div class="ct-checks ct-inline"><span class="ct-k">Grades</span>{checks("grades", ["K–5", "6–8", "9–12", "College or preservice"])}</div>
<div class="ct-grid">
<label>Number of teachers<select name="size"><option value="">Choose one</option>{opts(["1–15", "16–30", "31–60", "More than 60", "Not sure yet"])}</select></label>
<label>Timeline<select name="timeline"><option value="">Choose one</option>{opts(["This school year", "Summer", "Next school year", "Just exploring"])}</select></label>
<label>Funding<select name="funding"><option value="">Choose one</option>{opts(["We have a budget", "We're looking for funding", "Not sure yet"])}</select></label>
</div></fieldset>
<fieldset><legend>Anything else?</legend>
<label class="ct-wide">Goals, questions, or dates we should know about<textarea name="message" rows="4"></textarea></label>
<label class="ct-check"><input type="checkbox" name="call" value="Yes"> I&rsquo;d like a 20-minute call</label>
<label class="ct-wide ct-times" hidden>Days and times that usually work for you (with your time zone)<input name="times" placeholder="e.g. Tuesday or Thursday afternoons, Central time"></label>
<label class="ct-check"><input type="checkbox" name="updates" value="Yes"> Send me occasional MBI updates by email</label>
</fieldset>
<div aria-hidden="true" style="position:absolute;left:-9999px;width:240px"><label>Leave this blank<input name="ct_extra" tabindex="-1" autocomplete="off"></label><label><input type="checkbox" name="ct_extra2" value="Yes" tabindex="-1" autocomplete="off"> Leave this unchecked</label></div>
<p class="ct-error" role="alert" hidden></p>
<div class="actions"><button class="btn btn-primary" type="submit">Send request</button></div>
<p class="ct-fine">We use your information only to reply and, if you ask, to send updates. See <a href="/privacy/">Privacy</a>.</p>
</form>
<div class="ct-done" hidden tabindex="-1"></div>
<script>
(function () {{
  var f = document.getElementById('ct-form'); if (!f) return;
  var done = f.nextElementSibling, err = f.querySelector('.ct-error');
  var call = f.querySelector('[name=call]'), times = f.querySelector('.ct-times');
  call.addEventListener('change', function () {{ times.hidden = !call.checked; }});
  var t = new URLSearchParams(location.search).get('type');
  var pre = {{workshop: 'Workshop', coaching: 'Coaching or technical assistance', partnership: 'School or district partnership', speaking: 'Conference session or keynote'}}[t];
  if (pre) f.querySelectorAll('[name=interest]').forEach(function (c) {{ if (c.value === pre) c.checked = true; }});
  function val(n) {{
    var els = f.querySelectorAll('[name=' + n + ']');
    if (els.length > 1 || (els[0] && els[0].type === 'checkbox')) return [].filter.call(els, function (x) {{ return x.checked; }}).map(function (x) {{ return x.value; }}).join(', ');
    return els[0] ? els[0].value.trim() : '';
  }}
  var LABELS = [['name','Name'],['email','Email'],['role','Role'],['org','School, district, or organization'],['state','State or country'],['interest','Interested in'],['grades','Grades'],['size','Number of teachers'],['timeline','Timeline'],['funding','Funding'],['call','Would like a call'],['times','Good times for a call'],['updates','Send updates'],['message','Message']];
  /* Spam filter (Dec 23, 2026). Flags: hidden fields filled in, sent within 5 seconds of loading, random-letter
     answers in two or more fields, or a Gmail address broken up with many dots. Flagged requests are not sent to
     Google or Kit; the visitor is asked to email instead, so a real person is never silently dropped. */
  var opened = Date.now();
  function scrambled(v) {{ return v.length >= 12 && !/\\s/.test(v) && (v.match(/[a-z][A-Z]/g) || []).length >= 3; }}
  function looksLikeSpam() {{
    if (val('ct_extra') || val('ct_extra2') || Date.now() - opened < 5000) return true;
    if (['name','org','message'].filter(function (n) {{ return scrambled(val(n)); }}).length >= 2) return true;
    var m = val('email').split('@');
    return /^(gmail|googlemail)\\.com$/i.test(m[1]) && m[0].split('.').length > 5;
  }}
  f.addEventListener('submit', function (ev) {{
    ev.preventDefault(); err.hidden = true;
    var miss = ['name','email','org'].filter(function (n) {{ return !val(n); }});
    if (miss.length || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(val('email'))) {{
      err.textContent = 'Please add your name, a valid email, and your school, district, or organization.'; err.hidden = false; return;
    }}
    if (looksLikeSpam()) {{
      err.innerHTML = 'We couldn&rsquo;t send this from the form. Please email us at <a href="mailto:contact@modelbasedinquiry.com">contact@modelbasedinquiry.com</a> and we&rsquo;ll reply within two business days.'; err.hidden = false; return;
    }}
    var action = f.dataset.action;
    if (val('updates') && f.dataset.kit) {{ var kf = new FormData(); kf.append('email_address', val('email')); kf.append('fields[first_name]', val('name').split(' ')[0]); fetch(f.dataset.kit, {{ method: 'POST', mode: 'no-cors', body: kf }}).catch(function () {{}}); }}
    try {{ if (window.gtag) gtag('event', 'generate_lead', {{ lead_type: val('interest') || 'general', method: action ? 'form' : 'email' }}); }} catch (e) {{}}
    if (action) {{
      var fd = new FormData();
      LABELS.concat([['type','']]).forEach(function (p) {{ var id = f.dataset['e' + p[0].charAt(0).toUpperCase() + p[0].slice(1)]; if (id) fd.append(id, val(p[0])); }});
      fetch(action, {{ method: 'POST', mode: 'no-cors', body: fd }}).then(show, show);
    }} else {{
      var body = LABELS.map(function (p) {{ var v = val(p[0]); return v ? p[1] + ': ' + v : ''; }}).filter(Boolean).join('\\n');
      var subj = 'MBI request: ' + (val('interest') || 'information') + ' (' + val('org') + ')';
      location.href = 'mailto:contact@modelbasedinquiry.com?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
      show(true);
    }}
  }});
  function show(viaEmail) {{
    done.innerHTML = viaEmail === true
      ? '<h3>Almost done: check your email app</h3><p>Your request should be open in a new email to contact@modelbasedinquiry.com. Press send there, and we&rsquo;ll reply within two business days. If nothing opened, email us at <a href="mailto:contact@modelbasedinquiry.com">contact@modelbasedinquiry.com</a>.</p>'
      : '<h3>Thanks! We got your request.</h3><p>We&rsquo;ll reply within two business days. If you asked for a call, we&rsquo;ll suggest a few times by email.' + (val('updates') ? ' To start getting MBI updates, check your inbox and click the link to confirm.' : '') + '</p>';
    f.hidden = true; done.hidden = false; done.focus();
  }}
}})();
</script>'''


def updates_box():
    """Email sign-up. Shown only once GFORM is connected."""
    if not KIT_FORM:
        return ""
    return f'''<aside class="up-box" aria-label="Email updates"><div><h3>Get MBI updates</h3><p>A monthly email with a phenomenon to try, a classroom tip, what&rsquo;s new on the site, and upcoming workshops.</p></div>
<form class="up-form" novalidate data-kit="{e(KIT_FORM)}"><label class="sr-only" for="up-email">Email</label>
<input id="up-email" name="email" type="email" autocomplete="email" placeholder="Your email" required>
<button class="btn btn-primary" type="submit">Sign up</button><p class="up-msg" role="status"></p></form>
<p class="up-fine">Monthly, on the first Wednesday. Unsubscribe anytime. <a href="/privacy/">Privacy</a></p></aside>'''
