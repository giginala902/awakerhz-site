/* ══════════════════════════════════════════════════════════════
   AwakerHz — script comune a tutte le pagine
   - Inietta header (nav) e footer condivisi → un solo punto da modificare.
   - Evidenzia il tab attivo in base a <body data-page="...">.
   - Gestisce: scroll nav, menu mobile, switch lingua, card frequenze, newsletter.
   - Eseguito con defer DOPO i18n-data.js e i18n.js.
   ══════════════════════════════════════════════════════════════ */
(function () {

  const YT = 'https://youtube.com/@AwakerHz';
  const X_URL = 'https://x.com/thereal_Awaker';
  // Swap this to the Fourthwall shop URL when it is ready.
  const SHOP_URL = 'store.html';

  /* ─────────────── HEADER ─────────────── */
  const NAV_ITEMS = [
    { page: 'home',        href: 'index.html',            key: 'nav.home',        en: 'Home' },
    { page: 'frequencies', href: 'frequencies.html',      key: 'nav.frequencies', en: 'Frequencies' },
    { page: 'ask',         href: 'ask.html',              key: 'nav.ask',         en: 'Ask AwakerHz', short: 'Ask' },
    { page: 'books',       href: 'books.html',            key: 'nav.books',       en: 'Guides' },
    { page: 'health',      href: 'health.html',           key: 'nav.health',      en: 'Health & Food' },
    { page: 'sleepfocus',  href: 'sleep-focus.html',      key: 'nav.sleepfocus',  en: 'Sleep & Focus' },
    { page: 'hidden',      href: 'hidden-knowledge.html', key: 'nav.hidden',      en: 'Hidden Knowledge' }
  ];

  const STORE_ICON = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.2 8.2h11.6l-1 11.2H7.2L6.2 8.2Z"/><path d="M9 8.2V7a3 3 0 0 1 6 0v1.2"/></svg>';

  function storeButton(extraCls) {
    return `<a class="nav-store-btn ${extraCls || ''}" href="${SHOP_URL}" data-shop-link data-page-link="store">${STORE_ICON}<span data-i18n="nav.store">Store</span></a>`;
  }

  function navLabel(i, shortOk) {
    if (shortOk && i.short) {
      return `<span class="nav-label-full" data-i18n="${i.key}">${i.en}</span><span class="nav-label-short" data-i18n="nav.ask.short">${i.short}</span>`;
    }
    return `<span data-i18n="${i.key}">${i.en}</span>`;
  }

  function navLinks(cls) {
    return NAV_ITEMS.map(i =>
      `<a class="${cls}" data-page-link="${i.page}" href="${i.href}">${navLabel(i, false)}</a>`
    ).join('');
  }

  function langSwitch(extraCls) {
    return `<div class="lang-switch ${extraCls || ''}">
        <button class="lang-btn" data-lang="it" type="button">IT</button>
        <button class="lang-btn" data-lang="en" type="button">EN</button>
        <button class="lang-btn" data-lang="es" type="button">ES</button>
      </div>`;
  }

  const HEADER = `
    <div class="site-chrome">
      <nav id="mainNav">
        <a href="index.html" class="nav-logo">AWAKERHZ</a>
        <ul class="nav-links">
          ${NAV_ITEMS.map(i => `<li><a data-page-link="${i.page}" href="${i.href}">${navLabel(i, true)}</a></li>`).join('')}
        </ul>
        <div class="nav-end">
          ${storeButton('')}
          <button class="nav-ham" type="button" aria-label="Menu" id="navHam">☰</button>
        </div>
      </nav>
      <div class="lang-bar" id="langBar" role="navigation" aria-label="Language">
        ${langSwitch('lang-switch-bar')}
      </div>
    </div>
    <div class="nav-mobile" id="mobileMenu">
      ${navLinks('')}
      ${storeButton('nav-store-btn-mobile')}
    </div>`;

  const FOOTER = `
    <footer>
      <div class="footer-bar"></div>
      <div class="footer-logo">AWAKERHZ</div>
      <div class="footer-tagline" data-i18n="footer.tagline">Awaken body, mind and consciousness</div>
      <div class="footer-links">
        <a href="${X_URL}" target="_blank" rel="noopener noreferrer">X</a>
        <a href="${SHOP_URL}" data-shop-link data-i18n="nav.store">Store</a>
        <a href="frequencies.html" data-i18n="nav.frequencies">Frequencies</a>
        <a href="ask.html" data-i18n="nav.ask">Ask AwakerHz</a>
        <a href="books.html" data-i18n="nav.books">Guides</a>
        <a href="health.html" data-i18n="nav.health">Health &amp; Food</a>
        <a href="mailto:contact@awakerhz.com">contact@awakerhz.com</a>
      </div>
      <div class="footer-links" style="margin-top:8px;font-size:.82rem;opacity:.75">
        <a href="privacy.html">Privacy</a>
        <a href="cookies.html">Cookie Policy</a>
        <a href="terms.html">Terms</a>
        <a href="disclaimer.html">Disclaimer</a>
      </div>
      <div class="footer-copy" data-i18n="footer.copy">© 2026 AwakerHz  ·  awakerhz.com  ·  All rights reserved</div>
    </footer>`;

  /* ─────────────── MOUNT ─────────────── */
  function mount() {
    const h = document.getElementById('site-header');
    const f = document.getElementById('site-footer');
    if (h) h.innerHTML = HEADER;
    if (f) f.innerHTML = FOOTER;

    // tab attivo
    const page = document.body.getAttribute('data-page');
    if (page) {
      document.querySelectorAll('[data-page-link="' + page + '"]').forEach(a => a.classList.add('active'));
    }

    wireNav();
    wireLang();
    wireFreqRows();
    wireSubtabs();
    wireSocials();
    wireShopLinks();
    wireNewsletter();
    wireFadeIn();
    cookieBanner();
    wireShare();

    if (window.I18n) window.I18n.init();
  }

  /* ─────────────── NAV behaviour ─────────────── */
  function wireNav() {
    const nav = document.getElementById('mainNav');
    if (nav) {
      const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 50);
      addEventListener('scroll', onScroll, { passive: true });
      onScroll();
    }
    const ham = document.getElementById('navHam');
    if (ham) ham.addEventListener('click', toggleMenu);

    // chiudi il menu cliccando fuori o su un link
    document.addEventListener('click', e => {
      const menu = document.getElementById('mobileMenu');
      if (!menu) return;
      if (e.target.closest('#mobileMenu a')) { menu.classList.remove('open'); return; }
      if (!e.target.closest('#mobileMenu') && !e.target.closest('#navHam')) menu.classList.remove('open');
    });
  }

  function toggleMenu() {
    const menu = document.getElementById('mobileMenu');
    if (menu) menu.classList.toggle('open');
  }
  window.navToggle = toggleMenu; // compat

  /* ─────────────── language switch ─────────────── */
  function wireLang() {
    document.addEventListener('click', e => {
      const b = e.target.closest('.lang-btn');
      if (!b) return;
      if (window.I18n) window.I18n.setLang(b.getAttribute('data-lang'));
      const menu = document.getElementById('mobileMenu');
      if (menu) menu.classList.remove('open');
    });
  }

  /* ─────────────── frequency rows: accordion verticale ─────────────── */
  // Altezza esatta calcolata a runtime → niente clipping in nessuna lingua/larghezza.
  function setRowOpen(row, open) {
    const body = row.querySelector('.freq-row-body');
    const head = row.querySelector('.freq-row-head');
    row.classList.toggle('expanded', open);
    if (head) head.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (body) body.style.maxHeight = open ? (body.scrollHeight + 'px') : '0px';
  }

  function recalcOpenRows() {
    document.querySelectorAll('.freq-row.expanded .freq-row-body').forEach(b => {
      b.style.maxHeight = 'none';
      const h = b.scrollHeight;
      b.style.maxHeight = h + 'px';
    });
  }

  // delega: funziona anche per le righe generate dinamicamente (chakra/binaural)
  // apre una riga e CHIUDE le altre dello stesso gruppo (accordion a singola apertura)
  function toggleRowExclusive(row) {
    if (!row) return;
    const willOpen = !row.classList.contains('expanded');
    if (willOpen) {
      const scope = row.closest('.freq-list') || document;
      scope.querySelectorAll('.freq-row.expanded').forEach(r => { if (r !== row) setRowOpen(r, false); });
    }
    setRowOpen(row, willOpen);
  }

  function wireFreqRows() {
    document.addEventListener('click', (e) => {
      const head = e.target.closest('.freq-row-head');
      if (!head || e.target.closest('a')) return;
      toggleRowExclusive(head.closest('.freq-row'));
    });
    document.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const head = e.target.closest('.freq-row-head');
      if (!head) return;
      e.preventDefault();
      toggleRowExclusive(head.closest('.freq-row'));
    });
    // righe aperte staticamente all'avvio
    document.querySelectorAll('.freq-row.expanded').forEach(r => setRowOpen(r, true));
    // dopo un render dinamico o un cambio lingua → ricalcola le righe aperte
    document.addEventListener('content:rendered', () => requestAnimationFrame(recalcOpenRows));
    document.addEventListener('i18n:changed', () => requestAnimationFrame(recalcOpenRows));
    let rt;
    addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(recalcOpenRows, 150); }, { passive: true });

    // deep-link: apri la scheda della frequenza dall'URL (#528, #freq-528) o scrolla a una sezione (#how-to-use, #about-frequencies)
    function openFreqFromHash() {
      let h = '';
      try { h = decodeURIComponent((location.hash || '').replace(/^#/, '')); } catch (e) { h = (location.hash || '').replace(/^#/, ''); }
      h = h.toLowerCase().trim();
      if (!h) return;
      const num = (h.match(/\d{2,4}/) || [])[0];
      let target = null;
      if (num) {
        target = document.querySelector('.f' + num) ||
          [].slice.call(document.querySelectorAll('.freq-row')).find(function (r) {
            const hz = r.querySelector('.freq-row-hz');
            return hz && hz.textContent.replace(/\D/g, '') === num;
          });
      }
      if (!target) target = document.getElementById(h);
      if (!target) return;
      const panel = target.closest('.subpanel');
      if (panel && !panel.classList.contains('active')) {
        const tb = document.querySelector('.subtab[data-target="' + panel.id + '"]');
        if (tb) tb.click();
      }
      if (target.classList.contains('freq-row')) {
        const scope = target.closest('.freq-list') || document;
        scope.querySelectorAll('.freq-row.expanded').forEach(function (r) { if (r !== target) setRowOpen(r, false); });
        setRowOpen(target, true);
      }
      requestAnimationFrame(function () { target.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
    }
    openFreqFromHash();
    addEventListener('hashchange', openFreqFromHash);
    document.addEventListener('content:rendered', function () { requestAnimationFrame(openFreqFromHash); });
  }

  // sotto-tab (pills): mostra il pannello corrispondente, scope = genitore della barra
  function wireSubtabs() {
    document.addEventListener('click', (e) => {
      const btn = e.target.closest('.subtab');
      if (!btn) return;
      const bar = btn.closest('.subtabs');
      const scope = bar.parentElement;
      const target = btn.getAttribute('data-target');
      bar.querySelectorAll('.subtab').forEach(b => b.classList.toggle('active', b === btn));
      scope.querySelectorAll('.subpanel').forEach(p => p.classList.toggle('active', p.id === target));
      // reset: cambiando tab, chiudi tutte le righe aperte
      scope.querySelectorAll('.freq-row.expanded').forEach(r => setRowOpen(r, false));
    });
  }

  function wireSocials() {}

  function wireShopLinks() {
    document.querySelectorAll('[data-shop-link]').forEach(a => {
      a.setAttribute('href', SHOP_URL);
      if (/^https?:/i.test(SHOP_URL)) {
        a.setAttribute('target', '_blank');
        a.setAttribute('rel', 'noopener noreferrer');
      }
    });
  }

  /* ─────────────── newsletter (Formspree) ─────────────── */
  function wireNewsletter() {
    const form = document.getElementById('nlForm');
    if (!form) return;
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const btn = form.querySelector('button');
      const label = btn.textContent;
      btn.textContent = '…';
      try {
        const r = await fetch(form.action, {
          method: 'POST',
          body: new FormData(form),
          headers: { 'Accept': 'application/json' }
        });
        if (r.ok) {
          form.style.display = 'none';
          const s = document.getElementById('nlSuccess');
          if (s) s.style.display = 'block';
        } else { btn.textContent = label; }
      } catch { btn.textContent = label; }
    });
  }

  /* ─────────────── fade-in on scroll ─────────────── */
  function wireFadeIn() {
    const els = document.querySelectorAll('.fi');
    if (!els.length) return;
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) en.target.classList.add('vis'); });
    }, { threshold: 0.08 });
    els.forEach(el => io.observe(el));
  }

  /* ─────────────── cookie notice (informativo, scelta salvata in localStorage) ─────────────── */
  function cookieBanner() {
    try { if (localStorage.getItem('awk_cookie_ok')) return; } catch (e) { return; }
    const bar = document.createElement('div');
    bar.id = 'awk-cookie';
    bar.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:9999;background:rgba(7,7,20,.97);border-top:1px solid rgba(124,58,237,.4);padding:13px 18px;display:flex;gap:14px;align-items:center;justify-content:center;flex-wrap:wrap;font-size:.88rem;color:#cdd3e0';
    bar.innerHTML = 'We use only essential functionality plus some third-party embeds (YouTube, Google Fonts). See our <a href="cookies.html" style="color:var(--purple-l,#A855F7)">Cookie Policy</a>. <button id="awk-cookie-ok" class="btn btn-primary" style="padding:7px 18px;white-space:nowrap">Got it</button>';
    document.body.appendChild(bar);
    const ok = document.getElementById('awk-cookie-ok');
    if (ok) ok.addEventListener('click', function () { try { localStorage.setItem('awk_cookie_ok', '1'); } catch (e) {} bar.remove(); });
  }

  /* ─────────────── share (YouTube link): Web Share su mobile, copia link su desktop ─────────────── */
  function wireShare() {
    document.addEventListener('click', function (e) {
      const b = e.target.closest('[data-share]');
      if (!b) return;
      e.preventDefault();
      const url = b.getAttribute('data-share');
      if (navigator.share) { navigator.share({ title: 'AwakerHz', url: url }).catch(function () {}); return; }
      if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () {
          const t = b.textContent; b.textContent = 'Link copied'; setTimeout(function () { b.textContent = t; }, 1800);
        }).catch(function () { window.open(url, '_blank'); });
        return;
      }
      window.open(url, '_blank');
    });
  }

  /* go */
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount);
  } else {
    mount();
  }
})();
