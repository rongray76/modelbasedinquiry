// Builds the revised MBI Unit Development Template (full version), v4.1 mockup.
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, ExternalHyperlink, InternalHyperlink, Bookmark,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, AlignmentType,
  HeadingLevel, ImageRun, Header, Footer, PageNumber, TabStopType, HeightRule,
  VerticalAlign, LevelFormat, PageBreak,
} = require('docx');

const SITE = 'https://www.modelbasedinquiry.com';
const G = {
  1: SITE + '/template/stage-descriptions/planning-for-engagement-with-important-science-ideas',
  2: SITE + '/template/stage-descriptions/eliciting-ideas-about-the-phenomenon',
  3: SITE + '/template/stage-descriptions/negotiating-ideas-and-evidence-through-tasks',
  4: SITE + '/template/stage-descriptions/building-consensus',
  5: SITE + '/template/stage-descriptions/establishing-credibility',
};
const L = {
  dciMatrix: 'https://www.nextgenscience.org/sites/default/files/Handout%2004%20-%20NSTA%20DCIs%20Matrix.pdf',
  pes: 'https://www.nextgenscience.org/sites/default/files/AllTopic.pdf',
  sep: 'https://www.nextgenscience.org/sites/default/files/resource/files/Appendix%20F%20%20Science%20and%20Engineering%20Practices%20in%20the%20NGSS%20-%20FINAL%20060513.pdf',
  ccc: 'https://www.nextgenscience.org/sites/default/files/resource/files/Appendix%20G%20-%20Crosscutting%20Concepts%20FINAL%20edited%204.10.13.pdf',
  equity: SITE + '/support/equity-social-justice',
  // new links (additions only)
  sjc: SITE + '/support/social-justice-connections',
  phen: SITE + '/units-phenomena/phenomena-ideas',
  phenJustice: SITE + '/units-phenomena/phenomena-ideas?focus=justice',
  ai: SITE + '/template/designing-with-ai',
  dq: SITE + '/template/driving-question-makeover',
  unpack: SITE + '/support/unpacking-the-standards',
  ideas: SITE + '/support/identifying-science-ideas',
  explanation: SITE + '/support/explanation',
  models: SITE + '/support/models-and-modeling',
  modelTemplates: SITE + '/support/models-and-modeling#model-templates',
  phenDQ: SITE + '/support/phenomena-and-driving-questions',
  records: SITE + '/support/public-records',
  studentIdeas: SITE + '/support/student-ideas-as-resources',
  shareOut: SITE + '/support/share-out-sessions',
  tasks: SITE + '/support/purposeful-tasks-and-lesson-outlines',
  discussions: SITE + '/support/facilitating-productive-discussions',
  peer: SITE + '/support/peer-review',
  assess: SITE + '/support/assessing-mbi',
};

// Stage colors from the site logo, plus a darker tone for readable text and a light tint for boxes.
const S = {
  1: { c: '0B6FC2', dark: '0B6FC2', tint: 'EAF3FB', line: 'B9D6EF', band: 'FFFFFF', name: 'Planning for Engagement with Important Science Ideas' },
  2: { c: 'D81159', dark: 'B30E4A', tint: 'FCEDF2', line: 'F2B6CB', band: 'FFFFFF', name: 'Eliciting Ideas about the Phenomenon' },
  3: { c: '9F7CE5', dark: '6A4BBF', tint: 'F3EFFC', line: 'D5C8F4', band: 'FFFFFF', name: 'Negotiating Ideas and Evidence through Tasks' },
  4: { c: 'FFB100', dark: '8A5D00', tint: 'FFF6E0', line: 'FFDF94', band: '1D2330', name: 'Building Consensus' },
  5: { c: '49BA78', dark: '23794A', tint: 'EBF7F0', line: 'B5E2C7', band: 'FFFFFF', name: 'Establishing Credibility' },
};
const INK = '1D2330', SOFT = '5A6272', BODY = 'Public Sans', DISPLAY = 'Fraunces';
const W = 9360; // content width in DXA (6.5 in)

// ---------- text helpers ----------
// segs: string | {b} | {i} | {link, t} | {soft}
function runs(segs, base = {}) {
  if (typeof segs === 'string') segs = [segs];
  return segs.map(s => {
    if (typeof s === 'string') return new TextRun({ text: s, ...base });
    if (s.link) return new ExternalHyperlink({ link: s.link, children: [new TextRun({ text: s.t, style: 'Hyperlink', ...base, ...(s.b ? { bold: true } : {}) })] });
    if (s.b) return new TextRun({ text: s.b, bold: true, ...base });
    if (s.i) return new TextRun({ text: s.i, italics: true, ...base });
    if (s.soft) return new TextRun({ text: s.soft, color: SOFT, ...base });
    throw new Error('bad seg');
  });
}
const P = (segs, opts = {}) => new Paragraph({ children: runs(segs, opts.run || {}), spacing: { after: 120 }, ...opts.para });
const spacer = (pt = 6) => new Paragraph({ spacing: { before: 0, after: pt * 20 }, children: [] });

// The thing the teacher writes in response to: set off with a stage-colored bar.
function prompt(n, segs, hint) {
  const ch = runs(segs, { bold: true });
  if (hint) ch.push(new TextRun({ text: '  ' + hint, italics: true, color: SOFT, bold: false, size: 18 }));
  return new Paragraph({
    children: ch, keepNext: true, spacing: { before: 60, after: 80 },
    indent: { left: 160 },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color: S[n].c, space: 8 } },
  });
}

const noBorders = { top: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, bottom: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, left: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, right: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' } };
const thin = c => ({ style: BorderStyle.SINGLE, size: 4, color: c });
const boxBorders = c => ({ top: thin(c), bottom: thin(c), left: thin(c), right: thin(c), insideHorizontal: thin(c), insideVertical: thin(c) });
const cellMargins = { top: 100, bottom: 100, left: 140, right: 140 };

// Answer box: one shaded cell that grows as you type.
function box(n, inches = 0.8) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    borders: boxBorders(S[n].line),
    rows: [new TableRow({ cantSplit: inches <= 3, height: { value: Math.round(inches * 1440), rule: HeightRule.ATLEAST }, children: [
      new TableCell({ width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ children: [] })] }),
    ] })],
  });
}

// Label column + answer column.
function fields(n, rows, labelW = 2500, minH = 0.45) {
  const fw = W - labelW;
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [labelW, fw],
    borders: boxBorders(S[n].line),
    rows: rows.map(([label, sub, h]) => new TableRow({ cantSplit: true, height: { value: Math.round((h || minH) * 1440), rule: HeightRule.ATLEAST }, children: [
      new TableCell({ width: { size: labelW, type: WidthType.DXA }, margins: cellMargins, verticalAlign: VerticalAlign.TOP, children: [
        new Paragraph({ spacing: { after: 20 }, children: runs(label, { bold: true }) }),
        ...(sub ? [new Paragraph({ spacing: { after: 0 }, children: runs(sub, { size: 16, color: SOFT, italics: true }) })] : []),
      ] }),
      new TableCell({ width: { size: fw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ children: [] })] }),
    ] })),
  });
}

// ---------- headings ----------
function stageHeading(n) {
  const s = S[n];
  const band = (top, bottom) => ({
    shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' },
    border: { top: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 0 }, bottom: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 0 }, left: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 6 }, right: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 6 } },
  });
  return [
    new Paragraph({ pageBreakBefore: true, keepNext: true, spacing: { before: 0, after: 0, line: 240, lineRule: 'auto' }, ...band(),
      children: [new Bookmark({ id: 'stage' + n, children: [new TextRun({ text: `STAGE ${n}`, bold: true, size: 18, color: s.band, characterSpacing: 30 })] })] }),
    new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 0, after: 240, line: 240, lineRule: 'auto' }, ...band(),
      children: [new ExternalHyperlink({ link: G[n], children: [new TextRun({ text: s.name, font: DISPLAY, bold: true, size: 34, color: s.band })] })] }),
  ];
}
function partHeading(n, letter, title, anchor, sub) {
  const ch = [new ExternalHyperlink({ link: G[n] + '#' + anchor, children: [
    new TextRun({ text: `Part ${letter}: `, font: DISPLAY, bold: true, color: S[n].dark, size: 26 }),
    new TextRun({ text: title, font: DISPLAY, bold: true, color: S[n].dark, size: 26, underline: {} }),
  ] })];
  if (sub) ch.push(new TextRun({ text: '   ' + sub, font: BODY, size: 17, color: SOFT, bold: false }));
  return new Paragraph({ heading: HeadingLevel.HEADING_2, children: ch,
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: S[n].line, space: 4 } } });
}
const stepHeading = (n, text) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text, color: INK })] });

// "More help" line closing each part. First link always goes back to the same guide anchor.
function help(n, anchor, extra = []) {
  const segs = [{ soft: 'More help:  ' }, { link: G[n] + '#' + anchor, t: 'Examples and Check your draft' }];
  extra.forEach(([t, link]) => { segs.push({ soft: '  ·  ' }); segs.push({ link, t }); });
  return new Paragraph({ children: runs(segs, { size: 17 }), spacing: { before: 120, after: 280 } });
}
const intro = (segs) => P(segs, { para: { spacing: { after: 140 }, keepNext: true } });

// ---------- front page ----------
const logo = fs.readFileSync(__dirname + '/mbi-mark.png');
const front = [
  new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [new TextRun({ text: 'Version 4.1  ·  December 2026', size: 16, color: SOFT })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 60, line: 240, lineRule: 'auto' }, children: [new ImageRun({ type: 'png', data: logo, transformation: { width: 92, height: 92 }, altText: { title: 'MBI logo', description: 'Model-Based Inquiry logo: five colored bands, one for each stage', name: 'MBI logo' } })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 0 }, children: [new TextRun({ text: 'Model-Based Inquiry', font: DISPLAY, bold: true, size: 52, color: INK })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 280 }, children: [new TextRun({ text: 'Unit Development Template', size: 26, color: SOFT })] }),
  P('This template is designed to scaffold the development of model-based inquiry (MBI) units that align with three-dimensional instruction in the NGSS, the Ambitious Science Teaching framework, and commitments to social justice, equity, and the value of students’ ideas. MBI units anchored in real-world phenomena support all students in collaboratively engaging in science practices, constructing explanations, and considering justice-conscious solutions.'),
  P('While the template is organized in order, the design process is recursive: you will often revise earlier sections in light of insights further down.'),
  new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: 'How to use this template', color: INK })] }),
  ...[
    ['Each prompt you answer has a ', { b: 'colored bar' }, ' on its left. The plain text above it explains why that part matters.'],
    ['Write in the ', { b: 'shaded boxes' }, '. They grow as you type.'],
    [{ b: 'Blue links' }, ' (including every stage and part heading) open the online Template guide, with worked examples for high school, middle school, and elementary, plus a Check your draft list for each part.'],
    ['To jump between stages and parts, turn on ', { b: 'View > Navigation Pane' }, ' in Word.'],
  ].map(s => new Paragraph({ numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, children: runs(s) })),
  new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { before: 280, after: 120 }, children: [new TextRun({ text: 'The five stages', color: INK })] }),
  stageMap(),
];

function stageMap() {
  const cw = W / 5;
  const parts = { 1: 'Parts A to F', 2: 'Parts A to C', 3: 'Parts A and B', 4: 'Parts A to C', 5: 'Parts A to E' };
  const short = { 1: 'Planning for Engagement', 2: 'Eliciting Ideas', 3: 'Negotiating Ideas and Evidence', 4: 'Building Consensus', 5: 'Establishing Credibility' };
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: Array(5).fill(cw),
    borders: { top: thin('FFFFFF'), bottom: thin('FFFFFF'), left: thin('FFFFFF'), right: thin('FFFFFF'), insideHorizontal: thin('FFFFFF'), insideVertical: { style: BorderStyle.SINGLE, size: 24, color: 'FFFFFF' } },
    rows: [
      new TableRow({ children: [1, 2, 3, 4, 5].map(n => new TableCell({ width: { size: cw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].c, color: 'auto' }, margins: { top: 80, bottom: 60, left: 120, right: 100 }, children: [
        new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: String(n), font: DISPLAY, bold: true, size: 40, color: S[n].band })] }),
      ] })) }),
      new TableRow({ height: { value: 1250, rule: HeightRule.ATLEAST }, children: [1, 2, 3, 4, 5].map(n => new TableCell({ width: { size: cw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, margins: { top: 100, bottom: 100, left: 120, right: 100 }, children: [
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: short[n], bold: true, size: 18, color: INK })] }),
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: parts[n], size: 16, color: SOFT })] }),
        new Paragraph({ spacing: { after: 0 }, children: [new InternalHyperlink({ anchor: 'stage' + n, children: [new TextRun({ text: 'Go to Stage ' + n, style: 'Hyperlink', size: 16 })] })] }),
      ] })) }),
    ],
  });
}

const glance = [
  new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun({ text: 'Unit at a Glance', font: DISPLAY, color: INK, size: 34 })] }),
  P([{ soft: 'Fill in the first three rows now. Come back to the rest as your plan takes shape; it becomes a one-page summary of the unit for colleagues and reviewers.' }]),
  fieldsNeutral([
    ['Unit author(s)'], ['Unit title'], ['Science area focus', 'e.g., Middle School Life Science'],
    ['Grade level'], ['Approximate length', 'Number of class days'],
    ['Performance expectations', 'Codes from Stage 1, Part A', 0.7],
    ['Anchoring phenomenon', 'One or two sentences, from Stage 1, Part C', 0.9],
    ['Driving question', 'From Stage 1, Part C', 0.7],
    ['Social justice connection', 'Optional, from Stage 1, Part B', 0.7],
  ]),
];
function fieldsNeutral(rows) {
  // neutral gray version for the cover pages
  const saved = S[0]; S[0] = { tint: 'F4F5F7', line: 'D9DCE2' };
  const t = fields(0, rows, 2700, 0.42); S[0] = saved; return t;
}

// ---------- Stage 1 ----------
const st1 = [
  ...stageHeading(1),
  intro('This first stage of MBI focuses on the intellectually rigorous work of unpacking standards, developing an anchoring phenomenon and driving question, and identifying the equity approaches and science ideas students will need to build a scientific explanation of the phenomenon and/or propose justice-conscious solutions to problems. You also plan “with the end in mind” by drafting a target explanation and final model to use as learning targets throughout the unit.'),

  partHeading(1, 'A', 'Unpack the Standards', 'h.klrwkic0xfal'),
  intro('Use the NGSS resources linked below, which are built on the Framework for K-12 Science Education, to identify the Disciplinary Core Ideas (DCIs), DCI progressions, and Performance Expectations that will make up the student learning targets of the unit.'),
  stepHeading(1, 'Step 1. Identify the disciplinary core ideas'),
  prompt(1, ['Based on your science area focus, identify the appropriate ', { link: L.dciMatrix, t: 'disciplinary core idea(s)', b: true }, ' (DCIs). Include both the DCI (e.g., MS-LS2) and applicable sub-DCIs (e.g., MS-LS2.A).']),
  box(1, 0.8),
  stepHeading(1, 'Step 2. Trace the DCI progressions'),
  P('The progressions help you draw on what students learned before and see how today’s learning will be useful later.'),
  prompt(1, ['Identify the ', { link: L.dciMatrix, t: 'DCI grade band progressions', b: true }, ' for each of your DCIs. What does each progression say about your DCIs in the grade bands just before and after yours?']),
  fields(1, [['Previous grade band', 'If applicable', 0.7], ['Target grade band', null, 0.7], ['Next grade band', 'If applicable', 0.7]]),
  stepHeading(1, 'Step 3. Summarize the DCIs'),
  prompt(1, ['In your own words, explain why these are core ideas in science and which aspects are most important for student understanding.'], 'About one paragraph'),
  box(1, 1.1),
  stepHeading(1, 'Step 4. Identify the performance expectations'),
  prompt(1, ['Identify the relevant ', { link: L.pes, t: 'Performance Expectations', b: true }, ' you are working toward. Include both the code (e.g., MS-ESS2-1) and the description (e.g., Develop a model to describe the cycling of Earth’s materials and the flow of energy that drives this process).']),
  box(1, 0.9),
  help(1, 'h.klrwkic0xfal', [['Unpacking the standards', L.unpack]]),

  partHeading(1, 'B', 'Teaching for Equity and Social Justice', 'h.c4iuky4w1i2a'),
  intro(['This part guides you in building equity and social justice into your unit. It draws on ', { link: L.equity, t: 'four equity-oriented approaches' }, ' that ask you to reflect not only on what you teach, but also on why and how you teach it. The goal is a unit that is inclusive, relevant, and empowering: one that supports all students to engage meaningfully in science and to see themselves as capable contributors in their communities and beyond.']),
  stepHeading(1, 'Getting started: access and identity (Approaches 1 and 2)'),
  prompt(1, ['Jot brief notes on these two questions. You will come back to them as you plan tasks in Stage 3.']),
  fields(1, [
    ['Access', 'Approach 1. How will every student get into the unit’s tasks? Think about language supports, materials, grouping, and pacing.', 0.85],
    ['Identity', 'Approach 2. Who will students see doing this science? Think about people, careers, and communities connected to the phenomenon.', 0.85],
  ], 3000),
  stepHeading(1, 'Step 1. Center students’ community, cultural, and individual resources (Approach 3)'),
  P('You might partner with local organizations (museums, libraries, parks), invite guest speakers, or bring in multicultural texts and resources. You could also integrate other ways of knowing, such as Indigenous knowledge systems or lived experiences, by choosing a phenomenon that makes space for multiple perspectives. Where possible, plan student-led activities that highlight diverse traditions, languages, or histories.'),
  prompt(1, ['Describe how your unit will draw on and celebrate the strengths, knowledge, and experiences your students bring from their communities and cultures.']),
  box(1, 1.0),
  stepHeading(1, 'Step 2 (optional). Connect science learning to social justice issues'),
  P(['This step extends your unit with a social justice dimension (', { link: L.equity, t: 'Approach 4' }, '). For example, a unit on urban heat islands might examine how uneven green space across neighborhoods leads to temperature differences that fall hardest on low-income communities. Students use science to investigate the causes and consider possible actions or design solutions. The step is optional, but it can deepen engagement by connecting science to real-world challenges that matter to students and their communities. The ', { link: L.sjc, t: 'JuST framework' }, ' offers stage-by-stage moves for centering justice across a unit.']),
  prompt(1, ['If you add a social justice dimension, briefly describe the issue, how it connects to your science content, and how students will investigate its causes and consider possible actions.']),
  box(1, 1.0),
  help(1, 'h.c4iuky4w1i2a', [['Social justice connections', L.sjc], ['Phenomena with a justice connection', L.phenJustice]]),

  partHeading(1, 'C', 'Identify a Scientifically Rich, Complex Anchoring Phenomenon', 'h.nij5owl4a984'),
  intro(['The anchoring phenomenon is the real-world event students work to explain; explaining it is the purpose for engaging in the unit. Need ideas? Browse ', { link: L.phen, t: 'Phenomena ideas' }, ' or try the phenomenon prompt in ', { link: L.ai + '#find-a-phenomenon', t: 'Designing with AI' }, '.']),
  stepHeading(1, 'Step 1. Describe the phenomenon'),
  prompt(1, ['Describe a scientifically rich, complex phenomenon that will require students to use multiple science ideas central to your DCIs to explain.']),
  box(1, 1.0),
  stepHeading(1, 'Step 2. List resources for yourself'),
  prompt(1, ['List resources (websites, articles, books, etc.) that help you, the teacher, better understand the anchoring phenomenon.']),
  box(1, 0.8),
  stepHeading(1, 'Step 3. Develop a driving question'),
  P(['If your unit includes a social justice aim, orient the driving question toward both the scientific explanation and social interrogation and action. You may use one integrated question or a pair: one focused on scientific explanation and one on social inquiry and action. The ', { link: L.dq, t: 'Driving question makeover' }, ' shows how to move a question from what, to how, to why.']),
  prompt(1, ['Write the driving question that frames the anchoring phenomenon for students.']),
  box(1, 0.6),
  help(1, 'h.nij5owl4a984', [['Phenomena and driving questions', L.phenDQ]]),

  partHeading(1, 'D', 'Provide a Target Written Explanation', 'h.l10dfx55yk4s'),
  intro('The target explanation helps you identify which science ideas are important for explaining the phenomenon. Once you know them, you can plan when and how each idea is introduced across the unit. (You will list these ideas in Part F.)'),
  prompt(1, ['Write a target explanation of the phenomenon at your students’ grade level. Show how science ideas work together to explain the event that happened in the world. If your unit has a social justice aim, also address how the issue arose and what can be done about it.'], 'Usually one to two paragraphs'),
  box(1, 2.2),
  help(1, 'h.l10dfx55yk4s', [['Explanation', L.explanation], ['Target explanation AI prompt', L.ai + '#target-explanation']]),

  partHeading(1, 'E', 'Construct an Example Final Model', 'h.rfb61oyn751k'),
  intro('Drafting a final model now gives you a vision of what a student model might include (one possibility among many) before you teach the unit. It can also help you design a modeling template or conventions specific to your phenomenon.'),
  prompt(1, ['Construct an example final model you would expect students to develop over the unit. Include the system boundaries, the components of the system, connections between components, the “unseen” mechanisms at work, labels, and text boxes. Check that your model and target explanation (Part D) align.']),
  P([{ soft: 'Draw or paste an image of your model in the box below, or start from a ' }, { link: L.modelTemplates, t: 'blank model template' }, { soft: '.' }], { run: { size: 18 } }),
  box(1, 3.6),
  help(1, 'h.rfb61oyn751k', [['Models and modeling', L.models]]),

  partHeading(1, 'F', 'Identify Science Ideas', 'h.lq8v0akjs6yw', 'Revisit and finalize Part A'),
  intro('Using your final model and target explanation, identify the science ideas that are essential for explaining the phenomenon. Then choose at least one task for each idea to use in Stage 3. This is a good moment to revisit Part A: Unpack the Standards.'),
  stepHeading(1, 'Step 1. Name the science ideas'),
  prompt(1, ['From your target explanation and final model, identify the science ideas students need to explain the phenomenon. Write them in the left column below.'], 'Most units use 3 to 5'),
  stepHeading(1, 'Step 2. Match a task to each idea'),
  prompt(1, ['For each science idea, choose one task, reading, video, simulation, or investigation that will help students understand the idea and begin to see how it helps explain the phenomenon. Write it in the right column.']),
  ideasTable(),
  P([{ soft: 'Add or remove rows as needed.' }], { run: { size: 17 }, para: { spacing: { before: 60, after: 0 } } }),
  help(1, 'h.lq8v0akjs6yw', [['Identifying science ideas', L.ideas]]),
];

function ideasTable() {
  const a = 600, b = 4380, c = W - a - b, s = S[1];
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const cell = (w, fill, kids = []) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ spacing: { after: 0 }, children: kids })] });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [a, b, c], borders: boxBorders(s.line),
    rows: [
      new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('', a), hdr('Science idea (Step 1)', b), hdr('Task that builds it (Step 2)', c)] }),
      ...['A', 'B', 'C', 'D', 'E'].map(l => new TableRow({ cantSplit: true, height: { value: 820, rule: HeightRule.ATLEAST }, children: [
        cell(a, 'FFFFFF', [new TextRun({ text: l, font: DISPLAY, bold: true, size: 24, color: s.dark })]), cell(b, s.tint), cell(c, s.tint),
      ] })),
    ],
  });
}

// ---------- Stage 2 ----------
const st2 = [
  ...stageHeading(2),
  intro('The second stage of MBI is the first enacted in the classroom with students. It involves introducing the anchoring phenomenon and driving question; eliciting and making public students’ initial ideas and experiences through the creation of an initial public record; and constructing and sharing initial models of the phenomenon based on those ideas. This stage usually takes the first one or two days of the unit.'),
  P([{ b: 'Use the three parts below to outline how you will engage students in beginning to coordinate their initial ideas into a scientific explanation of the anchoring phenomenon.' }]),
  partHeading(2, 'A', 'Introduce the Anchoring Phenomenon and Driving Question', 'h.i1m3h8nqyxsp'),
  prompt(2, ['Describe how you will introduce the phenomenon (for example, with a video, image, demonstration, or story) and the driving question, and how students will first notice and wonder about it.']),
  box(2, 0.95),
  help(2, 'h.i1m3h8nqyxsp', [['Phenomena and driving questions', L.phenDQ]]),
  partHeading(2, 'B', 'Elicit Students’ Initial Ideas, Experiences, and Hypotheses while Creating the ‘Initial Hypotheses List’ Public Record', 'h.qso6n9b6196u'),
  prompt(2, ['Describe how you will draw out students’ ideas, experiences, and hypotheses, and how you will record them on the Initial Hypotheses List.']),
  box(2, 0.95),
  help(2, 'h.qso6n9b6196u', [['Public records', L.records], ['Student ideas as resources', L.studentIdeas]]),
  partHeading(2, 'C', 'Construct and Share Initial Group Models', 'h.dcdcfm5ub3tw'),
  prompt(2, ['Describe how groups will construct their initial models (including any model template or conventions) and how they will share them with the class.']),
  box(2, 0.95),
  help(2, 'h.dcdcfm5ub3tw', [['Models and modeling', L.models], ['Share-out sessions', L.shareOut]]),
];

// ---------- Stage 3 ----------
const C3 = { dci: 'FCE5CD', sep: 'C9DAF8', ccc: 'D9EAD3' };
function taskTable() {
  const lw = 2700, rw = W - lw, s = S[3];
  const lab = (t, extra) => new Paragraph({ spacing: { before: 80, after: 40 }, keepNext: true, children: [new TextRun({ text: t, bold: true, size: 18 }), ...(extra ? [new TextRun({ text: extra, size: 16, color: SOFT, italics: true })] : [])] });
  const fill = (color, h = 400) => new Table({ width: { size: lw - 280, type: WidthType.DXA }, columnWidths: [lw - 280], borders: boxBorders(color === 'FFFFFF' ? 'D9DCE2' : color),
    rows: [new TableRow({ height: { value: h, rule: HeightRule.ATLEAST }, children: [new TableCell({ width: { size: lw - 280, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: color, color: 'auto' }, margins: { top: 40, bottom: 40, left: 80, right: 80 }, children: [new Paragraph({ children: [] })] })] })] });
  const rfill = (h = 520) => new Table({ width: { size: rw - 280, type: WidthType.DXA }, columnWidths: [rw - 280], borders: boxBorders(s.line),
    rows: [new TableRow({ height: { value: h, rule: HeightRule.ATLEAST }, children: [new TableCell({ width: { size: rw - 280, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: [new Paragraph({ children: [] })] })] })] });
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const card = () => new TableRow({ cantSplit: true, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: cellMargins, children: [
      lab('Task #'), fill('F4F5F7', 320), lab('Day(s)'), fill('F4F5F7', 320),
      lab('DCI'), fill(C3.dci), lab('SEP'), fill(C3.sep), lab('CCC'), fill(C3.ccc), new Paragraph({ children: [] }),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: cellMargins, children: [
      lab('Launch the task'),
      lab('   Introduce or highlight the science idea to reason with'), rfill(420),
      lab('   Give instructions for completing the task'), rfill(420),
      lab('Main task', '  Include back-pocket questions'), rfill(650),
      lab('Adding to the summary table'), rfill(450), new Paragraph({ children: [] }),
    ] }),
  ] });
  const mid = new TableRow({ cantSplit: true, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, margins: cellMargins, children: [
      new Paragraph({ spacing: { before: 80, after: 40 }, children: [new TextRun({ text: 'Mid-Unit Model Revision', bold: true, color: s.dark })] }), lab('Day'), fill('FFFFFF', 360),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: cellMargins, children: [
      lab('Revise the Initial Hypotheses List'), rfill(600),
      lab('Facilitate the revision of groups’ models based on the tasks so far'), rfill(800), new Paragraph({ children: [] }),
    ] }),
  ] });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [lw, rw], borders: boxBorders('C9CDD6'),
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Purposeful task', lw), hdr('Outline', rw)] }), card(), card(), card(), mid, card(), card(), card()] });
}
function summaryTable() {
  const a = 2300, b = 3530, c = W - a - b, s = S[3];
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const cell = (w, fill, kids = []) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill, color: 'auto' }, margins: cellMargins, children: [new Paragraph({ spacing: { after: 0 }, children: kids })] });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [a, b, c], borders: boxBorders(s.line),
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Task', a), hdr('What we learned about the science ideas', b), hdr('How it helps us explain the phenomenon', c)] }),
      ...[1, 2, 3, 4, 5, 6].map(() => new TableRow({ cantSplit: true, height: { value: 1150, rule: HeightRule.ATLEAST }, children: [
        cell(a, 'FFFFFF', [new TextRun({ text: '[Task name]', color: SOFT, bold: true, size: 18 })]), cell(b, s.tint), cell(c, s.tint)] }))] });
}
const st3 = [
  ...stageHeading(3),
  intro('The goal of the third stage is to support ongoing changes in students’ thinking through learning experiences that help them coordinate their own ideas with powerful ideas in science to build a scientific explanation of the anchoring phenomenon. This involves designing or adapting purposeful tasks tied to the science ideas identified in Stage 1, and constructing and using public records, such as a Summary Table, to keep track of ideas over time. Revising and testing students’ models is central to this stage. It makes up the majority of the unit, as the class develops explanations through engagement in the practices of science.'),
  partHeading(3, 'A', 'Develop Unit Task Outline', 'h.kp8aw6lfrp3i'),
  intro(['Outline each purposeful task: how you will introduce or highlight the science idea to reason with, launch the task, run the main task, and update the summary table. Each task may take one or more days. For each task, identify the target Disciplinary Core Ideas (DCIs), ', { link: L.sep, t: 'Science and Engineering Practices (SEPs)' }, ', and ', { link: L.ccc, t: 'Crosscutting Concepts (CCCs)' }, ' that will guide student sensemaking; you can find these in the performance expectations. Also outline how you will facilitate the mid-unit model revision.']),
  prompt(3, ['Fill in one card per task. Include links to tasks and resources as needed.']),
  new Paragraph({ spacing: { after: 100 }, children: [
    new TextRun({ text: 'Key:  ', size: 17, color: SOFT }),
    new TextRun({ text: ' DCI ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.dci, color: 'auto' } }), new TextRun({ text: ' disciplinary core idea    ', size: 17, color: SOFT }),
    new TextRun({ text: ' SEP ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.sep, color: 'auto' } }), new TextRun({ text: ' science and engineering practice    ', size: 17, color: SOFT }),
    new TextRun({ text: ' CCC ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.ccc, color: 'auto' } }), new TextRun({ text: ' crosscutting concept', size: 17, color: SOFT }),
  ] }),
  tipBox(['To add a task card: ', { b: 'click inside a card, then choose Layout > Select > Select Row' }, ', copy, and paste it where you want it. To remove one, select its row and choose Layout > Delete > Delete Rows. Move the Mid-Unit Model Revision row to wherever it fits your unit.']),
  spacer(4),
  taskTable(),
  help(3, 'h.kp8aw6lfrp3i', [['Purposeful tasks and lesson outlines', L.tasks]]),
  partHeading(3, 'B', 'Draft Summary Table', 'h.kh1t05c0i7tn'),
  intro('The Summary Table records each task, what students learned about the science ideas, and how the task helps explain the anchoring phenomenon. In class, the entries are written together, with the goal of reaching consensus statements. Thinking through possible responses now will make facilitating that discussion easier. Adapt the table to the number of tasks in your unit.'),
  prompt(3, ['Draft possible responses for each task. Aim for full sentences, no more than two per box.']),
  summaryTable(),
  help(3, 'h.kh1t05c0i7tn', [['Public records', L.records]]),
];
function tipBox(segs) {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    borders: { top: thin('FFFFFF'), bottom: thin('FFFFFF'), right: thin('FFFFFF'), left: { style: BorderStyle.SINGLE, size: 18, color: 'C9CDD6' }, insideHorizontal: thin('FFFFFF'), insideVertical: thin('FFFFFF') },
    rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: 'F4F5F7', color: 'auto' }, margins: { top: 80, bottom: 80, left: 160, right: 160 },
      children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Tip  ', bold: true, size: 17, color: INK }), ...runs(segs, { size: 17 })] })] })] })] });
}

// ---------- Stage 4 ----------
const st4 = [
  ...stageHeading(4),
  intro('The goal of the fourth stage is to build consensus as a class about the scientific explanation of the anchoring phenomenon and to move toward the unit’s final summative assessment. At a minimum, this involves finalizing student models, building consensus through discussion, and constructing the final public record.'),
  partHeading(4, 'A', 'Finalize the Models', 'h.s2rtqa9yt0sh'),
  intro('Groups revise their models based on the unit’s tasks and any other information or evidence they have collected. The discussion is another opportunity for group sensemaking as students decide what to add, revise, or remove. It can begin with a quick, final revision of the Initial Hypotheses List.'),
  prompt(4, ['Describe how students will construct their final models.']),
  box(4, 1.2),
  help(4, 'h.s2rtqa9yt0sh', [['Models and modeling', L.models]]),
  partHeading(4, 'B', 'Facilitate a Consensus Building Discussion', 'h.o7gqeqfa4dgg'),
  intro('Finalizing the models lets each group reach consensus on its explanation. Next, facilitate a discussion that coordinates those explanations across groups to build whole-class consensus, for example through sharing and critiquing the groups’ final models.'),
  prompt(4, ['Describe how you will facilitate a consensus building discussion.']),
  box(4, 1.2),
  help(4, 'h.o7gqeqfa4dgg', [['Facilitating productive discussions', L.discussions]]),
  partHeading(4, 'C', 'Build the ‘Gotta Have Checklist’', 'h.o8t8o3o0iwgx'),
  intro('After building consensus, the class constructs the final public record together. The Gotta Have Checklist is a bulleted list of the important ideas and facts, coordinated with evidence, that are essential for a complete scientific explanation of the phenomenon.'),
  prompt(4, ['Describe how you will facilitate building the Gotta Have Checklist and map its ideas to evidence from the tasks.']),
  box(4, 1.2),
  help(4, 'h.o8t8o3o0iwgx', [['Public records', L.records]]),
];

// ---------- Stage 5 ----------
const st5 = [
  ...stageHeading(5),
  intro('In the final stage, students argue for their ideas in writing to convince their peers and the teacher that their explanation of the anchoring phenomenon is scientifically valid. They do this through peer review and revision, talking with peers about the strengths and weaknesses of their arguments as they improve their final products. The revisions are another opportunity for students to learn from one another as they consider and critique their peers’ explanations.'),
  partHeading(5, 'A', 'Write the Final Evidence-Based Explanations', 'h.3sy3bpkt13f9'),
  intro('As the unit’s summative assessment, students write individual evidence-based explanations of the phenomenon using the public records available, including the Gotta Have Checklist and Summary Table.'),
  prompt(5, ['Describe how you will facilitate and scaffold the writing of the evidence-based explanations.']),
  box(5, 1.1),
  help(5, 'h.3sy3bpkt13f9', [['Explanation', L.explanation]]),
  partHeading(5, 'B', 'Provide Example Final Evidence-Based Explanation', 'h.my7asmrhb6go'),
  intro('The evidence-based explanation builds on your target explanation (Stage 1, Part D) by including specific evidence from the tasks.'),
  prompt(5, ['Write an evidence-based explanation at the level you would expect from your students at the end of the unit.'], 'Usually two to three paragraphs'),
  box(5, 2.2),
  help(5, 'h.my7asmrhb6go'),
  partHeading(5, 'C', 'Facilitate Peer Review', 'h.fqqckpxe9yxj'),
  intro('Students give feedback on their peers’ written explanations based on specific criteria.'),
  prompt(5, ['Describe how you will facilitate and scaffold the peer review process.']),
  box(5, 1.1),
  help(5, 'h.fqqckpxe9yxj', [['Peer review', L.peer]]),
  partHeading(5, 'D', 'Finalize Evidence-Based Explanations', 'h.ue95mmrki1sq'),
  intro('Students consider the feedback they received during peer review to finalize their evidence-based explanations.'),
  prompt(5, ['Describe how you will facilitate students’ reflection on the peer review feedback and the revision of their written explanations.']),
  box(5, 1.1),
  help(5, 'h.ue95mmrki1sq'),
  partHeading(5, 'E', 'Evaluate the Final Evidence-Based Explanation', 'h.tt8znqt3jpl7'),
  prompt(5, ['Provide a rubric for evaluating the final evidence-based explanation.'], 'Paste a table or link'),
  box(5, 2.0),
  help(5, 'h.tt8znqt3jpl7', [['Assessing MBI', L.assess]]),
];

// ---------- header stripe and footer ----------
function stripe() {
  const cw = W / 5;
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: Array(5).fill(cw), borders: { top: thin('FFFFFF'), bottom: thin('FFFFFF'), left: thin('FFFFFF'), right: thin('FFFFFF'), insideHorizontal: thin('FFFFFF'), insideVertical: thin('FFFFFF') },
    rows: [new TableRow({ height: { value: 80, rule: HeightRule.EXACT }, children: [1, 2, 3, 4, 5].map(n => new TableCell({ width: { size: cw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].c, color: 'auto' }, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [new Paragraph({ spacing: { after: 0, line: 60, lineRule: 'exact' }, children: [new TextRun({ text: '', size: 2 })] })] })) })] });
}
const header = new Header({ children: [stripe(), new Paragraph({ spacing: { after: 0 }, children: [] })] });
const footer = new Footer({ children: [new Paragraph({
  tabStops: [{ type: TabStopType.RIGHT, position: W }],
  border: { top: { style: BorderStyle.SINGLE, size: 4, color: 'D9DCE2', space: 6 } },
  children: [
    new TextRun({ text: 'MBI Unit Development Template  ·  ', size: 16, color: SOFT }),
    new ExternalHyperlink({ link: SITE, children: [new TextRun({ text: 'www.modelbasedinquiry.com', size: 16, color: SOFT })] }),
    new TextRun({ children: ['\t', PageNumber.CURRENT], size: 16, color: SOFT }),
  ] })] });

// ---------- document ----------
const doc = new Document({
  creator: 'Ron Gray and Todd Campbell', title: 'MBI Unit Development Template', description: 'Model-Based Inquiry Unit Development Template, full version 4.1',
  styles: {
    default: { document: { run: { font: BODY, size: 20, color: INK }, paragraph: { spacing: { after: 120, line: 276, lineRule: 'auto' } } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: DISPLAY, bold: true, size: 34 }, paragraph: { spacing: { before: 0, after: 240 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: DISPLAY, bold: true, size: 26 }, paragraph: { spacing: { before: 360, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: BODY, bold: true, size: 21 }, paragraph: { spacing: { before: 220, after: 60 }, keepNext: true, outlineLevel: 2 } },
    ],
    characterStyles: [{ id: 'Hyperlink', name: 'Hyperlink', basedOn: 'DefaultParagraphFont', run: { color: '0B6FC2', underline: { type: 'single' } } }],
  },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1080, bottom: 1080, left: 1440, right: 1440, header: 500, footer: 500 } } },
    headers: { default: header }, footers: { default: footer },
    children: [...front, ...glance, ...st1, ...st2, ...st3, ...st4, ...st5],
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2] || 'out.docx', b); console.log('ok'); });
