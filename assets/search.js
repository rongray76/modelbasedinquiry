/* Site search for modelbasedinquiry.com.
   The index (assets/search/index.json) is written by build.py; see search_index.py for its format.
   Opens from the header button, "/" or Ctrl/Cmd+K. /search/?q=... shows the same results on a page.
   Also handles #go=<heading text> links: opens that section (and its <details>) and scrolls to it. */
(function () {
  'use strict';
  var me = document.currentScript;
  var BASE = me ? new URL(me.src, location.href).pathname.replace(/\/assets\/search\.js$/, '') : '';
  var INDEX_URL = BASE + '/assets/search/index.json';

  var KINDS = {
    page: 'Page', guide: 'Teaching guide', stage: 'Template guide', phenomenon: 'Phenomenon',
    unit: 'Example unit', material: 'Classroom material', poster: 'Poster'
  };
  var FILTERS = [
    ['all', 'All', null],
    ['learn', 'Guides and pages', ['page', 'guide', 'stage']],
    ['phenomenon', 'Phenomena', ['phenomenon']],
    ['unit', 'Example units', ['unit']],
    ['material', 'Classroom materials', ['material', 'poster']]
  ];
  var SUGGEST = ['unit template', 'driving question', 'elementary', 'peer review', 'social justice', 'rubric', 'models', 'energy'];
  // A query word on the left also matches the words on the right.
  var SYN = {
    pd: ['professional', 'workshop'], dq: ['driving'], worksheet: ['template', 'handout', 'sheet'],
    printable: ['template', 'handout', 'poster', 'print'], handout: ['handout', 'template'],
    ai: ['ai', 'chatgpt'], k5: ['elementary'], es: ['elementary'], ms: ['middle'], hs: ['high'],
    standards: ['standard', 'ngss', 'dci'], grading: ['assess', 'rubric', 'score'], grade: ['grade', 'assess', 'rubric'],
    assessment: ['assess', 'rubric'], pacing: ['pacing', 'time', 'week'], ell: ['multilingual', 'language', 'english'], equity: ['equity', 'justice'], justice: ['justice', 'equity']
  };
  // Field weights.
  var W = { t: 14, g: 7, h: 6, sub: 4, d: 4, w: 2, x: 1 };

  var docs = null, post = null, vocab = null, loading = null;

  /* ---------- text helpers ---------- */
  function norm(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  }
  function stem(w) {
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y';
    if (w.length > 4 && /(sh|ch|x|ss|z)es$/.test(w)) return w.slice(0, -2);
    if (w.length > 3 && /s$/.test(w) && !/(ss|us|is)$/.test(w)) return w.slice(0, -1);
    return w;
  }
  function words(s) { return (norm(s).match(/[a-z0-9]+/g) || []).map(stem); }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  function url(u) { return /^\//.test(u) ? BASE + u : u; }

  /* ---------- index ---------- */
  function add(word, d, s, f, n) {
    var p = post.get(word);
    if (!p) { p = []; post.set(word, p); }
    p.push([d, s, f, n || 1]);
  }
  function addField(str, d, s, f) {
    var counts = {};
    words(str).forEach(function (w) { counts[w] = (counts[w] || 0) + 1; });
    for (var w in counts) add(w, d, s, f, counts[w]);
  }
  function build(data) {
    docs = data; post = new Map();
    docs.forEach(function (doc, d) {
      addField(doc.t, d, -1, 't');
      addField((doc.g || []).join(' '), d, -1, 'g');
      addField(doc.d, d, -1, 'd');
      addField(doc.w, d, -1, 'w');
      (doc.s || []).forEach(function (sec, s) {
        addField(sec[0], d, s, 'h');
        addField(sec[2], d, s, 'sub');
        addField(sec[3], d, s, 'x');
      });
    });
    vocab = Array.from(post.keys());
  }
  function load() {
    if (docs) return Promise.resolve();
    if (!loading) {
      loading = fetch(INDEX_URL).then(function (r) {
        if (!r.ok) throw new Error('index ' + r.status);
        return r.json();
      }).then(build).catch(function (e) { loading = null; throw e; });
    }
    return loading;
  }

  /* ---------- search ---------- */
  // Index words a query word matches, with how well (1 exact, 0.65 starts with it).
  function expand(term) {
    var alts = [term].concat(SYN[term] || []).map(stem);
    var out = new Map();
    alts.forEach(function (a, i) {
      var q = i === 0 ? 1 : 0.8;
      if (post.has(a)) out.set(a, Math.max(out.get(a) || 0, q));
      if (a.length >= 3) {
        vocab.forEach(function (v) {
          if (v.length > a.length && v.lastIndexOf(a, 0) === 0) out.set(v, Math.max(out.get(v) || 0, q * 0.65));
        });
      }
    });
    return out;
  }

  function search(query) {
    var raw = (norm(query).match(/[a-z0-9]+/g) || []);
    var terms = raw.map(stem).filter(function (t, i, a) { return a.indexOf(t) === i; });
    if (!terms.length) return { results: [], terms: [], partial: false };
    var per = terms.map(function (t) {
      var docScore = new Map(); // doc -> best score for this term
      var secScore = new Map(); // "d:s" -> score for this term
      expand(t).forEach(function (q, w) {
        post.get(w).forEach(function (p) {
          var d = p[0], s = p[1], f = p[2], n = p[3];
          var sc = W[f] * q * (f === 'x' ? 1 + Math.log(n) : 1);
          if (sc > (docScore.get(d) || 0)) docScore.set(d, sc);
          if (s >= 0) {
            var k = d + ':' + s;
            secScore.set(k, (secScore.get(k) || 0) + sc);
          }
        });
      });
      return { docScore: docScore, secScore: secScore };
    });

    function collect(needAll) {
      var scores = new Map();
      per.forEach(function (pt) {
        pt.docScore.forEach(function (sc, d) {
          var e = scores.get(d) || { sum: 0, hits: 0 };
          e.sum += sc; e.hits++;
          scores.set(d, e);
        });
      });
      var out = [];
      scores.forEach(function (e, d) {
        if (needAll && e.hits < terms.length) return;
        var doc = docs[d], score = e.sum * (e.hits / terms.length);
        var tw = words(doc.t + ' ' + (doc.k === 'phenomenon' || doc.k === 'unit' ? '' : (doc.g || []).join(' ')));
        var inTitle = terms.every(function (t) { return tw.some(function (w) { return w.lastIndexOf(t, 0) === 0; }); });
        if (inTitle) score += 12;
        var phrase = raw.length > 1 ? norm(query).trim() : '';
        if (phrase && norm(doc.t).indexOf(phrase) >= 0) score += 10;
        // Best section: the one that matches the most terms, then the highest score.
        var best = -1, bestHits = 0, bestSc = 0;
        (doc.s || []).forEach(function (sec, s) {
          var hits = 0, sc = 0;
          per.forEach(function (pt) { var v = pt.secScore.get(d + ':' + s); if (v) { hits++; sc += v; } });
          if (hits > bestHits || (hits === bestHits && sc > bestSc)) { best = s; bestHits = hits; bestSc = sc; }
        });
        if (inTitle) score += 10 * terms.length / Math.max(1, words(doc.t).length);
        if (terms.length > 1 && bestHits === terms.length) score += 8;
        out.push({ doc: doc, score: score, sec: best, secAll: bestHits === terms.length, inTitle: inTitle });
      });
      out.sort(function (a, b) { return b.score - a.score; });
      return out;
    }
    var res = collect(true), partial = false;
    if (!res.length && terms.length > 1) { res = collect(false); partial = true; }
    return { results: res, terms: terms, partial: partial };
  }

  /* ---------- results ---------- */
  function hiRegex(terms) {
    var parts = terms.filter(function (t) { return t.length >= 2; }).map(function (t) {
      if (t.length > 4) t = t.replace(/[ye]$/, '');
      return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    });
    return parts.length ? new RegExp('\\b(' + parts.join('|') + ')[a-z0-9]*', 'gi') : null;
  }
  function highlight(text, re) {
    if (!re) return esc(text);
    var out = '', last = 0, m;
    re.lastIndex = 0;
    while ((m = re.exec(text))) {
      out += esc(text.slice(last, m.index)) + '<mark>' + esc(m[0]) + '</mark>';
      last = m.index + m[0].length;
      if (!m[0].length) re.lastIndex++;
    }
    return out + esc(text.slice(last));
  }
  function snippet(text, re, len) {
    len = len || 170;
    if (!text) return '';
    var start = 0;
    if (re) {
      re.lastIndex = 0;
      var m = re.exec(text);
      if (m) start = Math.max(0, m.index - 50);
    }
    if (start > 0) { var sp = text.indexOf(' ', start); start = sp > 0 && sp < start + 20 ? sp + 1 : start; }
    var end = Math.min(text.length, start + len);
    if (end < text.length) { var sp2 = text.lastIndexOf(' ', end); if (sp2 > start + 60) end = sp2; }
    return (start > 0 ? '… ' : '') + highlight(text.slice(start, end), re) + (end < text.length ? ' …' : '');
  }

  function itemHTML(r, re, i) {
    var doc = r.doc, sec = r.sec >= 0 ? doc.s[r.sec] : null, card = /^(phenomenon|unit|material|poster)$/.test(doc.k);
    // Go to a section when it, and not the page title, is what matched.
    var toSec = !card && !r.inTitle && sec && sec[1] && r.secAll;
    var href = toSec ? doc.u.replace(/#.*$/, '') + sec[1] : doc.u;
    var title = toSec && sec[0] ? sec[0] : doc.t;
    var kind = doc.k === 'page' ? (doc.p || 'Page') : (KINDS[doc.k] || 'Page');
    var where = '';
    if (toSec && sec[0]) where = doc.k === 'stage' ? doc.p.replace(/^Template guide \u00b7 /, '') + ': ' + doc.t : doc.t;
    else if (doc.k === 'stage') where = doc.p.replace(/^Template guide \u00b7 /, '');
    else if (doc.k === 'material' || doc.k === 'poster') where = doc.p.replace(/^Classroom materials \u00b7 /, '');
    var snip = '';
    if (card) {
      snip = '<span class="sq-q">' + highlight(doc.d || '', re) + '</span>';
      var extraTxt = (sec && sec[3]) || '';
      if (re) re.lastIndex = 0;
      var shown = doc.t + ' ' + (doc.d || '') + ' ' + (doc.g || []).join(' ');
      if (re && !re.test(shown)) {
        if (extraTxt) snip += '<span class="sq-snip">' + snippet(extraTxt, re, 140) + '</span>';
        else if (doc.w) snip += '<span class="sq-snip">Covers: ' + keywordHits(doc.w, re) + '</span>';
      }
    } else {
      var body = sec ? sec[3] : '';
      if (re) re.lastIndex = 0;
      var txt = (r.inTitle && doc.d && !(sec && r.secAll)) ? doc.d : (body || doc.d || '');
      snip = '<span class="sq-snip">' + snippet(txt, re) + '</span>';
    }
    var tags = '';
    if (doc.k === 'phenomenon' || doc.k === 'unit') {
      (doc.g || []).forEach(function (g, j) {
        if (doc.k === 'phenomenon' && j > 0 && g !== 'Social justice') return;
        if (doc.k === 'unit' && j > 1) return;
        tags += '<span class="sq-tag' + (g === 'Social justice' ? ' sj' : '') + '">' + esc(g) + '</span>';
      });
    }
    var file = /\.pdf$/.test(doc.u) ? ' target="_blank" rel="noopener"' : '';
    var extra = '';
    if (doc.x) {
      extra = '<span class="sq-extra">' + doc.x.map(function (x) {
        var dl = /\.docx$/.test(x[1]) ? ' download' : '';
        return '<a href="' + esc(url(x[1])) + '"' + dl + '>' + esc(x[0]) + '</a>';
      }).join('') + '</span>';
    }
    return '<li class="sq-item k-' + doc.k + '" id="sq-' + i + '" role="option">' +
      '<a class="sq-link" href="' + esc(url(href)) + '"' + file + ' data-kind="' + doc.k + '">' +
      '<span class="sq-meta"><span class="sq-kind">' + esc(kind) + (file ? ' \u00b7 PDF' : '') + '</span>' +
      (where ? '<span class="sq-where">' + esc(where) + '</span>' : '') + tags + '</span>' +
      '<span class="sq-title">' + highlight(title, re) + '</span>' + snip + '</a>' + extra + '</li>';
  }
  function keywordHits(w, re) {
    var hits = [];
    (w || '').split(' ').forEach(function (x) { re.lastIndex = 0; if (re.test(x) && hits.length < 4) hits.push(x); });
    return hits.map(function (h) { return '<mark>' + esc(h) + '</mark>'; }).join(', ');
  }

  /* ---------- the search box (dialog or /search/ page) ---------- */
  function Box(root, input, inDialog) {
    var out = root.querySelector('.sd-out');
    var filter = 'all', last = null, active = -1, shown = 30, sentFor = '', sendTimer = null;

    function render() {
      var q = input.value.trim();
      if (!docs) { out.innerHTML = '<p class="sd-note">Loading…</p>'; return; }
      if (q.length < 2) {
        last = null;
        out.innerHTML = '<div class="sd-start"><p class="sd-note">Try searching for</p><div class="sd-sugg">' +
          SUGGEST.map(function (s) { return '<button type="button" data-q="' + esc(s) + '">' + esc(s) + '</button>'; }).join('') +
          '</div></div>';
        return;
      }
      last = search(q);
      var counts = {}, all = last.results;
      FILTERS.forEach(function (f) {
        counts[f[0]] = f[2] ? all.filter(function (r) { return f[2].indexOf(r.doc.k) >= 0; }).length : all.length;
      });
      if (filter !== 'all' && !counts[filter]) filter = 'all';
      var fdef = FILTERS.filter(function (f) { return f[0] === filter; })[0];
      var list = fdef[2] ? all.filter(function (r) { return fdef[2].indexOf(r.doc.k) >= 0; }) : all;
      var re = hiRegex(last.terms);
      var h = '';
      if (all.length) {
        h += '<div class="sd-filters" role="group" aria-label="Show">' + FILTERS.map(function (f) {
          if (f[0] !== 'all' && !counts[f[0]]) return '';
          return '<button type="button" data-f="' + f[0] + '" aria-pressed="' + (f[0] === filter) + '">' +
            esc(f[1]) + ' <span>' + counts[f[0]] + '</span></button>';
        }).join('') + '</div>';
        if (last.partial) h += '<p class="sd-note">No results have every word. These have some of them.</p>';
        h += '<ul class="sd-list" role="listbox" aria-label="Search results">' +
          list.slice(0, shown).map(function (r, i) { return itemHTML(r, re, i); }).join('') + '</ul>';
        if (list.length > shown) h += '<button type="button" class="sd-more">Show ' + Math.min(30, list.length - shown) + ' more</button>';
      } else {
        h += '<div class="sd-none"><p><strong>No results for “' + esc(q) + '.”</strong> Try another word, or browse ' +
          '<a href="' + url('/units-phenomena/phenomena-ideas/') + '">Phenomena ideas</a>, ' +
          '<a href="' + url('/units-phenomena/example-units/') + '">Example units</a>, or ' +
          '<a href="' + url('/support/') + '">Teaching guides</a>.</p>' +
          '<p>Looking for something we don’t have yet? Tell us at ' +
          '<a href="mailto:contact@modelbasedinquiry.com?subject=' + encodeURIComponent('Site search: ' + q) + '">contact@modelbasedinquiry.com</a>.</p></div>';
      }
      out.innerHTML = h;
      setActive(list.length ? 0 : -1);
      queueSend(q, all.length);
    }
    function items() { return out.querySelectorAll('.sq-item'); }
    function setActive(i) {
      var it = items();
      if (active >= 0 && it[active]) it[active].classList.remove('active');
      active = it.length ? Math.max(0, Math.min(i, it.length - 1)) : -1;
      if (active >= 0) {
        it[active].classList.add('active');
        input.setAttribute('aria-activedescendant', it[active].id);
      } else input.removeAttribute('aria-activedescendant');
    }
    function queueSend(q, n) {
      clearTimeout(sendTimer);
      sendTimer = setTimeout(function () { send(q, n); }, 1500);
    }
    function send(q, n) {
      if (!q || q === sentFor || typeof window.gtag !== 'function') return;
      sentFor = q;
      window.gtag('event', 'search', { search_term: q, results_count: n });
    }

    input.addEventListener('input', function () { shown = 30; render(); });
    input.addEventListener('keydown', function (e) {
      var it = items();
      if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1); it[active] && it[active].scrollIntoView({ block: 'nearest' }); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active - 1); it[active] && it[active].scrollIntoView({ block: 'nearest' }); }
      else if (e.key === 'Enter' && active >= 0 && it[active]) {
        e.preventDefault();
        it[active].querySelector('.sq-link').click();
      }
    });
    root.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (b && b.dataset.q) { input.value = b.dataset.q; input.focus(); render(); return; }
      if (b && b.dataset.f) { filter = b.dataset.f; shown = 30; render(); return; }
      if (b && b.classList.contains('sd-more')) { shown += 30; render(); return; }
      var a = e.target.closest('a');
      if (a && last) {
        clearTimeout(sendTimer);
        send(input.value.trim(), last.results.length);
        if (typeof window.gtag === 'function' && a.classList.contains('sq-link')) {
          window.gtag('event', 'select_content', { content_type: 'search_result', item_id: a.getAttribute('href'), search_term: input.value.trim() });
        }
        // Same page, different spot: the browser won't reload, so jump there ourselves.
        var u = new URL(a.href, location.href);
        if (u.pathname === location.pathname && u.hash && !a.target) {
          e.preventDefault();
          if (inDialog) inDialog.close();
          if (location.hash === u.hash) goTo(u.hash); else location.hash = u.hash;
        }
      }
    });
    return { render: render };
  }

  /* ---------- header button and dialog ---------- */
  var dlg = null, dlgBox = null;
  function openDialog(prefill) {
    if (!dlg) {
      dlg = document.createElement('dialog');
      dlg.className = 'search-dlg';
      dlg.setAttribute('aria-label', 'Search the site');
      dlg.innerHTML =
        '<form class="sd-form" action="' + url('/search/') + '" method="get" role="search">' +
        '<svg class="sd-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>' +
        '<input class="sd-input" type="search" name="q" aria-label="Search the site" placeholder="Search units, phenomena, guides, and materials" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true" aria-controls="sd-out-d">' +
        '<button type="button" class="sd-close" aria-label="Close search"><span class="k-esc">Esc</span><span class="k-close">Close</span></button></form>' +
        '<div class="sd-out" id="sd-out-d"></div>';
      document.body.appendChild(dlg);
      var input = dlg.querySelector('.sd-input');
      dlgBox = Box(dlg, input, dlg);
      dlg.querySelector('.sd-close').addEventListener('click', function () { dlg.close(); });
      dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
      dlg.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); });
      dlg.addEventListener('close', function () { var b = document.querySelector('.search-toggle'); if (b) b.focus(); });
    }
    var inp = dlg.querySelector('.sd-input');
    if (typeof prefill === 'string') inp.value = prefill;
    dlg.showModal();
    inp.focus();
    inp.select();
    dlgBox.render();
    load().then(dlgBox.render, function () {
      dlg.querySelector('.sd-out').innerHTML = '<p class="sd-note">Search couldn’t load. Check your connection and try again.</p>';
    });
  }

  function typing(el) {
    return el && (el.isContentEditable || /^(input|textarea|select)$/i.test(el.tagName));
  }
  document.addEventListener('keydown', function (e) {
    if (dlg && dlg.open) return;
    if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) { e.preventDefault(); openDialog(); }
    else if (e.key === '/' && !typing(document.activeElement) && !e.metaKey && !e.ctrlKey && !e.altKey) {
      if (document.querySelector('dialog[open]')) return;
      e.preventDefault(); openDialog();
    }
  });
  document.querySelectorAll('.search-toggle').forEach(function (b) {
    b.addEventListener('click', function () { openDialog(); });
    b.addEventListener('pointerenter', function () { load().catch(function () {}); }, { once: true });
  });

  /* ---------- /search/ page ---------- */
  var page = document.querySelector('[data-search-page]');
  if (page) {
    var pin = page.querySelector('.sd-input');
    var params = new URLSearchParams(location.search);
    pin.value = params.get('q') || '';
    var box = Box(page, pin, null);
    page.querySelector('form').addEventListener('submit', function (e) { e.preventDefault(); });
    pin.addEventListener('input', function () {
      var q = pin.value.trim();
      history.replaceState(null, '', location.pathname + (q ? '?q=' + encodeURIComponent(q) : ''));
    });
    box.render();
    load().then(box.render, function () {
      page.querySelector('.sd-out').innerHTML = '<p class="sd-note">Search couldn’t load. Check your connection and try again.</p>';
    });
    pin.focus();
  }

  /* ---------- #go=<heading> and #id inside closed <details> ---------- */
  function openAndScroll(el) {
    for (var p = el; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true;
    el.classList.add('sq-flash');
    el.scrollIntoView({ block: 'start' });
    setTimeout(function () { el.classList.remove('sq-flash'); }, 2200);
  }
  function goTo(hash) {
    if (!hash || hash.length < 2) return;
    if (hash.lastIndexOf('#go=', 0) === 0) {
      var want = norm(decodeURIComponent(hash.slice(4))).replace(/\s+/g, ' ').trim();
      var els = document.querySelectorAll('main h2, main h3, main summary');
      for (var i = 0; i < els.length; i++) {
        if (norm(els[i].textContent).replace(/\s+/g, ' ').trim() === want) {
          var target = els[i].tagName === 'SUMMARY' ? els[i].parentElement : els[i];
          openAndScroll(target);
          return;
        }
      }
      return;
    }
    var el;
    try { el = document.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) { el = null; }
    if (el && el.closest('details:not([open])')) openAndScroll(el.tagName === 'SUMMARY' ? el.parentElement : el);
  }
  function onHash() { goTo(location.hash); }
  window.addEventListener('hashchange', onHash);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', onHash); else onHash();
})();
