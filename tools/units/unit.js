// Builds a filled MBI example unit on the Unit Development Template v4.1 (full)
// or the Short Version 2.0, from a unit spec (JSON).
// usage: node unit.js spec.json out.docx [--final]
//   default: review mode (Claude's drafted sections shaded yellow and labeled)
//   --final: drafted sections look like the rest of the unit
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ExternalHyperlink, InternalHyperlink, Bookmark,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, AlignmentType,
  HeadingLevel, ImageRun, Header, Footer, PageNumber, TabStopType, HeightRule,
  VerticalAlign, LevelFormat, PageBreak,
} = require('docx');

const specPath = process.argv[2];
const OUT = process.argv[3] || 'out.docx';
const FINAL = process.argv.includes('--final');
const U = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const IMGROOT = path.dirname(path.resolve(specPath));
const SHORT = U.kind === 'short';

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
  sjc: SITE + '/support/social-justice-connections',
  phen: SITE + '/units-phenomena/phenomena-ideas',
  phenJustice: SITE + '/units-phenomena/phenomena-ideas?focus=justice',
  ai: SITE + '/template/designing-with-ai',
  dq: SITE + '/template/driving-question-makeover',
  unpack: SITE + '/support/unpacking-the-standards',
  ideas: SITE + '/support/identifying-science-ideas',
  explanation: SITE + '/support/explanation',
  models: SITE + '/support/models-and-modeling',
  phenDQ: SITE + '/support/phenomena-and-driving-questions',
  records: SITE + '/support/public-records',
  studentIdeas: SITE + '/support/student-ideas-as-resources',
  shareOut: SITE + '/support/share-out-sessions',
  tasks: SITE + '/support/purposeful-tasks-and-lesson-outlines',
  discussions: SITE + '/support/facilitating-productive-discussions',
  peer: SITE + '/support/peer-review',
  assess: SITE + '/support/assessing-mbi',
  template: SITE + '/template/mbi-template',
  units: SITE + '/units-phenomena/example-units',
};
const S = {
  0: { c: '5A6272', dark: '1D2330', tint: 'F4F5F7', line: 'D9DCE2', band: 'FFFFFF' },
  1: { c: '0B6FC2', dark: '0B6FC2', tint: 'EAF3FB', line: 'B9D6EF', band: 'FFFFFF', name: 'Planning for Engagement with Important Science Ideas' },
  2: { c: 'D81159', dark: 'B30E4A', tint: 'FCEDF2', line: 'F2B6CB', band: 'FFFFFF', name: 'Eliciting Ideas about the Phenomenon' },
  3: { c: '9F7CE5', dark: '6A4BBF', tint: 'F3EFFC', line: 'D5C8F4', band: 'FFFFFF', name: 'Negotiating Ideas and Evidence through Tasks' },
  4: { c: 'FFB100', dark: '8A5D00', tint: 'FFF6E0', line: 'FFDF94', band: '1D2330', name: 'Building Consensus' },
  5: { c: '49BA78', dark: '23794A', tint: 'EBF7F0', line: 'B5E2C7', band: 'FFFFFF', name: 'Establishing Credibility' },
};
const FLAG = { tint: 'FFF4C2', line: 'E8C547', ink: '7A5A00' };
const INK = '1D2330', SOFT = '5A6272', BODY = 'Public Sans', DISPLAY = 'Fraunces';
const W = SHORT ? 12240 - 2 * 1080 : 9360;
const BASE = SHORT ? 19 : 20; // body size in half-points
const M = SHORT ? { top: 70, bottom: 70, left: 120, right: 120 } : { top: 100, bottom: 100, left: 140, right: 140 };

const thin = c => ({ style: BorderStyle.SINGLE, size: 4, color: c });
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const boxBorders = c => ({ top: thin(c), bottom: thin(c), left: thin(c), right: thin(c), insideHorizontal: thin(c), insideVertical: thin(c) });
const empty = () => new Paragraph({ spacing: { after: 0 }, children: [] });

// ---------- content (unit answers) ----------
// A value is: string | blocks[] | {flag:true, b: blocks|string, note?}
// block: {p:[run], li?, num?, c?} | {img, w, h, alt?} | {table:[[{b, span?, fill?}]], grid?, head?}
// run: {t, b?, i?, u?, link?, va?, hl?}
function norm(v) {
  if (v == null) return { blocks: [], flag: false };
  if (typeof v === 'string') return { blocks: textBlocks(v), flag: false };
  if (Array.isArray(v)) return { blocks: v, flag: false };
  if (v.flag !== undefined || v.b !== undefined) {
    const inner = norm(v.b);
    return { blocks: inner.blocks, flag: !!v.flag, note: v.note };
  }
  throw new Error('bad value ' + JSON.stringify(v).slice(0, 80));
}
function textBlocks(s) {
  return s.split(/\n/).filter(x => x.trim()).map(line => {
    const m = line.match(/^(\s*)[-*•] (.*)$/);
    if (m) return { p: inline(m[2]), li: Math.floor(m[1].length / 2) };
    return { p: inline(line) };
  });
}
// tiny inline markup: **bold**, _italic_, [text](url)
function inline(s) {
  const out = [];
  const rx = /\*\*(.+?)\*\*|\[(.+?)\]\((.+?)\)|_(.+?)_/g;
  let last = 0, m;
  while ((m = rx.exec(s))) {
    if (m.index > last) out.push({ t: s.slice(last, m.index) });
    if (m[1]) out.push({ t: m[1], b: 1 });
    else if (m[2]) out.push({ t: m[2], link: m[3] });
    else out.push({ t: m[4], i: 1 });
    last = rx.lastIndex;
  }
  if (last < s.length) out.push({ t: s.slice(last) });
  return out;
}
const isEmpty = v => norm(v).blocks.length === 0;

let OLI = 0; // numbered-list instance counter
function mkRuns(runs, base = {}) {
  const out = [];
  for (const r of runs) {
    const o = { text: r.t, ...base };
    if (r.b) o.bold = true;
    if (r.i) o.italics = true;
    if (r.u) o.underline = {};
    if (r.va === 'sup') o.superScript = true;
    if (r.va === 'sub') o.subScript = true;
    if (r.hl && r.hl !== 'none') o.highlight = r.hl;
    const parts = o.text.split('\n');
    const mk = (extra) => new TextRun({ ...o, ...extra });
    let tr;
    if (parts.length > 1) tr = parts.map((t, k) => mk({ text: t, break: k ? 1 : 0 }));
    else tr = [mk({})];
    if (r.link && /^(https?:|mailto:)/.test(r.link)) out.push(new ExternalHyperlink({ link: r.link, children: parts.map((t, k) => new TextRun({ ...o, text: t, break: k ? 1 : 0, style: 'Hyperlink' })) }));
    else out.push(...tr);
  }
  return out;
}
function pxFromPt(pt) { return Math.round(pt * 96 / 72); }
// Google Drive/Docs items are not linked from the example units (Ron, Dec 9).
const GDRIVE = /^https?:\/\/(drive|docs)\.google\.com\//i;
function noDrive(runs) {
  const out = [];
  for (const r0 of runs) {
    const r = { ...r0 };
    r.t = r.t.replace(/https?:\/\/(drive|docs)\.google\.com\/\S*/gi, '');
    if (r.link && GDRIVE.test(r.link)) {
      delete r.link;
      if (/^\S+$/.test(r.t.trim()) && /[\/.?=]/.test(r.t)) r.t = '';
    }
    if (r.t) out.push(r);
  }
  return out;
}
function rb(blocks, width, ctx = {}) {
  const out = [];
  let prevNum = false;
  for (const b0 of blocks) {
    let b = b0;
    if (b.p) {
      const p = noDrive(b.p);
      if (!p.map(r => r.t).join('').replace(/[\s:;,.()\-]/g, '')) continue;
      b = { ...b, p };
    }
    if (b.p) {
      const opts = { children: mkRuns(b.p, ctx.run || {}), spacing: { after: b.li !== undefined ? 40 : 80 } };
      if (b.c) opts.alignment = AlignmentType.CENTER;
      if (b.li !== undefined) {
        if (b.num) {
          if (!prevNum) OLI++;
          opts.numbering = { reference: 'ol', level: Math.min(b.li, 3), instance: OLI };
          prevNum = true;
        } else { opts.numbering = { reference: 'ul', level: Math.min(b.li, 4) }; }
      } else prevNum = false;
      if (b.li === undefined) prevNum = false;
      out.push(new Paragraph(opts));
    } else if (b.img) {
      prevNum = false;
      const file = path.join(IMGROOT, b.img);
      const ext = path.extname(file).slice(1).toLowerCase().replace('jpeg', 'jpg');
      let wpt = b.w, hpt = b.h;
      const maxpt = (width - 40) / 20;
      if (wpt > maxpt) { hpt = hpt * maxpt / wpt; wpt = maxpt; }
      out.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 100 }, children: [new ImageRun({
        type: ext, data: fs.readFileSync(file), transformation: { width: pxFromPt(wpt), height: pxFromPt(hpt) },
        altText: { title: b.alt || 'Figure', description: b.alt || 'Figure from the unit', name: path.basename(file) } })] }));
    } else if (b.table) {
      prevNum = false;
      out.push(contentTable(b, width - 20, ctx));
      out.push(new Paragraph({ spacing: { after: 60 }, children: [] }));
    } else if (b.flagged) {
      prevNum = false;
      if (FINAL) out.push(...rb(b.flagged, width, ctx));
      else out.push(new Table({ width: { size: width - 20, type: WidthType.DXA }, columnWidths: [width - 20], borders: boxBorders(FLAG.line),
        rows: [new TableRow({ children: [new TableCell({ width: { size: width - 20, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: FLAG.tint, color: 'auto' }, margins: { top: 60, bottom: 60, left: 100, right: 100 },
          children: [...flagNote(b.note || 'Added by Claude; not in the original unit.'), ...rb(b.flagged, width - 220, ctx)] })] })] }), new Paragraph({ spacing: { after: 60 }, children: [] }));
    } else throw new Error('bad block ' + JSON.stringify(b).slice(0, 80));
  }
  if (!out.length) out.push(empty());
  return out;
}
function contentTable(b, width, ctx) {
  const rows = b.table;
  const ncol = Math.max(...rows.map(r => r.reduce((a, c) => a + (c.span || 1), 0)));
  let grid = b.grid && b.grid.length === ncol ? b.grid.slice() : Array(ncol).fill(1);
  const tot = grid.reduce((a, x) => a + x, 0);
  grid = grid.map(x => Math.max(400, Math.round(x / tot * width)));
  const gsum = grid.reduce((a, x) => a + x, 0);
  grid[grid.length - 1] += width - gsum;
  const line = ctx.line || 'C9CDD6';
  return new Table({
    width: { size: width, type: WidthType.DXA }, columnWidths: grid, borders: boxBorders(line),
    rows: rows.map((r, ri) => {
      let col = 0;
      return new TableRow({ tableHeader: ri === 0 && !!b.head, children: r.map(c => {
        const span = c.span || 1;
        const w = grid.slice(col, col + span).reduce((a, x) => a + x, 0); col += span;
        const head = ri === 0 && b.head;
        const fill = head ? (ctx.headFill || 'E9EBEF') : (c.fill && c.fill !== 'EFEFEF' ? c.fill : 'FFFFFF');
        return new TableCell({ width: { size: w, type: WidthType.DXA }, columnSpan: span > 1 ? span : undefined,
          shading: { type: ShadingType.CLEAR, fill, color: 'auto' }, margins: { top: 60, bottom: 60, left: 100, right: 100 },
          children: rb(c.b, w - 200, { ...ctx, run: { size: ncol >= 5 ? BASE - 4 : BASE - 2, ...(head ? { bold: true } : {}) } }) });
      }) });
    }),
  });
}
function flagNote(note) {
  if (FINAL) return [];
  return [new Paragraph({ spacing: { after: 60 }, children: [
    new TextRun({ text: 'DRAFT FOR REVIEW  ', bold: true, size: 15, color: FLAG.ink, characterSpacing: 20 }),
    new TextRun({ text: note || 'Written by Claude for the new template; not in the original unit.', italics: true, size: 15, color: FLAG.ink }),
  ] })];
}

// Answer box with content.
function box(n, v, minIn = 0.4) {
  const { blocks, flag, note } = norm(v);
  const fl = flag && !FINAL;
  const kids = [...(flag ? flagNote(note) : []), ...rb(blocks, W - 280, { line: S[n].line })];
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W], borders: boxBorders(fl ? FLAG.line : S[n].line),
    rows: [new TableRow({ cantSplit: false, height: { value: Math.round(minIn * 1440), rule: HeightRule.ATLEAST }, children: [
      new TableCell({ width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : S[n].tint, color: 'auto' }, margins: M, children: kids }),
    ] })],
  });
}
// Label column + answer column, filled.
function fields(n, rows, labelW = 2500) {
  const fw = W - labelW;
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [labelW, fw], borders: boxBorders(S[n].line),
    rows: rows.map(([label, sub, v]) => {
      const { blocks, flag, note } = norm(v);
      const fl = flag && !FINAL;
      return new TableRow({ cantSplit: false, children: [
        new TableCell({ width: { size: labelW, type: WidthType.DXA }, margins: M, verticalAlign: VerticalAlign.TOP, children: [
          new Paragraph({ spacing: { after: 20 }, children: mkRuns(typeof label === 'string' ? [{ t: label }] : label, { bold: true, size: SHORT ? 19 : BASE }) }),
          ...(sub ? [new Paragraph({ spacing: { after: 0 }, children: mkRuns([{ t: sub }], { size: SHORT ? 15 : 16, color: SOFT, italics: true }) })] : []),
        ] }),
        new TableCell({ width: { size: fw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : S[n].tint, color: 'auto' }, margins: M,
          children: [...(flag ? flagNote(note) : []), ...rb(blocks, fw - 280, { line: S[n].line })] }),
      ] });
    }),
  });
}

// ---------- template text helpers (same as build.js) ----------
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
function prompt(n, segs, hint) {
  const ch = runs(segs, { bold: true });
  if (hint) ch.push(new TextRun({ text: '  ' + hint, italics: true, color: SOFT, bold: false, size: 18 }));
  return new Paragraph({ children: ch, keepNext: true, spacing: { before: 60, after: 80 }, indent: { left: 160 },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color: S[n].c, space: 8 } } });
}
function stageHeading(n) {
  const s = S[n];
  const band = () => ({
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
  return new Paragraph({ heading: HeadingLevel.HEADING_2, children: ch, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: S[n].line, space: 4 } } });
}
const stepHeading = (n, text) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text, color: INK })] });
function help(n, anchor, extra = []) {
  const segs = [{ soft: 'More help:  ' }, { link: G[n] + '#' + anchor, t: 'Examples and Check your draft' }];
  extra.forEach(([t, link]) => { segs.push({ soft: '  ·  ' }); segs.push({ link, t }); });
  return new Paragraph({ children: runs(segs, { size: 17 }), spacing: { before: 120, after: 280 } });
}
const intro = (segs) => P(segs, { para: { spacing: { after: 140 }, keepNext: true } });
function tipBox(segs, label = 'Tip') {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    borders: { top: thin('FFFFFF'), bottom: thin('FFFFFF'), right: thin('FFFFFF'), left: { style: BorderStyle.SINGLE, size: 18, color: 'C9CDD6' }, insideHorizontal: thin('FFFFFF'), insideVertical: thin('FFFFFF') },
    rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: 'F4F5F7', color: 'auto' }, margins: { top: 80, bottom: 80, left: 160, right: 160 },
      children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: label + '  ', bold: true, size: 17, color: INK }), ...runs(segs, { size: 17 })] })] })] })] });
}
function stripe() {
  const cw = W / 5;
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: Array(5).fill(cw), borders: { top: thin('FFFFFF'), bottom: thin('FFFFFF'), left: thin('FFFFFF'), right: thin('FFFFFF'), insideHorizontal: thin('FFFFFF'), insideVertical: thin('FFFFFF') },
    rows: [new TableRow({ height: { value: 80, rule: HeightRule.EXACT }, children: [1, 2, 3, 4, 5].map(n => new TableCell({ width: { size: cw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].c, color: 'auto' }, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [new Paragraph({ spacing: { after: 0, line: 60, lineRule: 'exact' }, children: [new TextRun({ text: '', size: 2 })] })] })) })] });
}

const logo = fs.readFileSync(path.join(__dirname, 'mbi-mark.png'));
const VERSION = SHORT ? 'Short Version 2.0' : 'Version 4.1';

// =====================================================================
// FULL VERSION
// =====================================================================
function fullDoc() {
  const g = U.glance;
  const front = [
    new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [new TextRun({ text: `Example unit  ·  MBI Unit Template ${VERSION}`, size: 16, color: SOFT })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 60, line: 240, lineRule: 'auto' }, children: [new ImageRun({ type: 'png', data: logo, transformation: { width: 80, height: 80 }, altText: { title: 'MBI logo', description: 'Model-Based Inquiry logo: five colored bands, one for each stage', name: 'MBI logo' } })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 }, children: [new TextRun({ text: 'MODEL-BASED INQUIRY  ·  EXAMPLE UNIT', size: 18, bold: true, color: SOFT, characterSpacing: 40 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 160, line: 264, lineRule: 'auto' }, children: [new TextRun({ text: U.title, font: DISPLAY, bold: true, size: 44, color: INK })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, children: [new TextRun({ text: U.byline, size: 21, color: INK })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 300 }, children: [new TextRun({ text: U.focusLine, size: 19, color: SOFT })] }),
    ...(U.adapted ? [P([{ soft: U.adapted }], { run: { size: 17, italics: true }, para: { alignment: AlignmentType.CENTER, spacing: { after: 240 } } })] : []),
    P(['This is a complete MBI unit written on the ', { link: L.template, t: 'MBI Unit Development Template' }, ` (${VERSION}). It is one of several `, { link: L.units, t: 'example units' }, ' on the MBI website. Use it to see how a finished unit answers each part of the template.']),
    ...(FINAL && JSON.stringify(U).includes('"flag":true') ? [P([{ soft: 'A few parts that are new in the version 4.1 template (for example, Unit at a Glance and the access and identity notes in Stage 1, Part B) were drafted by the MBI team in December 2026, based on the authors’ unit.' }], { run: { size: 17, italics: true } })] : []),
    new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: 'How to read this unit', color: INK })] }),
    ...[
      ['Each template prompt has a ', { b: 'colored bar' }, ' on its left. The ', { b: 'shaded box' }, ' under it is how the unit authors answered it.'],
      [{ b: 'Blue links' }, ' (including every stage and part heading) open the online Template guide, with more worked examples and a Check your draft list for each part.'],
      ['To jump between stages and parts, turn on ', { b: 'View > Navigation Pane' }, ' in Word, or use the bookmarks in the PDF.'],
      ...(U.readNote ? [U.readNote] : []),
    ].map(s => new Paragraph({ numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, children: runs(s) })),
    new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { before: 280, after: 120 }, children: [new TextRun({ text: 'The five stages', color: INK })] }),
    stageMap(),
  ];
  const glance = [
    new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun({ text: 'Unit at a Glance', font: DISPLAY, color: INK, size: 34 })] }),
    P([{ soft: 'A one-page summary of the unit for colleagues and reviewers.' }]),
    fields(0, [
      ['Unit author(s)', null, g.authors], ['Unit title', null, g.title], ['Science area focus', null, g.focus],
      ['Grade level', null, g.grade], ['Approximate length', 'Number of class days', g.length],
      ['Performance expectations', 'Codes from Stage 1, Part A', g.pes],
      ['Anchoring phenomenon', 'From Stage 1, Part C', g.phenomenon],
      ['Driving question', 'From Stage 1, Part C', g.dq],
      ['Social justice connection', 'Optional, from Stage 1, Part B', g.justice],
    ], 2700),
  ];
  const s1 = U.s1, s2 = U.s2, s3 = U.s3, s4 = U.s4, s5 = U.s5;
  const st1 = [
    ...stageHeading(1),
    intro('This first stage of MBI focuses on the intellectually rigorous work of unpacking standards, developing an anchoring phenomenon and driving question, and identifying the equity approaches and science ideas students will need to build a scientific explanation of the phenomenon and/or propose justice-conscious solutions to problems. You also plan “with the end in mind” by drafting a target explanation and final model to use as learning targets throughout the unit.'),
    partHeading(1, 'A', 'Unpack the Standards', 'h.klrwkic0xfal'),
    intro('Use the NGSS resources linked below, which are built on the Framework for K-12 Science Education, to identify the Disciplinary Core Ideas (DCIs), DCI progressions, and Performance Expectations that will make up the student learning targets of the unit.'),
    stepHeading(1, 'Step 1. Identify the disciplinary core ideas'),
    prompt(1, ['Based on your science area focus, identify the appropriate ', { link: L.dciMatrix, t: 'disciplinary core idea(s)', b: true }, ' (DCIs). Include both the DCI (e.g., MS-LS2) and applicable sub-DCIs (e.g., MS-LS2.A).']),
    box(1, s1.A1),
    stepHeading(1, 'Step 2. Trace the DCI progressions'),
    P('The progressions help you draw on what students learned before and see how today’s learning will be useful later.'),
    prompt(1, ['Identify the ', { link: L.dciMatrix, t: 'DCI grade band progressions', b: true }, ' for each of your DCIs. What does each progression say about your DCIs in the grade bands just before and after yours?']),
    fields(1, [['Previous grade band', 'If applicable', s1.A2.prev], ['Target grade band', null, s1.A2.target], ['Next grade band', 'If applicable', s1.A2.next]]),
    stepHeading(1, 'Step 3. Summarize the DCIs'),
    prompt(1, ['In your own words, explain why these are core ideas in science and which aspects are most important for student understanding.'], 'About one paragraph'),
    box(1, s1.A3),
    stepHeading(1, 'Step 4. Identify the performance expectations'),
    prompt(1, ['Identify the relevant ', { link: L.pes, t: 'Performance Expectations', b: true }, ' you are working toward. Include both the code (e.g., MS-ESS2-1) and the description.']),
    box(1, s1.A4),
    help(1, 'h.klrwkic0xfal', [['Unpacking the standards', L.unpack]]),

    partHeading(1, 'B', 'Teaching for Equity and Social Justice', 'h.c4iuky4w1i2a'),
    intro(['This part guides you in building equity and social justice into your unit. It draws on ', { link: L.equity, t: 'four equity-oriented approaches' }, ' that ask you to reflect not only on what you teach, but also on why and how you teach it.']),
    stepHeading(1, 'Getting started: access and identity (Approaches 1 and 2)'),
    prompt(1, ['Brief notes on access and identity. These are revisited when planning tasks in Stage 3.']),
    fields(1, [
      ['Access', 'Approach 1. How will every student get into the unit’s tasks?', s1.Bacc],
      ['Identity', 'Approach 2. Who will students see doing this science?', s1.Bid],
    ], 3000),
    stepHeading(1, 'Step 1. Center students’ community, cultural, and individual resources (Approach 3)'),
    prompt(1, ['Describe how your unit will draw on and celebrate the strengths, knowledge, and experiences your students bring from their communities and cultures.']),
    box(1, s1.B1),
    stepHeading(1, 'Step 2 (optional). Connect science learning to social justice issues'),
    P(['This step extends a unit with a social justice dimension (', { link: L.equity, t: 'Approach 4' }, '). The ', { link: L.sjc, t: 'JuST framework' }, ' offers stage-by-stage moves for centering justice across a unit.']),
    prompt(1, ['If you add a social justice dimension, briefly describe the issue, how it connects to your science content, and how students will investigate its causes and consider possible actions.']),
    box(1, isEmpty(s1.B2) ? 'Not included in this unit.' : s1.B2),
    help(1, 'h.c4iuky4w1i2a', [['Social justice connections', L.sjc], ['Phenomena with a justice connection', L.phenJustice]]),

    partHeading(1, 'C', 'Identify a Scientifically Rich, Complex Anchoring Phenomenon', 'h.nij5owl4a984'),
    intro(['The anchoring phenomenon is the real-world event students work to explain; explaining it is the purpose for engaging in the unit. Need ideas? Browse ', { link: L.phen, t: 'Phenomena ideas' }, '.']),
    stepHeading(1, 'Step 1. Describe the phenomenon'),
    prompt(1, ['Describe a scientifically rich, complex phenomenon that will require students to use multiple science ideas central to your DCIs to explain.']),
    box(1, s1.C1),
    stepHeading(1, 'Step 2. List resources for yourself'),
    prompt(1, ['List resources (websites, articles, books, etc.) that help you, the teacher, better understand the anchoring phenomenon.']),
    box(1, s1.C2),
    stepHeading(1, 'Step 3. Develop a driving question'),
    P(['If your unit includes a social justice aim, orient the driving question toward both the scientific explanation and social interrogation and action. The ', { link: L.dq, t: 'Driving question makeover' }, ' shows how to move a question from what, to how, to why.']),
    prompt(1, ['Write the driving question that frames the anchoring phenomenon for students.']),
    box(1, s1.C3),
    help(1, 'h.nij5owl4a984', [['Phenomena and driving questions', L.phenDQ]]),

    partHeading(1, 'D', 'Provide a Target Written Explanation', 'h.l10dfx55yk4s'),
    intro('The target explanation helps you identify which science ideas are important for explaining the phenomenon, so you can plan when and how each idea is introduced across the unit.'),
    prompt(1, ['Write a target explanation of the phenomenon at your students’ grade level. Show how science ideas work together to explain the event. If your unit has a social justice aim, also address how the issue arose and what can be done about it.'], 'Usually one to two paragraphs'),
    box(1, s1.D),
    help(1, 'h.l10dfx55yk4s', [['Explanation', L.explanation], ['Target explanation AI prompt', L.ai + '#target-explanation']]),

    partHeading(1, 'E', 'Construct an Example Final Model', 'h.rfb61oyn751k'),
    intro('Drafting a final model gives a vision of what a student model might include (one possibility among many) before teaching the unit.'),
    prompt(1, ['Construct an example final model you would expect students to develop over the unit. Include the system boundaries, the components of the system, connections between components, the “unseen” mechanisms at work, labels, and text boxes.']),
    box(1, s1.E),
    help(1, 'h.rfb61oyn751k', [['Models and modeling', L.models]]),

    partHeading(1, 'F', 'Identify Science Ideas', 'h.lq8v0akjs6yw', 'Revisit and finalize Part A'),
    intro('Using the final model and target explanation, identify the science ideas that are essential for explaining the phenomenon. Then choose at least one task for each idea to use in Stage 3.'),
    stepHeading(1, 'Step 1. Name the science ideas'),
    prompt(1, ['From your target explanation and final model, identify the science ideas students need to explain the phenomenon. They are in the left column below.']),
    stepHeading(1, 'Step 2. Match a task to each idea'),
    prompt(1, ['For each science idea, choose one task, reading, video, simulation, or investigation that will help students understand the idea and begin to see how it helps explain the phenomenon. It is in the right column.']),
    ideasTable(s1.F),
    help(1, 'h.lq8v0akjs6yw', [['Identifying science ideas', L.ideas]]),
  ];
  const st2 = [
    ...stageHeading(2),
    intro('The second stage of MBI is the first enacted in the classroom with students. It involves introducing the anchoring phenomenon and driving question; eliciting and making public students’ initial ideas and experiences through an initial public record; and constructing and sharing initial models of the phenomenon. This stage usually takes the first one or two days of the unit.'),
    partHeading(2, 'A', 'Introduce the Anchoring Phenomenon and Driving Question', 'h.i1m3h8nqyxsp'),
    prompt(2, ['Describe how you will introduce the phenomenon and the driving question, and how students will first notice and wonder about it.']),
    box(2, s2.A),
    help(2, 'h.i1m3h8nqyxsp', [['Phenomena and driving questions', L.phenDQ]]),
    partHeading(2, 'B', 'Elicit Students’ Initial Ideas, Experiences, and Hypotheses while Creating the ‘Initial Hypotheses List’ Public Record', 'h.qso6n9b6196u'),
    prompt(2, ['Describe how you will draw out students’ ideas, experiences, and hypotheses, and how you will record them on the Initial Hypotheses List.']),
    box(2, s2.B),
    help(2, 'h.qso6n9b6196u', [['Public records', L.records], ['Student ideas as resources', L.studentIdeas]]),
    partHeading(2, 'C', 'Construct and Share Initial Group Models', 'h.dcdcfm5ub3tw'),
    prompt(2, ['Describe how groups will construct their initial models (including any model template or conventions) and how they will share them with the class.']),
    box(2, s2.C),
    help(2, 'h.dcdcfm5ub3tw', [['Models and modeling', L.models], ['Share-out sessions', L.shareOut]]),
  ];
  const st3 = [
    ...stageHeading(3),
    intro('The goal of the third stage is to support ongoing changes in students’ thinking through learning experiences that help them coordinate their own ideas with powerful ideas in science to build a scientific explanation of the anchoring phenomenon. Revising and testing students’ models is central to this stage. It makes up the majority of the unit.'),
    partHeading(3, 'A', 'Develop Unit Task Outline', 'h.kp8aw6lfrp3i'),
    intro(['Each purposeful task card shows how the science idea is introduced, how the task is launched and run, and how the summary table is updated, with the target DCIs, ', { link: L.sep, t: 'Science and Engineering Practices (SEPs)' }, ', and ', { link: L.ccc, t: 'Crosscutting Concepts (CCCs)' }, '. The Mid-Unit Model Revision sits where it falls in the unit.']),
    keyLine(),
    taskTable(s3.tasks),
    ...(s3.note ? [P([{ soft: s3.note }], { run: { size: 17 } })] : []),
    help(3, 'h.kp8aw6lfrp3i', [['Purposeful tasks and lesson outlines', L.tasks]]),
    partHeading(3, 'B', 'Draft Summary Table', 'h.kh1t05c0i7tn'),
    intro('The Summary Table records each task, what students learned about the science ideas, and how the task helps explain the anchoring phenomenon. In class, the entries are written together, with the goal of reaching consensus statements.'),
    prompt(3, ['Draft possible responses for each task. Aim for full sentences, no more than two per box.']),
    summaryTable(s3.summary),
    help(3, 'h.kh1t05c0i7tn', [['Public records', L.records]]),
  ];
  const st4 = [
    ...stageHeading(4),
    intro('The goal of the fourth stage is to build consensus as a class about the scientific explanation of the anchoring phenomenon and to move toward the unit’s final summative assessment.'),
    partHeading(4, 'A', 'Finalize the Models', 'h.s2rtqa9yt0sh'),
    prompt(4, ['Describe how students will construct their final models.']),
    box(4, s4.A),
    help(4, 'h.s2rtqa9yt0sh', [['Models and modeling', L.models]]),
    partHeading(4, 'B', 'Facilitate a Consensus Building Discussion', 'h.o7gqeqfa4dgg'),
    prompt(4, ['Describe how you will facilitate a consensus building discussion.']),
    box(4, s4.B),
    help(4, 'h.o7gqeqfa4dgg', [['Facilitating productive discussions', L.discussions]]),
    partHeading(4, 'C', 'Build the ‘Gotta Have Checklist’', 'h.o8t8o3o0iwgx'),
    prompt(4, ['Describe how you will facilitate building the Gotta Have Checklist and map its ideas to evidence from the tasks.']),
    box(4, s4.C),
    help(4, 'h.o8t8o3o0iwgx', [['Public records', L.records]]),
  ];
  const st5 = [
    ...stageHeading(5),
    intro('In the final stage, students argue for their ideas in writing to convince their peers and the teacher that their explanation of the anchoring phenomenon is scientifically valid, through peer review and revision.'),
    partHeading(5, 'A', 'Write the Final Evidence-Based Explanations', 'h.3sy3bpkt13f9'),
    prompt(5, ['Describe how you will facilitate and scaffold the writing of the evidence-based explanations.']),
    box(5, s5.A),
    help(5, 'h.3sy3bpkt13f9', [['Explanation', L.explanation]]),
    partHeading(5, 'B', 'Provide Example Final Evidence-Based Explanation', 'h.my7asmrhb6go'),
    prompt(5, ['Write an evidence-based explanation at the level you would expect from your students at the end of the unit.'], 'Usually two to three paragraphs'),
    box(5, s5.B),
    help(5, 'h.my7asmrhb6go'),
    partHeading(5, 'C', 'Facilitate Peer Review', 'h.fqqckpxe9yxj'),
    prompt(5, ['Describe how you will facilitate and scaffold the peer review process.']),
    box(5, s5.C),
    help(5, 'h.fqqckpxe9yxj', [['Peer review', L.peer]]),
    partHeading(5, 'D', 'Finalize Evidence-Based Explanations', 'h.ue95mmrki1sq'),
    prompt(5, ['Describe how you will facilitate students’ reflection on the peer review feedback and the revision of their written explanations.']),
    box(5, s5.D),
    help(5, 'h.ue95mmrki1sq'),
    partHeading(5, 'E', 'Evaluate the Final Evidence-Based Explanation', 'h.tt8znqt3jpl7'),
    prompt(5, ['Provide a rubric for evaluating the final evidence-based explanation.']),
    box(5, s5.E),
    help(5, 'h.tt8znqt3jpl7', [['Assessing MBI', L.assess]]),
  ];
  const ex = (k, n) => {
    const lst = (U.extras || {})[k] || [];
    if (!lst.length) return [];
    return [
      new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: 'From the original unit', font: DISPLAY, bold: true, color: S[n].dark, size: 26 })], border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: S[n].line, space: 4 } } }),
      P([{ soft: 'Parts of the original unit that the version 4.1 template has no separate place for.' }], { run: { size: 18 } }),
      ...lst.flatMap(e => [prompt(n, [e.label]), box(n, e.b), spacer(8)]),
    ];
  };
  return [...front, ...glance, ...st1, ...ex('s1', 1), ...st2, ...ex('s2', 2), ...st3, ...ex('s3', 3), ...st4, ...ex('s4', 4), ...st5, ...ex('s5', 5)];
}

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
      new TableRow({ height: { value: 1100, rule: HeightRule.ATLEAST }, children: [1, 2, 3, 4, 5].map(n => new TableCell({ width: { size: cw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: S[n].tint, color: 'auto' }, margins: { top: 100, bottom: 100, left: 120, right: 100 }, children: [
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: short[n], bold: true, size: 18, color: INK })] }),
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: parts[n], size: 16, color: SOFT })] }),
        new Paragraph({ spacing: { after: 0 }, children: [new InternalHyperlink({ anchor: 'stage' + n, children: [new TextRun({ text: 'Go to Stage ' + n, style: 'Hyperlink', size: 16 })] })] }),
      ] })) }),
    ],
  });
}

function ideasTable(rows) {
  const a = 600, b = 4380, c = W - a - b, s = S[1];
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: cellM(), children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const cell = (w, fill, v, flagOK = true) => {
    const { blocks, flag, note } = norm(v); const fl = flag && !FINAL;
    return new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : fill, color: 'auto' }, margins: cellM(), children: [...(flag ? flagNote(note) : []), ...rb(blocks, w - 280)] });
  };
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [a, b, c], borders: boxBorders(s.line),
    rows: [
      new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('', a), hdr('Science idea (Step 1)', b), hdr('Task that builds it (Step 2)', c)] }),
      ...rows.map((r, k) => new TableRow({ cantSplit: true, children: [
        new TableCell({ width: { size: a, type: WidthType.DXA }, margins: cellM(), children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: r.letter || String.fromCharCode(65 + k), font: DISPLAY, bold: true, size: 24, color: s.dark })] })] }),
        cell(b, s.tint, r.idea), cell(c, s.tint, r.task),
      ] })),
    ],
  });
}
function cellM() { return M; }

const C3 = { dci: 'FCE5CD', sep: 'C9DAF8', ccc: 'D9EAD3' };
function keyLine() {
  return new Paragraph({ spacing: { after: 100 }, children: [
    new TextRun({ text: 'Key:  ', size: 17, color: SOFT }),
    new TextRun({ text: ' DCI ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.dci, color: 'auto' } }), new TextRun({ text: ' disciplinary core idea    ', size: 17, color: SOFT }),
    new TextRun({ text: ' SEP ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.sep, color: 'auto' } }), new TextRun({ text: ' science and engineering practice    ', size: 17, color: SOFT }),
    new TextRun({ text: ' CCC ', size: 17, bold: true, shading: { type: ShadingType.CLEAR, fill: C3.ccc, color: 'auto' } }), new TextRun({ text: ' crosscutting concept', size: 17, color: SOFT }),
  ] });
}
function taskTable(tasks) {
  const lw = 2700, rw = W - lw, s = S[3];
  const lab = (t, extra) => new Paragraph({ spacing: { before: 80, after: 40 }, keepNext: true, children: [new TextRun({ text: t, bold: true, size: 18 }), ...(extra ? [new TextRun({ text: extra, size: 16, color: SOFT, italics: true })] : [])] });
  const lfill = (color, v) => {
    const { blocks, flag } = norm(v);
    const fl = flag && !FINAL;
    const kids = [...(fl ? [new Paragraph({ spacing: { after: 20 }, children: [new TextRun({ text: 'DRAFT', bold: true, size: 13, color: FLAG.ink, characterSpacing: 20 })] })] : []), ...rb(blocks, lw - 460, { run: { size: 18 } })];
    return new Table({ width: { size: lw - 280, type: WidthType.DXA }, columnWidths: [lw - 280], borders: boxBorders(fl ? FLAG.line : (color === 'F4F5F7' ? 'D9DCE2' : color)),
      rows: [new TableRow({ children: [new TableCell({ width: { size: lw - 280, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : color, color: 'auto' }, margins: { top: 40, bottom: 40, left: 80, right: 80 }, children: kids })] })] });
  };
  const rfill = (v) => {
    const { blocks, flag, note } = norm(v); const fl = flag && !FINAL;
    return new Table({ width: { size: rw - 280, type: WidthType.DXA }, columnWidths: [rw - 280], borders: boxBorders(fl ? FLAG.line : s.line),
      rows: [new TableRow({ children: [new TableCell({ width: { size: rw - 280, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : s.tint, color: 'auto' }, margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: [...(flag ? flagNote(note) : []), ...rb(blocks, rw - 480, { line: s.line })] })] })] });
  };
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: M, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const extras = t => (t.extra || []).flatMap(e => [lab(e.label), rfill(e.b)]);
  const card = t => new TableRow({ cantSplit: false, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: M, children: [
      new Paragraph({ spacing: { before: 40, after: 40 }, children: [new TextRun({ text: t.num ? `Task ${t.num}` : 'Task', bold: true, font: DISPLAY, size: 24, color: s.dark })] }),
      ...(isEmpty(t.label) ? [] : [new Paragraph({ spacing: { after: 20 }, children: mkRuns(norm(t.label).blocks[0].p, { size: 16, bold: true, color: s.dark }) })]),
      lfill('F4F5F7', t.title),
      lab('Day(s)'), lfill('F4F5F7', t.days),
      lab('DCI'), lfill(C3.dci, t.dci), lab('SEP'), lfill(C3.sep, t.sep), lab('CCC'), lfill(C3.ccc, t.ccc), empty(),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: M, children: [
      lab('Launch the task'),
      lab('   Introduce or highlight the science idea to reason with'), rfill(t.intro),
      ...(isEmpty(t.instr) ? [] : [lab('   Give instructions for completing the task'), rfill(t.instr)]),
      lab('Main task', '  Including back-pocket questions'), rfill(t.main),
      ...(isEmpty(t.tools) ? [] : [lab('Tools and resources'), rfill(t.tools)]),
      ...extras(t),
      lab('Adding to the summary table'), rfill(t.summary), empty(),
    ] }),
  ] });
  const mid = t => new TableRow({ cantSplit: false, children: [
    new TableCell({ width: { size: lw, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, margins: M, children: [
      new Paragraph({ spacing: { before: 80, after: 40 }, children: [new TextRun({ text: 'Mid-Unit Model Revision', bold: true, color: s.dark })] }), lab('Day'), lfill('FFFFFF', t.days),
    ] }),
    new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: M, children: [
      lab('Revise the Initial Hypotheses List'), rfill(t.hyp),
      lab('Facilitate the revision of groups’ models based on the tasks so far'), rfill(t.models),
      ...extras(t), empty(),
    ] }),
  ] });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [lw, rw], borders: boxBorders('C9CDD6'),
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Purposeful task', lw), hdr('Outline', rw)] }), ...tasks.map(t => t.mid ? mid(t) : card(t))] });
}
function summaryTable(rows) {
  const a = 2300, b = 3530, c = W - a - b, s = S[3];
  const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, margins: M, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, color: 'FFFFFF', size: 18 })] })] });
  const cell = (w, fill, v, bold) => {
    const { blocks, flag, note } = norm(v); const fl = flag && !FINAL;
    return new TableCell({ width: { size: w, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: fl ? FLAG.tint : fill, color: 'auto' }, margins: M, children: [...(flag ? flagNote(note) : []), ...rb(blocks, w - 280, { run: { size: 18, ...(bold ? { bold: true } : {}) } })] });
  };
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [a, b, c], borders: boxBorders(s.line),
    rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Task', a), hdr('What we learned about the science ideas', b), hdr('How it helps us explain the phenomenon', c)] }),
      ...rows.map(r => new TableRow({ cantSplit: true, children: [cell(a, 'FFFFFF', r.task, true), cell(b, s.tint, r.learned), cell(c, s.tint, r.helps)] }))] });
}

// =====================================================================
// SHORT VERSION
// =====================================================================
function shortDoc() {
  const band = (n, brk) => {
    const s = S[n];
    return new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: !!brk, keepNext: true, spacing: { before: 200, after: 100, line: 240, lineRule: 'auto' },
      shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' },
      border: { top: { style: BorderStyle.SINGLE, size: 24, color: s.c, space: 0 }, bottom: { style: BorderStyle.SINGLE, size: 24, color: s.c, space: 0 }, left: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 4 }, right: { style: BorderStyle.SINGLE, size: 48, color: s.c, space: 4 } },
      children: [new ExternalHyperlink({ link: G[n], children: [
        new TextRun({ text: `STAGE ${n}   `, font: BODY, bold: true, size: 16, color: s.band, characterSpacing: 30 }),
        new TextRun({ text: s.name, font: DISPLAY, bold: true, size: 24, color: s.band }),
      ] })] });
  };
  const when = (n, label, text) => new Paragraph({ keepNext: true, spacing: { after: 60 }, indent: { left: 140 },
    border: { left: { style: BorderStyle.SINGLE, size: 18, color: S[n].c, space: 6 } },
    children: [new TextRun({ text: label + '  ', bold: true, color: S[n].dark }), new TextRun({ text })] });
  const X = U.short;
  const title = new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [800, W - 800 - 2900, 2900],
    borders: { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none },
    rows: [new TableRow({ children: [
      new TableCell({ width: { size: 800, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER, margins: { top: 0, bottom: 0, left: 0, right: 80 }, children: [new Paragraph({ spacing: { after: 0, line: 240, lineRule: 'auto' }, children: [new ImageRun({ type: 'png', data: logo, transformation: { width: 46, height: 46 }, altText: { title: 'MBI logo', description: 'Model-Based Inquiry logo', name: 'MBI logo' } })] })] }),
      new TableCell({ width: { size: W - 3700, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [
        new Paragraph({ spacing: { after: 0, line: 240, lineRule: 'auto' }, children: [new TextRun({ text: 'Model-Based Inquiry', font: DISPLAY, bold: true, size: 34, color: INK })] }),
        new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Unit Template, Short Version: Example Unit', size: 20, color: SOFT })] }),
      ] }),
      new TableCell({ width: { size: 2900, type: WidthType.DXA }, verticalAlign: VerticalAlign.TOP, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: [
        new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [new TextRun({ text: 'Example unit  ·  Short Version 2.0', size: 15, color: SOFT })] })] }),
    ] })] });
  const tasks = () => {
    const s = S[3], lw = 1500, rw = W - lw;
    const hdr = (t, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: s.c, color: 'auto' }, children: [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t, bold: true, size: 17, color: 'FFFFFF' })] })] });
    const row = t => new TableRow({ cantSplit: true, children: [
      new TableCell({ width: { size: lw, type: WidthType.DXA }, margins: M, shading: t.mid ? { type: ShadingType.CLEAR, fill: 'E6DEF8', color: 'auto' } : undefined, children: [
        new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: t.mid ? 'Mid-Unit Model Revision' : `Task ${t.num}`, bold: true, font: t.mid ? BODY : DISPLAY, size: t.mid ? 17 : 20, color: s.dark })] }),
        ...(t.days ? [new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: (t.mid ? 'Day: ' : 'Day(s): ') + t.days, size: 15, color: SOFT })] })] : []),
      ] }),
      new TableCell({ width: { size: rw, type: WidthType.DXA }, margins: M, shading: { type: ShadingType.CLEAR, fill: s.tint, color: 'auto' }, children: rb(norm(t.desc).blocks, rw - 240) }),
    ] });
    return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [lw, rw], borders: boxBorders(s.line),
      rows: [new TableRow({ tableHeader: true, cantSplit: true, children: [hdr('Purposeful task', lw), hdr('Description and resources  (science idea, what students do, how it adds to the Summary Table)', rw)] }), ...X.tasks.map(row)] });
  };
  return [
    title,
    new Paragraph({ spacing: { before: 140, after: 120 }, children: [
      new TextRun({ text: 'A whole unit planned on the short template. For step-by-step support, use the ' }),
      new ExternalHyperlink({ link: L.template, children: [new TextRun({ text: 'full template', style: 'Hyperlink' })] }),
      new TextRun({ text: X.fullLink ? '; the full version of this unit is on the ' : '.' }),
      ...(X.fullLink ? [new ExternalHyperlink({ link: X.fullLink, children: [new TextRun({ text: 'Example units page', style: 'Hyperlink' })] }), new TextRun({ text: '.' })] : []),
    ] }),
    fields(1, [['Unit title', null, X.title], ['Author(s)', null, X.authors]], 2300),
    band(1),
    fields(1, [
      ['Science area focus', null, X.focus],
      ['Target standards', 'DCIs and PEs', X.standards],
      ['Anchoring phenomenon', null, X.phenomenon],
      ['Driving question', null, X.dq],
      ['Social justice connection', 'Optional', X.justice],
    ], 2300),
    new Paragraph({ keepNext: true, spacing: { before: 120, after: 60 }, indent: { left: 140 }, border: { left: { style: BorderStyle.SINGLE, size: 18, color: S[1].c, space: 6 } }, children: [
      new TextRun({ text: 'Target explanation  ', bold: true, color: S[1].dark }),
      new TextRun({ text: 'The important science ideas are in ' }), new TextRun({ text: 'bold', bold: true }), new TextRun({ text: '.' }),
    ] }),
    box(1, X.target),
    band(2),
    when(2, X.s2when || 'Day 1', X.s2what || 'Introduce the phenomenon, elicit initial ideas and build the Initial Hypotheses List, develop initial group models, and share out models as a whole class.'),
    box(2, X.s2notes),
    band(3, X.breakStage3), // LibreOffice can drop rows when this table splits across pages
    tasks(),
    band(4),
    when(4, X.s4when || 'First day after the final task', X.s4what || 'Groups finalize and share out their models, you lead a consensus building discussion, and the class builds the Gotta Have Checklist.'),
    box(4, X.s4notes),
    band(5),
    when(5, X.s5when || 'Final day(s)', X.s5what || 'Students write individual evidence-based explanations, give peer review, and revise their explanations to turn in.'),
    box(5, X.s5notes),
  ];
}

// ---------- document ----------
const header = new Header({ children: [stripe(), new Paragraph({ spacing: { after: 0 }, children: [] })] });
const footer = new Footer({ children: [new Paragraph({
  tabStops: [{ type: TabStopType.RIGHT, position: W }],
  border: { top: { style: BorderStyle.SINGLE, size: 4, color: 'D9DCE2', space: 6 } },
  children: [
    new TextRun({ text: `MBI Example Unit: ${U.footer}  ·  `, size: SHORT ? 15 : 16, color: SOFT }),
    new ExternalHyperlink({ link: SITE, children: [new TextRun({ text: 'www.modelbasedinquiry.com', size: SHORT ? 15 : 16, color: SOFT })] }),
    new TextRun({ children: ['\t', PageNumber.CURRENT], size: SHORT ? 15 : 16, color: SOFT }),
  ] })] });
const bulletChars = ['•', '◦', '▪', '•', '◦'];
const doc = new Document({
  creator: U.authorsPlain || 'MBI', title: `MBI Example Unit: ${U.title}`, description: `Model-Based Inquiry example unit on the Unit Development Template ${VERSION}`,
  styles: {
    default: { document: { run: { font: BODY, size: BASE, color: INK }, paragraph: { spacing: { after: SHORT ? 80 : 120, line: SHORT ? 264 : 276, lineRule: 'auto' } } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: DISPLAY, bold: true, size: SHORT ? 24 : 34 }, paragraph: { spacing: { before: 0, after: 240 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: DISPLAY, bold: true, size: 26 }, paragraph: { spacing: { before: 360, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: BODY, bold: true, size: 21 }, paragraph: { spacing: { before: 220, after: 60 }, keepNext: true, outlineLevel: 2 } },
    ],
    characterStyles: [{ id: 'Hyperlink', name: 'Hyperlink', basedOn: 'DefaultParagraphFont', run: { color: '0B6FC2', underline: { type: 'single' } } }],
  },
  numbering: { config: [
    { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } } } }] },
    { reference: 'ul', levels: [0, 1, 2, 3, 4].map(l => ({ level: l, format: LevelFormat.BULLET, text: bulletChars[l], alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 300 + 320 * l, hanging: 220 } } } })) },
    { reference: 'ol', levels: [0, 1, 2, 3].map(l => ({ level: l, format: [LevelFormat.DECIMAL, LevelFormat.LOWER_LETTER, LevelFormat.LOWER_ROMAN, LevelFormat.DECIMAL][l], text: `%${l + 1}.`, alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360 + 320 * l, hanging: 300 } } } })) },
  ] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: SHORT ? { top: 900, bottom: 900, left: 1080, right: 1080, header: 450, footer: 450 } : { top: 1080, bottom: 1080, left: 1440, right: 1440, header: 500, footer: 500 } } },
    headers: { default: header }, footers: { default: footer },
    children: SHORT ? shortDoc() : fullDoc(),
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log('ok', OUT); });
