"""
Build the offline-ready interactive HTML learning portal (site/) directly from:
  - books/<book_id>/*.md (canonical bilingual Markdown files)
  - glossary/trading_glossary.json
  - glossary/trading_setups.json

V4 Studio Edition — Craft / Apple Books / WeRead Desktop inspired reading UX:
  - Bespoke typographic SVG book covers on the Bookshelf Dashboard
  - Clean single translucent topbar + WeRead-style floating right quick-rail
  - 4 paper themes: Warm Paper / Sepia / Sage Eye-Care / Soft Night
  - 8 locally-verified Windows/macOS editorial fonts + size, line-height, width, CN first-line indent
  - 4 reading modes: Pure CN / Stacked Bilingual / Side-by-Side (with sync hover) / Pure EN
  - Resizable 50/50 Split-Screen Chart Study Pane + 400% Zoom/Pan Lightbox
  - Chapter Chart Gallery Drawer (browse all charts in a chapter & jump straight to prose)
  - Paragraph Highlighting (3 colors) & Bookmarks Drawer + exact scroll-position memory
  - Scroll-Spy Chapter Outline + Zen Focus Mode (F) + Cross-book Search (Ctrl+K)
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = ROOT / "books"
GLOSSARY_DIR = ROOT / "glossary"
SITE_DIR = ROOT / "site"

BOOK_META = [
    {
        "id": "01-volume-profile",
        "num": "01",
        "short": "Volume Profile",
        "short_cn": "成交量分布",
        "phase": "第一册 · Where（定位关键位）",
        "title_cn": "成交量分布：交易内幕指南",
        "title_en": "Volume Profile: The Insider's Guide to Trading",
        "subtitle_cn": "透视机构筹码堆积区、构建高胜率支撑阻力框架，并掌握完整风控、仓位与交易心理。",
        "accent": "#b45309",
        "cover_bg": "linear-gradient(155deg, #271b10 0%, #442810 55%, #1d140c 100%)",
    },
    {
        "id": "02-vwap",
        "num": "02",
        "short": "VWAP",
        "short_cn": "VWAP 实战",
        "phase": "第二册 · Context（趋势与共振）",
        "title_cn": "VWAP：成交量加权平均价实战指南",
        "title_en": "VWAP: The Ultimate Guide to Volume Weighted Average Price",
        "subtitle_cn": "用机构算法成本基准线与一倍标准差带判断控盘方向，与成交量分布构筑多重共振。",
        "accent": "#0369a1",
        "cover_bg": "linear-gradient(155deg, #0d1f33 0%, #0f3a5c 55%, #091524 100%)",
    },
    {
        "id": "03-order-flow",
        "num": "03",
        "short": "Order Flow",
        "short_cn": "订单流形态",
        "phase": "第三册 · When（精准进场确认）",
        "title_cn": "订单流：交易形态与进场确认",
        "title_en": "Order Flow: Trading Setups",
        "subtitle_cn": "剖开 K 线内部读懂足迹图、Delta、堆叠失衡与筹码吸收，在关键位精准扣动扳机。",
        "accent": "#047857",
        "cover_bg": "linear-gradient(155deg, #0b241d 0%, #0d4334 55%, #071914 100%)",
    },
]

BLOCK_RE = re.compile(r"^<!--\s*block:(\w+):p(\d+):id=(\d+)(?::w=(\d+):h=(\d+))?\s*-->$")
EN_COMMENT_RE = re.compile(r"^<!--\s*en:\s*(.*?)\s*-->$")
IMG_MD_RE = re.compile(r"^!\[(.*?)\]\((.*?)\)$")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    fm_raw, body = parts[1], parts[2]
    meta = {}
    cur_list_key = None
    for line in fm_raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and cur_list_key:
            val = line[4:].strip()
            if val.startswith('"') and val.endswith('"'):
                val = json.loads(val)
            meta[cur_list_key].append(val)
            continue
        m = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m:
            k, v = m.group(1), m.group(2).strip()
            if v == "":
                meta[k] = []
                cur_list_key = k
            else:
                cur_list_key = None
                if v.startswith('"') and v.endswith('"'):
                    try:
                        meta[k] = json.loads(v)
                    except Exception:
                        meta[k] = v.strip('"')
                elif v.isdigit():
                    meta[k] = int(v)
                else:
                    meta[k] = v
    return meta, body


def parse_chapter_md(md_path: Path, book_id: str) -> dict:
    raw = md_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)
    lines = body.splitlines()

    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        m = BLOCK_RE.match(lines[i].strip())
        if not m:
            i += 1
            continue
        btype = m.group(1)
        page = int(m.group(2))
        bid = int(m.group(3))
        w = int(m.group(4)) if m.group(4) else 0
        h = int(m.group(5)) if m.group(5) else 0
        i += 1

        chunk_lines = []
        while i < n and not BLOCK_RE.match(lines[i].strip()):
            chunk_lines.append(lines[i])
            i += 1

        if btype == "image":
            src, alt = "", ""
            for cl in chunk_lines:
                im = IMG_MD_RE.match(cl.strip())
                if im:
                    alt, src = im.group(1), im.group(2)
                    break
            if src:
                fname = Path(src).name
                blocks.append({
                    "id": bid,
                    "type": "image",
                    "page": page,
                    "src": f"assets/{book_id}/{fname}",
                    "alt": alt,
                    "w": w,
                    "h": h,
                })
        elif btype in ("h2", "h3"):
            cn_parts, en_text = [], ""
            for cl in chunk_lines:
                s = cl.strip()
                if not s:
                    continue
                em = EN_COMMENT_RE.match(s)
                if em:
                    en_text = em.group(1)
                else:
                    cn_parts.append(re.sub(r"^#{1,6}\s+", "", s))
            cn_text = " ".join(cn_parts).strip()
            blocks.append({
                "id": bid,
                "type": btype,
                "page": page,
                "cn": cn_text,
                "en": en_text or cn_text,
            })
        elif btype == "li":
            cn_parts, en_parts = [], []
            for cl in chunk_lines:
                s = cl.strip()
                if not s:
                    continue
                if s.startswith("> *EN:*"):
                    en_parts.append(s[len("> *EN:*"):].strip())
                elif s.startswith("- "):
                    cn_parts.append(s[2:].strip())
                else:
                    cn_parts.append(s)
            blocks.append({
                "id": bid,
                "type": "li",
                "page": page,
                "cn": " ".join(cn_parts).strip(),
                "en": " ".join(en_parts).strip(),
            })
        else:
            cn_parts, en_parts = [], []
            for cl in chunk_lines:
                s = cl.strip()
                if not s:
                    continue
                if s.startswith("> *EN:*"):
                    en_parts.append(s[len("> *EN:*"):].strip())
                else:
                    cn_parts.append(s)
            blocks.append({
                "id": bid,
                "type": "p",
                "page": page,
                "cn": "\n".join(cn_parts).strip(),
                "en": "\n".join(en_parts).strip(),
            })

    outline = [
        {"id": f"sec-{b['id']}", "level": b["type"], "cn": b["cn"], "en": b["en"], "page": b["page"]}
        for b in blocks
        if b["type"] in ("h2", "h3")
    ]
    word_est = sum(len(b.get("cn", "")) for b in blocks if b["type"] != "image")
    read_min = max(2, round(word_est / 420))

    return {
        "id": meta.get("chapter_id", md_path.stem),
        "index": meta.get("chapter_index", 0),
        "file": md_path.name,
        "title_cn": meta.get("title_cn", md_path.stem),
        "title_en": meta.get("title_en", ""),
        "start_page": meta.get("start_page", 1),
        "end_page": meta.get("end_page", 1),
        "image_count": sum(1 for b in blocks if b["type"] == "image"),
        "read_min": read_min,
        "summary_cn": meta.get("summary_cn", ""),
        "takeaways_cn": meta.get("takeaways_cn", []),
        "outline": outline,
        "blocks": blocks,
    }


def collect_books() -> list[dict]:
    books = []
    for bm in BOOK_META:
        bdir = BOOKS_DIR / bm["id"]
        md_files = sorted(p for p in bdir.glob("*.md") if not p.name.startswith("_"))
        chapters = [parse_chapter_md(p, bm["id"]) for p in md_files]
        chapters.sort(key=lambda c: c["index"])
        books.append({
            **bm,
            "total_pages": max((c["end_page"] for c in chapters), default=0),
            "total_images": sum(c["image_count"] for c in chapters),
            "total_read_min": sum(c["read_min"] for c in chapters),
            "chapters": chapters,
        })
    return books


INDEX_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="paper" data-font="noto-sans">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" id="metaThemeColor" content="#faf9f6" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <title>Trader Dale 交易三部曲 · 精读室</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="readProgressBar" class="read-progress-bar"></div>
  <!-- Zen mode top hover trigger -->
  <div id="zenHoverZone" class="zen-hover-zone"></div>
  <!-- Unified mobile overlay backdrop -->
  <div id="mobileBackdrop" class="mobile-backdrop hidden" aria-hidden="true"></div>

  <div id="app" class="app-shell">
    <!-- Clean Single Translucent Topbar -->
    <header class="topbar" id="topbar">
      <div class="topbar-left">
        <button id="btnSidebarToggle" class="icon-btn hidden" title="展开 / 收起目录 (B)" aria-label="切换目录">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><line x1="9" y1="4" x2="9" y2="20"/></svg>
        </button>
        <button class="brand" id="brandHome" title="返回书架总览">
          <span class="brand-mark">TD</span>
          <span class="brand-name">交易三部曲</span>
        </button>
        <span id="readerCrumb" class="crumb hidden"></span>
      </div>

      <nav class="main-nav" aria-label="主导航">
        <button class="nav-tab active" data-view="dashboard">书架</button>
        <button class="nav-tab" data-view="reader">精读</button>
        <button class="nav-tab" data-view="setups">策略清单</button>
        <button class="nav-tab" data-view="glossary">术语词典</button>
      </nav>

      <div class="topbar-right">
        <div id="topbarLangSwitch" class="quick-lang hidden" role="group" aria-label="中英对照切换">
          <button data-mode="cn" title="纯中文沉浸阅读 (L)">纯中</button>
          <button data-mode="bilingual" title="中英上下对照">上下</button>
          <button data-mode="split" title="左中右英双栏并排">双栏</button>
          <button data-mode="en" title="纯英文原版">EN</button>
        </div>

        <button id="btnOpenSearch" class="ghost-btn" title="跨三册全文检索 (Ctrl+K)" aria-label="全文检索">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.65" y2="16.65"/></svg>
          <kbd class="hide-md">⌘K</kbd>
        </button>

        <button id="btnAppearance" class="ghost-btn" title="字体、纸色与版式设置" aria-label="阅读外观设置">
          <span class="aa-glyph">Aa</span>
        </button>

        <button id="btnZenMode" class="icon-btn hidden" title="专注沉浸模式 (F)" aria-label="专注模式">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>
        </button>
      </div>
    </header>

    <!-- Workspace -->
    <div class="workspace">
      <!-- Clean Collapsible Left Sidebar -->
      <aside id="sidebar" class="sidebar hidden">
        <div class="sidebar-mobile-head">
          <span>书目与章节目录</span>
          <button id="btnCloseSidebar" class="icon-btn sm" aria-label="关闭目录">✕</button>
        </div>
        <div class="sidebar-books" id="bookSwitcher"></div>
        <div class="sidebar-meta">
          <span id="sidebarBookTitle"></span>
          <span id="sidebarBookProgress"></span>
        </div>
        <div class="sidebar-progress-track"><div id="sidebarBookProgressFill"></div></div>
        <div class="chapter-list" id="chapterList"></div>
        <div class="sidebar-mobile-nav">
          <button data-sb-view="dashboard">书架</button>
          <button data-sb-view="setups">策略清单</button>
          <button data-sb-view="glossary">术语词典</button>
        </div>
      </aside>

      <!-- Reading Stage (Supports Draggable Split Chart Mode: Left/Right on Desktop, Top/Bottom on Mobile) -->
      <div class="stage-wrap" id="stageWrap">
        <aside id="splitChartPane" class="split-chart-pane hidden">
          <div class="split-chart-head">
            <span id="splitChartTitle">对照图表</span>
            <div class="split-chart-tools">
              <button id="splitZoomOut" class="tiny-btn" title="缩小">−</button>
              <span id="splitZoomPct" class="zoom-readout">100%</span>
              <button id="splitZoomIn" class="tiny-btn" title="放大">＋</button>
              <button id="splitZoomReset" class="tiny-btn hide-xs" title="复位">复位</button>
              <button id="splitOpenLb" class="tiny-btn" title="全屏精看">全屏</button>
              <button id="splitClose" class="tiny-btn" title="关闭分屏">✕</button>
            </div>
          </div>
          <div id="splitChartCanvas" class="split-chart-canvas">
            <img id="splitChartImg" src="" alt="固定对照图表" draggable="false" />
          </div>
          <div class="split-chart-foot">
            <button id="splitPrev" class="tiny-btn">← 上一张</button>
            <span id="splitChartCounter">1 / 1</span>
            <button id="splitNext" class="tiny-btn">下一张 →</button>
          </div>
        </aside>

        <!-- Draggable Split Resizer Handle -->
        <div id="splitResizer" class="split-resizer hidden" title="拖动调整图表与正文比例"></div>

        <main id="mainContent" class="main-content">
          <section id="view-dashboard" class="view-section active"></section>
          <section id="view-reader" class="view-section">
            <article id="readerArticle" class="reader-article"></article>
          </section>
          <section id="view-setups" class="view-section"></section>
          <section id="view-glossary" class="view-section"></section>
        </main>
      </div>

      <!-- WeRead-style Floating Right Quick Rail (Desktop) / Bottom Reader Bar (Mobile) -->
      <div id="floatingRail" class="floating-rail hidden" aria-label="快捷阅读工具栏">
        <button class="rail-btn mobile-only-rail" id="railCatalog" title="切换书目与章节目录">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><line x1="9" y1="4" x2="9" y2="20"/></svg>
          <span>目录</span>
        </button>
        <button class="rail-btn mobile-only-rail" id="railLang" title="切换中英对照模式">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8l6 6"/><path d="M4 14l6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="M22 22l-5-10-5 10"/><path d="M14 18h6"/></svg>
          <span id="railLangLabel">上下</span>
        </button>
        <button class="rail-btn" id="railOutline" title="本章小节提纲 (O)">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><circle cx="4" cy="6" r="1"/><circle cx="4" cy="12" r="1"/><circle cx="4" cy="18" r="1"/></svg>
          <span>提纲</span>
        </button>
        <button class="rail-btn" id="railGallery" title="本章全部实盘图表速览 (G)">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>
          <span id="railChartCount">图表</span>
        </button>
        <button class="rail-btn" id="railHighlights" title="我的高亮划重点与书签">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
          <span id="railHlCount">划重点</span>
        </button>
        <button class="rail-btn" id="railNotes" title="跳转至本章复盘笔记">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
          <span>笔记</span>
        </button>
        <div class="rail-divider"></div>
        <button class="rail-btn desktop-only-rail" id="railTop" title="回到顶部">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><polyline points="18 15 12 9 6 15"/></svg>
          <span>顶部</span>
        </button>
      </div>

      <!-- Unified Slide-over Right Drawer (Desktop) / Bottom Sheet (Mobile) -->
      <aside id="sideDrawer" class="side-drawer hidden">
        <div class="sheet-handle" aria-hidden="true"></div>
        <div class="drawer-head">
          <div class="drawer-tabs">
            <button class="drawer-tab active" data-dtab="outline">本章提纲</button>
            <button class="drawer-tab" data-dtab="gallery">图表墙</button>
            <button class="drawer-tab" data-dtab="highlights">划重点</button>
          </div>
          <button id="btnCloseDrawer" class="icon-btn sm" aria-label="关闭抽屉">✕</button>
        </div>
        <div id="drawerBody" class="drawer-body"></div>
      </aside>
    </div>

    <!-- Subtle Bottom Reading Status Strip (Desktop Reader Only) -->
    <footer id="readerStatusBar" class="reader-status-bar hidden">
      <span id="statusSection">准备就绪</span>
      <span id="statusProgress">0%</span>
    </footer>
  </div>

  <!-- Mobile Bottom Tab Bar (Direct child of body so backdrop-filter on topbar never traps fixed positioning) -->
  <nav id="mobileBottomNav" class="mobile-bottom-nav" aria-label="移动端主导航">
    <button class="m-nav-btn active" data-view="dashboard">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
      <span>书架</span>
    </button>
    <button class="m-nav-btn" data-view="reader">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
      <span>精读</span>
    </button>
    <button class="m-nav-btn" data-view="setups">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 11 12 14 22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>
      <span>策略清单</span>
    </button>
    <button class="m-nav-btn" data-view="glossary">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/><line x1="9" y1="7" x2="15" y2="7"/><line x1="9" y1="11" x2="15" y2="11"/></svg>
      <span>术语词典</span>
    </button>
  </nav>

  <!-- Typography & Reading Settings Popover (Desktop) / Bottom Sheet (Mobile) -->
  <div id="appearancePopover" class="popover hidden">
    <div class="sheet-handle" aria-hidden="true"></div>
    <div class="sheet-head">
      <span>阅读外观与排版</span>
      <button id="btnCloseAppearance" class="icon-btn sm" aria-label="关闭设置">✕</button>
    </div>

    <div class="pop-section">
      <div class="pop-label">阅读纸色</div>
      <div class="theme-pills">
        <button class="theme-dot" data-set-theme="paper"><span class="swatch swatch-paper"></span>纸白</button>
        <button class="theme-dot" data-set-theme="sepia"><span class="swatch swatch-sepia"></span>羊皮</button>
        <button class="theme-dot" data-set-theme="sage"><span class="swatch swatch-sage"></span>青黛</button>
        <button class="theme-dot" data-set-theme="night"><span class="swatch swatch-night"></span>暗夜</button>
      </div>
    </div>

    <div class="pop-section">
      <div class="pop-label">中英对照模式</div>
      <div class="seg-grid" id="langModeGroup">
        <button data-mode="cn">纯中文</button>
        <button data-mode="bilingual">上下对照</button>
        <button data-mode="split" class="desktop-only-opt">左右双栏</button>
        <button data-mode="en">纯英文</button>
      </div>
    </div>

    <div class="pop-section">
      <div class="pop-label">阅读字体（高清适配）</div>
      <div class="font-grid" id="fontFamilyGroup">
        <button data-font="noto-sans" style="font-family:'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif">思源黑体</button>
        <button data-font="noto-serif" style="font-family:'Noto Serif SC','Songti SC','STZhongsong',serif">思源宋体</button>
        <button data-font="kaiti" style="font-family:'STKaiti','KaiTi','Kaiti SC',serif">华文楷体</button>
        <button data-font="fangsong" style="font-family:'STFangsong','FangSong','FangSong SC',serif">华文仿宋</button>
        <button data-font="zhongsong" style="font-family:'STZhongsong','STSong','Songti SC',serif">华文中宋</button>
        <button data-font="dengxian" style="font-family:'DengXian','PingFang SC','Microsoft YaHei',sans-serif">现代等线</button>
        <button data-font="yahei" style="font-family:'Microsoft YaHei','PingFang SC','Segoe UI',sans-serif">微软雅黑</button>
        <button data-font="editorial" style="font-family:'Georgia','Noto Serif SC','Songti SC',serif">双语出版混排</button>
      </div>
    </div>

    <div class="pop-section">
      <div class="pop-label">
        <span>正文字号</span>
        <span id="fontSizeVal" class="pop-val">17px</span>
      </div>
      <div class="stepper">
        <button id="btnFontDec">A−</button>
        <input id="fontRange" type="range" min="14" max="24" step="1" value="17" />
        <button id="btnFontInc">A+</button>
      </div>
    </div>

    <div class="pop-section">
      <div class="pop-label"><span class="lh-label-text">行距与版心宽度</span></div>
      <div class="seg-tri" id="lineHeightGroup">
        <button data-lh="1.7">紧凑行距</button>
        <button data-lh="1.9">舒适行距</button>
        <button data-lh="2.15">宽松行距</button>
      </div>
      <div class="seg-tri desktop-only-row" id="widthGroup" style="margin-top:6px">
        <button data-w="narrow">窄栏</button>
        <button data-w="normal">标准</button>
        <button data-w="wide">宽屏</button>
      </div>
    </div>

    <div class="pop-section pop-switches">
      <label class="switch-row">
        <span>中文段落首行缩进</span>
        <input type="checkbox" id="chkIndent" />
      </label>
      <label class="switch-row">
        <span>术语释义标注</span>
        <input type="checkbox" id="chkTerms" checked />
      </label>
      <label class="switch-row">
        <span>章节导读卡片</span>
        <input type="checkbox" id="chkSummary" checked />
      </label>
    </div>

    <div class="pop-footer">
      <button id="btnExportNotes" class="link-btn">导出全部笔记与高亮 (.md)</button>
    </div>
  </div>

  <!-- Mobile Zen Mode Exit Pill -->
  <button id="btnExitZenMobile" class="zen-exit-pill hidden" aria-label="退出专注模式">退出专注</button>

  <!-- Mobile Tap Paragraph Action Bar (Highlight & EN Peek) -->
  <div id="paraActionBar" class="para-action-bar hidden" role="toolbar" aria-label="段落标注工具">
    <div class="pab-swatches">
      <button class="pab-swatch s-yellow" data-pab-color="yellow" aria-label="暖黄高亮"></button>
      <button class="pab-swatch s-green" data-pab-color="green" aria-label="翡翠绿高亮"></button>
      <button class="pab-swatch s-rose" data-pab-color="rose" aria-label="警示红高亮"></button>
      <button class="pab-btn" data-pab-color="" id="pabClear">清除</button>
    </div>
    <div class="pab-right">
      <button class="pab-btn" id="pabPeekEn">EN 原文</button>
      <button class="pab-btn" id="pabClose" aria-label="关闭">✕</button>
    </div>
  </div>

  <!-- Fullscreen Lightbox for Trading Charts (400% Zoom & Pan + Touch Pinch) -->
  <div id="lightbox" class="lightbox hidden" role="dialog" aria-modal="true">
    <div class="lightbox-bar">
      <div class="lb-info">
        <span id="lbTitle">实盘图表</span>
        <span id="lbCounter" class="lb-counter">1 / 1</span>
      </div>
      <div class="lb-controls">
        <button id="lbPrev" class="lb-btn">← 上一张</button>
        <button id="lbNext" class="lb-btn">下一张 →</button>
        <span class="lb-sep"></span>
        <button id="lbZoomOut" class="lb-btn">−</button>
        <span id="lbZoomPct" class="zoom-readout">100%</span>
        <button id="lbZoomIn" class="lb-btn">＋</button>
        <button id="lbZoomReset" class="lb-btn">1:1</button>
        <span class="lb-sep"></span>
        <button id="lbPin" class="lb-btn accent">分屏对照</button>
        <button id="lbClose" class="lb-btn">关闭</button>
      </div>
    </div>
    <div id="lbStage" class="lightbox-stage">
      <img id="lbImg" src="" alt="图表大图" draggable="false" />
    </div>
    <div class="lightbox-hint" id="lbHint">滚轮无损缩放（最高 400%） · 按住拖拽平移看足迹图细节 · 方向键 ← / → 切图 · Esc 关闭</div>
  </div>

  <!-- Global Search Modal (Ctrl+K) -->
  <div id="searchModal" class="modal-overlay hidden" role="dialog" aria-modal="true">
    <div class="search-dialog">
      <div class="search-input-wrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.65" y2="16.65"/></svg>
        <input id="searchInput" type="search" placeholder="搜索全书内容、交易形态或中英文术语（如 POC、吸收、VWAP）..." autocomplete="off" />
        <button id="btnCloseSearch" class="tiny-btn">关闭</button>
      </div>
      <div class="search-filters" id="searchFilters">
        <button class="filter-pill active" data-book="all">全部三册</button>
        <button class="filter-pill" data-book="01-volume-profile">01 成交量分布</button>
        <button class="filter-pill" data-book="02-vwap">02 VWAP</button>
        <button class="filter-pill" data-book="03-order-flow">03 订单流</button>
      </div>
      <div id="searchResults" class="search-results">
        <div class="empty-hint">输入 2 个以上字符，实时检索 3 本书 478 页双语内容</div>
      </div>
    </div>
  </div>

  <!-- Editorial Glossary Popover Tooltip -->
  <div id="termTooltip" class="term-tooltip hidden">
    <div class="tt-top">
      <strong id="ttCn"></strong>
      <div class="tt-top-right">
        <span id="ttCat" class="tt-cat"></span>
        <button id="ttClose" class="tt-close" aria-label="关闭释义">✕</button>
      </div>
    </div>
    <div id="ttTerm" class="tt-en"></div>
    <div id="ttDef" class="tt-def"></div>
  </div>

  <!-- Subtle Toast Feedback -->
  <div id="toast" class="toast hidden"></div>

  <script src="data/tbook_data.js"></script>
  <script src="app.js"></script>
</body>
</html>
"""

STYLES_CSS = r"""/* ==========================================================================
   V4 Studio Editorial Book Reader — Paper / Sepia / Sage / Soft Night
   Mobile-Ready Responsive Edition
   ========================================================================== */
:root {
  --bg: #faf9f6;
  --bg-subtle: #f2f0ea;
  --surface: #ffffff;
  --surface-glass: rgba(250, 249, 246, 0.9);
  --hover: #edeae2;
  --border: #e6e2d9;
  --border-strong: #d4cfc4;
  --ink: #1d2128;
  --ink-2: #505764;
  --ink-3: #838a97;
  --accent: #1d4ed8;
  --accent-soft: rgba(29, 78, 216, 0.08);
  --gold: #9a5b13;
  --gold-line: rgba(180, 115, 35, 0.34);
  --gold-soft: rgba(180, 115, 35, 0.1);
  --green: #0f766e;
  --green-soft: rgba(15, 118, 110, 0.1);
  --hl-yellow: rgba(250, 204, 21, 0.24);
  --hl-green: rgba(16, 185, 129, 0.18);
  --hl-rose: rgba(244, 63, 94, 0.15);
  --shadow-sm: 0 1px 2px rgba(20, 20, 20, 0.04);
  --shadow-md: 0 8px 28px rgba(20, 20, 20, 0.08);
  --shadow-lg: 0 22px 58px rgba(15, 20, 30, 0.15);
  --chart-filter: none;
  --reader-size: 17px;
  --reader-lh: 1.9;
  --reader-maxw: 760px;
  --font-ui: "Noto Sans SC", -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei UI", "Segoe UI", sans-serif;
}

[data-theme="sepia"] {
  --bg: #f4eee1;
  --bg-subtle: #ebe2d0;
  --surface: #fbf6ec;
  --surface-glass: rgba(244, 238, 225, 0.92);
  --hover: #e5dac5;
  --border: #ddd2bc;
  --border-strong: #c8b99e;
  --ink: #2b2319;
  --ink-2: #5c4f3f;
  --ink-3: #8a7b67;
  --accent: #8f4714;
  --accent-soft: rgba(143, 71, 20, 0.09);
  --gold: #8a4b08;
  --gold-line: rgba(143, 71, 20, 0.36);
  --gold-soft: rgba(143, 71, 20, 0.1);
  --green: #2c6e49;
  --green-soft: rgba(44, 110, 73, 0.1);
  --chart-filter: sepia(0.08) contrast(0.98);
}

[data-theme="sage"] {
  --bg: #edf3ee;
  --bg-subtle: #e2ebe3;
  --surface: #f5f9f5;
  --surface-glass: rgba(237, 243, 238, 0.92);
  --hover: #dae6dc;
  --border: #d0dfd2;
  --border-strong: #b6cbb9;
  --ink: #1b2820;
  --ink-2: #43574a;
  --ink-3: #6f8577;
  --accent: #0f766e;
  --accent-soft: rgba(15, 118, 110, 0.1);
  --gold: #855814;
  --gold-line: rgba(133, 88, 20, 0.34);
  --gold-soft: rgba(133, 88, 20, 0.1);
  --green: #047857;
  --green-soft: rgba(4, 120, 87, 0.12);
  --chart-filter: contrast(0.98);
}

[data-theme="night"] {
  --bg: #15171c;
  --bg-subtle: #1b1e25;
  --surface: #1f232b;
  --surface-glass: rgba(21, 23, 28, 0.92);
  --hover: #272c36;
  --border: #2a2f3a;
  --border-strong: #3c4352;
  --ink: #e2e6ee;
  --ink-2: #a0a8b8;
  --ink-3: #717b8d;
  --accent: #60a5fa;
  --accent-soft: rgba(96, 165, 250, 0.14);
  --gold: #e2a856;
  --gold-line: rgba(226, 168, 86, 0.4);
  --gold-soft: rgba(226, 168, 86, 0.14);
  --green: #34d399;
  --green-soft: rgba(52, 211, 153, 0.14);
  --hl-yellow: rgba(250, 204, 21, 0.17);
  --hl-green: rgba(16, 185, 129, 0.18);
  --hl-rose: rgba(244, 63, 94, 0.18);
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.25);
  --shadow-md: 0 10px 30px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 24px 64px rgba(0, 0, 0, 0.6);
  --chart-filter: brightness(0.91) contrast(1.03);
}

/* 8 Local High-Definition Reading Fonts */
[data-font="noto-sans"] .reader-article { font-family: "Noto Sans SC", "PingFang SC", "Microsoft YaHei UI", "Segoe UI", sans-serif; }
[data-font="noto-serif"] .reader-article { font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STZhongsong", Georgia, serif; }
[data-font="kaiti"] .reader-article { font-family: "STKaiti", "KaiTi", "Kaiti SC", Georgia, serif; }
[data-font="fangsong"] .reader-article { font-family: "STFangsong", "FangSong", "FangSong SC", Georgia, serif; }
[data-font="zhongsong"] .reader-article { font-family: "STZhongsong", "STSong", "Songti SC", "Noto Serif SC", Georgia, serif; }
[data-font="dengxian"] .reader-article { font-family: "DengXian", "PingFang SC", "Noto Sans SC", "Segoe UI", sans-serif; }
[data-font="yahei"] .reader-article { font-family: "Microsoft YaHei", "PingFang SC", "Microsoft YaHei UI", "Segoe UI", sans-serif; }
[data-font="editorial"] .reader-article { font-family: "Noto Serif SC", "Songti SC", "STZhongsong", serif; }
[data-font="editorial"] .reader-article .en-txt { font-family: "Georgia", "Garamond", serif; }

* { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
html, body {
  margin: 0; padding: 0; height: 100%;
  background: var(--bg); color: var(--ink);
  font-family: var(--font-ui);
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
  overscroll-behavior: none;
}
.hidden { display: none !important; }

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 99px; border: 2px solid transparent; background-clip: content-box; }
::-webkit-scrollbar-thumb:hover { background: var(--ink-3); border: 2px solid transparent; background-clip: content-box; }

.read-progress-bar {
  position: fixed; top: 0; left: 0; height: 2.5px; width: 0%;
  background: var(--accent); z-index: 70; transition: width 0.1s linear; pointer-events: none;
}

/* Mobile-only elements hidden on desktop */
.mobile-bottom-nav,
.sheet-handle,
.sheet-head,
.sidebar-mobile-head,
.sidebar-mobile-nav,
.mobile-only-rail,
.mobile-backdrop,
.zen-exit-pill,
.tt-close { display: none; }

/* Zen Mode: Distraction-Free Full-Screen Book Canvas */
.zen-hover-zone { display: none; position: fixed; top: 0; left: 0; right: 0; height: 14px; z-index: 55; }
body.zen-mode .zen-hover-zone { display: block; }
body.zen-mode .topbar {
  position: fixed; top: -64px; left: 0; right: 0; transition: top 0.2s ease;
}
body.zen-mode.zen-reveal .topbar,
body.zen-mode .topbar:hover { top: 0; }
body.zen-mode .sidebar { width: 0 !important; border: none !important; opacity: 0; pointer-events: none; }
body.zen-mode .reader-status-bar { opacity: 0.45; }

.app-shell { display: flex; flex-direction: column; height: 100vh; height: 100dvh; overflow: hidden; }

/* ==========================================================================
   Topbar (52px)
   ========================================================================== */
.topbar {
  height: calc(52px + env(safe-area-inset-top));
  padding: env(safe-area-inset-top) 14px 0 14px;
  flex-shrink: 0; z-index: 40;
  position: relative;
  background: transparent;
  border-bottom: 1px solid var(--border);
  display: grid; grid-template-columns: 1fr auto 1fr; align-items: center;
  gap: 10px;
}
.topbar::before {
  content: "";
  position: absolute; inset: 0; z-index: -1;
  background: var(--surface-glass);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
  pointer-events: none;
}
.topbar-left { display: flex; align-items: center; gap: 6px; min-width: 0; }
.topbar-right { display: flex; align-items: center; justify-content: flex-end; gap: 6px; flex-shrink: 0; }

.brand {
  display: inline-flex; align-items: center; gap: 8px;
  background: none; border: none; padding: 4px 6px; border-radius: 7px;
  cursor: pointer; color: var(--ink); font-weight: 600; font-size: 14px;
  transition: background 0.15s; flex-shrink: 0;
}
.brand:hover { background: var(--hover); }
.brand-mark {
  width: 24px; height: 24px; border-radius: 6px;
  background: var(--ink); color: var(--bg);
  font-size: 11px; font-weight: 700; display: grid; place-items: center;
}
.crumb {
  font-size: 12.5px; color: var(--ink-3); white-space: nowrap;
  overflow: hidden; text-overflow: ellipsis; padding-left: 8px;
  border-left: 1px solid var(--border); min-width: 0;
}

.main-nav {
  display: inline-flex; align-items: center; gap: 2px;
  background: var(--bg-subtle); padding: 3px; border-radius: 9px;
}
.nav-tab {
  background: transparent; border: none; color: var(--ink-2);
  padding: 5px 13px; border-radius: 6.5px; cursor: pointer;
  font-size: 13px; font-weight: 500; transition: all 0.14s; white-space: nowrap;
  display: inline-flex; align-items: center; justify-content: center;
}
.nav-tab:hover { color: var(--ink); }
.nav-tab.active { background: var(--surface); color: var(--ink); font-weight: 600; box-shadow: var(--shadow-sm); }

.quick-lang {
  display: inline-flex; align-items: center; gap: 1px;
  background: var(--bg-subtle); border: 1px solid var(--border);
  padding: 2px; border-radius: 8px;
}
.quick-lang button {
  background: transparent; border: none; color: var(--ink-2);
  padding: 4px 8px; border-radius: 6px; cursor: pointer;
  font-size: 12px; font-weight: 500; transition: all 0.13s; white-space: nowrap;
}
.quick-lang button:hover { color: var(--ink); }
.quick-lang button.active { background: var(--surface); color: var(--ink); font-weight: 600; box-shadow: var(--shadow-sm); }

.icon-btn, .ghost-btn {
  height: 32px; display: inline-flex; align-items: center; justify-content: center; gap: 5px;
  background: transparent; border: 1px solid transparent; color: var(--ink-2);
  border-radius: 7px; cursor: pointer; font-size: 13px; padding: 0 8px;
  transition: all 0.14s;
}
.icon-btn { width: 32px; padding: 0; }
.icon-btn.sm { width: 28px; height: 28px; font-size: 13px; }
.icon-btn svg, .ghost-btn svg { width: 16px; height: 16px; flex-shrink: 0; }
.icon-btn:hover, .ghost-btn:hover { background: var(--hover); color: var(--ink); }
.icon-btn.active, .ghost-btn.active { background: var(--hover); color: var(--ink); border-color: var(--border); }
.ghost-btn kbd {
  font-family: ui-monospace, monospace; font-size: 10.5px; color: var(--ink-3);
  background: var(--bg-subtle); border: 1px solid var(--border); border-radius: 4px; padding: 1px 4px;
}
.aa-glyph { font-family: Georgia, serif; font-weight: 600; font-size: 14.5px; }

/* ==========================================================================
   Aa Typography Popover (Direct child of body to avoid backdrop-filter trap)
   ========================================================================== */
.popover {
  position: fixed; top: 58px; right: 14px; width: 324px; max-height: calc(100vh - 74px);
  overflow-y: auto; z-index: 80;
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 14px; box-shadow: var(--shadow-lg); padding: 14px 16px;
}
.pop-section { padding: 10px 0; border-bottom: 1px solid var(--border); }
.pop-section:first-of-type { padding-top: 2px; }
.pop-section:last-of-type { border-bottom: none; }
.pop-label {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 11.5px; font-weight: 600; color: var(--ink-3); margin-bottom: 8px;
}
.pop-val { font-family: ui-monospace, monospace; color: var(--ink-2); }

.theme-pills { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
.theme-dot {
  display: flex; flex-direction: column; align-items: center; gap: 4px;
  padding: 7px 4px; border-radius: 8px; border: 1px solid var(--border);
  background: var(--bg); color: var(--ink-2); font-size: 11.5px; cursor: pointer;
}
.theme-dot.active { border-color: var(--accent); color: var(--ink); font-weight: 600; background: var(--accent-soft); }
.swatch { width: 16px; height: 16px; border-radius: 50%; border: 1px solid rgba(0,0,0,0.16); }
.swatch-paper { background: #faf9f6; }
.swatch-sepia { background: #eee2ca; }
.swatch-sage { background: #dde9df; }
.swatch-night { background: #1d2028; }

.seg-grid, .font-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; }
.seg-tri { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }
.seg-grid button, .seg-tri button, .font-grid button {
  padding: 6px 8px; border-radius: 7px; border: 1px solid var(--border);
  background: var(--bg); color: var(--ink-2); font-size: 12.5px; cursor: pointer; transition: all 0.13s;
}
.font-grid button { font-size: 13.5px; padding: 7px 8px; }
.seg-grid button:hover, .seg-tri button:hover, .font-grid button:hover { border-color: var(--border-strong); color: var(--ink); }
.seg-grid button.active, .seg-tri button.active, .font-grid button.active {
  background: var(--ink); color: var(--bg); border-color: var(--ink); font-weight: 600;
}

.stepper { display: flex; align-items: center; gap: 8px; }
.stepper button {
  padding: 5px 11px; border-radius: 6px; border: 1px solid var(--border);
  background: var(--bg); color: var(--ink); font-size: 12.5px; cursor: pointer;
}
.stepper button:hover { background: var(--hover); }
.stepper input[type="range"] { flex: 1; accent-color: var(--ink); cursor: pointer; }

.pop-switches { display: flex; flex-direction: column; gap: 10px; }
.switch-row {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 13px; color: var(--ink-2); cursor: pointer;
}
.switch-row input { width: 17px; height: 17px; accent-color: var(--ink); cursor: pointer; }
.pop-footer { padding-top: 8px; text-align: center; }
.link-btn {
  background: none; border: none; color: var(--accent); cursor: pointer;
  font-size: 12.5px; padding: 6px 10px; border-radius: 6px; font-weight: 500;
}
.link-btn:hover { background: var(--accent-soft); }

/* ==========================================================================
   Workspace, Sidebar, Draggable Split Pane & Floating Rail
   ========================================================================== */
.workspace { display: flex; flex: 1; overflow: hidden; position: relative; min-height: 0; }

.sidebar {
  width: 264px; flex-shrink: 0;
  background: var(--bg-subtle); border-right: 1px solid var(--border);
  display: flex; flex-direction: column; overflow: hidden;
  transition: width 0.2s ease, opacity 0.15s ease;
}
.sidebar.collapsed { width: 0; border-right: none; opacity: 0; pointer-events: none; }

.sidebar-books { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4px; padding: 11px 10px 8px; flex-shrink: 0; }
.sb-book-btn {
  padding: 6px 4px; border-radius: 7px; border: 1px solid transparent;
  background: transparent; color: var(--ink-2); cursor: pointer;
  font-size: 12px; font-weight: 500; text-align: center; transition: all 0.13s;
}
.sb-book-btn:hover { background: var(--hover); color: var(--ink); }
.sb-book-btn.active { background: var(--surface); color: var(--ink); font-weight: 600; border-color: var(--border); box-shadow: var(--shadow-sm); }

.sidebar-meta {
  display: flex; justify-content: space-between; align-items: baseline;
  padding: 2px 14px 6px; font-size: 11.5px; color: var(--ink-3); flex-shrink: 0;
}
.sidebar-meta span:first-child { font-weight: 600; color: var(--ink-2); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.sidebar-progress-track { height: 2px; background: var(--border); margin: 0 14px 8px; border-radius: 2px; overflow: hidden; flex-shrink: 0; }
#sidebarBookProgressFill { height: 100%; background: var(--green); width: 0%; transition: width 0.25s; }

.chapter-list { flex: 1; overflow-y: auto; -webkit-overflow-scrolling: touch; padding: 4px 10px 24px; }
.ch-item {
  display: flex; align-items: flex-start; gap: 9px;
  padding: 9px 10px; border-radius: 8px; cursor: pointer; margin-bottom: 2px; transition: background 0.12s;
}
.ch-item:hover { background: var(--hover); }
.ch-item.active { background: var(--surface); box-shadow: var(--shadow-sm); }
.ch-dot {
  width: 18px; height: 18px; border-radius: 50%; flex-shrink: 0; margin-top: 2px;
  border: 1.5px solid var(--border-strong); display: grid; place-items: center;
  font-size: 10px; color: transparent; transition: all 0.14s;
}
.ch-item.done .ch-dot { background: var(--green); border-color: var(--green); color: #fff; }
.ch-num { font-size: 11.5px; color: var(--ink-3); font-variant-numeric: tabular-nums; margin-right: 4px; }
.ch-name { font-size: 13px; line-height: 1.4; color: var(--ink-2); font-weight: 500; }
.ch-item.active .ch-name { color: var(--ink); font-weight: 600; }
.ch-foot { font-size: 11px; color: var(--ink-3); margin-top: 2px; }

/* Stage & Draggable Split Chart Pane */
.stage-wrap { display: flex; flex: 1; overflow: hidden; min-width: 0; min-height: 0; }
.split-chart-pane {
  width: 46%; min-width: 300px; max-width: 72%; flex-shrink: 0;
  background: var(--bg-subtle); display: flex; flex-direction: column; overflow: hidden;
}
.split-resizer {
  width: 6px; flex-shrink: 0; cursor: col-resize; position: relative;
  background: var(--border); transition: background 0.15s;
}
.split-resizer:hover, .split-resizer.dragging { background: var(--accent); }

.split-chart-head, .split-chart-foot {
  display: flex; justify-content: space-between; align-items: center; gap: 8px;
  padding: 8px 14px; background: var(--surface); border-bottom: 1px solid var(--border);
  font-size: 12.5px; color: var(--ink-2); flex-shrink: 0;
}
.split-chart-head > span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.split-chart-foot { border-bottom: none; border-top: 1px solid var(--border); }
.split-chart-tools { display: flex; align-items: center; gap: 5px; flex-shrink: 0; }
.split-chart-canvas {
  flex: 1; overflow: auto; -webkit-overflow-scrolling: touch;
  display: flex; align-items: flex-start; justify-content: center;
  padding: 18px; background: var(--bg);
}
.split-chart-canvas img {
  width: 100%; height: auto; border-radius: 6px; box-shadow: var(--shadow-md);
  transition: width 0.1s ease; filter: var(--chart-filter); cursor: zoom-in; flex-shrink: 0;
}
.tiny-btn {
  background: var(--bg); border: 1px solid var(--border); color: var(--ink-2);
  padding: 4px 9px; border-radius: 6px; font-size: 12px; cursor: pointer;
}
.tiny-btn:hover { background: var(--hover); color: var(--ink); }
.zoom-readout { font-family: ui-monospace, monospace; font-size: 12px; min-width: 42px; text-align: center; }

.main-content {
  flex: 1; overflow-y: auto; overflow-x: hidden;
  -webkit-overflow-scrolling: touch; scroll-behavior: smooth; min-width: 0; min-height: 0;
}
.view-section { display: none; }
.view-section.active { display: block; }

/* WeRead-style Floating Right Quick Rail */
.floating-rail {
  position: fixed; right: 20px; bottom: 52px; z-index: 35;
  display: flex; flex-direction: column; gap: 4px;
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 14px; padding: 6px; box-shadow: var(--shadow-md);
}
.rail-btn {
  width: 48px; padding: 7px 4px; border: none; background: transparent;
  color: var(--ink-2); border-radius: 9px; cursor: pointer;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px;
  font-size: 10.5px; transition: all 0.14s;
}
.rail-btn.mobile-only-rail { display: none; }
.rail-btn svg { width: 17px; height: 17px; }
.rail-btn:hover { background: var(--hover); color: var(--ink); }
.rail-btn.active { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
.rail-divider { height: 1px; background: var(--border); margin: 2px 6px; }

/* Unified Slide-over Right Drawer (Outline / Chart Gallery / Highlights) */
.side-drawer {
  position: fixed; top: 52px; right: 0; bottom: 28px; width: 330px; z-index: 48;
  background: var(--surface); border-left: 1px solid var(--border);
  box-shadow: var(--shadow-lg); display: flex; flex-direction: column;
}
.drawer-head {
  display: flex; justify-content: space-between; align-items: center;
  padding: 10px 12px; border-bottom: 1px solid var(--border); gap: 6px; flex-shrink: 0;
}
.drawer-tabs { display: flex; gap: 2px; background: var(--bg-subtle); padding: 2px; border-radius: 8px; }
.drawer-tab {
  background: transparent; border: none; color: var(--ink-2);
  padding: 5px 10px; border-radius: 6px; font-size: 12px; font-weight: 500; cursor: pointer;
}
.drawer-tab.active { background: var(--surface); color: var(--ink); font-weight: 600; box-shadow: var(--shadow-sm); }
.drawer-body { flex: 1; overflow-y: auto; -webkit-overflow-scrolling: touch; padding: 12px; }

.outline-link {
  display: block; padding: 8px 10px; border-radius: 7px; cursor: pointer;
  color: var(--ink-2); font-size: 13px; line-height: 1.45; border-left: 2px solid transparent;
}
.outline-link:hover { background: var(--hover); color: var(--ink); }
.outline-link.active { background: var(--accent-soft); color: var(--accent); border-left-color: var(--accent); font-weight: 600; }
.outline-link.lvl-h3 { padding-left: 22px; font-size: 12.5px; color: var(--ink-3); }

/* Chart Gallery inside Drawer */
.gallery-grid { display: grid; grid-template-columns: 1fr; gap: 12px; }
.gal-card {
  border: 1px solid var(--border); border-radius: 10px; overflow: hidden;
  background: var(--bg); transition: border-color 0.14s;
}
.gal-card:hover { border-color: var(--border-strong); }
.gal-thumb { background: #fff; padding: 6px; cursor: zoom-in; }
.gal-thumb img { width: 100%; height: auto; display: block; border-radius: 4px; filter: var(--chart-filter); }
.gal-meta {
  display: flex; justify-content: space-between; align-items: center;
  padding: 7px 10px; font-size: 12px; color: var(--ink-3);
}
.gal-actions { display: flex; gap: 10px; }
.gal-link { background: none; border: none; color: var(--accent); font-size: 12px; cursor: pointer; padding: 2px 4px; font-weight: 500; }
.gal-link:hover { text-decoration: underline; }

/* Highlights inside Drawer */
.hl-item {
  padding: 10px 12px; border-radius: 9px; border: 1px solid var(--border);
  margin-bottom: 10px; cursor: pointer; background: var(--bg);
}
.hl-item:hover { border-color: var(--border-strong); }
.hl-meta { display: flex; justify-content: space-between; font-size: 11px; color: var(--ink-3); margin-bottom: 5px; }
.hl-snippet { font-size: 12.5px; line-height: 1.6; color: var(--ink); }
.hl-dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 5px; }

/* Bottom Reading Status Strip */
.reader-status-bar {
  height: 28px; flex-shrink: 0; padding: 0 20px;
  background: var(--bg); border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; align-items: center;
  font-size: 11.5px; color: var(--ink-3); transition: opacity 0.2s; gap: 12px;
}
.reader-status-bar span:first-child { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.reader-status-bar span:last-child { flex-shrink: 0; font-variant-numeric: tabular-nums; }

/* ==========================================================================
   Editorial Bookshelf Dashboard with Bespoke SVG Book Covers
   ========================================================================== */
.dash-wrap { max-width: 1060px; margin: 0 auto; padding: 44px 28px 80px; }
.dash-hero {
  display: flex; justify-content: space-between; align-items: flex-end;
  gap: 28px; flex-wrap: wrap; padding-bottom: 30px; border-bottom: 1px solid var(--border);
}
.dash-kicker { font-size: 11.5px; font-weight: 600; letter-spacing: 1.4px; color: var(--ink-3); margin-bottom: 10px; }
.dash-hero h1 { margin: 0 0 12px; font-size: 32px; font-weight: 700; letter-spacing: -0.5px; line-height: 1.2; }
.dash-hero p { margin: 0; max-width: 580px; font-size: 15px; line-height: 1.78; color: var(--ink-2); }
.dash-actions { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 22px; }
.btn-primary {
  background: var(--ink); color: var(--bg); border: 1px solid var(--ink);
  padding: 10px 18px; border-radius: 9px; font-size: 13.5px; font-weight: 600; cursor: pointer;
}
.btn-primary:hover { opacity: 0.88; }
.btn-secondary {
  background: var(--surface); color: var(--ink); border: 1px solid var(--border-strong);
  padding: 10px 16px; border-radius: 9px; font-size: 13.5px; font-weight: 500; cursor: pointer;
}
.btn-secondary:hover { background: var(--hover); }
.dash-stats { display: flex; gap: 28px; flex-wrap: wrap; }
.stat-item strong { display: block; font-size: 26px; font-weight: 700; font-variant-numeric: tabular-nums; }
.stat-item span { font-size: 12px; color: var(--ink-3); }

.shelf-heading { margin: 36px 0 18px; font-size: 13.5px; font-weight: 600; color: var(--ink-3); letter-spacing: 0.4px; }
.books-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 290px), 1fr)); gap: 22px; }

.book-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
  overflow: hidden; display: flex; flex-direction: column;
  box-shadow: var(--shadow-sm); cursor: pointer;
  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}
.book-card:hover { transform: translateY(-3px); box-shadow: var(--shadow-md); border-color: var(--border-strong); }

.book-cover {
  height: 156px; padding: 20px 22px; position: relative; overflow: hidden;
  color: #f8fafc; display: flex; flex-direction: column; justify-content: space-between;
}
.book-cover-svg {
  position: absolute; right: -8px; bottom: -10px; width: 170px; height: 120px;
  opacity: 0.28; pointer-events: none;
}
.cover-tag {
  font-size: 11px; font-weight: 600; letter-spacing: 0.8px; opacity: 0.82;
  text-transform: uppercase; z-index: 1;
}
.cover-title { font-size: 20px; font-weight: 700; line-height: 1.25; z-index: 1; letter-spacing: -0.2px; }
.cover-en { font-size: 11.5px; opacity: 0.72; z-index: 1; margin-top: 3px; }

.book-card-body { padding: 18px 22px 20px; display: flex; flex-direction: column; gap: 12px; flex: 1; }
.book-desc { margin: 0; font-size: 13.5px; line-height: 1.72; color: var(--ink-2); flex: 1; }
.book-bar { height: 3px; background: var(--bg-subtle); border-radius: 99px; overflow: hidden; }
.book-bar-fill { height: 100%; border-radius: 99px; }
.book-card-meta { display: flex; justify-content: space-between; font-size: 12px; color: var(--ink-3); gap: 8px; }

.tips-strip {
  margin-top: 36px; padding: 18px 22px; border-radius: 12px;
  background: var(--bg-subtle); border: 1px solid var(--border);
  display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 210px), 1fr)); gap: 18px;
}
.tip-col strong { display: block; font-size: 13px; color: var(--ink); margin-bottom: 4px; }
.tip-col span { font-size: 12.5px; color: var(--ink-2); line-height: 1.65; }

/* ==========================================================================
   Book Reader Typography, Highlighting & Bilingual Modes
   ========================================================================== */
.reader-article {
  max-width: var(--reader-maxw); margin: 0 auto; padding: 48px 58px 110px;
  font-size: var(--reader-size); line-height: var(--reader-lh); color: var(--ink);
  transition: max-width 0.2s ease;
  word-wrap: break-word; overflow-wrap: break-word;
}
.reader-article.mode-split { max-width: 1180px; }
.reader-article.cn-indent .blk-p .cn-txt { text-indent: 2em; }

.ch-header { margin-bottom: 34px; padding-bottom: 22px; border-bottom: 1px solid var(--border); }
.ch-kicker {
  font-size: 12.5px; font-weight: 600; letter-spacing: 0.4px;
  margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap;
}
.ch-header h1 { margin: 0 0 8px; font-size: 1.9em; line-height: 1.28; font-weight: 700; letter-spacing: -0.02em; }
.ch-en-title { font-size: 0.92em; color: var(--ink-3); font-weight: 400; margin-bottom: 14px; line-height: 1.45; }
.ch-meta-row { display: flex; gap: 14px; flex-wrap: wrap; font-size: 12.5px; color: var(--ink-3); }
.done-pill {
  background: var(--surface); border: 1px solid var(--border-strong); color: var(--ink-2);
  padding: 5px 12px; border-radius: 99px; font-size: 12.5px; cursor: pointer; transition: all 0.14s;
}
.done-pill:hover { border-color: var(--ink); color: var(--ink); }
.done-pill.is-done { background: var(--green-soft); border-color: var(--green); color: var(--green); font-weight: 600; }

.summary-box {
  background: var(--bg-subtle); border-left: 3px solid var(--border-strong);
  border-radius: 0 10px 10px 0; padding: 18px 22px; margin-bottom: 34px;
}
.summary-box.hidden-summary { display: none; }
.summary-title { font-size: 11.5px; font-weight: 700; letter-spacing: 0.8px; color: var(--ink-3); text-transform: uppercase; margin-bottom: 8px; }
.summary-box p { margin: 0 0 10px; font-size: 0.92em; line-height: 1.75; color: var(--ink-2); }
.summary-box ul { margin: 0; padding-left: 18px; font-size: 0.89em; line-height: 1.7; color: var(--ink-2); }
.summary-box li { margin-bottom: 4px; }

/* Content Blocks + Paragraph Highlight Controls */
.blk {
  margin-bottom: 1.25em; position: relative; border-radius: 8px;
  padding: 3px 8px; margin-left: -8px; margin-right: -8px;
  transition: background 0.2s ease, box-shadow 0.16s ease;
}
.blk.highlight-jump { background: var(--gold-soft) !important; }
.blk.para-selected { box-shadow: inset 0 0 0 1.5px var(--accent); background: var(--accent-soft); }
.blk.hl-yellow { background: var(--hl-yellow); }
.blk.hl-green { background: var(--hl-green); }
.blk.hl-rose { background: var(--hl-rose); }

/* Left-margin subtle highlight toolbar on hover (Desktop) */
.blk-tools {
  position: absolute; left: -38px; top: 0; width: 42px; padding: 6px 18px 8px 6px;
  display: flex; flex-direction: column; gap: 5px; align-items: center;
  opacity: 0; pointer-events: none; transition: opacity 0.14s;
}
.blk-p:hover .blk-tools, .blk-li:hover .blk-tools,
.blk-tools:hover,
.blk.hl-yellow .blk-tools, .blk.hl-green .blk-tools, .blk.hl-rose .blk-tools {
  opacity: 1; pointer-events: auto;
}
.hl-swatch {
  width: 12px; height: 12px; border-radius: 50%; border: 1.5px solid rgba(0,0,0,0.18);
  cursor: pointer; padding: 0; transition: transform 0.12s; flex-shrink: 0;
}
.hl-swatch:hover { transform: scale(1.28); }
.hl-swatch.s-yellow, .pab-swatch.s-yellow { background: #facc15; }
.hl-swatch.s-green, .pab-swatch.s-green { background: #10b981; }
.hl-swatch.s-rose, .pab-swatch.s-rose { background: #f43f5e; }
.hl-swatch.s-clear { background: var(--surface); border-color: var(--ink-3); font-size: 8px; line-height: 8px; color: var(--ink-3); display: none; }
.blk.hl-yellow .hl-swatch.s-clear, .blk.hl-green .hl-swatch.s-clear, .blk.hl-rose .hl-swatch.s-clear { display: block; }

.blk-h2 { margin-top: 2.35em; margin-bottom: 0.8em; }
.blk-h2 .cn-txt { font-size: 1.38em; font-weight: 700; line-height: 1.35; letter-spacing: -0.015em; }
.blk-h2 .en-txt { font-size: 0.82em; font-weight: 400; color: var(--ink-3); margin-top: 3px; line-height: 1.45; }

.blk-h3 { margin-top: 1.8em; margin-bottom: 0.6em; }
.blk-h3 .cn-txt { font-size: 1.12em; font-weight: 700; line-height: 1.4; }
.blk-h3 .en-txt { font-size: 0.82em; font-weight: 400; color: var(--ink-3); margin-top: 2px; line-height: 1.45; }

.blk-p .cn-txt { margin: 0; color: var(--ink); }
.blk-p .en-txt {
  margin: 0.42em 0 0; color: var(--ink-3); font-size: 0.86em; line-height: 1.68;
  transition: color 0.15s;
}
.blk-p:hover .en-txt, .blk-li:hover .en-txt { color: var(--ink-2); }

.blk-li { padding-left: 1.55em; margin-bottom: 0.7em; }
.blk-li::before {
  content: ""; position: absolute; left: 0.55em; top: 0.92em;
  width: 5px; height: 5px; border-radius: 50%; background: var(--ink-3);
}
.blk-li .en-txt { margin-top: 0.28em; color: var(--ink-3); font-size: 0.85em; line-height: 1.62; transition: color 0.15s; }

/* On-demand EN peek in Pure CN mode (Desktop hover) */
.peek-en-btn {
  display: none; position: absolute; right: -36px; top: 4px;
  font-size: 10.5px; font-weight: 600; color: var(--ink-3);
  background: var(--bg-subtle); border: 1px solid var(--border);
  border-radius: 5px; padding: 2px 6px; cursor: pointer; opacity: 0; transition: opacity 0.14s;
}
.peek-en-btn::before {
  content: ""; position: absolute; left: -16px; top: -6px; bottom: -6px; width: 18px;
}
.peek-en-btn:hover { color: var(--ink); border-color: var(--border-strong); }
.mode-cn .blk-p:hover .peek-en-btn,
.mode-cn .blk-li:hover .peek-en-btn,
.mode-cn .peek-en-btn:hover,
.mode-cn .blk.peek-open .peek-en-btn { display: inline-block; opacity: 1; }

.mode-cn .en-txt { display: none; }
.mode-cn .blk.peek-open .en-txt {
  display: block; margin-top: 0.45em; padding: 9px 13px;
  background: var(--bg-subtle); border-radius: 7px; color: var(--ink-2);
}

.mode-en .cn-txt { display: none; }
.mode-en .blk-p .en-txt, .mode-en .blk-li .en-txt {
  margin-top: 0; color: var(--ink); font-size: 1em; line-height: var(--reader-lh);
}
.mode-en .blk-h2 .en-txt { font-size: 1.36em; font-weight: 700; color: var(--ink); }
.mode-en .blk-h3 .en-txt { font-size: 1.12em; font-weight: 700; color: var(--ink); }

/* In Bilingual & Split modes, keep English clean without duplicate glossary underlines */
.mode-bilingual .en-txt .term-hl,
.mode-split .en-txt .term-hl { border-bottom: none; cursor: inherit; background: transparent !important; }

/* True Side-by-Side Bilingual Mode with Sync Hover */
@media (min-width: 960px) {
  .mode-split .blk-p, .mode-split .blk-li {
    display: grid; grid-template-columns: 1.05fr 1fr; gap: 28px; align-items: baseline;
  }
  .mode-split .blk-p:hover, .mode-split .blk-li:hover {
    background: var(--bg-subtle);
  }
  .mode-split .blk-p .en-txt, .mode-split .blk-li .en-txt {
    margin-top: 0; padding-left: 22px; border-left: 1px solid var(--border);
    font-size: 0.88em; line-height: 1.76; color: var(--ink-2);
  }
  .mode-split .blk-h2, .mode-split .blk-h3 {
    display: grid; grid-template-columns: 1.05fr 1fr; gap: 28px; align-items: baseline;
  }
  .mode-split .blk-h2 .en-txt, .mode-split .blk-h3 .en-txt {
    margin-top: 0; padding-left: 22px; font-size: 0.96em; color: var(--ink-2); font-weight: 600;
  }
}

/* Editorial Chart Figures */
.chart-figure { margin: 2em 0; position: relative; text-align: center; }
.chart-frame {
  position: relative; display: inline-block; max-width: 100%;
  background: #ffffff; border: 1px solid var(--border); border-radius: 10px;
  padding: 10px; box-shadow: var(--shadow-sm); transition: box-shadow 0.2s, border-color 0.2s;
}
.chart-frame:hover { box-shadow: var(--shadow-md); border-color: var(--border-strong); }
.chart-frame img { max-width: 100%; height: auto; display: block; border-radius: 4px; cursor: zoom-in; filter: var(--chart-filter); }
.chart-hover-actions {
  position: absolute; top: 16px; right: 16px; display: flex; gap: 6px;
  opacity: 0; transform: translateY(-2px); transition: opacity 0.16s, transform 0.16s;
}
.chart-frame:hover .chart-hover-actions { opacity: 1; transform: translateY(0); }
.chart-pill {
  background: rgba(20, 22, 27, 0.86); color: #fff; border: none;
  backdrop-filter: blur(8px); padding: 5px 10px; border-radius: 7px;
  font-size: 12px; font-weight: 500; cursor: pointer;
}
.chart-pill:hover { background: rgba(10, 12, 16, 0.96); }
.chart-caption {
  margin-top: 8px; font-size: 12px; color: var(--ink-3);
  display: flex; justify-content: center; align-items: center; gap: 12px; flex-wrap: wrap;
}
.chart-cap-btn {
  background: none; border: none; color: var(--ink-3); font-size: 12px;
  cursor: pointer; padding: 2px 4px; text-decoration: underline; text-underline-offset: 3px;
}
.chart-cap-btn:hover { color: var(--ink); }

/* Restrained Glossary Underline */
.term-hl { border-bottom: 1px solid var(--gold-line); cursor: help; transition: background 0.14s, border-color 0.14s; }
.term-hl:hover { background: var(--gold-soft); border-bottom-color: var(--gold); border-radius: 2px; }
.no-terms .term-hl { border-bottom: none; cursor: inherit; background: transparent !important; }

/* Notes & Pager */
.notes-box { margin-top: 52px; padding-top: 24px; border-top: 1px solid var(--border); }
.notes-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; font-size: 13px; font-weight: 600; color: var(--ink-2); }
.notes-box textarea {
  width: 100%; min-height: 108px; background: var(--surface); color: var(--ink);
  border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px;
  font-family: var(--font-ui); font-size: 14px; line-height: 1.65; resize: vertical;
}
.notes-box textarea:focus { outline: none; border-color: var(--border-strong); box-shadow: var(--shadow-sm); }

.ch-pager { margin-top: 28px; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.pager-btn {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 14px 16px; text-align: left; cursor: pointer; color: var(--ink); transition: border-color 0.15s, box-shadow 0.15s;
}
.pager-btn:hover { border-color: var(--border-strong); box-shadow: var(--shadow-sm); }
.pager-btn.next { text-align: right; }
.pager-btn small { display: block; font-size: 11.5px; color: var(--ink-3); margin-bottom: 4px; }
.pager-btn strong { font-size: 14px; font-weight: 600; }

/* ==========================================================================
   Setups & Glossary Pages
   ========================================================================== */
.page-wrap { max-width: 1060px; margin: 0 auto; padding: 40px 28px 80px; }
.page-header { margin-bottom: 24px; }
.page-header h1 { margin: 0 0 8px; font-size: 26px; font-weight: 700; letter-spacing: -0.4px; }
.page-header p { margin: 0; font-size: 14.5px; color: var(--ink-2); line-height: 1.65; }

.filter-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-bottom: 22px; }
.filter-pill {
  background: var(--surface); border: 1px solid var(--border); color: var(--ink-2);
  padding: 6px 13px; border-radius: 99px; cursor: pointer; font-size: 12.5px; font-weight: 500;
  transition: all 0.13s; white-space: nowrap; flex-shrink: 0;
}
.filter-pill:hover { border-color: var(--border-strong); color: var(--ink); }
.filter-pill.active { background: var(--ink); border-color: var(--ink); color: var(--bg); font-weight: 600; }

.setup-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 18px; }
.setup-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
  padding: 22px; display: flex; flex-direction: column; gap: 11px; box-shadow: var(--shadow-sm);
}
.setup-meta { display: flex; justify-content: space-between; font-size: 11.5px; font-weight: 600; color: var(--ink-3); gap: 8px; }
.setup-tag { color: var(--accent); }
.setup-card h3 { margin: 0; font-size: 17px; }
.setup-en { font-size: 12px; color: var(--ink-3); margin-top: -6px; }
.setup-logic { margin: 0; font-size: 13.5px; line-height: 1.7; color: var(--ink-2); }
.setup-checks { margin: 2px 0; padding-left: 18px; font-size: 13px; line-height: 1.65; color: var(--ink-2); }
.setup-checks li { margin-bottom: 4px; }
.setup-sltp { background: var(--bg-subtle); border-radius: 8px; padding: 10px 12px; font-size: 12.5px; line-height: 1.6; color: var(--ink-2); }
.setup-foot { display: flex; justify-content: space-between; align-items: center; margin-top: auto; padding-top: 10px; border-top: 1px solid var(--border); font-size: 12px; color: var(--ink-3); }

.search-inline {
  flex: 1; min-width: 220px; background: var(--surface); border: 1px solid var(--border);
  color: var(--ink); padding: 8px 13px; border-radius: 9px; font-size: 13.5px;
}
.search-inline:focus { outline: none; border-color: var(--border-strong); }

.glossary-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 290px), 1fr)); gap: 14px; }
.gloss-card { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 18px; box-shadow: var(--shadow-sm); }
.g-top { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; }
.g-cn { font-size: 15.5px; font-weight: 700; }
.g-cat { font-size: 11px; color: var(--ink-3); font-weight: 600; flex-shrink: 0; }
.g-en { font-size: 12.5px; color: var(--gold); font-weight: 600; margin: 2px 0 8px; }
.g-def { margin: 0; font-size: 13px; line-height: 1.68; color: var(--ink-2); }
.g-alias { margin-top: 8px; font-size: 11.5px; color: var(--ink-3); }

/* ==========================================================================
   Mobile Paragraph Action Bar (Tap to Highlight / Peek EN)
   ========================================================================== */
.para-action-bar {
  position: fixed; left: 50%; transform: translateX(-50%);
  bottom: calc(66px + env(safe-area-inset-bottom)); z-index: 50;
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  background: var(--surface); border: 1px solid var(--border-strong);
  border-radius: 99px; padding: 7px 12px; box-shadow: var(--shadow-lg);
  max-width: calc(100vw - 24px);
}
.pab-swatches, .pab-right { display: flex; align-items: center; gap: 8px; }
.pab-swatch {
  width: 24px; height: 24px; border-radius: 50%; border: 2px solid rgba(0, 0, 0, 0.14);
  cursor: pointer; padding: 0; flex-shrink: 0;
}
.pab-btn {
  background: var(--bg-subtle); border: 1px solid var(--border); color: var(--ink);
  border-radius: 99px; padding: 5px 10px; font-size: 12px; font-weight: 600;
  cursor: pointer; white-space: nowrap;
}
.pab-btn.active { background: var(--ink); color: var(--bg); border-color: var(--ink); }

/* ==========================================================================
   Tooltip, Lightbox, Search Modal & Toast
   ========================================================================== */
.term-tooltip {
  position: fixed; z-index: 95; max-width: 320px;
  background: var(--surface); border: 1px solid var(--border-strong);
  border-radius: 11px; padding: 12px 14px; box-shadow: var(--shadow-lg); pointer-events: none;
}
.tt-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.tt-top strong { font-size: 13.5px; }
.tt-top-right { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
.tt-cat { font-size: 11px; color: var(--ink-3); }
.tt-en { font-size: 12px; color: var(--gold); font-weight: 600; margin: 2px 0 6px; }
.tt-def { font-size: 12.5px; color: var(--ink-2); line-height: 1.6; }

.lightbox { position: fixed; inset: 0; z-index: 100; background: rgba(12, 14, 18, 0.96); display: flex; flex-direction: column; }
.lightbox-bar {
  display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;
  padding: calc(10px + env(safe-area-inset-top)) 18px 10px;
  background: #14171d; border-bottom: 1px solid #262b36; color: #e5e7eb; font-size: 13px;
}
.lb-info, .lb-controls { display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
.lb-counter { color: #9ca3af; font-size: 12px; padding-left: 6px; }
.lb-sep { width: 1px; height: 16px; background: #2d3340; margin: 0 3px; }
.lb-btn { background: #1f242e; border: 1px solid #303746; color: #e5e7eb; padding: 5px 10px; border-radius: 6px; cursor: pointer; font-size: 12.5px; }
.lb-btn:hover { background: #2b3240; }
.lb-btn.accent { background: #e5e7eb; color: #111827; border-color: #e5e7eb; font-weight: 600; }
.lightbox-stage { flex: 1; overflow: hidden; display: grid; place-items: center; cursor: grab; user-select: none; touch-action: none; }
.lightbox-stage:active { cursor: grabbing; }
.lightbox-stage img { max-width: 92vw; max-height: 82vh; background: #fff; border-radius: 6px; transform-origin: center center; transition: transform 0.04s linear; }
.lightbox-hint {
  text-align: center; padding: 8px 12px calc(8px + env(safe-area-inset-bottom));
  font-size: 12px; color: #9ca3af; background: #14171d; border-top: 1px solid #262b36;
}

.modal-overlay {
  position: fixed; inset: 0; z-index: 90; background: rgba(15, 18, 24, 0.5);
  backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px);
  display: flex; justify-content: center; align-items: flex-start; padding-top: 9vh;
}
.search-dialog {
  width: min(680px, 92vw); max-height: 76vh; background: var(--surface);
  border: 1px solid var(--border-strong); border-radius: 14px; box-shadow: var(--shadow-lg);
  display: flex; flex-direction: column; overflow: hidden;
}
.search-input-wrap { display: flex; align-items: center; gap: 10px; padding: 14px 16px; border-bottom: 1px solid var(--border); color: var(--ink-3); flex-shrink: 0; }
.search-input-wrap svg { width: 17px; height: 17px; flex-shrink: 0; }
.search-input-wrap input { flex: 1; min-width: 0; background: transparent; border: none; color: var(--ink); font-size: 15px; outline: none; }
.search-filters { display: flex; gap: 6px; padding: 10px 16px; border-bottom: 1px solid var(--border); flex-wrap: wrap; flex-shrink: 0; }
.search-results { flex: 1; overflow-y: auto; -webkit-overflow-scrolling: touch; padding: 8px 10px 14px; }
.sr-item { padding: 10px 12px; border-radius: 9px; cursor: pointer; margin-bottom: 2px; }
.sr-item:hover { background: var(--hover); }
.sr-meta { font-size: 11.5px; color: var(--ink-3); margin-bottom: 3px; font-weight: 600; }
.sr-snippet { font-size: 13.5px; color: var(--ink-2); line-height: 1.55; }
.sr-snippet mark { background: var(--gold-soft); color: var(--ink); padding: 0 3px; border-radius: 3px; font-weight: 600; }
.empty-hint { text-align: center; padding: 40px 16px; color: var(--ink-3); font-size: 13.5px; line-height: 1.6; }

.toast {
  position: fixed; bottom: 44px; left: 50%; transform: translateX(-50%); z-index: 120;
  background: var(--ink); color: var(--bg); padding: 8px 16px; border-radius: 99px;
  font-size: 12.5px; font-weight: 500; box-shadow: var(--shadow-md); white-space: nowrap;
}

/* ==========================================================================
   Tablet Breakpoint (<= 1080px)
   ========================================================================== */
@media (max-width: 1080px) {
  .crumb, .hide-md { display: none; }
  .floating-rail { right: 10px; bottom: 38px; }
}

/* ==========================================================================
   Mobile & Small Tablet Breakpoint (<= 860px)
   Native-App Bottom TabBar, Bottom Sheets, Top/Bottom Split Chart, Touch UI
   ========================================================================== */
@media (max-width: 860px) {
  .mobile-backdrop {
    display: block; position: fixed; inset: 0; z-index: 44;
    background: rgba(15, 18, 24, 0.48);
    backdrop-filter: blur(2px); -webkit-backdrop-filter: blur(2px);
  }

  /* Compact Single-Row Topbar */
  .topbar {
    grid-template-columns: minmax(0, 1fr) auto;
    height: calc(50px + env(safe-area-inset-top));
    padding: env(safe-area-inset-top) 10px 0 10px;
    gap: 6px;
  }
  .quick-lang { display: none !important; }
  .icon-btn, .ghost-btn { height: 36px; min-width: 36px; }
  .icon-btn { width: 36px; }
  .icon-btn svg, .ghost-btn svg { width: 18px; height: 18px; }

  /* Show Brand Name on Dashboard/Setups/Glossary; Show Chapter Crumb in Reader */
  body.view-reader .brand-name { display: none; }
  body.view-reader .brand { padding: 4px; }
  body.view-reader .crumb {
    display: block !important;
    font-size: 13px; font-weight: 600; color: var(--ink);
    border-left: none; padding-left: 2px;
  }
  body:not(.view-reader) .brand-name { display: inline; font-size: 15px; }

  /* Hide desktop center nav; show fixed Mobile Bottom TabBar */
  .main-nav { display: none !important; }
  .mobile-bottom-nav {
    position: fixed; left: 0; right: 0; bottom: 0; z-index: 42;
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 0;
    background: var(--surface-glass);
    backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
    border-top: 1px solid var(--border);
    padding: 5px 4px calc(5px + env(safe-area-inset-bottom));
    box-shadow: 0 -4px 18px rgba(0, 0, 0, 0.05);
  }
  .m-nav-btn {
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    gap: 3px; padding: 4px 2px; min-height: 44px;
    background: transparent; border: none; color: var(--ink-2);
    font-size: 11px; font-weight: 500; border-radius: 8px; cursor: pointer;
    transition: color 0.14s;
  }
  .m-nav-btn svg { width: 20px; height: 20px; flex-shrink: 0; }
  .m-nav-btn.active { color: var(--accent); font-weight: 600; }

  /* Reader Mode swaps Bottom TabBar for Dedicated Mobile Reader Toolbar */
  body.view-reader .mobile-bottom-nav { display: none !important; }

  .floating-rail {
    position: fixed; left: 0; right: 0; bottom: 0; top: auto; z-index: 42;
    flex-direction: row; justify-content: space-around; align-items: center; gap: 2px;
    border-radius: 0; border: none; border-top: 1px solid var(--border);
    background: var(--surface-glass);
    backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
    padding: 4px 4px calc(4px + env(safe-area-inset-bottom));
    box-shadow: 0 -4px 18px rgba(0, 0, 0, 0.05);
    transition: transform 0.22s ease;
  }
  .rail-btn.mobile-only-rail { display: flex; }
  .rail-btn.desktop-only-rail, .rail-divider { display: none; }
  .rail-btn {
    flex: 1; width: auto; min-height: 46px; padding: 4px 2px;
    font-size: 10.5px; gap: 2px; border-radius: 8px;
  }
  .rail-btn svg { width: 18px; height: 18px; }
  .reader-status-bar { display: none !important; }

  /* Mobile Zen Mode */
  body.zen-mode .zen-hover-zone { display: none; }
  body.zen-mode .topbar { top: calc(-64px - env(safe-area-inset-top)); }
  body.zen-mode .floating-rail { transform: translateY(110%); }
  body.zen-mode.zen-reveal .topbar { top: 0; }
  body.zen-mode.zen-reveal .floating-rail { transform: translateY(0); }
  body.zen-mode .zen-exit-pill {
    display: inline-flex !important; align-items: center; gap: 5px;
    position: fixed; right: 14px; bottom: calc(18px + env(safe-area-inset-bottom)); z-index: 55;
    background: var(--surface-glass); color: var(--ink);
    border: 1px solid var(--border-strong); border-radius: 99px;
    padding: 8px 14px; font-size: 12.5px; font-weight: 600;
    backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
    box-shadow: var(--shadow-md); cursor: pointer;
  }

  /* Slide-Over Left Catalog Sidebar */
  .sidebar {
    position: fixed; top: 0; bottom: 0; left: 0;
    width: min(85vw, 320px); z-index: 60;
    box-shadow: var(--shadow-lg);
    padding-top: env(safe-area-inset-top);
    padding-bottom: env(safe-area-inset-bottom);
    transform: translateX(0);
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }
  .sidebar.collapsed {
    width: min(85vw, 320px);
    transform: translateX(-105%);
    opacity: 1;
    border-right: 1px solid var(--border);
    pointer-events: none;
  }
  .sidebar-mobile-head {
    display: flex; justify-content: space-between; align-items: center;
    padding: 12px 14px 8px; border-bottom: 1px solid var(--border);
    font-size: 14px; font-weight: 700; color: var(--ink); flex-shrink: 0;
  }
  .sidebar-mobile-nav {
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px;
    padding: 10px 12px; border-top: 1px solid var(--border);
    background: var(--surface); flex-shrink: 0;
  }
  .sidebar-mobile-nav button {
    background: var(--bg-subtle); border: 1px solid var(--border); color: var(--ink-2);
    padding: 8px 4px; border-radius: 8px; font-size: 12.5px; font-weight: 600; cursor: pointer;
  }
  .ch-item { padding: 11px 10px; }
  .ch-dot { width: 20px; height: 20px; }

  /* Bottom Sheet for Appearance Popover */
  .popover {
    position: fixed; left: 0; right: 0; bottom: 0; top: auto;
    width: 100%; max-height: 82dvh; z-index: 80;
    border-radius: 18px 18px 0 0; border: none; border-top: 1px solid var(--border);
    padding: 8px 16px calc(20px + env(safe-area-inset-bottom));
    box-shadow: 0 -12px 40px rgba(0, 0, 0, 0.22);
  }
  .sheet-handle {
    display: block; width: 38px; height: 4px; border-radius: 99px;
    background: var(--border-strong); margin: 4px auto 10px; flex-shrink: 0;
  }
  .sheet-head {
    display: flex; justify-content: space-between; align-items: center;
    padding-bottom: 10px; margin-bottom: 4px; border-bottom: 1px solid var(--border);
    font-size: 14.5px; font-weight: 700; color: var(--ink);
  }
  .desktop-only-opt, .desktop-only-row { display: none !important; }
  #langModeGroup { grid-template-columns: repeat(3, 1fr); }
  .seg-grid button, .seg-tri button, .font-grid button { padding: 9px 8px; font-size: 13px; }
  .stepper button { padding: 8px 14px; font-size: 13.5px; }
  .switch-row { padding: 3px 0; font-size: 14px; }
  .switch-row input { width: 20px; height: 20px; }

  /* Bottom Sheet for Right Drawer (Outline / Chart Gallery / Highlights) */
  .side-drawer {
    left: 0; right: 0; bottom: 0; top: auto;
    width: 100%; height: 74dvh; max-height: 82dvh; z-index: 65;
    border-left: none; border-top: 1px solid var(--border);
    border-radius: 18px 18px 0 0;
    padding-top: 6px;
    padding-bottom: env(safe-area-inset-bottom);
  }
  .drawer-head { padding: 6px 14px 10px; }
  .drawer-tabs { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); }
  .drawer-tab { padding: 7px 6px; font-size: 13px; }
  .outline-link { padding: 11px 10px; font-size: 14px; }
  .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 10px; }

  /* Top/Bottom Flowing Split Chart Mode (No Occlusion!) */
  .stage-wrap { flex-direction: column; }
  .split-chart-pane {
    position: relative; width: 100% !important; min-width: 0; max-width: none;
    height: 36dvh; min-height: 165px; max-height: 64dvh;
    border-bottom: none;
  }
  .split-resizer {
    display: flex; align-items: center; justify-content: center;
    width: 100%; height: 16px; cursor: row-resize;
    background: var(--bg-subtle); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);
    touch-action: none;
  }
  .split-resizer::after {
    content: ""; width: 38px; height: 4px; border-radius: 99px; background: var(--border-strong);
  }
  .split-resizer.dragging::after { background: var(--accent); }
  .split-chart-head, .split-chart-foot { padding: 6px 10px; font-size: 12px; }
  .split-chart-canvas { padding: 10px; }
  .hide-xs { display: none; }

  /* Reader Article Mobile Typography & Spacing */
  .reader-article { padding: 20px 16px calc(92px + env(safe-area-inset-bottom)); }
  .ch-header { margin-bottom: 22px; padding-bottom: 16px; }
  .ch-header h1 { font-size: 1.5em; line-height: 1.3; }
  .ch-en-title { font-size: 0.88em; margin-bottom: 10px; }
  .ch-meta-row { gap: 10px; font-size: 12px; }
  .done-pill { padding: 6px 12px; font-size: 12px; }
  .summary-box { padding: 14px 16px; margin-bottom: 24px; }

  .blk { margin-left: -6px; margin-right: -6px; padding: 4px 6px; }
  .blk-tools { display: none !important; }
  .peek-en-btn { display: none !important; }
  .blk-h2 { margin-top: 1.9em; }
  .blk-h2 .cn-txt { font-size: 1.26em; }
  .blk-h3 { margin-top: 1.5em; }
  .blk-h3 .cn-txt { font-size: 1.08em; }
  .blk-li { padding-left: 1.35em; }
  .blk-li::before { left: 0.45em; }

  /* Charts: Hide hover-only overlay, upgrade caption actions to touch pills */
  .chart-figure { margin: 1.5em 0; }
  .chart-frame { padding: 6px; width: 100%; }
  .chart-frame img { margin: 0 auto; }
  .chart-hover-actions { display: none; }
  .chart-caption { margin-top: 10px; gap: 8px; }
  .chart-cap-btn {
    text-decoration: none; background: var(--bg-subtle); border: 1px solid var(--border);
    color: var(--ink-2); border-radius: 99px; padding: 5px 12px; font-size: 12px; font-weight: 500;
  }

  /* Notes & Chapter Pager */
  .notes-box { margin-top: 36px; }
  .notes-box textarea { font-size: 16px; min-height: 112px; }
  .ch-pager { grid-template-columns: 1fr; gap: 10px; }
  .pager-btn, .pager-btn.next { text-align: left; padding: 13px 14px; }

  /* Dashboard, Setups & Glossary Mobile Polish */
  .dash-wrap { padding: 20px 16px calc(88px + env(safe-area-inset-bottom)); }
  .dash-hero { gap: 18px; padding-bottom: 22px; }
  .dash-kicker { font-size: 10.5px; letter-spacing: 1px; margin-bottom: 8px; }
  .dash-hero h1 { font-size: 24px; margin-bottom: 10px; }
  .dash-hero p { font-size: 14px; line-height: 1.7; }
  .dash-actions { width: 100%; display: grid; grid-template-columns: 1fr; gap: 8px; margin-top: 16px; }
  .btn-primary, .btn-secondary { width: 100%; text-align: center; padding: 12px 16px; font-size: 14px; }
  .dash-stats {
    width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px;
    background: var(--bg-subtle); border: 1px solid var(--border); border-radius: 12px; padding: 12px 8px;
  }
  .stat-item { text-align: center; }
  .stat-item strong { font-size: 21px; }
  .stat-item span { font-size: 11px; }

  .shelf-heading { margin: 24px 0 14px; }
  .books-grid { gap: 14px; }
  .book-cover { height: 138px; padding: 16px 18px; }
  .cover-title { font-size: 18px; }
  .book-card-body { padding: 14px 16px 16px; gap: 10px; }
  .tips-strip { margin-top: 24px; padding: 14px 16px; gap: 14px; }

  .page-wrap { padding: 20px 14px calc(88px + env(safe-area-inset-bottom)); }
  .page-header { margin-bottom: 16px; }
  .page-header h1 { font-size: 22px; }
  .page-header p { font-size: 13.5px; }
  .filter-row {
    gap: 7px; margin-bottom: 16px;
    overflow-x: auto; flex-wrap: nowrap; -webkit-overflow-scrolling: touch;
    padding-bottom: 4px; scrollbar-width: none;
  }
  .filter-row::-webkit-scrollbar { display: none; }
  .filter-row.has-search { flex-wrap: wrap; overflow-x: visible; }
  .search-inline { width: 100%; flex: 1 0 100%; font-size: 16px; padding: 10px 13px; }
  .filter-pill { padding: 7px 14px; font-size: 13px; }
  .setup-card { padding: 16px; border-radius: 12px; }
  .gloss-card { padding: 15px; }

  /* Term Tooltip becomes Bottom Card on Mobile */
  .term-tooltip {
    left: 12px !important; right: 12px !important;
    bottom: calc(66px + env(safe-area-inset-bottom)) !important;
    top: auto !important; max-width: none;
    pointer-events: auto; padding: 14px 16px; border-radius: 14px;
  }
  .tt-close {
    display: inline-flex; align-items: center; justify-content: center;
    width: 26px; height: 26px; border-radius: 50%;
    background: var(--bg-subtle); border: 1px solid var(--border);
    color: var(--ink-2); font-size: 12px; cursor: pointer;
  }
  .tt-top strong { font-size: 15px; }
  .tt-def { font-size: 13.5px; line-height: 1.65; }

  /* Search Modal: Top-Aligned Sheet for Virtual Keyboard Compatibility */
  .modal-overlay { padding: calc(10px + env(safe-area-inset-top)) 10px 10px; align-items: flex-start; }
  .search-dialog { width: 100%; max-height: 86dvh; border-radius: 16px; }
  .search-input-wrap { padding: 12px 12px; }
  .search-input-wrap input { font-size: 16px; }
  .search-filters { padding: 8px 12px; overflow-x: auto; flex-wrap: nowrap; scrollbar-width: none; }
  .search-filters::-webkit-scrollbar { display: none; }

  /* Lightbox Mobile Controls */
  .lightbox-bar { padding: calc(8px + env(safe-area-inset-top)) 10px 8px; gap: 8px; }
  .lb-info { width: 100%; justify-content: space-between; }
  .lb-controls { width: 100%; justify-content: space-between; gap: 4px; }
  .lb-sep { display: none; }
  .lb-btn { padding: 7px 9px; min-height: 36px; font-size: 12px; }
  .lightbox-stage img { max-width: 98vw; max-height: 74dvh; }
  .lightbox-hint { font-size: 11.5px; }

  /* Toast sits cleanly above Bottom Bar */
  .toast {
    bottom: calc(68px + env(safe-area-inset-bottom));
    max-width: calc(100vw - 28px); text-align: center;
  }
}

@media (max-width: 420px) {
  .gallery-grid { grid-template-columns: 1fr; }
  .lb-btn { padding: 6px 7px; font-size: 11.5px; }
  .zoom-readout { min-width: 34px; font-size: 11px; }
}
"""

APP_JS = r"""(function () {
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
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch {}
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
"""


def sync_site_assets() -> int:
    """Copy chart images into site/assets/<book_id>/ so site/ is 100% self-contained for GitHub/Cloudflare Pages."""
    copied = 0
    for bm in BOOK_META:
        src_dir = BOOKS_DIR / bm["id"] / "assets"
        dst_dir = SITE_DIR / "assets" / bm["id"]
        if not src_dir.exists():
            continue
        dst_dir.mkdir(parents=True, exist_ok=True)
        for f in src_dir.iterdir():
            if not f.is_file():
                continue
            dst = dst_dir / f.name
            if not dst.exists() or dst.stat().st_size != f.stat().st_size:
                shutil.copy2(f, dst)
                copied += 1
    return copied


def main():
    books = collect_books()
    glossary = json.loads((GLOSSARY_DIR / "trading_glossary.json").read_text(encoding="utf-8"))
    setups = json.loads((GLOSSARY_DIR / "trading_setups.json").read_text(encoding="utf-8"))

    SITE_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "data").mkdir(parents=True, exist_ok=True)
    copied = sync_site_assets()

    payload = {
        "generated_at": "2026-11-27",
        "books": books,
        "glossary": glossary,
        "setups": setups,
    }
    js_data = "window.TBOOK_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n"
    (SITE_DIR / "data" / "tbook_data.js").write_text(js_data, encoding="utf-8")
    (SITE_DIR / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (SITE_DIR / "styles.css").write_text(STYLES_CSS, encoding="utf-8")
    (SITE_DIR / "app.js").write_text(APP_JS, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    total_ch = sum(len(b["chapters"]) for b in books)
    total_blk = sum(len(c["blocks"]) for b in books for c in b["chapters"])
    total_img = sum(b["total_images"] for b in books)
    print(f"Built self-contained V4 Studio site -> {SITE_DIR / 'index.html'}")
    print(f"  Books: {len(books)} | Chapters: {total_ch} | Blocks: {total_blk} | Charts: {total_img} (newly synced: {copied})")


if __name__ == "__main__":
    main()
