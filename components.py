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
    <!--mbi:guide-link 3-->           "Planning this stage?" link from the stage overview to the Template guide
build.py expands the markers when it builds each page.
"""
import html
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
    "assessing-mbi": "Assessing MBI", "explanation": "Explanation",
    "identifying-science-ideas": "Identifying science ideas", "models-and-modeling": "Models and modeling",
    "peer-review": "Peer review", "phenomena-and-driving-questions": "Phenomena and driving questions",
    "public-records": "Public records", "purposeful-tasks-and-lesson-outlines": "Purposeful tasks and lesson outlines",
    "unpacking-the-standards": "Unpacking the standards", "share-out-sessions": "Share-out sessions",
    "student-ideas-as-resources": "Student ideas as resources",
    "facilitating-productive-discussions": "Facilitating productive discussions",
    "equity-social-justice": "Equity and social justice",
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
        if name == "grade-legend":
            return grade_legend()
        if name == "support-hub":
            return support_hub()
        if name == "model-bridge":
            return model_bridge()
        if name == "guide-link":
            return guide_link(int(arg))
        raise ValueError(f"Unknown component: {name}")
    return re.sub(r"<!--mbi:([\w-]+)(\s[^>]*?)?-->", rep, text)


# ---------------- Teaching tools (the /support/ pages) ----------------
# (slug, title, group, one-line description, stages that use it)
SUPPORT = [
    ("unpacking-the-standards", "Unpacking the Standards", "plan", "Clarify what students need to know and be able to do.", [1]),
    ("identifying-science-ideas", "Identifying Science Ideas", "plan", "Focus your unit on the key disciplinary ideas students need.", [1]),
    ("phenomena-and-driving-questions", "Phenomena and Driving Questions", "plan", "Select a compelling phenomenon and craft a driving question.", [1]),
    ("purposeful-tasks-and-lesson-outlines", "Purposeful Tasks and Lesson Outlines", "plan", "Sequence tasks so students build and revise ideas over time.", [3]),
    ("assessing-mbi", "Assessing MBI", "plan", "Approaches to formative and summative assessment, with a rubric.", [5]),
    ("equity-social-justice", "Equity and Social Justice", "plan", "Design for inclusive, justice-oriented learning throughout a unit.", [1, 2, 3, 4, 5]),
    ("models-and-modeling", "Models and Modeling", "teach", "Introduce and support student modeling from first draft to final model.", [1, 2, 4]),
    ("explanation", "Explanation", "teach", "Guide students in constructing evidence-based explanations.", [1, 5]),
    ("public-records", "Public Records", "teach", "Make student thinking visible to support collective knowledge-building.", [2, 3, 4]),
    ("facilitating-productive-discussions", "Facilitating Productive Discussions", "teach", "Talk moves and discussion types for sensemaking and consensus.", [2, 3, 4]),
    ("share-out-sessions", "Share-Out Sessions", "teach", "Ways for groups to share models and learn from each other.", [2, 4]),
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


def support_bottom(slug):
    row = support_info(slug)
    if not row:
        return ""
    _, title, grp, _, stages = row
    def score(r):
        return (len(set(r[4]) & set(stages)) + (1 if r[2] == grp else 0))
    rel = sorted((r for r in SUPPORT if r[0] != slug), key=lambda r: -score(r))[:3]
    rel_html = "".join(f'<li><a href="/support/{r[0]}/"><b>{e(r[1])}</b><span>{e(r[3])}</span></a></li>' for r in rel)
    st = ""
    if stages:
        chips = "".join(f'<a class="flow-pill s{n}" href="{stage_url(n)}"><b>{n}</b> {e(STAGES[n][0])}</a>' for n in stages)
        st = f'<div class="sup-where"><h2>Where this shows up</h2><p>The Template guide points to this tool at these stages.</p><div class="sup-where-chips">{chips}</div></div>'
    return (f'<aside class="sup-bottom">{st}<div class="sup-related"><h2>Related tools</h2><ul>{rel_html}</ul>'
            f'<a class="text-link" href="/support/">All teaching tools <span aria-hidden="true">&rarr;</span></a></div></aside>')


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


def guide_tools(n):
    """Bottom of each Template guide page: every teaching tool tagged for this stage."""
    rows = [r for r in SUPPORT if n in r[4] or not r[4]]
    lis = "".join(f'<li><a href="/support/{r[0]}/"><b>{e(r[1])}</b><span>{e(r[3])}</span></a></li>' for r in rows)
    return (f'<aside class="sup-bottom guide-tools"><div class="sup-related"><h2>Teaching tools for Stage {n}</h2>'
            f'<ul>{lis}</ul><a class="text-link" href="/support/">All teaching tools <span aria-hidden="true">&rarr;</span></a>'
            '</div></aside>')
