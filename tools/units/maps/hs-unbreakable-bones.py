NOT = 'Not included in the original unit.'
ST = 'The class revisits the Summary Table and models at the end of this lesson (see the lesson plan above).'
U = dict(
  slug='hs-unbreakable-bones', version='3',
  adapted='Originally written on an earlier MBI template with day-by-day lesson plans; moved to the version 4.1 template in December 2026.',
  title='Unbreakable Bones as a Superpower', footer='Unbreakable bones', byline='Mackenzie Mace',
  focusLine='High School Biology  ·  HS-LS3 Heredity',
  glance=dict(
    authors='Mackenzie Mace', title='Unbreakable Bones as a Superpower', focus='High School Biology', grade='Grades 9-12',
    length='About 7 class days (the unit refers to Days 1 to 7).',
    pes='HS-LS3-1, HS-LS3-2',
    phenomenon='!A man named John walked away unharmed from a deadly car crash, and X-rays showed his bones were eight times denser than normal. Years later, surgeons could not drive screws into the hip of a man named Bob, whose bones were just as dense. The two men turned out to be related.',
    dq='L50', justice='Not included in this unit.'),
  s1=dict(
    A1='L12-18', A2=dict(prev='L72-81', target='L83-86', next='L88'), A3='L29', A4='L32-33',
    Bacc='!The unit uses hands-on models (Pop Beads, protein sentences, mutation cut-outs, Create a Baby) and guided interactive notes, with fact sheets and discussion sheets to get groups started. Discussion and modeling norms are reviewed on Day 1 for students who need support.',
    Bid='!The doctors and geneticists who traced John’s and Bob’s dense bones to a mutation in the LRP5 gene, and researchers who study bone density. Students take on the role of geneticists when they build DNA models and create babies from inherited traits.',
    B1='!The unit hooks students with a “superpower” story and invites them to bring in what they know about heroes, injuries, and family traits. Let students share (only if they choose) traits that run in their own families, and use those alongside John and Bob’s family as examples of inheritance.',
    B2=NOT,
    C1='L37', C2='L39-41', C3='L50', D='L53', E='L56',
    F=[
      dict(letter='A', idea='L58', task='L64'),
      dict(letter='B', idea='L59', task='L66'),
      dict(letter='C', idea='L60', task='L68'),
      dict(letter='D', idea='L61', task='L70'),
    ]),
  s2=dict(A='L95-102', B='L104-105', C='L106-113'),
  s3=dict(tasks=[
    dict(num=1, title='Investigating the Structure and Function of DNA', days='2', intro='L129-133', main='L135-136', summary=NOT,
         extra=[('Student supports', 'L137-140'), ('Materials and resources', 'L141-144')], dci='!LS1.A, LS3.A', sep='!Developing and using models', ccc='!Structure and function'),
    dict(num=2, title='Investigating Protein Synthesis', days='3', intro='L146-149', main='L151-152', summary=ST,
         extra=[('Student supports', 'L153-156'), ('Materials and resources', 'L157-161')], dci='!LS1.A, LS3.A', sep='!Developing and using models', ccc='!Cause and effect; Structure and function'),
    dict(num=3, title='Investigating Mutations', days='!4 (labeled Day 3 in the original unit)', intro=NOT, main='L167-168', summary=NOT,
         extra=[('Student supports', 'L169-171'), ('Materials and resources', 'L172-176')], dci='!LS3.B', sep='!Constructing explanations (CER)', ccc='!Cause and effect'),
    dict(num=4, title='Investigating Gene Expression and Meiosis: Create a Baby Activity', days='!5 (labeled Day 3 in the original unit)', intro='L178-182', main='L183-184', summary=NOT,
         extra=[('Student supports', 'L185-187'), ('Materials and resources', 'L188-191')], dci='!LS3.A, LS3.B', sep='!Developing and using models', ccc='!Patterns; Cause and effect'),
  ], summary='T193 T195', summary_imgs={0: 'L194', 2: 'L196', 3: 'L197', 4: 'L198'}, summary_add={4: ('learned', 'L199')},
     note='The original unit does not include a separate mid-unit model revision.'),
  s4=dict(A='L205-213', B='The class discussion and model sharing is the last step of the Day 7 lesson plan in Part A.', C='The class revises the Gotta Have List at the start of the Day 7 lesson plan in Part A.'),
  s5=dict(
    A='!After the final model revision, each student writes an individual evidence-based explanation using the Gotta Have List, the Summary Table, and their group’s final model. A sentence stem such as “We learned ______ when we ______, which showed that ______” helps students tie each claim to a task.',
    B='L228-230',
    C='!Students trade drafts with a partner and check them against the Gotta Have List. Reviewers mark which ideas (DNA and proteins, mutations, inheritance through meiosis) are present, point to one claim that needs evidence from a task, and write one question for the author.',
    D='!Students read their feedback, choose at least two changes, and revise before turning in the final explanation.',
    E='L233'),
  extras=dict(
    s1=[('What the Framework says about the core ideas', 'L23-25'), ('Crosscutting concepts that orient students to the phenomenon', 'L44-47')],
    s4=[('Student supports and materials (Day 7)', 'L214-217')],
    s5=[('Formative assessment', 'L221-225')]),
)

U['s3']['mid_insert'] = dict(after=2, days='After Task 2 (part of a class period)', topics='DNA structure and protein synthesis', note='Using sticky notes in three colors (add, change, remove), groups revise their initial models to show how John’s and Bob’s DNA could lead to a protein that makes their bones denser.')
