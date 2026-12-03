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
        raise ValueError(f"Unknown component: {name}")
    return re.sub(r"<!--mbi:([\w-]+)(\s[^>]*?)?-->", rep, text)
