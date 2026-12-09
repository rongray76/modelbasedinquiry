NOT = 'Not included in the original unit.'
U = dict(
  slug='ms-polar-bear', version='2.2',
  title='The Ecology of Polar Bears', footer='Polar bears in peril', byline='Amanda Sibley and Ron Gray',
  focusLine='Middle School Life Science  ·  MS-LS2 Ecosystems',
  glance=dict(
    authors='Amanda Sibley, Ron Gray', title='The Ecology of Polar Bears', focus='Middle School Life Science', grade='Grades 6-8',
    length='About 14 class days (the unit is planned as Days 1 to 14).',
    pes='MS-LS2-1, MS-LS2-2, MS-LS2-3, MS-LS2-4, MS-LS2-5',
    phenomenon='!In December 2017, a video of an emaciated polar bear searching for food on land with no sea ice went viral, seen by millions of people online. Why is this polar bear starving?',
    dq='L62', justice='Not included in this unit.'),
  s1=dict(
    A1='L11-20', A2=dict(prev='L83', target='L84', next='L85'), A3='L36', A4='L28-32',
    Bacc='!Students work with a partner or small group for nearly every task (observations, graphing, the bead simulation), the class draws each cycle together on the board before students model it on their own, and sentence stems support arguing and writing.',
    Bid='!Arctic researchers and wildlife biologists who track polar bears and sea ice, the photographers and filmmakers who documented the starving bear, and Arctic Indigenous communities who live alongside polar bears and see the changes firsthand.',
    B1='!Students start from something many have seen: a video that went viral online. Before the science, they talk about what it means for something to go viral and what they noticed. The water cycle review asks what students remember from earlier grades, and students argue toward consensus using their own words and sentence stems. Where possible, invite students to share animals, places, or weather changes from their own communities that connect to a warming climate.',
    B2=NOT,
    C1='L43', C2='L45-49', C3='L62', D='L65-68', E='L71',
    F=[
      dict(letter='A', idea='Sea ice', task='Graph and explain sea ice changes\nExtrapolate data to make a hypothesis of the levels of future sea ice'),
      dict(letter='B', idea='Predator/prey relationships and their adaptations', task='Black footed ferret simulation\nClass discussion of polar bear/seal'),
      dict(letter='C', idea='Food chain/webs', task='Chesapeake Bay chain and web study\nPolar bear food web'),
      dict(letter='D', idea='Climate change', task='Creation of greenhouse model\nFocus on feedback loop'),
    ]),
  s2=dict(A='L91-100', B='L101-106', C='L107-110'),
  s3=dict(tasks=[
    dict(num=1, head=118, intro='L119-120', main='L121-129', summary='L130-131', dci='!LS2.B', sep='!Developing and using models', ccc='!Systems and system models'),
    dict(num=2, head=132, intro='L133', main='L134-139', summary='L140', dci='!LS2.B', sep='!Developing and using models', ccc='!Energy and matter'),
    dict(num=3, head=141, intro='L142', main='L143-147', summary='L148', dci='!LS2.B', sep='!Developing and using models', ccc='!Patterns'),
    dict(num=4, head=149, intro='L150-151', main='L152-158', summary='L159', dci='!LS2.A, LS2.C', sep='!Analyzing and interpreting data; Developing and using models', ccc='!Stability and change'),
    dict(mid=True, head=160, hyp=NOT, models='L161-162', extra=[('Adding to the summary table', 'L163')]),
    dict(num=5, head=164, intro='L165-166', main='L167-170', summary='L171', dci='!LS2.C', sep='!Analyzing and interpreting data; Using mathematics and computational thinking', ccc='!Patterns'),
    dict(num=6, head=172, intro='L173', main='L174-179', summary='L180', dci='!LS2.A', sep='!Developing and using models', ccc='!Cause and effect'),
    dict(num=7, head=181, intro='L182-184', main='L185-186', summary='L187', dci='!LS2.C', sep='!Developing and using models', ccc='!Cause and effect; Stability and change'),
  ], summary='T189'),
  s4=dict(A='L199', B='L200', C='L202-203'),
  s5=dict(A='L204-207', B='L215-218',
    C='!Pair students to read each other’s draft explanations against the Gotta Have Checklist. Each reviewer marks which checklist ideas are present, circles one claim that needs more evidence from a task (for example, the sea ice graphs or the bead simulation), and writes one question for the author.',
    D='!Students reread their reviewer’s marks and question, choose at least two changes to make, and revise using the Summary Table and Gotta Have Checklist. Before turning it in, they note which change they made and why.',
    E='L221'),
  extras=dict(
    s1=[('What the Framework says about the core idea', 'L25'), ('Big idea of the unit', 'L39'), ('Crosscutting concepts that orient students to the phenomenon', 'L52-59')],
    s3=[('How students will test their models', 'L192')],
    s5=[('Formative assessment', 'L212')]),
)

U['s3']['hyp_topics'] = 'the water, carbon, and nitrogen cycles and food webs'
