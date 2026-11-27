(function () {
  const DATA = window.TBOOK_DATA;
  if (!DATA) {
    document.body.innerHTML = '<div style="padding:48px;font-family:sans-serif">未能加载 data/tbook_data.js，请先运行 build_site.py</div>';
    return;
  }

  const STORAGE_KEY = 'tbook_trader_dale_v4';
  const isMobile = () => window.innerWidth <= 860;
  const THEME_COLORS = {
    paper: '#faf9f6',
    sepia: '#f4eee1',
    sage: '#edf3ee',
    night: '#15171c',
  };

  const defaultState = {
    theme: 'paper',        // paper | sepia | sage | night
    font: 'noto-sans',     // 8 local fonts
    view: 'dashboard',
    bookId: DATA.books[0].id,
    chapterId: DATA.books[0].chapters[0]?.id || '',
    langMode: 'bilingual', // cn | bilingual | split | en
    fontSize: 17,
    lineHeight: 1.9,
    widthMode: 'normal',   // narrow | normal | wide
    cnIndent: false,
    showTerms: true,
    showSummary: true,
    sidebarCollapsed: false,
    zenMode: false,
    completed: {},
    notes: {},
    highlights: {},        // { "bookId/chapterId/blockId": "yellow" | "green" | "rose" }
    scrollPos: {},         // { "bookId/chapterId": scrollTop }
    setupFilter: 'all',
    glossFilter: 'all',
  };

  let state = loadState();
  // Mobile catalog drawer starts closed by default without overwriting desktop preference
  let mobileSidebarOpen = false;

  function loadState() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || 'null');
      if (saved) {
        return {
          ...defaultState, ...saved,
          completed: saved.completed || {},
          notes: saved.notes || {},
          highlights: saved.highlights || {},
          scrollPos: saved.scrollPos || {},
        };
      }
      // Seamless migration from v3 / v2
      const prev = JSON.parse(localStorage.getItem('tbook_trader_dale_v3') || localStorage.getItem('tbook_trader_dale_v2') || '{}');
      return {
        ...defaultState,
        view: prev.view || defaultState.view,
        bookId: prev.bookId || defaultState.bookId,
        chapterId: prev.chapterId || defaultState.chapterId,
        theme: prev.theme || defaultState.theme,
        font: prev.font && prev.font !== 'sans' && prev.font !== 'serif' ? prev.font : defaultState.font,
        langMode: prev.langMode || defaultState.langMode,
        fontSize: prev.fontSize || defaultState.fontSize,
        completed: prev.completed || {},
        notes: prev.notes || {},
      };
    } catch { return { ...defaultState }; }
  }
  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch { }
  }

  let toastTimer = null;
  function showToast(msg) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.classList.remove('hidden');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.add('hidden'), 1800);
  }

  // Restrained glossary matcher (at most 1 highlight per unique term per paragraph)
  const SKIP_GENERIC = new Set(['support', 'resistance', 's/r', 'of', 'vp', 'bid', 'ask', 'passive', 'aggressive', 'combo', 'combos', 'rejection', 'vwap']);
  const glossaryMap = new Map();
  const termPatterns = [];
  for (const g of DATA.glossary) {
    const candidates = [g.term, ...(g.aliases || [])].filter(t => t && t.length >= 3 && !SKIP_GENERIC.has(t.toLowerCase()));
    for (const name of candidates) {
      glossaryMap.set(name.toLowerCase(), g);
      termPatterns.push(name);
    }
    const cnBase = g.cn.replace(/\s*\(.*?\)\s*/g, '').trim();
    if (cnBase.length >= 3 && !cnBase.includes('/')) {
      glossaryMap.set(cnBase.toLowerCase(), g);
      termPatterns.push(cnBase);
    }
  }
  for (const keep of ['POC', 'HVN', 'LVN', 'VWAP', 'AVWAP', 'Delta', 'Footprint', 'Absorption', 'Imbalance', 'RRR', 'ATR']) {
    const g = DATA.glossary.find(x => x.term.toLowerCase() === keep.toLowerCase() || (x.aliases || []).some(a => a.toLowerCase() === keep.toLowerCase()));
    if (g) {
      glossaryMap.set(keep.toLowerCase(), g);
      if (!termPatterns.includes(keep)) termPatterns.push(keep);
    }
  }
  termPatterns.sort((a, b) => b.length - a.length);
  const escRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const termRegex = new RegExp(
    '(' + termPatterns.map(p => (/^[A-Za-z0-9]/.test(p) ? `\\b${escRe(p)}\\b` : escRe(p))).join('|') + ')',
    'gi'
  );

  function escHtml(s) {
    return String(s || '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function highlightTerms(rawText) {
    const safe = escHtml(rawText);
    const seen = new Set();
    return safe.replace(termRegex, (match) => {
      const g = glossaryMap.get(match.toLowerCase());
      if (!g || seen.has(g.term)) return match;
      seen.add(g.term);
      return `<span class="term-hl" data-term="${escHtml(g.term)}">${match}</span>`;
    });
  }

  function getBook(id) { return DATA.books.find(b => b.id === id) || DATA.books[0]; }
  function getChapter(book, id) { return book.chapters.find(c => c.id === id) || book.chapters[0]; }
  function chKey(bId, cId) { return `${bId}/${cId}`; }
  function hlKey(bId, cId, blkId) { return `${bId}/${cId}/${blkId}`; }

  const WIDTH_MAP = { narrow: '650px', normal: '760px', wide: '920px' };
  const LANG_SHORT_LABEL = { cn: '纯中', bilingual: '上下', split: '双栏', en: 'EN' };

  const mobileBackdrop = document.getElementById('mobileBackdrop');
  const pop = document.getElementById('appearancePopover');
  const btnAa = document.getElementById('btnAppearance');
  const sideDrawer = document.getElementById('sideDrawer');
  const drawerBody = document.getElementById('drawerBody');
  const sidebarEl = document.getElementById('sidebar');

  function syncMobileBackdrop() {
    if (!isMobile()) {
      mobileBackdrop.classList.add('hidden');
      return;
    }
    const sidebarVisible = state.view === 'reader' && mobileSidebarOpen;
    const drawerVisible = !sideDrawer.classList.contains('hidden');
    const popVisible = !pop.classList.contains('hidden');
    mobileBackdrop.classList.toggle('hidden', !(sidebarVisible || drawerVisible || popVisible));
  }

  function closeAllMobileSheets() {
    mobileSidebarOpen = false;
    closeDrawer();
    pop.classList.add('hidden');
    btnAa.classList.remove('active');
    applyPrefs();
  }

  mobileBackdrop.onclick = closeAllMobileSheets;

  function applyPrefs() {
    document.documentElement.setAttribute('data-theme', state.theme);
    document.documentElement.setAttribute('data-font', state.font);
    document.documentElement.style.setProperty('--reader-size', `${state.fontSize}px`);
    document.documentElement.style.setProperty('--reader-lh', String(state.lineHeight));
    document.documentElement.style.setProperty('--reader-maxw', WIDTH_MAP[state.widthMode] || '760px');

    const metaTheme = document.getElementById('metaThemeColor');
    if (metaTheme) metaTheme.setAttribute('content', THEME_COLORS[state.theme] || '#faf9f6');

    document.body.classList.toggle('zen-mode', state.zenMode && state.view === 'reader');
    if (!state.zenMode) document.body.classList.remove('zen-reveal');
    document.getElementById('btnZenMode').classList.toggle('active', state.zenMode);

    const effectiveLang = (isMobile() && state.langMode === 'split') ? 'bilingual' : state.langMode;
    const art = document.getElementById('readerArticle');
    art.classList.remove('mode-cn', 'mode-bilingual', 'mode-split', 'mode-en', 'no-terms', 'cn-indent');
    art.classList.add(`mode-${effectiveLang}`);
    if (!state.showTerms) art.classList.add('no-terms');
    if (state.cnIndent) art.classList.add('cn-indent');

    const sum = art.querySelector('.summary-box');
    if (sum) sum.classList.toggle('hidden-summary', !state.showSummary);

    document.querySelectorAll('[data-set-theme]').forEach(b => b.classList.toggle('active', b.dataset.setTheme === state.theme));
    document.querySelectorAll('#langModeGroup button, #topbarLangSwitch button').forEach(b => b.classList.toggle('active', b.dataset.mode === effectiveLang));
    document.querySelectorAll('#fontFamilyGroup button').forEach(b => b.classList.toggle('active', b.dataset.font === state.font));
    document.querySelectorAll('#lineHeightGroup button').forEach(b => b.classList.toggle('active', Number(b.dataset.lh) === Number(state.lineHeight)));
    document.querySelectorAll('#widthGroup button').forEach(b => b.classList.toggle('active', b.dataset.w === state.widthMode));
    document.getElementById('fontSizeVal').textContent = `${state.fontSize}px`;
    document.getElementById('fontRange').value = state.fontSize;
    document.getElementById('chkIndent').checked = state.cnIndent;
    document.getElementById('chkTerms').checked = state.showTerms;
    document.getElementById('chkSummary').checked = state.showSummary;

    const railLangLbl = document.getElementById('railLangLabel');
    if (railLangLbl) railLangLbl.textContent = LANG_SHORT_LABEL[effectiveLang] || '上下';

    const collapsed = isMobile() ? !mobileSidebarOpen : state.sidebarCollapsed;
    sidebarEl.classList.toggle('collapsed', collapsed);
    document.getElementById('btnSidebarToggle').classList.toggle('active', !collapsed);
    const railCat = document.getElementById('railCatalog');
    if (railCat) railCat.classList.toggle('active', isMobile() && mobileSidebarOpen);

    syncMobileBackdrop();
  }

  function setView(viewName) {
    state.view = viewName;
    if (viewName !== 'reader') {
      state.zenMode = false;
      mobileSidebarOpen = false;
    }
    saveState();
    const isReader = viewName === 'reader';
    document.body.classList.toggle('view-reader', isReader);
    document.querySelectorAll('.nav-tab, .m-nav-btn').forEach(b => b.classList.toggle('active', b.dataset.view === viewName));
    document.querySelectorAll('.view-section').forEach(s => s.classList.toggle('active', s.id === `view-${viewName}`));
    sidebarEl.classList.toggle('hidden', !isReader);
    document.getElementById('btnSidebarToggle').classList.toggle('hidden', !isReader);
    document.getElementById('btnZenMode').classList.toggle('hidden', !isReader);
    document.getElementById('readerCrumb').classList.toggle('hidden', !isReader);
    document.getElementById('topbarLangSwitch').classList.toggle('hidden', !isReader);
    document.getElementById('floatingRail').classList.toggle('hidden', !isReader);
    document.getElementById('readerStatusBar').classList.toggle('hidden', !isReader);
    hideParaActionBar();
    hideTermTooltip();
    if (!isReader) {
      closeSplitChart();
      closeDrawer();
      document.getElementById('readProgressBar').style.width = '0%';
    }
    applyPrefs();

    if (viewName === 'dashboard') renderDashboard();
    if (viewName === 'reader') { renderSidebar(); renderChapter(); }
    if (viewName === 'setups') renderSetups();
    if (viewName === 'glossary') renderGlossary();
    if (!isReader) document.getElementById('mainContent').scrollTop = 0;
  }

  // Bespoke minimalist SVG cover motifs for the 3 books
  const COVER_SVGS = {
    '01-volume-profile': `<svg class="book-cover-svg" viewBox="0 0 180 120" fill="currentColor"><rect x="120" y="14" width="48" height="6" rx="2"/><rect x="92" y="24" width="76" height="6" rx="2"/><rect x="52" y="34" width="116" height="7" rx="2" opacity="0.95"/><rect x="24" y="45" width="144" height="8" rx="2"/><rect x="64" y="57" width="104" height="6" rx="2"/><rect x="110" y="67" width="58" height="6" rx="2"/><rect x="84" y="77" width="84" height="6" rx="2"/><rect x="128" y="87" width="40" height="6" rx="2"/><line x1="16" y1="49" x2="170" y2="49" stroke="#f59e0b" stroke-width="2" stroke-dasharray="4 3"/></svg>`,
    '02-vwap': `<svg class="book-cover-svg" viewBox="0 0 180 120" fill="none" stroke="currentColor"><path d="M10 92 Q 55 78, 92 52 T 172 22" stroke-width="3"/><path d="M10 108 Q 55 96, 92 70 T 172 42" stroke-width="1.5" stroke-dasharray="4 4" opacity="0.7"/><path d="M10 74 Q 55 58, 92 34 T 172 6" stroke-width="1.5" stroke-dasharray="4 4" opacity="0.7"/><circle cx="92" cy="52" r="5" fill="#38bdf8" stroke="none"/></svg>`,
    '03-order-flow': `<svg class="book-cover-svg" viewBox="0 0 180 120" fill="currentColor"><g opacity="0.85"><rect x="26" y="20" width="38" height="78" rx="4" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="31" y="32" width="12" height="9" rx="1.5"/><rect x="47" y="32" width="12" height="9" rx="1.5" opacity="0.45"/><rect x="31" y="46" width="12" height="9" rx="1.5" opacity="0.4"/><rect x="47" y="46" width="12" height="9" rx="1.5" fill="#34d399"/><rect x="31" y="60" width="12" height="9" rx="1.5" opacity="0.5"/><rect x="47" y="60" width="12" height="9" rx="1.5" fill="#34d399"/><rect x="78" y="10" width="38" height="82" rx="4" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="83" y="24" width="12" height="9" rx="1.5" fill="#34d399"/><rect x="99" y="24" width="12" height="9" rx="1.5"/><rect x="83" y="38" width="12" height="9" rx="1.5" opacity="0.5"/><rect x="99" y="38" width="12" height="9" rx="1.5" fill="#34d399"/><rect x="130" y="28" width="38" height="72" rx="4" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="135" y="42" width="12" height="9" rx="1.5"/><rect x="151" y="42" width="12" height="9" rx="1.5" fill="#34d399"/></g></svg>`,
  };

  // =========================================================================
  // 1. Bookshelf Dashboard
  // =========================================================================
  function renderDashboard() {
    const totalChapters = DATA.books.reduce((s, b) => s + b.chapters.length, 0);
    const totalDone = Object.values(state.completed).filter(Boolean).length;
    const totalImages = DATA.books.reduce((s, b) => s + b.total_images, 0);
    const totalPages = DATA.books.reduce((s, b) => s + b.total_pages, 0);
    const pct = totalChapters ? Math.round((totalDone / totalChapters) * 100) : 0;

    const curBook = getBook(state.bookId);
    const curCh = getChapter(curBook, state.chapterId);

    const cards = DATA.books.map(b => {
      const doneCnt = b.chapters.filter(c => state.completed[chKey(b.id, c.id)]).length;
      const bpct = b.chapters.length ? Math.round((doneCnt / b.chapters.length) * 100) : 0;
      return `
        <article class="book-card" data-open-book="${b.id}">
          <div class="book-cover" style="background:${b.cover_bg}">
            ${COVER_SVGS[b.id] || ''}
            <div class="cover-tag">${escHtml(b.phase)}</div>
            <div>
              <div class="cover-title">${escHtml(b.title_cn)}</div>
              <div class="cover-en">${escHtml(b.title_en)}</div>
            </div>
          </div>
          <div class="book-card-body">
            <p class="book-desc">${escHtml(b.subtitle_cn)}</p>
            <div class="book-bar"><div class="book-bar-fill" style="width:${bpct}%;background:${b.accent}"></div></div>
            <div class="book-card-meta">
              <span>${b.chapters.length} 章 · ${b.total_pages} 页 · ${b.total_images} 图</span>
              <span>已学 ${doneCnt}/${b.chapters.length}</span>
            </div>
          </div>
        </article>
      `;
    }).join('');

    document.getElementById('view-dashboard').innerHTML = `
      <div class="dash-wrap">
        <header class="dash-hero">
          <div>
            <div class="dash-kicker">TRADER DALE · INSTITUTIONAL TRADING TRILOGY</div>
            <h1>交易三部曲双语精读室</h1>
            <p>遵循 <strong>Where（成交量分布定位）→ Context（VWAP 控盘与共振）→ When（订单流进场确认）</strong> 实战学习路径。支持 4 种护眼纸色、中英切换、分屏对照看图、双指缩放足迹图与段落划重点。</p>
            <div class="dash-actions">
              <button class="btn-primary" id="btnResume">继续精读 · ${escHtml(curBook.short_cn)} 第 ${curCh.index} 章</button>
              <button class="btn-secondary" id="btnToSetups">实战策略清单 (${DATA.setups.length})</button>
            </div>
          </div>
          <div class="dash-stats">
            <div class="stat-item"><strong>${pct}%</strong><span>总完成度</span></div>
            <div class="stat-item"><strong>${totalPages}</strong><span>原书页数</span></div>
            <div class="stat-item"><strong>${totalImages}</strong><span>高清图表</span></div>
          </div>
        </header>

        <div class="shelf-heading">三步学习书架（点击封面直接开始精读）</div>
        <div class="books-grid">${cards}</div>

        <div class="tips-strip">
          <div class="tip-col"><strong>中英对照一键切换</strong><span>随时切换「纯中 / 上下 / EN」模式（桌面端支持左右双栏）；纯中模式下点按段落或悬停可按需展开英文原文。</span></div>
          <div class="tip-col"><strong>分屏对照 + 400% 看图</strong><span>桌面支持左右拖拽分屏，手机支持上下分屏对照；点击任意实盘图表可全屏双指捏合缩放查看足迹图细节。</span></div>
          <div class="tip-col"><strong>段落划重点与笔记导出</strong><span>手机轻点段落、桌面悬停段首即可三色荧光高亮；所有重点与复盘笔记可在「划重点」汇总并导出 Markdown。</span></div>
          <div class="tip-col"><strong>术语释义与全文检索</strong><span>点按或悬停正文金色下划线术语即时弹出中英定义；点击搜索按钮或 <code>Ctrl+K</code> 跨三册秒查内容。</span></div>
        </div>
      </div>
    `;

    document.getElementById('btnResume').onclick = () => setView('reader');
    document.getElementById('btnToSetups').onclick = () => setView('setups');
    document.querySelectorAll('[data-open-book]').forEach(card => {
      card.onclick = () => {
        const b = getBook(card.dataset.openBook);
        state.bookId = b.id;
        const nextUnread = b.chapters.find(c => !state.completed[chKey(b.id, c.id)]) || b.chapters[0];
        state.chapterId = nextUnread.id;
        saveState();
        setView('reader');
      };
    });
  }

  // =========================================================================
  // 2. Sidebar & Book Reader
  // =========================================================================
  function renderSidebar() {
    const book = getBook(state.bookId);
    const sw = document.getElementById('bookSwitcher');
    sw.innerHTML = DATA.books.map(b => `
      <button class="sb-book-btn ${b.id === book.id ? 'active' : ''}" data-bid="${b.id}">${escHtml(b.short_cn)}</button>
    `).join('');
    sw.querySelectorAll('.sb-book-btn').forEach(btn => {
      btn.onclick = () => {
        const nb = getBook(btn.dataset.bid);
        state.bookId = nb.id;
        state.chapterId = nb.chapters[0].id;
        saveState();
        closeSplitChart();
        renderSidebar();
        renderChapter();
      };
    });

    const doneCnt = book.chapters.filter(c => state.completed[chKey(book.id, c.id)]).length;
    const pct = book.chapters.length ? Math.round((doneCnt / book.chapters.length) * 100) : 0;
    document.getElementById('sidebarBookTitle').textContent = book.title_cn;
    document.getElementById('sidebarBookProgress').textContent = `${doneCnt}/${book.chapters.length}`;
    document.getElementById('sidebarBookProgressFill').style.width = `${pct}%`;

    const listEl = document.getElementById('chapterList');
    listEl.innerHTML = book.chapters.map(c => {
      const done = !!state.completed[chKey(book.id, c.id)];
      const active = c.id === state.chapterId;
      return `
        <div class="ch-item ${active ? 'active' : ''} ${done ? 'done' : ''}" data-cid="${c.id}">
          <div class="ch-dot" data-toggle-done="${c.id}" title="标记 / 取消完成">${done ? '✓' : ''}</div>
          <div style="min-width:0;flex:1">
            <div class="ch-name"><span class="ch-num">${String(c.index).padStart(2, '0')}</span>${escHtml(c.title_cn)}</div>
            <div class="ch-foot">p.${c.start_page}–${c.end_page} · ${c.image_count} 图 · ${c.read_min}m</div>
          </div>
        </div>
      `;
    }).join('');

    listEl.querySelectorAll('.ch-item').forEach(el => {
      el.onclick = (e) => {
        if (e.target.dataset.toggleDone) {
          e.stopPropagation();
          const k = chKey(book.id, e.target.dataset.toggleDone);
          state.completed[k] = !state.completed[k];
          saveState();
          renderSidebar();
          syncDonePill();
          return;
        }
        state.chapterId = el.dataset.cid;
        saveState();
        closeSplitChart();
        renderSidebar();
        renderChapter();
        if (isMobile()) {
          mobileSidebarOpen = false;
          applyPrefs();
        }
      };
    });
  }

  document.getElementById('btnCloseSidebar').onclick = () => {
    mobileSidebarOpen = false;
    applyPrefs();
  };
  document.querySelectorAll('[data-sb-view]').forEach(btn => {
    btn.onclick = () => {
      mobileSidebarOpen = false;
      setView(btn.dataset.sbView);
    };
  });

  let currentCharts = [];
  let currentChapterObj = null;

  function syncDonePill() {
    const pill = document.getElementById('btnMarkDone');
    if (!pill) return;
    const done = !!state.completed[chKey(state.bookId, state.chapterId)];
    pill.classList.toggle('is-done', done);
    pill.textContent = done ? '✓ 本章已学完' : '标记已学完';
  }

  function updateRailCounts() {
    document.getElementById('railChartCount').textContent = currentCharts.length ? `图 ${currentCharts.length}` : '图表';
    const hlCnt = Object.keys(state.highlights).length;
    document.getElementById('railHlCount').textContent = hlCnt ? `重点 ${hlCnt}` : '划重点';
  }

  // Mobile tap-to-highlight & peek-EN action bar
  const paraActionBar = document.getElementById('paraActionBar');
  const pabPeekEn = document.getElementById('pabPeekEn');
  const pabClear = document.getElementById('pabClear');
  let selectedParaBlk = null;

  function hideParaActionBar() {
    if (selectedParaBlk) {
      selectedParaBlk.classList.remove('para-selected');
      selectedParaBlk = null;
    }
    paraActionBar.classList.add('hidden');
  }

  function showParaActionBar(blkEl) {
    if (selectedParaBlk === blkEl) {
      hideParaActionBar();
      return;
    }
    if (selectedParaBlk) selectedParaBlk.classList.remove('para-selected');
    selectedParaBlk = blkEl;
    selectedParaBlk.classList.add('para-selected');

    const blkId = Number(blkEl.id.replace('blk-', ''));
    const hasHl = !!state.highlights[hlKey(state.bookId, state.chapterId, blkId)];
    pabClear.classList.toggle('hidden', !hasHl);

    const isCnOnly = state.langMode === 'cn';
    pabPeekEn.classList.toggle('hidden', !isCnOnly);
    if (isCnOnly) {
      const opened = blkEl.classList.contains('peek-open');
      pabPeekEn.textContent = opened ? '收起 EN' : 'EN 原文';
      pabPeekEn.classList.toggle('active', opened);
    }
    paraActionBar.classList.remove('hidden');
  }

  function applyHighlightToBlock(bookId, chId, blkId, color) {
    const key = hlKey(bookId, chId, blkId);
    const blkEl = document.getElementById(`blk-${blkId}`);
    if (!blkEl) return;
    blkEl.classList.remove('hl-yellow', 'hl-green', 'hl-rose');
    if (!color || state.highlights[key] === color) {
      delete state.highlights[key];
      showToast('已清除段落高亮');
    } else {
      state.highlights[key] = color;
      blkEl.classList.add(`hl-${color}`);
      showToast('已高亮收藏至「划重点」');
    }
    saveState();
    updateRailCounts();
    if (!sideDrawer.classList.contains('hidden') && activeDrawerTab === 'highlights') {
      renderDrawerBody();
    }
  }

  paraActionBar.querySelectorAll('[data-pab-color]').forEach(btn => {
    btn.onclick = (e) => {
      e.stopPropagation();
      if (!selectedParaBlk) return;
      const blkId = Number(selectedParaBlk.id.replace('blk-', ''));
      applyHighlightToBlock(state.bookId, state.chapterId, blkId, btn.dataset.pabColor);
      hideParaActionBar();
    };
  });
  pabPeekEn.onclick = (e) => {
    e.stopPropagation();
    if (!selectedParaBlk) return;
    selectedParaBlk.classList.toggle('peek-open');
    const opened = selectedParaBlk.classList.contains('peek-open');
    pabPeekEn.textContent = opened ? '收起 EN' : 'EN 原文';
    pabPeekEn.classList.toggle('active', opened);
  };
  document.getElementById('pabClose').onclick = (e) => {
    e.stopPropagation();
    hideParaActionBar();
  };

  function renderChapter(jumpBlockId) {
    const book = getBook(state.bookId);
    const ch = getChapter(book, state.chapterId);
    state.chapterId = ch.id;
    currentChapterObj = ch;
    currentCharts = [];
    hideParaActionBar();

    document.getElementById('readerCrumb').textContent = `${book.short_cn} · 第 ${ch.index} 章 ${ch.title_cn}`;
    document.getElementById('statusSection').textContent = `${book.title_cn} · 第 ${ch.index} 章 ${ch.title_cn}`;

    let summaryHtml = '';
    if (ch.summary_cn || (ch.takeaways_cn && ch.takeaways_cn.length)) {
      const lis = (ch.takeaways_cn || []).map(t => `<li>${highlightTerms(t)}</li>`).join('');
      summaryHtml = `
        <aside class="summary-box ${state.showSummary ? '' : 'hidden-summary'}">
          <div class="summary-title">本章导读</div>
          ${ch.summary_cn ? `<p>${highlightTerms(ch.summary_cn)}</p>` : ''}
          ${lis ? `<ul>${lis}</ul>` : ''}
        </aside>
      `;
    }

    const blocksHtml = ch.blocks.map(b => {
      if (b.type === 'image') {
        const idx = currentCharts.length;
        currentCharts.push({ idx, blockId: b.id, src: b.src, page: b.page, alt: b.alt });
        return `
          <figure class="chart-figure blk" id="blk-${b.id}">
            <div class="chart-frame">
              <img src="${escHtml(b.src)}" alt="${escHtml(b.alt)}" loading="lazy" data-open-lb="${idx}" />
              <div class="chart-hover-actions">
                <button class="chart-pill" data-pin-chart="${idx}">分屏对照</button>
                <button class="chart-pill" data-open-lb="${idx}">放大精看</button>
              </div>
            </div>
            <figcaption class="chart-caption">
              <span>图 ${idx + 1} · 原书第 ${b.page} 页</span>
              <button class="chart-cap-btn" data-pin-chart="${idx}">分屏对照</button>
              <button class="chart-cap-btn" data-open-lb="${idx}">全屏缩放</button>
            </figcaption>
          </figure>
        `;
      }
      if (b.type === 'h2' || b.type === 'h3') {
        return `
          <div class="blk blk-${b.type}" id="sec-${b.id}" data-heading-title="${escHtml(b.cn)}">
            <div class="cn-txt">${highlightTerms(b.cn)}</div>
            <div class="en-txt">${highlightTerms(b.en)}</div>
          </div>
        `;
      }
      const hlColor = state.highlights[hlKey(book.id, ch.id, b.id)] || '';
      const hlClass = hlColor ? `hl-${hlColor}` : '';
      const tools = `
        <div class="blk-tools" data-hl-blk="${b.id}">
          <button class="hl-swatch s-yellow" data-color="yellow" title="暖黄高亮重点"></button>
          <button class="hl-swatch s-green" data-color="green" title="翡翠绿高亮要点"></button>
          <button class="hl-swatch s-rose" data-color="rose" title="警示红高亮风控"></button>
          <button class="hl-swatch s-clear" data-color="" title="取消高亮">×</button>
        </div>
      `;
      if (b.type === 'li') {
        return `
          <div class="blk blk-li ${hlClass}" id="blk-${b.id}">
            ${tools}
            <button class="peek-en-btn" title="显示 / 收起该段英文原文">EN</button>
            <div class="cn-txt">${highlightTerms(b.cn)}</div>
            <div class="en-txt">${highlightTerms(b.en)}</div>
          </div>
        `;
      }
      return `
        <div class="blk blk-p ${hlClass}" id="blk-${b.id}">
          ${tools}
          <button class="peek-en-btn" title="显示 / 收起该段英文原文">EN</button>
          <p class="cn-txt">${highlightTerms(b.cn)}</p>
          <p class="en-txt">${highlightTerms(b.en)}</p>
        </div>
      `;
    }).join('');

    const idxInBook = book.chapters.findIndex(c => c.id === ch.id);
    const prevCh = idxInBook > 0 ? book.chapters[idxInBook - 1] : null;
    const nextCh = idxInBook < book.chapters.length - 1 ? book.chapters[idxInBook + 1] : null;
    const noteVal = state.notes[chKey(book.id, ch.id)] || '';
    const isDone = !!state.completed[chKey(book.id, ch.id)];

    const art = document.getElementById('readerArticle');
    art.innerHTML = `
      <header class="ch-header">
        <div class="ch-kicker">
          <span style="color:${book.accent}">${escHtml(book.phase)} · 第 ${ch.index} 章</span>
          <button id="btnMarkDone" class="done-pill ${isDone ? 'is-done' : ''}">${isDone ? '✓ 本章已学完' : '标记已学完'}</button>
        </div>
        <h1>${escHtml(ch.title_cn)}</h1>
        <div class="ch-en-title">${escHtml(ch.title_en)}</div>
        <div class="ch-meta-row">
          <span>原书第 ${ch.start_page}–${ch.end_page} 页</span>
          <span>${ch.image_count} 张实盘图</span>
          <span>预计阅读 ${ch.read_min} 分钟</span>
        </div>
      </header>
      ${summaryHtml}
      <div class="chapter-body">${blocksHtml}</div>

      <section class="notes-box" id="chapterNotesSection">
        <div class="notes-head">
          <span>本章复盘笔记</span>
          <span id="noteStatus" style="color:var(--green);font-weight:500"></span>
        </div>
        <textarea id="chapterNoteInput" placeholder="记录你对本章策略的理解、实盘品种参数或复盘观察（自动保存，可在 Aa 菜单导出 Markdown）...">${escHtml(noteVal)}</textarea>
      </section>

      <nav class="ch-pager">
        ${prevCh ? `<button class="pager-btn" data-jump-ch="${prevCh.id}"><small>← 上一章</small><strong>${prevCh.index}. ${escHtml(prevCh.title_cn)}</strong></button>` : '<div></div>'}
        ${nextCh ? `<button class="pager-btn next" data-jump-ch="${nextCh.id}"><small>下一章 →</small><strong>${nextCh.index}. ${escHtml(nextCh.title_cn)}</strong></button>` : '<div></div>'}
      </nav>
    `;

    // Bind events
    document.getElementById('btnMarkDone').onclick = () => {
      const k = chKey(book.id, ch.id);
      state.completed[k] = !state.completed[k];
      saveState();
      syncDonePill();
      renderSidebar();
      showToast(state.completed[k] ? '已标记本章学完' : '已取消完成标记');
    };
    art.querySelectorAll('.peek-en-btn').forEach(btn => {
      btn.onclick = (e) => {
        e.stopPropagation();
        btn.closest('.blk').classList.toggle('peek-open');
      };
    });
    art.querySelectorAll('.blk-tools .hl-swatch').forEach(sw => {
        sw.onclick = (e) => {
          e.stopPropagation();
          const blkId = Number(sw.parentElement.dataset.hlBlk);
          applyHighlightToBlock(book.id, ch.id, blkId, sw.dataset.color);
        };
      });
    art.querySelectorAll('[data-open-lb]').forEach(el => {
      el.onclick = () => openLightbox(Number(el.dataset.openLb));
    });
    art.querySelectorAll('[data-pin-chart]').forEach(el => {
      el.onclick = () => openSplitChart(Number(el.dataset.pinChart));
    });
    art.querySelectorAll('[data-jump-ch]').forEach(el => {
      el.onclick = () => {
        state.chapterId = el.dataset.jumpCh;
        saveState();
        closeSplitChart();
        renderSidebar();
        renderChapter();
      };
    });

    const noteEl = document.getElementById('chapterNoteInput');
    noteEl.oninput = () => {
      state.notes[chKey(book.id, ch.id)] = noteEl.value;
      saveState();
      const st = document.getElementById('noteStatus');
      st.textContent = '已自动保存';
      clearTimeout(st._t);
      st._t = setTimeout(() => { st.textContent = ''; }, 1400);
    };

    updateRailCounts();
    applyPrefs();
    if (!sideDrawer.classList.contains('hidden')) renderDrawerBody();

    const mainEl = document.getElementById('mainContent');
    if (jumpBlockId !== undefined && jumpBlockId !== null) {
      setTimeout(() => {
        const el = document.getElementById(`blk-${jumpBlockId}`) || document.getElementById(`sec-${jumpBlockId}`);
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'center' });
          el.classList.add('highlight-jump');
          setTimeout(() => el.classList.remove('highlight-jump'), 2400);
        }
      }, 60);
    } else {
      const savedY = state.scrollPos[chKey(book.id, ch.id)] || 0;
      mainEl.scrollTop = savedY;
      updateScrollIndicators();
    }
  }

  // Mobile tap on paragraph -> toggle highlight / EN peek bar (or toggle zen reveal)
  document.getElementById('readerArticle').addEventListener('click', (e) => {
    if (!isMobile()) return;
    if (e.target.closest('button, a, img, textarea, input, .term-hl, .chart-figure')) return;
    const sel = window.getSelection && window.getSelection().toString();
    if (sel && sel.length > 0) return;

    if (state.zenMode) {
      document.body.classList.toggle('zen-reveal');
      return;
    }

    const blk = e.target.closest('.blk-p, .blk-li');
    if (blk) {
      e.stopPropagation();
      hideTermTooltip();
      showParaActionBar(blk);
    } else {
      hideParaActionBar();
    }
  });

  // Scroll Progress, Exact Position Memory & Scroll-Spy Active Heading
  const mainEl = document.getElementById('mainContent');
  let scrollSaveTimer = null;
  let lastScrollYForBar = 0;
  function updateScrollIndicators() {
    if (state.view !== 'reader' || !currentChapterObj) return;
    const maxS = mainEl.scrollHeight - mainEl.clientHeight;
    const pct = maxS > 0 ? Math.min(100, Math.round((mainEl.scrollTop / maxS) * 100)) : 0;
    document.getElementById('readProgressBar').style.width = `${pct}%`;
    document.getElementById('statusProgress').textContent = `已读 ${pct}%`;

    // Scroll-spy current heading
    const headings = document.querySelectorAll('#readerArticle [data-heading-title]');
    let curId = null, curTitle = null;
    const topThreshold = mainEl.getBoundingClientRect().top + 110;
    for (const h of headings) {
      if (h.getBoundingClientRect().top <= topThreshold) {
        curId = h.id;
        curTitle = h.dataset.headingTitle;
      } else {
        break;
      }
    }
    const book = getBook(state.bookId);
    document.getElementById('statusSection').textContent = curTitle
      ? `${book.short_cn} · 第 ${currentChapterObj.index} 章 · ${curTitle}`
      : `${book.short_cn} · 第 ${currentChapterObj.index} 章 ${currentChapterObj.title_cn}`;

    if (curId && activeDrawerTab === 'outline') {
      document.querySelectorAll('#drawerBody .outline-link').forEach(a => {
        a.classList.toggle('active', a.dataset.target === curId);
      });
    }
  }
  mainEl.addEventListener('scroll', () => {
    updateScrollIndicators();
    if (Math.abs(mainEl.scrollTop - lastScrollYForBar) > 48) {
      hideParaActionBar();
      lastScrollYForBar = mainEl.scrollTop;
    }
    if (state.view !== 'reader') return;
    clearTimeout(scrollSaveTimer);
    scrollSaveTimer = setTimeout(() => {
      state.scrollPos[chKey(state.bookId, state.chapterId)] = Math.round(mainEl.scrollTop);
      saveState();
    }, 300);
  });

  // =========================================================================
  // Unified Slide-over Drawer / Mobile Bottom Sheet (Outline / Chart Gallery / Highlights)
  // =========================================================================
  let activeDrawerTab = 'outline';

  function openDrawer(tabName) {
    if (!sideDrawer.classList.contains('hidden') && activeDrawerTab === tabName) {
      closeDrawer(); return;
    }
    if (isMobile()) {
      mobileSidebarOpen = false;
      pop.classList.add('hidden');
      btnAa.classList.remove('active');
      hideParaActionBar();
    }
    activeDrawerTab = tabName;
    sideDrawer.classList.remove('hidden');
    document.querySelectorAll('.drawer-tab').forEach(t => t.classList.toggle('active', t.dataset.dtab === tabName));
    document.getElementById('railOutline').classList.toggle('active', tabName === 'outline');
    document.getElementById('railGallery').classList.toggle('active', tabName === 'gallery');
    document.getElementById('railHighlights').classList.toggle('active', tabName === 'highlights');
    renderDrawerBody();
    applyPrefs();
  }
  function closeDrawer() {
    sideDrawer.classList.add('hidden');
    document.getElementById('railOutline').classList.remove('active');
    document.getElementById('railGallery').classList.remove('active');
    document.getElementById('railHighlights').classList.remove('active');
    syncMobileBackdrop();
  }

  function renderDrawerBody() {
    if (activeDrawerTab === 'outline') {
      const ol = currentChapterObj?.outline || [];
      if (!ol.length) {
        drawerBody.innerHTML = '<div class="empty-hint">本章无子小节</div>';
        return;
      }
      drawerBody.innerHTML = ol.map(o => `<a class="outline-link lvl-${o.level}" data-target="${o.id}">${escHtml(o.cn)}</a>`).join('');
      drawerBody.querySelectorAll('.outline-link').forEach(a => {
        a.onclick = () => {
          const t = document.getElementById(a.dataset.target);
          if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' });
          if (isMobile()) closeDrawer();
        };
      });
      updateScrollIndicators();
    } else if (activeDrawerTab === 'gallery') {
      if (!currentCharts.length) {
        drawerBody.innerHTML = '<div class="empty-hint">本章没有实盘图表</div>';
        return;
      }
      drawerBody.innerHTML = `<div class="gallery-grid">${currentCharts.map(c => `
        <div class="gal-card">
          <div class="gal-thumb" data-gal-lb="${c.idx}"><img src="${escHtml(c.src)}" loading="lazy" alt="图 ${c.idx + 1}" /></div>
          <div class="gal-meta">
            <span>图 ${c.idx + 1} · p.${c.page}</span>
            <div class="gal-actions">
              <button class="gal-link" data-gal-pin="${c.idx}">分屏</button>
              <button class="gal-link" data-gal-jump="${c.blockId}">跳至正文</button>
            </div>
          </div>
        </div>
      `).join('')}</div>`;
      drawerBody.querySelectorAll('[data-gal-lb]').forEach(el => {
        el.onclick = () => {
          if (isMobile()) closeDrawer();
          openLightbox(Number(el.dataset.galLb));
        };
      });
      drawerBody.querySelectorAll('[data-gal-pin]').forEach(el => {
        el.onclick = () => {
          if (isMobile()) closeDrawer();
          openSplitChart(Number(el.dataset.galPin));
        };
      });
      drawerBody.querySelectorAll('[data-gal-jump]').forEach(el => {
        el.onclick = () => {
          if (isMobile()) closeDrawer();
          const t = document.getElementById(`blk-${el.dataset.galJump}`);
          if (t) {
            t.scrollIntoView({ behavior: 'smooth', block: 'center' });
            t.classList.add('highlight-jump');
            setTimeout(() => t.classList.remove('highlight-jump'), 2000);
          }
        };
      });
    } else if (activeDrawerTab === 'highlights') {
      const entries = Object.entries(state.highlights);
      if (!entries.length) {
        const hint = isMobile()
          ? '还没有划重点。<br/>阅读时轻点任意段落，点击底部色点即可高亮收藏！'
          : '还没有划重点。<br/>鼠标移到任意段落左侧，点击色点即可高亮收藏！';
        drawerBody.innerHTML = `<div class="empty-hint">${hint}</div>`;
        return;
      }
      const colorHex = { yellow: '#facc15', green: '#10b981', rose: '#f43f5e' };
      const items = [];
      for (const [k, color] of entries) {
        const [bid, cid, blkidStr] = k.split('/');
        const blkid = Number(blkidStr);
        const b = getBook(bid);
        const c = getChapter(b, cid);
        const blk = c.blocks.find(x => x.id === blkid);
        if (!blk) continue;
        items.push({ b, c, blk, color });
      }
      drawerBody.innerHTML = items.map((it, idx) => `
        <div class="hl-item" data-hl-jump="${idx}">
          <div class="hl-meta">
            <span><span class="hl-dot" style="background:${colorHex[it.color] || '#facc15'}"></span>${escHtml(it.b.short_cn)} · 第 ${it.c.index} 章</span>
            <span>p.${it.blk.page}</span>
          </div>
          <div class="hl-snippet">${escHtml((it.blk.cn || '').slice(0, 110))}${(it.blk.cn || '').length > 110 ? '…' : ''}</div>
        </div>
      `).join('');
      drawerBody.querySelectorAll('[data-hl-jump]').forEach(el => {
        el.onclick = () => {
          const it = items[Number(el.dataset.hlJump)];
          state.bookId = it.b.id; state.chapterId = it.c.id; saveState();
          if (isMobile()) closeDrawer();
          renderSidebar();
          renderChapter(it.blk.id);
        };
      });
    }
  }

  document.querySelectorAll('.drawer-tab').forEach(t => {
    t.onclick = () => {
      activeDrawerTab = t.dataset.dtab;
      document.querySelectorAll('.drawer-tab').forEach(x => x.classList.toggle('active', x.dataset.dtab === activeDrawerTab));
      document.getElementById('railOutline').classList.toggle('active', activeDrawerTab === 'outline');
      document.getElementById('railGallery').classList.toggle('active', activeDrawerTab === 'gallery');
      document.getElementById('railHighlights').classList.toggle('active', activeDrawerTab === 'highlights');
      renderDrawerBody();
    };
  });
  document.getElementById('btnCloseDrawer').onclick = closeDrawer;
  document.getElementById('railCatalog').onclick = () => {
    closeDrawer();
    pop.classList.add('hidden');
    btnAa.classList.remove('active');
    hideParaActionBar();
    mobileSidebarOpen = !mobileSidebarOpen;
    applyPrefs();
  };
  document.getElementById('railLang').onclick = () => {
    const mobileCycle = ['bilingual', 'cn', 'en'];
    const cur = state.langMode === 'split' ? 'bilingual' : state.langMode;
    const next = mobileCycle[(mobileCycle.indexOf(cur) + 1) % mobileCycle.length];
    state.langMode = next;
    saveState();
    applyPrefs();
    showToast({ bilingual: '中英上下对照', cn: '纯中文模式（点按段落看原文）', en: '纯英文原版' }[next]);
  };
  document.getElementById('railOutline').onclick = () => openDrawer('outline');
  document.getElementById('railGallery').onclick = () => openDrawer('gallery');
  document.getElementById('railHighlights').onclick = () => openDrawer('highlights');
  document.getElementById('railNotes').onclick = () => {
    if (isMobile()) closeDrawer();
    const n = document.getElementById('chapterNotesSection');
    if (n) n.scrollIntoView({ behavior: 'smooth', block: 'start' });
  };
  document.getElementById('railTop').onclick = () => mainEl.scrollTo({ top: 0, behavior: 'smooth' });

  // =========================================================================
  // Draggable Split-Screen Chart Study Pane (Left/Right Desktop, Top/Bottom Mobile)
  // =========================================================================
  let splitIdx = 0, splitScale = 1;
  const splitPane = document.getElementById('splitChartPane');
  const splitResizer = document.getElementById('splitResizer');
  const splitImg = document.getElementById('splitChartImg');

  function updateSplitView() {
    const item = currentCharts[splitIdx];
    if (!item) return;
    splitImg.src = item.src;
    splitImg.style.width = `${Math.round(splitScale * 100)}%`;
    document.getElementById('splitChartTitle').textContent = `图 ${splitIdx + 1} · p.${item.page}`;
    document.getElementById('splitChartCounter').textContent = `${splitIdx + 1} / ${currentCharts.length}`;
    document.getElementById('splitZoomPct').textContent = `${Math.round(splitScale * 100)}%`;
  }
  function openSplitChart(idx) {
    if (!currentCharts.length) return;
    splitIdx = (idx + currentCharts.length) % currentCharts.length;
    splitScale = 1;
    splitPane.classList.remove('hidden');
    splitResizer.classList.remove('hidden');
      if (!isMobile() && window.innerWidth < 1420 && !state.sidebarCollapsed) {
        state.sidebarCollapsed = true; applyPrefs();
      }
      updateSplitView();
    }
    function closeSplitChart() {
      splitPane.classList.add('hidden');
      splitResizer.classList.add('hidden');
    }

    // Drag resizer for split pane (Mouse + Touch)
    let resizing = false;
      function handleResizeMove(clientX, clientY) {
        if (!resizing) return;
        const stageRect = document.getElementById('stageWrap').getBoundingClientRect();
        if (isMobile()) {
          const pct = Math.min(64, Math.max(22, ((clientY - stageRect.top) / stageRect.height) * 100));
          splitPane.style.height = `${pct.toFixed(1)}%`;
        } else {
          const pct = Math.min(72, Math.max(26, ((clientX - stageRect.left) / stageRect.width) * 100));
          splitPane.style.width = `${pct.toFixed(1)}%`;
        }
      }
      splitResizer.addEventListener('mousedown', (e) => {
        resizing = true; splitResizer.classList.add('dragging');
        document.body.style.cursor = isMobile() ? 'row-resize' : 'col-resize';
        e.preventDefault();
      });
        splitResizer.addEventListener('touchstart', (e) => {
          resizing = true; splitResizer.classList.add('dragging');
          e.preventDefault();
        }, { passive: false });
        window.addEventListener('mousemove', (e) => handleResizeMove(e.clientX, e.clientY));
        window.addEventListener('touchmove', (e) => {
          if (!resizing || !e.touches.length) return;
          e.preventDefault();
          handleResizeMove(e.touches[0].clientX, e.touches[0].clientY);
        }, { passive: false });
        function endResize() {
          if (!resizing) return;
          resizing = false; splitResizer.classList.remove('dragging'); document.body.style.cursor = '';
    }
  window.addEventListener('mouseup', endResize);
    window.addEventListener('touchend', endResize);
    window.addEventListener('touchcancel', endResize);

    document.getElementById('splitClose').onclick = closeSplitChart;
    document.getElementById('splitPrev').onclick = () => { splitIdx = (splitIdx - 1 + currentCharts.length) % currentCharts.length; splitScale = 1; updateSplitView(); };
    document.getElementById('splitNext').onclick = () => { splitIdx = (splitIdx + 1) % currentCharts.length; splitScale = 1; updateSplitView(); };
    document.getElementById('splitZoomIn').onclick = () => { splitScale = Math.min(3, splitScale + 0.25); updateSplitView(); };
    document.getElementById('splitZoomOut').onclick = () => { splitScale = Math.max(0.6, splitScale - 0.25); updateSplitView(); };
    document.getElementById('splitZoomReset').onclick = () => { splitScale = 1; updateSplitView(); };
    document.getElementById('splitOpenLb').onclick = () => openLightbox(splitIdx);
    splitImg.onclick = () => openLightbox(splitIdx);

    // =========================================================================
    // Fullscreen Lightbox (400% Zoom & Pan + Mobile Pinch, Drag, Double-Tap, Swipe)
    // =========================================================================
    let lbIdx = 0, lbScale = 1, lbX = 0, lbY = 0, dragging = false, dragX = 0, dragY = 0;
    const lbEl = document.getElementById('lightbox');
    const lbImg = document.getElementById('lbImg');
    const lbStage = document.getElementById('lbStage');

    function updateLb() {
      lbImg.style.transform = `translate(${lbX}px, ${lbY}px) scale(${lbScale})`;
      document.getElementById('lbZoomPct').textContent = `${Math.round(lbScale * 100)}%`;
    }
    function openLightbox(idx) {
      if (!currentCharts.length) return;
      lbIdx = (idx + currentCharts.length) % currentCharts.length;
      const item = currentCharts[lbIdx];
      lbImg.src = item.src;
      lbScale = 1; lbX = 0; lbY = 0;
      updateLb();
      document.getElementById('lbTitle').textContent = `图 ${lbIdx + 1} · 原书第 ${item.page} 页`;
      document.getElementById('lbCounter').textContent = `${lbIdx + 1} / ${currentCharts.length}`;
      const hintEl = document.getElementById('lbHint');
      if (hintEl) {
        hintEl.textContent = isMobile()
          ? '双指缩放（最高 400%） · 单指拖动看细节 · 双击放大/复位 · 左右滑切图'
          : '滚轮无损缩放（最高 400%） · 按住拖拽平移看足迹图细节 · 方向键 ← / → 切图 · Esc 关闭';
      }
      lbEl.classList.remove('hidden');
    }
    function closeLightbox() { lbEl.classList.add('hidden'); }

    document.getElementById('lbClose').onclick = closeLightbox;
    document.getElementById('lbPrev').onclick = () => openLightbox(lbIdx - 1);
    document.getElementById('lbNext').onclick = () => openLightbox(lbIdx + 1);
    document.getElementById('lbZoomIn').onclick = () => { lbScale = Math.min(4, lbScale + 0.35); updateLb(); };
    document.getElementById('lbZoomOut').onclick = () => { lbScale = Math.max(0.5, lbScale - 0.35); updateLb(); };
    document.getElementById('lbZoomReset').onclick = () => { lbScale = 1; lbX = 0; lbY = 0; updateLb(); };
    document.getElementById('lbPin').onclick = () => { closeLightbox(); openSplitChart(lbIdx); };

    lbStage.addEventListener('wheel', (e) => {
      e.preventDefault();
      lbScale = Math.min(4, Math.max(0.5, lbScale + (e.deltaY < 0 ? 0.2 : -0.2)));
      updateLb();
    }, { passive: false });
    lbStage.addEventListener('mousedown', (e) => { dragging = true; dragX = e.clientX - lbX; dragY = e.clientY - lbY; });
    window.addEventListener('mousemove', (e) => { if (!dragging) return; lbX = e.clientX - dragX; lbY = e.clientY - dragY; updateLb(); });
    window.addEventListener('mouseup', () => { dragging = false; });

    // Touch gestures for Lightbox
    let touchMode = 'none'; // 'pan' | 'pinch' | 'swipe'
    let pinchStartDist = 0, pinchStartScale = 1;
    let touchStartX = 0, touchStartY = 0, lastTapTime = 0;

    function touchDist(t1, t2) {
      return Math.hypot(t2.clientX - t1.clientX, t2.clientY - t1.clientY);
    }

    lbStage.addEventListener('touchstart', (e) => {
      if (e.touches.length === 2) {
        touchMode = 'pinch';
        pinchStartDist = touchDist(e.touches[0], e.touches[1]);
        pinchStartScale = lbScale;
        e.preventDefault();
      } else if (e.touches.length === 1) {
        const t = e.touches[0];
        const now = Date.now();
        if (now - lastTapTime < 280) {
          // Double tap toggles 1x <-> 2.2x zoom
          if (lbScale > 1.1) { lbScale = 1; lbX = 0; lbY = 0; }
          else { lbScale = 2.2; lbX = 0; lbY = 0; }
          updateLb();
          lastTapTime = 0;
          touchMode = 'none';
          e.preventDefault();
          return;
        }
        lastTapTime = now;
        touchStartX = t.clientX;
        touchStartY = t.clientY;
        dragX = t.clientX - lbX;
        dragY = t.clientY - lbY;
        touchMode = lbScale > 1.05 ? 'pan' : 'swipe';
      }
    }, { passive: false });

    lbStage.addEventListener('touchmove', (e) => {
      if (touchMode === 'pinch' && e.touches.length === 2) {
        e.preventDefault();
        const d = touchDist(e.touches[0], e.touches[1]);
        if (pinchStartDist > 0) {
          lbScale = Math.min(4, Math.max(0.7, pinchStartScale * (d / pinchStartDist)));
          if (lbScale <= 1.02) { lbX = 0; lbY = 0; }
          updateLb();
        }
      } else if (touchMode === 'pan' && e.touches.length === 1) {
        e.preventDefault();
        lbX = e.touches[0].clientX - dragX;
        lbY = e.touches[0].clientY - dragY;
        updateLb();
      }
    }, { passive: false });

    lbStage.addEventListener('touchend', (e) => {
      if (touchMode === 'swipe' && e.changedTouches.length === 1 && lbScale <= 1.05) {
        const dx = e.changedTouches[0].clientX - touchStartX;
        const dy = e.changedTouches[0].clientY - touchStartY;
        if (Math.abs(dx) > 55 && Math.abs(dy) < 80) {
          if (dx < 0) openLightbox(lbIdx + 1);
          else openLightbox(lbIdx - 1);
        }
      }
      if (e.touches.length === 0) touchMode = 'none';
    });

    // =========================================================================
    // 3. Setups & 4. Glossary Views
    // =========================================================================
    function renderSetups() {
      const tags = ['all', 'Volume Profile', 'Price Action', 'VWAP', 'Order Flow'];
      const list = state.setupFilter === 'all' ? DATA.setups : DATA.setups.filter(s => s.tag === state.setupFilter);
      const sec = document.getElementById('view-setups');
      sec.innerHTML = `
      <div class="page-wrap">
        <div class="page-header">
          <h1>实战策略速查清单</h1>
          <p>汇集三本书全部 ${DATA.setups.length} 套核心交易形态与核对要点，适合盘前准备与实盘核验，点击即可直达原书对应章节。</p>
        </div>
        <div class="filter-row">
          ${tags.map(t => `<button class="filter-pill ${state.setupFilter === t ? 'active' : ''}" data-stag="${t}">${t === 'all' ? '全部策略' : t}</button>`).join('')}
        </div>
        <div class="setup-grid">
          ${list.map(s => `
            <article class="setup-card">
              <div class="setup-meta"><span class="setup-tag">${escHtml(s.tag)}</span><span>${escHtml(s.role)}</span></div>
              <h3>${escHtml(s.name_cn)}</h3>
              <div class="setup-en">${escHtml(s.name_en)} · ${escHtml(s.market_state)}</div>
              <p class="setup-logic">${highlightTerms(s.logic)}</p>
              <ul class="setup-checks">${s.checklist.map(c => `<li>${highlightTerms(c)}</li>`).join('')}</ul>
              <div class="setup-sltp"><strong>止损与止盈：</strong>${highlightTerms(s.sl_tp)}</div>
              <div class="setup-foot">
                <span>${escHtml(getBook(s.book_id).short_cn)}</span>
                <button class="link-btn" data-go-book="${s.book_id}" data-go-ch="${s.chapter_id}">直达原书精读 →</button>
              </div>
            </article>
          `).join('')}
        </div>
      </div>
    `;
      sec.querySelectorAll('[data-stag]').forEach(b => { b.onclick = () => { state.setupFilter = b.dataset.stag; saveState(); renderSetups(); }; });
      sec.querySelectorAll('[data-go-book]').forEach(b => {
        b.onclick = () => { state.bookId = b.dataset.goBook; state.chapterId = b.dataset.goCh; saveState(); setView('reader'); };
      });
    }

    let glossQ = '';
    function renderGlossary() {
      const cats = ['all', ...new Set(DATA.glossary.map(g => g.category))];
      const q = glossQ.trim().toLowerCase();
      const list = DATA.glossary.filter(g => {
        if (state.glossFilter !== 'all' && g.category !== state.glossFilter) return false;
        if (!q) return true;
        return (g.term + ' ' + g.cn + ' ' + (g.aliases || []).join(' ') + ' ' + g.definition).toLowerCase().includes(q);
      });
      const sec = document.getElementById('view-glossary');
      sec.innerHTML = `
      <div class="page-wrap">
        <div class="page-header">
          <h1>统一核心交易术语词典</h1>
          <p>三本书统一译法与实盘软件英文原词对照，覆盖 Volume Profile、VWAP、Order Flow 与风险管理。</p>
        </div>
        <div class="filter-row has-search">
          <input id="glossSearch" class="search-inline" type="search" placeholder="筛选术语（如 POC、Delta、失衡、VWAP）..." value="${escHtml(glossQ)}" />
          ${cats.map(c => `<button class="filter-pill ${state.glossFilter === c ? 'active' : ''}" data-gcat="${c}">${c === 'all' ? '全部' : c}</button>`).join('')}
        </div>
        <div class="glossary-grid">
          ${list.map(g => `
            <article class="gloss-card">
              <div class="g-top"><div class="g-cn">${escHtml(g.cn)}</div><span class="g-cat">${escHtml(g.category)}</span></div>
              <div class="g-en">${escHtml(g.term)}</div>
              <p class="g-def">${escHtml(g.definition)}</p>
              ${g.aliases && g.aliases.length ? `<div class="g-alias">别名：${escHtml(g.aliases.join(' / '))}</div>` : ''}
            </article>
          `).join('')}
        </div>
      </div>
    `;
      const inp = document.getElementById('glossSearch');
      inp.oninput = () => {
        glossQ = inp.value;
        const pos = inp.selectionStart;
        renderGlossary();
        const inp2 = document.getElementById('glossSearch');
        inp2.focus(); inp2.setSelectionRange(pos, pos);
      };
      sec.querySelectorAll('[data-gcat]').forEach(b => { b.onclick = () => { state.glossFilter = b.dataset.gcat; saveState(); renderGlossary(); }; });
    }

    // Hover (Desktop) & Tap (Mobile) Glossary Tooltip
    const tt = document.getElementById('termTooltip');
      let ttPinned = false;

      function showTermTooltip(hl) {
        if (!hl || hl.closest('.no-terms')) return false;
        if (hl.closest('.en-txt') && (state.langMode === 'bilingual' || state.langMode === 'split')) return false;
        const g = DATA.glossary.find(x => x.term === hl.dataset.term);
        if (!g) return false;
        document.getElementById('ttCn').textContent = g.cn;
        document.getElementById('ttCat').textContent = g.category;
        document.getElementById('ttTerm').textContent = g.term;
        document.getElementById('ttDef').textContent = g.definition;
        tt.classList.remove('hidden');
        if (!isMobile()) {
          const r = hl.getBoundingClientRect();
          const top = r.bottom + 140 > window.innerHeight ? Math.max(12, r.top - 134) : r.bottom + 8;
          const left = Math.min(window.innerWidth - 336, Math.max(12, r.left));
          tt.style.top = `${top}px`;
          tt.style.left = `${left}px`;
        }
        return true;
      }

      function hideTermTooltip() {
        ttPinned = false;
        tt.classList.add('hidden');
      }

      document.addEventListener('mouseover', (e) => {
        if (isMobile() || ttPinned) return;
        const hl = e.target.closest('.term-hl');
        if (hl) showTermTooltip(hl);
      });
      document.addEventListener('mouseout', (e) => {
        if (isMobile() || ttPinned) return;
        if (e.target.closest('.term-hl')) tt.classList.add('hidden');
      });
      document.addEventListener('click', (e) => {
        const hl = e.target.closest('.term-hl');
        if (hl) {
          if (showTermTooltip(hl)) {
            e.stopPropagation();
            hideParaActionBar();
            ttPinned = true;
          }
          return;
        }
        if (!e.target.closest('#termTooltip')) {
          hideTermTooltip();
        }
      });
      document.getElementById('ttClose').onclick = (e) => {
        e.stopPropagation();
        hideTermTooltip();
      };

      // Global Search Modal (Ctrl+K)
      const searchModal = document.getElementById('searchModal');
      const searchInput = document.getElementById('searchInput');
      const searchResults = document.getElementById('searchResults');
      let searchBook = 'all';

      function openSearch() {
        if (isMobile()) closeAllMobileSheets();
        searchModal.classList.remove('hidden');
        searchInput.focus();
        searchInput.select();
      }
      function closeSearch() { searchModal.classList.add('hidden'); }

      function runSearch() {
        const q = searchInput.value.trim();
        if (q.length < 2) {
          searchResults.innerHTML = '<div class="empty-hint">输入 2 个以上字符，实时检索 3 本书 478 页双语内容</div>';
          return;
        }
        const ql = q.toLowerCase();
        const hits = [];
        for (const b of DATA.books) {
          if (searchBook !== 'all' && b.id !== searchBook) continue;
          for (const ch of b.chapters) {
            for (const blk of ch.blocks) {
              if (blk.type === 'image') continue;
              const ic = (blk.cn || '').toLowerCase().indexOf(ql);
              const ie = (blk.en || '').toLowerCase().indexOf(ql);
              if (ic !== -1 || ie !== -1) {
                const src = ic !== -1 ? blk.cn : blk.en;
                const pos = ic !== -1 ? ic : ie;
                const s = Math.max(0, pos - 38), e = Math.min(src.length, pos + q.length + 78);
                const raw = (s > 0 ? '…' : '') + src.slice(s, e) + (e < src.length ? '…' : '');
                const marked = escHtml(raw).replace(new RegExp(escRe(escHtml(q)), 'ig'), m => `<mark>${m}</mark>`);
                hits.push({ book: b, ch, blk, snippet: marked });
                if (hits.length >= 60) break;
              }
            }
            if (hits.length >= 60) break;
          }
          if (hits.length >= 60) break;
        }
        if (!hits.length) { searchResults.innerHTML = '<div class="empty-hint">未找到匹配内容</div>'; return; }
        searchResults.innerHTML = hits.map((h, i) => `
      <div class="sr-item" data-hit="${i}">
        <div class="sr-meta">${escHtml(h.book.short_cn)} · 第 ${h.ch.index} 章 ${escHtml(h.ch.title_cn)} · p.${h.blk.page}</div>
        <div class="sr-snippet">${h.snippet}</div>
      </div>
    `).join('');
        searchResults.querySelectorAll('.sr-item').forEach(el => {
          el.onclick = () => {
            const h = hits[Number(el.dataset.hit)];
            state.bookId = h.book.id; state.chapterId = h.ch.id; saveState();
            closeSearch();
            setView('reader');
            renderChapter(h.blk.id);
          };
        });
      }

      document.getElementById('btnOpenSearch').onclick = openSearch;
      document.getElementById('btnCloseSearch').onclick = closeSearch;
      searchModal.onclick = (e) => { if (e.target === searchModal) closeSearch(); };
      searchInput.oninput = runSearch;
      document.querySelectorAll('#searchFilters .filter-pill').forEach(p => {
        p.onclick = () => {
          searchBook = p.dataset.book;
          document.querySelectorAll('#searchFilters .filter-pill').forEach(x => x.classList.toggle('active', x === p));
          runSearch();
        };
      });

      // Topbar, Aa Popover / Mobile Bottom Sheet & Zen Mode
      btnAa.onclick = (e) => {
        e.stopPropagation();
        const opening = pop.classList.contains('hidden');
        if (opening && isMobile()) {
          mobileSidebarOpen = false;
          closeDrawer();
          hideParaActionBar();
        }
        pop.classList.toggle('hidden', !opening);
        btnAa.classList.toggle('active', opening);
        syncMobileBackdrop();
      };
      document.getElementById('btnCloseAppearance').onclick = (e) => {
        e.stopPropagation();
        pop.classList.add('hidden');
        btnAa.classList.remove('active');
        syncMobileBackdrop();
      };
      document.addEventListener('click', (e) => {
        if (!e.target.closest('#appearancePopover') && !e.target.closest('#btnAppearance')) {
          pop.classList.add('hidden');
          btnAa.classList.remove('active');
          syncMobileBackdrop();
        }
        if (!e.target.closest('#paraActionBar') && !e.target.closest('.blk-p, .blk-li')) {
          hideParaActionBar();
        }
      });

      document.querySelectorAll('[data-set-theme]').forEach(b => { b.onclick = () => { state.theme = b.dataset.setTheme; saveState(); applyPrefs(); }; });
      document.querySelectorAll('#langModeGroup button, #topbarLangSwitch button').forEach(b => { b.onclick = () => { state.langMode = b.dataset.mode; saveState(); applyPrefs(); }; });
      document.querySelectorAll('#fontFamilyGroup button').forEach(b => { b.onclick = () => { state.font = b.dataset.font; saveState(); applyPrefs(); }; });
      document.querySelectorAll('#lineHeightGroup button').forEach(b => { b.onclick = () => { state.lineHeight = Number(b.dataset.lh); saveState(); applyPrefs(); }; });
      document.querySelectorAll('#widthGroup button').forEach(b => { b.onclick = () => { state.widthMode = b.dataset.w; saveState(); applyPrefs(); }; });
      document.getElementById('fontRange').oninput = (e) => { state.fontSize = Number(e.target.value); saveState(); applyPrefs(); };
      document.getElementById('btnFontInc').onclick = () => { state.fontSize = Math.min(24, state.fontSize + 1); saveState(); applyPrefs(); };
      document.getElementById('btnFontDec').onclick = () => { state.fontSize = Math.max(14, state.fontSize - 1); saveState(); applyPrefs(); };
      document.getElementById('chkIndent').onchange = (e) => { state.cnIndent = e.target.checked; saveState(); applyPrefs(); };
      document.getElementById('chkTerms').onchange = (e) => { state.showTerms = e.target.checked; saveState(); applyPrefs(); };
      document.getElementById('chkSummary').onchange = (e) => { state.showSummary = e.target.checked; saveState(); applyPrefs(); };

      document.getElementById('btnSidebarToggle').onclick = () => {
        if (isMobile()) {
          closeDrawer();
          pop.classList.add('hidden');
          btnAa.classList.remove('active');
          hideParaActionBar();
          mobileSidebarOpen = !mobileSidebarOpen;
          applyPrefs();
        } else {
          state.sidebarCollapsed = !state.sidebarCollapsed;
          saveState();
          applyPrefs();
        }
      };
      document.getElementById('btnZenMode').onclick = () => {
        if (isMobile()) closeAllMobileSheets();
        state.zenMode = !state.zenMode; saveState(); applyPrefs();
        showToast(state.zenMode
          ? (isMobile() ? '已进入专注模式（轻点正文呼出菜单，或点右下角退出）' : '已进入专注模式（移至顶部或按 F 退出）')
          : '已退出专注模式');
      };
      document.getElementById('btnExitZenMobile').onclick = () => {
        state.zenMode = false;
        saveState();
        applyPrefs();
        showToast('已退出专注模式');
      };
      document.getElementById('zenHoverZone').addEventListener('mouseenter', () => document.body.classList.add('zen-reveal'));
      document.getElementById('topbar').addEventListener('mouseleave', () => {
        if (!isMobile()) document.body.classList.remove('zen-reveal');
      });

      document.getElementById('brandHome').onclick = () => setView('dashboard');
      document.querySelectorAll('.nav-tab, .m-nav-btn').forEach(b => { b.onclick = () => setView(b.dataset.view); });

      // Clean inline split dimensions when switching between mobile & desktop viewports
      let wasMobile = isMobile();
      window.addEventListener('resize', () => {
        const nowMobile = isMobile();
        if (nowMobile !== wasMobile) {
          wasMobile = nowMobile;
          splitPane.style.width = '';
          splitPane.style.height = '';
          mobileSidebarOpen = false;
          hideParaActionBar();
          hideTermTooltip();
          applyPrefs();
        }
      });

      document.getElementById('btnExportNotes').onclick = () => {
        const lines = ['# Trader Dale 交易三部曲 · 个人复盘笔记与高亮汇总', '', `导出时间：${new Date().toLocaleString()}`, ''];
        for (const b of DATA.books) {
          lines.push(`## ${b.title_cn} (${b.title_en})`, '');
          for (const c of b.chapters) {
            const k = chKey(b.id, c.id);
            lines.push(`- [${state.completed[k] ? 'x' : ' '}] 第 ${c.index} 章：${c.title_cn} (p.${c.start_page}-${c.end_page})`);
            const chHls = c.blocks.filter(blk => blk.type !== 'image' && state.highlights[hlKey(b.id, c.id, blk.id)]);
            for (const blk of chHls) {
              lines.push(`  - [高亮 p.${blk.page}] ${blk.cn}`);
            }
            if (state.notes[k] && state.notes[k].trim()) {
              lines.push('', ...state.notes[k].trim().split('\n').map(l => `  > ${l}`), '');
            }
          }
          lines.push('');
        }
        const blob = new Blob([lines.join('\n')], { type: 'text/markdown;charset=utf-8' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a'); a.href = url; a.download = 'trader-dale-study-notes.md'; a.click();
        URL.revokeObjectURL(url);
        showToast('已导出 Markdown 笔记与高亮');
      };

      // Keyboard shortcuts
      const LANG_CYCLE = ['bilingual', 'split', 'cn', 'en'];
      window.addEventListener('keydown', (e) => {
        const inInput = ['INPUT', 'TEXTAREA'].includes(document.activeElement?.tagName);
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openSearch(); return; }
        if (e.key === 'Escape') { closeSearch(); closeLightbox(); closeAllMobileSheets(); hideTermTooltip(); hideParaActionBar(); return; }
        if (!lbEl.classList.contains('hidden')) {
          if (e.key === 'ArrowLeft') openLightbox(lbIdx - 1);
          if (e.key === 'ArrowRight') openLightbox(lbIdx + 1);
          if (e.key === '+' || e.key === '=') { lbScale = Math.min(4, lbScale + 0.35); updateLb(); }
          if (e.key === '-') { lbScale = Math.max(0.5, lbScale - 0.35); updateLb(); }
          if (e.key === '0') { lbScale = 1; lbX = 0; lbY = 0; updateLb(); }
          return;
        }
        if (!inInput && state.view === 'reader') {
          const k = e.key.toLowerCase();
          if (k === 'b') { state.sidebarCollapsed = !state.sidebarCollapsed; saveState(); applyPrefs(); }
          if (k === 'o') { openDrawer('outline'); }
          if (k === 'g') { openDrawer('gallery'); }
          if (k === 'f') { state.zenMode = !state.zenMode; saveState(); applyPrefs(); showToast(state.zenMode ? '专注模式（按 F 退出）' : '已退出专注模式'); }
          if (k === 'l') {
            const nextIdx = (LANG_CYCLE.indexOf(state.langMode) + 1) % LANG_CYCLE.length;
            state.langMode = LANG_CYCLE[nextIdx]; saveState(); applyPrefs();
            showToast({ bilingual: '上下对照', split: '左右双栏', cn: '纯中文', en: '纯英文' }[state.langMode]);
          }
        }
      });

      applyPrefs();
      setView(state.view);
    })();
