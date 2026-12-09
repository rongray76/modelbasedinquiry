NOT = 'Not included in the original unit.'
U = dict(
  slug='ms-bark-beetle-climate-change', version='2.2',
  title='Bark Beetles and Climate Change', footer='Bark beetles', byline='Tia Raught, Stephanie Rains, and Ron Gray',
  focusLine='Middle School Earth Science  ·  ESS3.D Global Climate Change',
  glance=dict(
    authors='Tia Raught, Stephanie Rains, Ron Gray', title='Bark Beetles and Climate Change', focus='Middle School Earth Science', grade='Grades 6-8',
    length='About 10 class days (the unit is planned as Days 1 to 10).',
    pes='MS-ESS3-5',
    phenomenon='!Bark beetles are a native, natural part of western pine forests, but in recent decades beetle outbreaks have killed pine trees across the western United States, including forests near Flagstaff, at much higher rates than before.',
    dq='L49', justice='Not included in this unit.'),
  s1=dict(
    A1=['**ESS3.D: Global Climate Change**', 'L12'], A2=dict(prev='L71', target='L72', next='L73'), A3='L24', A4='L20',
    Bacc='!Videos with short, timed clips, pictures, and a class PowerPoint introduce the phenomenon before any reading. Groups use a guided worksheet with the PhET simulation, draw trees on sticky notes, play the Trees vs. Beetles game, and graph data together, so students can show understanding in several ways.',
    Bid='!Forest ecologists and entomologists who study bark beetle outbreaks, U.S. Forest Service scientists in the Rocky Mountain region, the historical scientist Alexander von Humboldt (and the researchers who repeated his Chimborazo study), and local forest workers, firefighters, and tribal forestry programs who manage these forests.',
    B1='!The unit opens by asking which forests and national parks students have visited and why forests matter to them, and the life zones task starts from the drive between Phoenix and Flagstaff. Invite students to share family knowledge of local forests, wood gathering, hunting, or fire, and include how Indigenous communities of the region have cared for these forests.',
    B2=NOT,
    C1='L31', C2='L33-37', C3='L49', D='L52-56', E='L59',
    F=[
      dict(letter='A', idea='CO2, greenhouse gas, how humans contribute', task='Brief powerpoint and discussion about greenhouse gases\nPhet Greenhouse Gas simulation [https://phet.colorado.edu/en/simulation/greenhouse](https://phet.colorado.edu/en/simulation/greenhouse)\nGuided worksheet'),
      dict(letter='B', idea='Increased temperature, less severe winters; Less precipitation, more droughts', task='Show as consequence of Science Idea A'),
      dict(letter='C', idea='Bark beetles change in life cycle due to higher temperatures', task='Bark beetle outbreak game [https://www.windows2universe.org/teacher_resources/bark_beetle_outbreaks_game.pdf](https://www.windows2universe.org/teacher_resources/bark_beetle_outbreaks_game.pdf)'),
      dict(letter='D', idea='L64', task='Humboldt mapping life zones'),
    ]),
  s2=dict(A='L79-97', B='L98-102', C='L103-109'),
  s3=dict(tasks=[
    dict(num=1, head=117, intro='L118-121', main='L122-124', summary=NOT, dci='!ESS3.D', sep='!Asking questions', ccc='!Cause and effect'),
    dict(num=2, head=125, intro='L126-127', main='L128-131', summary='L132-133', dci='!ESS3.D', sep='!Developing and using models (simulation)', ccc='!Cause and effect; Systems and system models'),
    dict(num=3, head=134, intro='L135-139', main='L140-141', summary=NOT, dci='!ESS3.D', sep='!Analyzing and interpreting data', ccc='!Patterns'),
    dict(num=4, head=142, intro='L143-149', main='L150-155', summary='L156', dci='!ESS3.D (and LS2.C)', sep='!Analyzing and interpreting data', ccc='!Stability and change'),
    dict(mid=True, head=157, hyp=NOT, models='L158-159', extra=[('Adding to the summary table', 'L160')]),
    dict(num=5, head=161, intro='L162', main='L163-166', summary='L167', dci='!LS2.C, ESS3.D', sep='!Developing and using models', ccc='!Cause and effect'),
    dict(num=6, head=168, intro='L169', main='L170-178', summary='L179', dci='!ESS3.D', sep='!Analyzing and interpreting data', ccc='!Patterns; Cause and effect'),
  ], summary='T181'),
  s4=dict(A='L191', B='L192', C='L194-195'),
  s5=dict(A='L196-199', B='L207-211',
    C='!Students trade drafts with a partner and check them against the Gotta Have Checklist. Reviewers mark which ideas (greenhouse gases, warmer winters and drought, weaker tree defenses, beetle life cycle, shifting life zones) are present, point to one claim that needs evidence from a task, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have Checklist before turning in the final explanation.',
    E='L213'),
  extras=dict(
    s1=[('What the Framework says about the core idea', 'L17'), ('Big idea of the unit', 'L27'), ('Crosscutting concepts that orient students to the phenomenon', 'L40-46')],
    s3=[('How students will test their models', 'L184')],
    s5=[('Formative assessment', 'L204')]),
)

U['s3']['hyp_topics'] = 'greenhouse gases, carbon dioxide data, and life zones'
