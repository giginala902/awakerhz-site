/* ══════════════════════════════════════════════════════════════
   AwakerHz: renderer dei contenuti data-driven
   Legge i JSON multilingua da assets/data/ e costruisce le sezioni
   nella lingua attiva (window.I18n.lang). Si ri-renderizza al cambio lingua.
   ══════════════════════════════════════════════════════════════ */
(function () {
  const DATA = 'assets/data/';
  const cache = {};

  function lang() { return (window.I18n && window.I18n.lang) || 'en'; }
  function t(o) { if (!o) return ''; return o[lang()] || o.en || o.it || ''; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }

  const UI = {
    usage: { it: 'Uso pratico', en: 'Practical use', es: 'Uso practico' },
    risks: { it: 'Se lo ignori / cautele', en: 'If ignored / cautions', es: 'Si lo ignoras / precauciones' },
    clinical: { it: 'Evidenza clinica/scientifica', en: 'Clinical/Scientific Evidence', es: 'Evidencia clinica/cientifica' },
    historical: { it: 'Documentato storicamente', en: 'Historically Documented', es: 'Documentado historicamente' },
    tradition: { it: 'Tradizione simbolica / ipotesi', en: 'Symbolic Tradition / Hypothesis', es: 'Tradicion simbolica / hipotesis' }
  };

  async function load(name) {
    if (cache[name]) return cache[name];
    const r = await fetch(DATA + name + '.json', { cache: 'no-cache' });
    if (!r.ok) throw new Error('fetch ' + name + ' ' + r.status);
    const j = await r.json();
    cache[name] = j;
    return j;
  }

  function notice(mount, msg) {
    mount.innerHTML = `<div class="notice"><p class="notice-text">${esc(msg)}</p></div>`;
  }

  function evidenceBadge(level) {
    const key = UI[level] ? level : 'clinical';
    return `<span class="kc-badge kc-badge-${esc(key)}">${esc(t(UI[key]))}</span>`;
  }

  function knowledgeCard(item) {
    const img = item.image
      ? `<div class="kc-visual"><img src="${esc(item.image)}" alt="" width="800" height="500" loading="lazy"></div>`
      : '';
    const author = item.author ? `<p class="kc-author">${esc(item.author)}</p>` : '';
    return `<article class="kc-card" id="${esc(item.id || '')}">
      ${img}
      <div class="kc-body">
        ${evidenceBadge(item.evidence)}
        ${author}
        <h3 class="kc-title">${esc(t(item.title))}</h3>
        <p class="kc-blurb">${esc(t(item.blurb))}</p>
        <p class="kc-desc">${esc(t(item.description))}</p>
        <div class="kc-block">
          <p class="kc-label">${esc(t(UI.usage))}</p>
          <p class="kc-text">${esc(t(item.usage))}</p>
        </div>
        <div class="kc-block kc-block-risk">
          <p class="kc-label">${esc(t(UI.risks))}</p>
          <p class="kc-text">${esc(t(item.risks))}</p>
        </div>
      </div>
    </article>`;
  }

  function cardGrid(items) {
    return `<div class="kc-grid">${(items || []).map(knowledgeCard).join('')}</div>`;
  }

  async function renderVideos(mount) {
    let d;
    try { d = await load('videos'); } catch (e) { mount.innerHTML = ''; return; }
    const vids = (d && d.videos) || [];
    if (!vids.length) { mount.innerHTML = ''; return; }
    mount.innerHTML = vids.map(function (v) {
      const tag = v.hz ? '<span class="video-tag">' + esc(v.hz) + '</span> ' : '';
      return '<a class="video-card fi" href="https://www.youtube.com/watch?v=' + esc(v.id) + '" target="_blank" rel="noopener" style="text-decoration:none;color:inherit;display:block">'
        + '<div class="video-thumb" style="position:relative;aspect-ratio:16/9;overflow:hidden">'
        + '<img src="assets/img/video-fallback.svg" alt="' + esc(v.title) + '" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block">'
        + '<span aria-hidden="true" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(7,7,20,.25)"><span style="width:54px;height:54px;border-radius:50%;background:rgba(124,58,237,.92);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="22" height="22" fill="#fff"><path d="M8 5v14l11-7z"/></svg></span></span>'
        + '</div>'
        + '<div class="video-info"><div class="video-title">' + esc(v.title) + '</div>'
        + '<div class="video-meta">' + tag + '<span>' + esc(v.duration || '') + '</span></div></div>'
        + '</a>';
    }).join('');
  }

  async function renderTopics(mount, name) {
    const d = await load(name);
    const intro = d.intro ? `<p class="cat-intro">${esc(t(d.intro))}</p>` : '';
    mount.innerHTML = intro + cardGrid(d.topics || d.items || []);
  }

  function cardProduct(p) {
    return `<div class="content-card">
      <div class="cc-media"><div class="cc-ph">✦</div></div>
      <div class="cc-body">
        <h3 class="cc-title">${esc(t(p.name))}</h3>
        <p class="cc-text">${esc(t(p.desc))}</p>
        <div class="cc-foot"><span class="cc-price">${esc(p.price || '')}</span><span class="cc-link">${esc(soon())}</span></div>
      </div></div>`;
  }
  function soon() {
    return { it: 'In arrivo', en: 'Coming soon', es: 'Proximamente' }[lang()] || 'Coming soon';
  }

  async function renderTabbed(mount, name, cardFn, opts) {
    const d = await load(name);
    const secs = d.sections;
    const ids = secs.map((s, i) => `tab-${name}-${i}`);
    const bar = secs.map((s, i) =>
      `<button class="subtab${i === 0 ? ' active' : ''}" data-target="${ids[i]}" type="button">${esc(t(s.title))}</button>`
    ).join('');
    const rowsMode = !!(opts && opts.rows);
    const panels = secs.map((s, i) => {
      const items = (s.products || s.items || []);
      const inner = items.map(cardFn).join('');
      const wrapClass = (opts && opts.gridClass) || (rowsMode ? 'freq-list' : 'card-grid');
      return `<div class="subpanel${i === 0 ? ' active' : ''}" id="${ids[i]}">
        <p class="cat-intro">${esc(t(s.intro))}</p>
        <div class="${wrapClass}">${inner}</div>
      </div>`;
    }).join('');
    const disclaimer = (opts && opts.disclaimer && d.disclaimer)
      ? `<p class="content-disclaimer">${esc(t(d.disclaimer))}</p>` : '';
    mount.innerHTML = `<div class="subtabs" role="tablist">${bar}</div><div class="subpanels">${panels}</div>${disclaimer}`;
  }

  async function renderGuides(mount) {
    const d = await load('books');
    const intro = d.intro ? `<p class="guides-lead">${esc(t(d.intro))}</p>` : '';
    const themes = (d.themes || []).map(function (theme) {
      const paras = (theme.paragraphs || []).map(p => `<p>${esc(t(p))}</p>`).join('');
      return `<article class="guide-block" id="${esc(theme.id || '')}">
        <h2>${esc(t(theme.title))}</h2>
        ${paras}
      </article>`;
    }).join('');
    mount.innerHTML = `<div class="guides">${intro}${themes}</div>`;
  }

  async function renderAbout(mount) {
    const d = await load('about');
    const paras = (d.paragraphs || []).map(p => `<p class="about-p">${esc(t(p))}</p>`).join('');
    const values = (d.values || []).map(v => `
      <div class="value-card">
        <h3 class="value-title">${esc(t(v.title))}</h3>
        <p class="value-text">${esc(t(v.text))}</p>
      </div>`).join('');
    mount.innerHTML = `
      <p class="about-lead">${esc(t(d.lead))}</p>
      ${paras}
      <div class="about-mission">
        <div class="about-mission-label">${esc({ it: 'La Missione', en: 'The Mission', es: 'La Mision' }[lang()] || 'The Mission')}</div>
        <p class="about-p">${esc(t(d.mission))}</p>
      </div>
      <div class="values-grid">${values}</div>`;
  }

  const RENDERERS = {
    hidden: (m) => renderTopics(m, 'hidden'),
    videos: renderVideos,
    sleep: (m) => renderTopics(m, 'sleep'),
    focus: (m) => renderTopics(m, 'focus'),
    about: renderAbout,
    store: (m) => renderTabbed(m, 'store', cardProduct),
    food: (m) => renderTabbed(m, 'food', knowledgeCard, { disclaimer: true, gridClass: 'kc-grid' }),
    books: renderGuides,
    frequencies: (m) => renderTabbed(m, 'frequencies', knowledgeCard, { gridClass: 'kc-grid' })
  };

  async function renderAll() {
    const mounts = document.querySelectorAll('[data-content]');
    for (const m of mounts) {
      const kind = m.getAttribute('data-content');
      const fn = RENDERERS[kind];
      if (!fn) continue;
      try { await fn(m); }
      catch (e) {
        notice(m, 'Per vedere questa sezione servi il sito da un server locale (es. http://localhost:8123). Il caricamento dei contenuti non funziona aprendo il file direttamente.');
      }
    }
    document.dispatchEvent(new CustomEvent('content:rendered'));
  }

  if (!document.querySelector('[data-content]')) return;
  document.addEventListener('i18n:changed', renderAll);
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => { if (!window.I18n) renderAll(); });
  } else if (!window.I18n) {
    renderAll();
  }
})();
