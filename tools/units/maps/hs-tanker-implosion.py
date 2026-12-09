NOT = 'Not included in the original unit.'
U = dict(
  slug='hs-tanker-implosion', version='2.2',
  title='The Tanker Implosion', footer='The imploding tanker car', byline='Emily Huff and Ron Gray',
  focusLine='High School Chemistry  ·  PS1.A Structure and Properties of Matter',
  glance=dict(
    authors='Emily Huff, Ron Gray', title='The Tanker Implosion', focus='High School Chemistry', grade='Grades 9-12',
    length='About 9 class days (the unit is planned as Days 1 to 9).',
    pes='HS-PS1-3',
    phenomenon='!Workers steam-cleaned the inside of a railroad tanker car, sealed all its valves, and went home for the night. When they came back the next morning, the steel tanker had collapsed inward.',
    dq='L43', justice='Not included in this unit.'),
  s1=dict(
    A1=['**PS1.A: Structure and Properties of Matter**', 'L12'], A2=dict(prev='L77-78', target='L79', next='Not given in the original unit (high school is the last grade band).'), A3='L24', A4='L20',
    Bacc='!Students work in the same groups of three to four for the whole unit. Each lab pairs hands-on data collection (syringes, pressure sensors, thermometers) with graphing and molecular models, and demonstrations and simulations give extra ways to see what the gas molecules are doing.',
    Bid='!Chemists and chemical engineers, railroad and industrial safety workers who clean and seal tanker cars, and the MythBusters team who recreated the tanker crush. Students also act as experimenters collecting their own pressure data.',
    B1='!The unit opens by asking what students already know about how gas molecules move, then has them predict what will happen before the video. Invite students to share everyday experiences that connect to pressure and temperature, such as cooking, crushed water bottles on a cold night or in the mountains, car tires, or work family members do with steam and pressure.',
    B2=NOT,
    C1='L31', C2='L33-36', C3='L43', D='L46-57', E='L60-61',
    F=[
      dict(letter='A', idea='L63', task='L69'),
      dict(letter='B', idea='L64', task='L71'),
      dict(letter='C', idea='L65', task='L73'),
      dict(letter='D', idea='L66', task='L75'),
    ]),
  s2=dict(A='L90-100', B='L85-89 L101-110', C='L111-119'),
  s3=dict(tasks=[
    dict(num=1, head=127, intro='L128', main='L129-130', summary='L131', dci='!PS1.A', sep='!Planning and carrying out investigations; Analyzing and interpreting data', ccc='!Patterns'),
    dict(num=2, head=132, intro='L133', main='L134-135', summary='L136', dci='!PS1.A', sep='!Planning and carrying out investigations; Analyzing and interpreting data', ccc='!Patterns'),
    dict(mid=True, head=137, hyp=NOT, models='L138-139', extra=[('Adding to the summary table', 'L140')]),
    dict(num=3, head=141, intro='L142', main='L143-144', summary='L145', dci='!PS1.A', sep='!Analyzing and interpreting data; Using mathematics and computational thinking', ccc='!Patterns; Energy and matter'),
    dict(num=4, head=146, intro='L147', main='L148', summary=NOT, dci='!PS1.A', sep='!Developing and using models', ccc='!Structure and function'),
    dict(num=5, head=149, intro='L150', main='L151', summary=NOT, extra=[('Possible demonstrations', 'L153-157'), ('Possible simulations', 'L159-162')],
         dci='!PS1.A', sep='!Analyzing and interpreting data', ccc='!Energy and matter; Cause and effect'),
  ], summary='T164 T165'),
  s4=dict(A='L176', B='L177', C='L179-180'),
  s5=dict(A='L181-184', B='L195-207',
    C='!Students trade drafts with a partner and check them against the Gotta Have Checklist. Reviewers mark which ideas (molecular motion, pressure and temperature, condensation and moles of gas, outside air pressure) are present, point to one claim that needs evidence from a lab, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have Checklist before turning in the final explanation.',
    E='L209'),
  extras=dict(
    s1=[('What the Framework says about the core idea', 'L17'), ('Big idea of the unit', 'L27'), ('Crosscutting concepts that orient students to the phenomenon', 'L39-40')],
    s3=[('How students will test their models', 'L168-170')],
    s5=[('Formative assessment', 'L189-192')]),
)

U['s3']['hyp_topics'] = 'how pressure changes with volume and with the amount of gas'
