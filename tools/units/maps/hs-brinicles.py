NOT = 'Not included in the original unit.'
SUM = 'Not listed separately in the original unit; see the discussion step in the lesson plan above. The draft Summary Table is in Part B.'
U = dict(
  slug='hs-brinicles', version='3',
  adapted='Originally written on an earlier MBI template with day-by-day lesson plans; moved to the version 4.1 template in December 2026.',
  title='Formation of Brinicles', footer='Brinicles', byline='Taryn Wisniewski and Todd Campbell',
  focusLine='High School Chemistry  ·  PS1.A and ESS2.C',
  glance=dict(
    authors='Taryn Wisniewski, Todd Campbell', title='Formation of Brinicles', focus='High School Chemistry', grade='Grades 9-12',
    length='About 10 class days (the unit is planned as Days 1 to 10).',
    pes='HS-PS1-3',
    phenomenon='!Under the sea ice near the poles, scientists have filmed “brinicles”: hollow tubes of ice that grow downward from the ice through the water, sometimes all the way to the seafloor, freezing the animals they touch.',
    dq='L60', justice='Not included in this unit.'),
  s1=dict(
    A1=['**PS1.A: Structure and Properties of Matter**', 'L11', '**ESS2.C: The Roles of Water in Earth’s Surface Properties**', 'L13'],
    A2=dict(prev='L86-87', target='L89-90', next='L91'), A3='L24-31', A4='L34',
    Bacc='!The unit plans for students who need support with the mole and with algebra: concentration stations offer several levels of support, and every lesson pairs short direct instruction with demonstrations, PhET simulations, videos, and visual aids. Discussion and modeling norms are reviewed on Day 1.',
    Bid='!Ocean and polar scientists who filmed and studied brinicles, and the chemists who published the original research on how they form. Students design and carry out their own freezing point depression investigation, acting as chemists themselves.',
    B1='!Students connect the phenomenon to everyday experiences with salt and ice: salting icy roads and sidewalks, making ice cream, or freezing water at home. Invite students to share how their families deal with ice and snow, or what they know about oceans and sea life, and use those examples when building the Gotta Have List.',
    B2=NOT,
    C1='L38-41', C2='L43-51', C3='L60', D='L63-64', E='L67',
    F=[
      dict(letter='A', idea='L69', task='L74-75'),
      dict(letter='B', idea='L70', task='L77-79'),
      dict(letter='C', idea='L71', task='L81-83'),
    ]),
  s2=dict(A='L102-110', B='L112', C='L113-120'),
  s3=dict(tasks=[
    dict(num=1, title='Phase Changes (some review)', days='2', intro='L133-138', main='L140-141', summary=SUM,
         extra=[('Student supports', 'L142-143'), ('Materials and resources', 'L144-147')], dci='!PS1.A', sep='!Analyzing and interpreting data', ccc='!Energy and matter'),
    dict(num=2, title='Solubility and Concentration', days='3-4', intro='L149-155', main='L157-160', summary=SUM,
         extra=[('Student supports', 'L161-166'), ('Materials and resources', 'L167-175')], dci='!PS1.A', sep='!Using mathematics and computational thinking; Developing and using models', ccc='!Structure and function'),
    dict(num=3, title='Density of Solutions', days='5-6', intro='L177-182', main='L184-186', summary=SUM,
         extra=[('Student supports', 'L187-189'), ('Materials and resources', 'L190-193')], dci='!PS1.A, ESS2.C', sep='!Planning and carrying out investigations', ccc='!Cause and effect'),
    dict(num=4, title='Colligative Properties of Solutions: Freezing Point Depression', days='7-9', intro='L195-200', main='L202-204', summary=SUM,
         extra=[('Student supports', 'L205-207'), ('Materials and resources', 'L208-212')], dci='!PS1.A', sep='!Planning and carrying out investigations; Engaging in argument from evidence', ccc='!Cause and effect; Energy and matter'),
  ], summary='T214 T215', summary_imgs={7: 'L216'},
     note='The original unit has no separate mid-unit model revision; groups revisit their initial models with sticky notes at the start of Task 3.'),
  s4=dict(A='L227-235', B='The class discussion and model sharing is part of the Day 10 lesson plan in Part A.', C='The class revises the Gotta Have List at the start of the Day 10 lesson plan in Part A.'),
  s5=dict(A='The final evidence-based explanation is written at home after Day 10 (last row of the lesson plan in Stage 4, Part A).', B='L252-254',
    C='!Students trade drafts with a partner and check them against the Gotta Have List. Reviewers mark which ideas (ice crystal structure, salt concentration, density, freezing point depression) are present, point to one claim that needs evidence from a task, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise using the Summary Table and Gotta Have List before turning in the final explanation.',
    E='L257'),
  extras=dict(
    s1=[('What the Framework says about the core ideas', 'L18-20'), ('Crosscutting concepts that orient students to the phenomenon', 'L54-57')],
    s4=[('Student supports and materials (Day 10)', 'L236-242')],
    s5=[('Formative assessment', 'L245-249'), ('Appendix 1: Freezing Point Depression Lab', 'L258-273')]),
)

U['s3']['mid_insert'] = dict(after=2, days='After Task 2 (part of a class period)', topics='phase changes, solubility, and concentration', note='Using sticky notes in three colors (add, change, remove), groups revise their initial models to show what happens to the salt when seawater freezes and how salty the water just under the ice becomes.')
