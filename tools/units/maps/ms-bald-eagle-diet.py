NOT = 'Not included in the original unit.'
U = dict(
  slug='ms-bald-eagle-diet', version='2.2',
  title='Sea Otter Populations and Bald Eagle Diets', footer='Bald eagles and sea otters', byline='Allison Davidson and Ron Gray',
  focusLine='Middle School Life Science  ·  MS-LS2 Ecosystems',
  glance=dict(
    authors='Allison Davidson, Ron Gray', title='Sea Otter Populations and Bald Eagle Diets', focus='Middle School Life Science', grade='Grades 6-8',
    length='About 10 class days (the unit is planned as Days 1 to 10).',
    pes='MS-LS2-1, MS-LS2-2',
    phenomenon='!In the Aleutian Islands of Alaska in the 1990s, sea otter populations crashed and kelp forests disappeared. At the same time, bald eagles there switched from eating mostly fish to eating other seabirds, and they raised more young.',
    dq='L51-52', justice='Not included in this unit.'),
  s1=dict(
    A1='L12-16', A2=dict(prev='L76', target='L77', next='L78'), A3='L29', A4='L24-25',
    Bacc='!Students work in small groups throughout. The string modeling game puts every student in the role of an organism, the poster research and gallery walk let groups share what they found in several ways, and the Gizmo simulation lets students test ideas about predators and prey at their own pace.',
    Bid='!Marine ecologists who studied the Aleutian sea otter decline, wildlife biologists who track bald eagles, and Unangan (Aleut) communities whose lives and knowledge are tied to the islands’ sea otters, kelp, and fisheries.',
    B1='!The unit opens by asking what experiences students already have with sea otters and bald eagles. Invite students to share local food chains they know from fishing, hunting, gardening, or wildlife near home, and use those as examples next to the Aleutian ecosystem when building food webs.',
    B2=NOT,
    C1='L36', C2='L38-42', C3='L51-52', D='L55-58', E='L61-62',
    F=[
      dict(letter='A', idea='Keystone species', task='Keystone species reading passage\nOtters keystone species video (Monterey Bay)'),
      dict(letter='B', idea='Food chains and food webs', task='Food chains and food webs modeling with string activity\nFood Chain Gizmo'),
      dict(letter='C', idea='Predator/prey interactions', task='Food Chain Gizmo'),
      dict(letter='D', idea='Feeding strategies', task='Aleutian Island animal research'),
      dict(letter='E', idea='Energy and trophic levels', task='Energy and trophic levels lab'),
    ]),
  s2=dict(A='L84-92', B='L93-95', C='L96-101'),
  s3=dict(tasks=[
    dict(num=1, head=109, intro='L110', main='L111-113', summary='L114', dci='!LS2.A', sep='!Obtaining, evaluating, and communicating information', ccc='!Patterns'),
    dict(num=2, head=115, intro='L116', main='L117-120', summary='L121', dci='!LS2.A', sep='!Developing and using models', ccc='!Patterns'),
    dict(num=3, head=122, intro='L123', main='L124-125', summary='L126', dci='!LS2.A', sep='!Planning and carrying out investigations; Analyzing and interpreting data', ccc='!Cause and effect'),
    dict(mid=True, head=127, hyp=NOT, models='L128-129', extra=[('Adding to the summary table', 'L130')]),
    dict(num=4, head=131, intro='L132', main='L133-135', summary='L136', dci='!LS2.A', sep='!Obtaining, evaluating, and communicating information', ccc='!Cause and effect'),
    dict(num=5, head=137, intro='L138', main='L139', summary='L140', dci='!LS2.A (and LS2.B, energy flow)', sep='!Planning and carrying out investigations', ccc='!Energy and matter'),
  ], summary='T142 T143'),
  s4=dict(A='L153', B='L154', C='L156-157'),
  s5=dict(A='L158-161', B='L170-173',
    C='!Students exchange drafts with a partner and check them against the Gotta Have Checklist. Reviewers mark which checklist ideas are present, point to one claim that needs evidence from a task (for example, the Gizmo data or the energy lab), and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have Checklist before turning in the final explanation.',
    E='L176'),
  extras=dict(
    s1=[('What the Framework says about the core idea', 'L21'), ('Big idea of the unit', 'L32'), ('Crosscutting concepts that orient students to the phenomenon', 'L45-48')],
    s3=[('How students will test their models', 'L146')],
    s5=[('Formative assessment', 'L166-167')]),
)

U['s3']['hyp_topics'] = 'feeding strategies, food webs, and predator and prey populations'
