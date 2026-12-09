// Builds the revised MBI Unit Template, Short Version 2.0 (two pages), mockup.
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, ExternalHyperlink, Table, TableRow, TableCell, WidthType,
  ShadingType, BorderStyle, AlignmentType, HeadingLevel, ImageRun, Header, Footer, PageNumber,
  TabStopType, HeightRule, VerticalAlign, PageBreak,
} = require('docx');

const SITE = 'https://www.modelbasedinquiry.com';
const G = {
  1: SITE + '/template/stage-descriptions/planning-for-engagement-with-important-science-ideas',
  2: SITE + '/template/stage-descriptions/eliciting-ideas-about-the-phenomenon',
  3: SITE + '/template/stage-descriptions/negotiating-ideas-and-evidence-through-tasks',
  4: SITE + '/template/stage-descriptions/building-consensus',
  5: SITE + '/template/stage-descriptions/establishing-credibility',
};
const FULL = SITE + '/template/mbi-template';
const S = {
  1: { c: '0B6FC2', dark: '0B6FC2', tint: 'EAF3FB', line: 'B9D6EF', band: 'FFFFFF', name: 'Planning for Engagement with Important Science Ideas' },
  2: { c: 'D81159', dark: 'B30E4A', tint: 'FCEDF2', line: 'F2B6CB', band: 'FFFFFF', name: 'Eliciting Ideas about the Phenomenon' },
  3: { c: '9F7CE5', dark: '6A4BBF', tint: 'F3EFFC', line: 'D5C8F4', band: 'FFFFFF', name: 'Negotiating Ideas and Evidence through Tasks' },
  4: { c: 'FFB100', dark: '8A5D00', tint: 'FFF6E0', line: 'FFDF94', band: '1D2330', name: 'Building Consensus' },
  5: { c: '49BA78', dark: '23794A', tint: 'EBF7F0', line: 'B5E2C7', band: 'FFFFFF', name: 'Establishing Credibility' },
};
const INK = '1D2330', SOFT = '5A6272', BODY = 'Public Sans', DISPLAY = 'Fraunces';
const W = 12240 - 2 * 1080; // 0.75 in side margins -> 10080

const thin = c => ({ style: BorderStyle.SINGLE, size: 4, color: c });
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const boxBorders = c => ({ top: thin(c), bottom: thin(c), left: thin(c), right: thin(c), insideHorizontal: thin(c), insideVertical: thin(c) });
const M = { top: 70, bottom: 70, left: 120, right: 120 };
const empty = () => new Paragraph({ spacing: { after: 0 }, children: [] });

function band(n) {
  const s = S[n];
  return new Paragraph({
    heading: HeadingLevel.HEADING_1, keepNext: true, spacing: { before: 200, after: 100, line: 240, lineRule: 'auto' },
    shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' },
    border: { top: { style: BorderStyle.SINGLE, size: 24, color: s.c, space: 0 }, bottom: { style: BorderStyle.SINGLE, size: 24, color: s.c, space: 0 }, left: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 4 }, right: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 4 } },
    children: [new ExternalHyperlink({ link: G[n], children: [
      new TextRun({ text: `STAGE ${n}   `, font: BODY, bold: true, size: 16, color: s.band, characterSpacing: 30 }),
      new TextRun({ text: s.name, font: DISPLAY, bold: true, size: 24, color: s.band }),
    ] })],
  });
}
// When/what line under a stage band
const when = (n, label, text) => new Paragraph({ keepNext: true, spacing: { after: 60 }, indent: { left: 140 },
  border: { left: { style: BorderStyle.SINGLE, size: 18, color: S[n].c, space: 6 } },
  children: [new TextRun({ text: label + '  ', bold: true, color: S[n].dark }), new TextRun({ text })] });

function fields(n, rows, lw = 2300) {
  const fw = W - lw;
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [lw, fw], borders: boxBorders(S[n].line),
    rows: rows.map(([label, sub, h]) => new TableRow({ cantSplit: true, height: { value: Math.round(h * 1440), rule: HeightRule.ATLEAST }, children: [
      new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: M, children: [
        new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: label, bold: true, size: 19 })] }),
        ...(sub ? [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: sub, italics: true, size: 15, color: SOFT })] })] : []),
      ] }),
      new TableCell({ width: { size: fw, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, children: [empty()] }),
    ] })) });
}
function box(n, inches, label) {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], borders: boxBorders(S[n].line),
    rows: [new TableRow({ cantSplit: true, height: { value: Math.round(inches * 1440), rule: HeightRule.ATLEAST }, children: [
      new TableCell({ width: { size: W, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, children: [
        label ? new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: label, italics: true, size: 15, color: SOFT })] }) : empty()] }),
    ] })] });
}

function taskTable() {
  const s = S[3], lw = 1500, rw = W - lw;
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, size: 17, color: 'FFFFFF' })] })] });
  const row = k => new TableRow({ cantSplit: true, height: { value: 720, rule: HeightRule.ATLEAST }, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: M, children: [
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: `Task ${k}`, bold: true, font: DISPLAY, size: 20, color: s.dark })] }),
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Day(s):', size: 15, color: SOFT })] }),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, children: [empty()] }),
  ] });
  const mid = new TableRow({ cantSplit: true, height: { value: 720, rule: HeightRule.ATLEAST }, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: 'E6DEF8', color: 'auto' }, children: [
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Mid-Unit Model Revision', bold: true, size: 17, color: s.dark })] }),
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Day:', size: 15, color: SOFT })] }),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, children: [
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Groups update their models based on what we’ve learned so far.', italics: true, size: 15, color: SOFT })] })] }),
  ] });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [lw, rw], borders: boxBorders(s.line),
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Purposeful task', lw), hdr('Description and resources  (science idea, what students do, how it adds to the Summary Table)', rw)] }),
      row(1), row(2), row(3), mid, row(4), row(5), row(6)] });
}

const logo = fs.readFileSync(__dirname + '/mbi-mark.png');
const title = new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [800, W - 800 - 2600, 2600],
  borders: { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none },
  rows: [new TableRow({ children: [
    new TableCell({ width: { size: 800, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER, margins: { top: 0, bottom: 0, left: 0, right: 80 }, children: [new Paragraph({ spacing: { after: 0, line: 240, lineRule: 'auto' }, children: [new ImageRun({ type: 'png', data: logo, transformation: { width: 46, height: 46 }, altText: { title: 'MBI logo', description: 'Model-Based Inquiry logo', name: 'MBI logo' } })] })] }),
    new TableCell({ width: { size: W - 3400, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [
      new Paragraph({ spacing: { after: 0, line: 240, lineRule: 'auto' }, children: [new TextRun({ text: 'Model-Based Inquiry', font: DISPLAY, bold: true, size: 34, color: INK })] }),
      new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Unit Template, Short Version', size: 20, color: SOFT })] }),
    ] }),
    new TableCell({ width: { size: 2600, type: WidthType.DXA }, verticalAlign: VerticalAlign.TOP, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [
      new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [new TextRun({ text: 'Short Version 2.0  ·  December 2026', size: 15, color: SOFT })] })] }),
  ] })] });

const children = [
  title,
  new Paragraph({ spacing: { before: 140, after: 120 }, children: [
    new TextRun({ text: 'For experienced MBI unit designers. Plan the whole unit on two pages; stage headings link to the online Template guide. For step-by-step support, use the ' }),
    new ExternalHyperlink({ link: FULL, children: [new TextRun({ text: 'full template', style: 'Hyperlink' })] }),
    new TextRun({ text: '.' }),
  ] }),
  fields(1, [['Unit title', null, 0.3], ['Author(s)', null, 0.3]], 2300),
  band(1),
  fields(1, [
    ['Science area focus', 'e.g., Middle School Life Science', 0.42],
    ['Target standards', 'DCIs and PEs, e.g., MS-ESS2, MS-ESS2-1', 0.5],
    ['Anchoring phenomenon', null, 0.62],
    ['Driving question', null, 0.42],
    ['Social justice connection', 'Optional', 0.42],
  ]),
  new Paragraph({ keepNext: true, spacing: { before: 120, after: 60 }, indent: { left: 140 }, border: { left: { style: BorderStyle.SINGLE, size: 18, color: S[1].c, space: 6 } }, children: [
    new TextRun({ text: 'Target explanation  ', bold: true, color: S[1].dark }),
    new TextRun({ text: 'Write a target explanation of the phenomenon with the important science ideas in ' }),
    new TextRun({ text: 'bold', bold: true }), new TextRun({ text: '.' }),
  ] }),
  box(1, 2.1),
  band(2),
  when(2, 'Day 1', 'Introduce the phenomenon, elicit initial ideas and build the Initial Hypotheses List, develop initial group models, and share out models as a whole class.'),
  box(2, 1.25, 'Notes and resources'),

  new Paragraph({ children: [new PageBreak()], spacing: { after: 0 } }),
  band(3),
  taskTable(),
  new Paragraph({ spacing: { before: 40, after: 0 }, children: [new TextRun({ text: 'Add or remove task rows as needed (Layout > Insert or Delete).', size: 15, color: SOFT, italics: true })] }),
  band(4),
  when(4, 'First day after the final task', 'Groups finalize and share out their models, you lead a consensus building discussion, and the class builds the Gotta Have Checklist.'),
  box(4, 1.15, 'Notes and resources'),
  band(5),
  when(5, 'Final day(s)', 'Students write individual evidence-based explanations, give peer review, and revise their explanations to turn in.'),
  box(5, 1.15, 'Notes and resources (include your rubric or a link to it)'),
];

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
    new TextRun({ text: 'MBI Unit Template, Short Version  ·  ', size: 15, color: SOFT }),
    new ExternalHyperlink({ link: SITE, children: [new TextRun({ text: 'www.modelbasedinquiry.com', size: 15, color: SOFT })] }),
    new TextRun({ children: ['\t', PageNumber.CURRENT], size: 15, color: SOFT }),
  ] })] });

const doc = new Document({
  creator: 'Ron Gray and Todd Campbell', title: 'MBI Unit Template, Short Version', description: 'Model-Based Inquiry Unit Template, Short Version 2.0',
  styles: {
    default: { document: { run: { font: BODY, size: 19, color: INK }, paragraph: { spacing: { after: 80, line: 264, lineRule: 'auto' } } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: DISPLAY, bold: true, size: 24 }, paragraph: { keepNext: true, outlineLevel: 0, spacing: { before: 200, after: 100 } } }],
    characterStyles: [{ id: 'Hyperlink', name: 'Hyperlink', basedOn: 'DefaultParagraphFont', run: { color: '0B6FC2', underline: { type: 'single' } } }],
  },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 900, bottom: 900, left: 1080, right: 1080, header: 450, footer: 450 } } },
    headers: { default: header }, footers: { default: footer }, children,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2] || 'short.docx', b); console.log('ok'); });
