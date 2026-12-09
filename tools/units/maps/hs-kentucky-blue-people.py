NOT = 'Not included in the original unit.'
ST = 'The Summary Table is updated during this lesson (see the Summary Table step in the lesson plan above).'
U = dict(
  slug='hs-kentucky-blue-people', version='3',
  adapted='Originally written on an earlier MBI template with day-by-day lesson plans; moved to the version 4.1 template in December 2026.',
  title='Kentucky Blue People', footer='The Blue People of Kentucky',
  byline='Samantha Salvador and Todd Campbell (adapted from QUeST-LC resources)',
  focusLine='High School Biology  ·  HS-LS3 Heredity',
  glance=dict(
    authors=['Samantha Salvador, Todd Campbell (unit adapted from [QUeST-LC resources](http://questlc.org/life-science.html))'],
    title='Kentucky Blue People', focus='High School Biology', grade='Grades 9-12',
    length='About 10 class days (the unit is planned as Days 1 to 10).',
    pes='HS-LS3-1, HS-LS3-2',
    phenomenon='!For more than a century, members of the Fugate family of Troublesome Creek, Kentucky, were born with blue skin. Only some family members were affected, and the trait showed up again in Benjy Stacy, born in 1975.',
    dq='L53-55', justice='Not included in this unit.'),
  s1=dict(
    A1=['**LS3.A Inheritance of Traits**', 'L12-15'], A2=dict(prev='L108-112', target='L113-117', next='Not given in the original unit (high school is the last grade band).'),
    A3='L25', A4='L28-31',
    Bacc='!Each lesson plan names its student supports: a pre-made list of guiding and back-pocket questions, discussion and modeling norms, chart paper for group work, worksheets, and videos. The unit plans for students who need support with modeling and with regulating discussion, and the Day 8 activity has a back-up plan for students who don’t know their family history.',
    Bid='!Geneticists and physicians like Dr. Madison Cawein, who identified the cause of the Fugate family’s blue skin, and the Fugate family members themselves. Students also act as geneticists when they model the inheritance of their own traits.',
    B1='!Students model their own monohybrid traits (eye or hair color) on Day 8, which brings their families into the science. Invite students to share family resemblances they notice, and treat family stories as evidence the class can reason with. Be ready for students who don’t know their family history, as the original unit notes, and avoid stereotypes about Appalachian communities when discussing the Fugates’ isolation.',
    B2=NOT,
    C1='L34-38', C2='L40-45', C3='L53-55', D='L58-59', E='L62',
    F=[
      dict(letter='A', idea='L64-71', task='L89-92'),
      dict(letter='B', idea='L72-78', task='L94-102'),
      dict(letter='C', idea='L79-86', task='L103-106'),
    ]),
  s2=dict(A='L127-135', B='L137-138', C='L139-145'),
  s3=dict(tasks=[
    dict(num=1, title='Review of Protein Synthesis & Relating to Driving Question', days='2', intro='L159-164', main='L166-167', summary=ST,
         extra=[('Student supports', 'L168-174'), ('Materials and resources', 'L175-179')], dci='!LS3.A', sep='!Asking questions; Developing and using models', ccc='!Cause and effect; Structure and function'),
    dict(num=2, title='Introduction to Meiosis: Stages of Meiosis', days='3', intro='L181-188', main='L190-191', summary=NOT,
         extra=[('Student supports', 'L192-196'), ('Materials and resources', 'L197-201')], dci='!LS3.B', sep='!Developing and using models', ccc='!Systems and system models'),
    dict(num=3, title='Meiosis continued: Haploid/Diploid & Crossing Over/Independent Assortment', days='4', intro='L203-210', main='L212-213', summary=ST,
         extra=[('Student supports', 'L214-222'), ('Materials and resources', 'L223-228')], dci='!LS3.B', sep='!Developing and using models', ccc='!Cause and effect'),
    dict(num=4, title='Comparing Mitosis and Meiosis', days='5', intro='L230-237', main='L239', summary=NOT,
         extra=[('Student supports', 'L240-244'), ('Materials and resources', 'L245-247')], dci='!LS3.B, LS1.B', sep='!Developing and using models; Obtaining, evaluating, and communicating information', ccc='!Patterns'),
    dict(num=5, title='Introduction to Genetics & Gregor Mendel', days='6', intro='L249-255', main='L257-258', summary=ST,
         extra=[('Student supports', 'L259-264'), ('Materials and resources', 'L265-269')], dci='!LS3.A, LS3.B', sep='!Analyzing and interpreting data; Using mathematics and computational thinking', ccc='!Patterns'),
    dict(num=6, title='Recessive vs. Dominant Investigation', days='7', intro='L271-276', main='L278-279', summary=ST,
         extra=[('Student supports', 'L280-282'), ('Materials and resources', 'L283-286')], dci='!LS3.B', sep='!Planning and carrying out investigations', ccc='!Patterns'),
    dict(num=7, title='Punnett Squares: Modeling Their Own Monohybrid Genes (Eye or Hair Color)', days='8', intro='L288-295', main='L297-298', summary=ST,
         extra=[('Student supports', 'L299-300'), ('Materials and resources', 'L301-304')], dci='!LS3.A, LS3.B', sep='!Developing and using models; Using mathematics and computational thinking', ccc='!Cause and effect'),
  ], summary='T306 T310', summary_imgs={0: 'L307', 1: 'L308', 2: 'L309', 4: 'L311'},
     note='The original unit does not include a separate mid-unit model revision; groups revise their initial models on Day 8 (Task 7).'),
  s4=dict(A='L320-330', B='The class discussion and model sharing is part of the Day 9 to 10 lesson plan in Part A.', C='The class revises the Gotta Have List at the start of the Day 9 to 10 lesson plan in Part A.'),
  s5=dict(A='The evidence-based explanation is written at home after Days 9 to 10 (last row of the lesson plan in Stage 4, Part A).', B='L347-348',
    C='!Before final explanations are turned in, students trade drafts with a partner and check them against the Gotta Have List. Reviewers mark which ideas (protein synthesis, meiosis, recessive inheritance, Punnett square probabilities) are present, point to one claim that needs evidence from a task, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have List before turning in the final explanation.',
    E='L351'),
  extras=dict(
    s1=[('What the Framework says about the core ideas', 'L20-21'), ('Crosscutting concepts that orient students to the phenomenon', 'L48-50')],
    s4=[('Student supports and materials (Days 9 to 10)', 'L331-336')],
    s5=[('Formative assessment', 'L340-344')]),
)

U['s3']['mid_insert'] = dict(after=4, days='After Task 4 (part of a class period)', topics='protein synthesis, mutations, and meiosis', note='Using sticky notes in three colors (add, change, remove), groups revise their initial models to show how a mutation in a gene could change a protein, and how meiosis passes that gene from parents to children.')
