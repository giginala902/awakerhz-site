/* Ask AwakerHz: local matcher. No external APIs. */
(function () {
  const SOURCES = [
    { file: 'food', page: 'health.html', items: d => (d.sections || []).flatMap(s => s.items || []) },
    { file: 'frequencies', page: 'frequencies.html', items: d => (d.sections || []).flatMap(s => s.items || []) },
    { file: 'sleep', page: 'sleep-focus.html', items: d => d.topics || [] },
    { file: 'focus', page: 'sleep-focus.html', items: d => d.topics || [] },
    { file: 'hidden', page: 'hidden-knowledge.html', items: d => d.topics || [] },
    { file: 'books', page: 'books.html', items: d => (d.themes || []).map(theme => ({
      id: theme.id,
      title: theme.title,
      blurb: (theme.paragraphs || [])[0] || {},
      description: (theme.paragraphs || []).slice(1).map(p => p).reduce((acc, p) => ({
        en: [acc.en, p.en].filter(Boolean).join(' '),
        it: [acc.it, p.it].filter(Boolean).join(' '),
        es: [acc.es, p.es].filter(Boolean).join(' ')
      }), {}),
      usage: null,
      risks: null
    })) }
  ];

  const STOP = new Set(['the','and','for','with','have','has','had','this','that','from','your','you','are','was','what','when','how','why','can','cant','cannot','i','a','an','to','of','in','on','my','me','is','it','do','does','ho','hai','ha','il','lo','la','gli','le','un','una','di','da','del','della','che','mi','ti','si','non','per','con','sono','tengo','tiene','el','los','las','de','que','por','para','uno','se','no','es','protocol','protocollo','protocolo','card','scheda','ficha']);

  let guides = null;
  let cards = [];
  let lastQuery = '';

  function lang() { return (window.I18n && window.I18n.lang) || 'en'; }
  function t(obj) { if (!obj) return ''; return obj[lang()] || obj.en || obj.it || ''; }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  }
  function norm(s) {
    return String(s || '')
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/[^a-z0-9\s]/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }
  function tokens(s) {
    return norm(s).split(' ').filter(w => w && !STOP.has(w) && (w.length >= 3 || /^\d+$/.test(w) || w === 'hz'));
  }
  function stemHit(hay, needle) {
    if (!needle) return false;
    const words = hay.split(' ').filter(Boolean);
    if (words.includes(needle)) return true;
    if (needle.length < 5) return false;
    const stem = needle.slice(0, needle.length - 1);
    return words.some(word => word.startsWith(stem) || (word.length >= 5 && needle.startsWith(word)));
  }

  async function loadJson(name) {
    const r = await fetch('assets/data/' + name + '.json', { cache: 'no-cache' });
    if (!r.ok) throw new Error(name);
    return r.json();
  }

  function scoreTopic(query, topic) {
    const q = norm(query);
    let score = 0;
    const bags = []
      .concat(topic.keywords.en || [], topic.keywords.it || [], topic.keywords.es || [], [t(topic.title)]);
    bags.forEach(phrase => {
      const p = norm(phrase);
      if (!p) return;
      if (q === p) score += 24;
      else if (q.includes(p)) score += 14 + Math.min(8, p.length / 3);
      else if (p.includes(q) && q.length >= 5) score += 10;
    });
    const qTokens = tokens(query);
    const keyText = norm(bags.join(' '));
    qTokens.forEach(tok => { if (stemHit(keyText, tok)) score += tok.length >= 6 ? 4 : 3; });
    return score;
  }

  function cardText(card) {
    return [card.title, card.blurb, card.description, card.usage, card.id]
      .map(v => typeof v === 'string' ? v : t(v))
      .join(' ');
  }

  function scoreCard(query, card) {
    const q = norm(query);
    const title = norm([card.title.en, card.title.it, card.title.es, card.id].filter(Boolean).join(' '));
    const body = norm([cardText(card), card.title.en, card.title.it, card.title.es].join(' '));
    const qTokens = tokens(query);
    const numbers = qTokens.filter(tok => /^\d+$/.test(tok));
    const titleWords = title.split(' ');
    if (numbers.some(num => !titleWords.includes(num))) return 0;
    let score = 0;
    let titleHits = 0;
    if (q.length >= 4 && title.includes(q)) score += 16;
    qTokens.forEach(tok => {
      if (stemHit(title, tok)) { score += 8; titleHits += 1; }
      else if (stemHit(body, tok)) score += 2;
    });
    if (!titleHits && score < 16) return 0;
    return score;
  }

  function list(items, cls) {
    return `<ul class="${cls}">${items.map(item => `<li>${esc(item)}</li>`).join('')}</ul>`;
  }

  function cardLink(card) {
    const href = card.page + '#' + encodeURIComponent(card.id);
    const usage = card.usage ? `<p class="ask-card-usage"><span>${esc(t(guides.ui.usage))}</span> ${esc(t(card.usage))}</p>` : '';
    const risks = card.risks ? `<div class="ask-block ask-block-caution"><p class="ask-label-caution">${esc(t(guides.ui.cautions))}</p><p>${esc(t(card.risks))}</p></div>` : '';
    return `<article class="ask-related-card">
      <h3>${esc(t(card.title))}</h3>
      <p class="ask-blurb">${esc(t(card.blurb))}</p>
      <p>${esc(t(card.description))}</p>
      ${usage}
      ${risks}
      <a class="ask-open" href="${esc(href)}">${esc(t(guides.ui.open))}</a>
    </article>`;
  }

  function findCard(source, id) {
    return cards.find(c => c.source === source && c.id === id);
  }

  function renderTopic(topic, extraCards) {
    const related = (topic.related || []).map(ref => findCard(ref.source, ref.id)).filter(Boolean);
    const seen = new Set(related.map(c => c.source + ':' + c.id));
    const extras = extraCards.filter(c => !seen.has(c.source + ':' + c.id)).slice(0, 3);
    const relatedHtml = related.length
      ? `<section class="ask-related"><h2>${esc(t(guides.ui.related))}</h2>${related.map(c => `<a class="ask-related-link" href="${esc(c.page + '#' + c.id)}"><strong>${esc(t(c.title))}</strong><span class="ask-blurb">${esc(t(c.blurb))}</span></a>`).join('')}</section>`
      : '';
    const extraHtml = extras.length
      ? `<section class="ask-related"><h2>${esc(t(guides.ui.cards))}</h2>${extras.map(cardLink).join('')}</section>`
      : '';
    return `<article class="ask-answer">
      <h2>${esc(t(topic.title))}</h2>
      <p class="ask-blurb">${esc(t(topic.blurb))}</p>
      <section class="ask-block">
        <p class="ask-label-steps">${esc(t(guides.ui.steps))}</p>
        ${list(t(topic.steps), 'ask-steps')}
      </section>
      <section class="ask-block ask-block-caution">
        <p class="ask-label-caution">${esc(t(guides.ui.cautions))}</p>
        ${list(t(topic.cautions), 'ask-cautions')}
      </section>
      <section class="ask-block ask-block-flag">
        <p class="ask-label-caution">${esc(t(guides.ui.flags))}</p>
        ${list(t(topic.redFlags), 'ask-flags')}
      </section>
      ${relatedHtml}
      ${extraHtml}
    </article>`;
  }

  function renderCards(matches) {
    return `<section class="ask-answer">
      <h2>${esc(t(guides.ui.cards))}</h2>
      ${matches.map(cardLink).join('')}
    </section>`;
  }

  function renderFallback() {
    return `<article class="ask-answer ask-fallback">
      <h2>${esc(t(guides.ui.fallbackTitle))}</h2>
      <p>${esc(t(guides.ui.fallback))}</p>
    </article>`;
  }

  function answer(query) {
    const box = document.getElementById('askResult');
    if (!box || !guides) return;
    const q = String(query || '').trim();
    lastQuery = q;
    if (!q) {
      box.hidden = false;
      box.innerHTML = `<p class="ask-empty">${esc(t(guides.ui.empty))}</p>`;
      return;
    }
    const topicRanked = guides.topics
      .map(topic => ({ topic, score: scoreTopic(q, topic) }))
      .sort((a, b) => b.score - a.score);
    const cardRanked = cards
      .map(card => ({ card, score: scoreCard(q, card) }))
      .filter(row => row.score >= 8)
      .sort((a, b) => b.score - a.score);
    const best = topicRanked[0];
    box.hidden = false;
    if (best && best.score >= 10) {
      box.innerHTML = renderTopic(best.topic, cardRanked.map(r => r.card));
    } else if (cardRanked.length) {
      box.innerHTML = renderCards(cardRanked.slice(0, 4).map(r => r.card));
    } else {
      box.innerHTML = renderFallback();
    }
  }

  function syncHead() {
    if (!guides) return;
    const title = t(guides.ui.title);
    document.title = title + ' · AwakerHz';
    const meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute('content', t(guides.ui.sub));
  }

  function renderChips() {
    const mount = document.getElementById('askChips');
    if (!mount || !guides) return;
    mount.innerHTML = guides.chips.map(chip =>
      `<button type="button" class="ask-chip" data-query="${esc(t(chip))}">${esc(t(chip))}</button>`
    ).join('');
  }

  function bind() {
    const form = document.getElementById('askForm');
    const input = document.getElementById('askInput');
    const chips = document.getElementById('askChips');
    if (!form || !input) return;
    form.addEventListener('submit', e => {
      e.preventDefault();
      answer(input.value);
    });
    chips.addEventListener('click', e => {
      const btn = e.target.closest('.ask-chip');
      if (!btn) return;
      input.value = btn.getAttribute('data-query') || '';
      answer(input.value);
    });
    document.addEventListener('i18n:changed', () => {
      syncHead();
      renderChips();
      if (lastQuery) answer(lastQuery);
    });
  }

  async function boot() {
    if (!document.getElementById('askForm')) return;
    try {
      guides = await loadJson('ask-guides');
      const loaded = await Promise.all(SOURCES.map(async src => {
        const data = await loadJson(src.file);
        return src.items(data).map(item => Object.assign({ source: src.file, page: src.page }, item));
      }));
      cards = loaded.flat();
      syncHead();
      renderChips();
      bind();
    } catch (e) {
      const box = document.getElementById('askResult');
      if (box) {
        box.hidden = false;
        box.innerHTML = '<p class="ask-empty">Serve il sito da un server locale per leggere le schede.</p>';
      }
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
