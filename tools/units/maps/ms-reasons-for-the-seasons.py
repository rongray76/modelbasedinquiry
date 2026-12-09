NOT = 'Not included in the original unit.'
U = dict(
  slug='ms-reasons-for-the-seasons', version='2.2',
  title='The Reason for the Seasons', footer='Christmas in two seasons', byline='Nathanael Barker, Josh Carmen, Lindsey Barron, and Ron Gray',
  focusLine='Middle School Earth and Space Science  ·  ESS1.B Earth and the Solar System',
  glance=dict(
    authors='Nathanael Barker, Josh Carmen, Lindsey Barron, Ron Gray', title='The Reason for the Seasons', focus='Middle School Earth and Space Science', grade='Grades 6-8',
    length='About 8 class days: Stage 2 on Day 1, Stage 3 tasks on Days 2 to 6, then two final days for Stages 4 and 5.',
    pes='MS-ESS1-1',
    phenomenon='!On December 25, 2016, the high temperature was 24°F in Flagstaff, Arizona, and 82°F in Sydney, Australia, where people in Santa suits went surfing. Why are the two cities in different seasons on the same day?',
    dq='L47', justice='Not included in this unit.'),
  s1=dict(
    A1='L11-12', A2=dict(prev='L78-79', target='L80', next='L81'), A3='L24', A4='L20',
    Bacc='!Students first draw their own ideas about how Earth moves, then use globes, flashlights and graph paper, and a class simulation, so everyone has a physical way into the ideas. Groups share hypotheses with the reminder that there is no wrong answer.',
    Bid='!Astronomers and climate scientists who study Earth’s orbit and tilt, and the many cultures that have tracked solstices and equinoxes for thousands of years (the unit’s historical solstices and equinoxes activity), including Indigenous sites in the Southwest.',
    B1='!The unit starts from students’ own experience of Flagstaff winters and invites students who have family or friends in the Southern Hemisphere, or who have lived elsewhere, to share how holidays and seasons line up there. The solstice and equinox activity can include how students’ own families and cultures mark the turning of the seasons.',
    B2=NOT,
    C1='L31', C2='L33-37', C3='L47', D='L50-55', E='L58',
    F=[
      dict(letter='A', idea='L60', task='L68'),
      dict(letter='B', idea='L61', task='Graphing of temperatures activity'),
      dict(letter='C', idea='L62', task='Graph paper and flashlight activity\nPaper angle and temperature activity'),
      dict(letter='D', idea='L63', task='L73'),
      dict(letter='E', idea='L64', task='L75'),
      dict(letter='F', idea='L65', task='[Tilt simulation](http://highered.mheducation.com/sites/007299181x/student_view0/chapter2/seasons_interactive.html) activity'),
    ]),
  s2=dict(A='L87-96', B='L97-101', C='L102-107'),
  s3=dict(tasks=[
    dict(num=1, head=115, intro='L116', main='L117-118', summary='L119-120', dci='!ESS1.B', sep='!Developing and using models', ccc='!Patterns'),
    dict(num=2, head=121, intro='L122', main='L123-129', summary='L130', dci='!ESS1.B', sep='!Analyzing and interpreting data', ccc='!Patterns; Cause and effect'),
    dict(mid=True, head=131, hyp=NOT, models='L132-133', extra=[('Adding to the summary table', 'L134')]),
    dict(num=3, head=135, intro='L136-139', main='L140', summary='L141', dci='!ESS1.B', sep='!Developing and using models', ccc='!Energy and matter; Scale, proportion, and quantity'),
    dict(num=4, head=142, intro='L143', main='L144-147', summary='L148', dci='!ESS1.B', sep='!Developing and using models', ccc='!Systems and system models'),
  ], summary='T150', summary_add={3: [('learned', 'These patterns are marked by solstices and equinoxes.'), ('helps', 'receives less direct solar energy causing the region to be cool.')]}),
  s4=dict(A='L161', B='L162', C='L164-165'),
  s5=dict(A='L166-169', B='L177-182',
    C='!Students trade drafts with a partner and check them against the Gotta Have Checklist. Reviewers mark which ideas (tilt, angle of incidence, distance is not the cause, opposite hemispheres) are present, point to one claim that needs evidence from a task, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have Checklist before turning in the final explanation.',
    E='L184'),
  extras=dict(
    s1=[('What the Framework says about the core idea', 'L17'), ('Big idea of the unit', 'L27'), ('Crosscutting concepts that orient students to the phenomenon', 'L40-44')],
    s3=[('How students will test their models', 'L154')],
    s5=[('Formative assessment', 'L174')]),
)

U['s3']['hyp_topics'] = 'how Earth moves and whether distance from the sun explains the seasons'
