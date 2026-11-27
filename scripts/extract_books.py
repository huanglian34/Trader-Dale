"""
Extract Trader Dale's 3 PDF trading books into structured JSON + high-resolution chart assets.
Preserves exact reading order of text and charts, handles overlaid vector arrows/labels in VWAP,
removes page headers/footers and printed TOC pages, and groups content into clean chapters.
"""
import json
import os
import re
from pathlib import Path
import pymupdf

ROOT = Path(r"d:\Desktop\tbook")
EXTRACTED_DIR = ROOT / "data" / "extracted"
BOOKS_DIR = ROOT / "books"

BOOK_CONFIGS = [
    {
        "id": "01-volume-profile",
        "slug": "volume-profile",
        "pdf": "VOLUME-PROFILE-The-insiders-guide-to-trading-golden-ticket-edition-13.5.2024.pdf",
        "title_en": "Volume Profile: The Insider's Guide to Trading",
        "title_cn": "成交量分布：交易内幕指南",
        "subtitle_cn": "第一册 · 定位关键支撑阻力与机构筹码区（Where to Trade）",
        "author": "Trader Dale",
        "start_page": 8,  # 1-indexed PDF page (page 8 bottom has BONUS VIDEO CONTENT)
        "h1_min": 19.0,
        "h1_bold": True,
        "h2_min": 13.8,
        "h2_max": 18.9,
        "h2_bold": True,
        "h3_min": 12.8,
        "h3_max": 13.79,
        "h3_bold": True,
        "merge_short_h1": {
            "BONUS VIDEO CONTENT": "Introduction",
            "BONUS CONTENT": "Putting it together",
            "Accelerate Your Learning": "Putting it together",
            "Just a few testimonials on the course": "Putting it together",
        },
    },
    {
        "id": "02-vwap",
        "slug": "vwap",
        "pdf": "VWAP-book-final-6-7-24.pdf",
        "title_en": "VWAP: The Ultimate Guide to Volume Weighted Average Price",
        "title_cn": "VWAP：成交量加权平均价实战指南",
        "subtitle_cn": "第二册 · 追踪机构控盘方向与动态共振区域（Market Context & Confluences）",
        "author": "Trader Dale",
        "start_page": 5,
        "h1_min": 24.0,
        "h1_bold": False,
        "h2_min": 18.0,
        "h2_max": 23.9,
        "h2_bold": False,
        "h3_min": 13.5,
        "h3_max": 17.9,
        "h3_bold": False,
        "merge_short_h1": {
            "Bonus content": "Introduction & About Me",
            "About me": "Introduction & About Me",
            "What you will learn": "Introduction & About Me",
            "Just a few testimonials on the course": "What to do next",
            "Thank you!": "What to do next",
        },
    },
    {
        "id": "03-order-flow",
        "slug": "order-flow",
        "pdf": "ORDER-FLOW-Trading-Setups-Golden-ticket-edition-13.5.2024-1.pdf",
        "title_en": "Order Flow: Trading Setups",
        "title_cn": "订单流：交易形态与进场确认",
        "subtitle_cn": "第三册 · 透过 Footprint 与 Delta 精准扣动扳机（When to Enter）",
        "author": "Trader Dale",
        "start_page": 8,
        "h1_min": 19.0,
        "h1_bold": True,
        "h2_min": 15.5,
        "h2_max": 18.9,
        "h2_bold": True,
        "h3_min": 13.5,
        "h3_max": 15.49,
        "h3_bold": True,
        "merge_short_h1": {
            "My Story": "Introduction",
            "Why I Started Using Order Flow": "Introduction",
            "What Will You Learn?": "Introduction",
            "E-book Download": "Introduction",
            "Important Notice": "Introduction",
            "Where to Get More Info about Volume Profile": "Resources & Glossary",
            "Live Trading Examples - Link": "Resources & Glossary",
            "What to Do Next": "Resources & Glossary",
            "Accelerate Your Learning!": "Resources & Glossary",
            "Just a Few Testimonials on My Trading Courses": "Resources & Glossary",
            "Glossary": "Resources & Glossary",
            "Thank you!": "Resources & Glossary",
        },
    },
]

TOC_DOT_RE = re.compile(r"\.{4,}\s*\d+\s*$")
PAGE_NUM_RE = re.compile(r"^\d{1,3}$")


def clean_text(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\uf0b7", "•").replace("\u2022", "•")
    # Fix stray space before punctuation caused by PDF kerning
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    s = re.sub(r" {2,}", " ", s)
    return s.strip()


def rect_intersects(r1: pymupdf.Rect, r2: pymupdf.Rect, pad: float = 2.0) -> bool:
    exp = pymupdf.Rect(r1.x0 - pad, r1.y0 - pad, r1.x1 + pad, r1.y1 + pad)
    return exp.intersects(r2)


def span_inside_any(span_rect: pymupdf.Rect, img_rects: list[pymupdf.Rect]) -> bool:
    cx = (span_rect.x0 + span_rect.x1) / 2.0
    cy = (span_rect.y0 + span_rect.y1) / 2.0
    pt = pymupdf.Point(cx, cy)
    for ir in img_rects:
        exp = pymupdf.Rect(ir.x0 - 2, ir.y0 - 2, ir.x1 + 2, ir.y1 + 2)
        if exp.contains(pt):
            return True
    return False


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    return s[:48] or "chapter"


def classify_line(cfg: dict, max_sz: float, is_bold: bool, text: str) -> str:
    if len(text) > 130:
        return "p"
    if max_sz >= cfg["h1_min"] and (not cfg["h1_bold"] or is_bold):
        return "h1"
    # Guard against stray trailing sentence fragments mistakenly formatted at 14pt in PDF
    if text and text[0].islower() and len(text.split()) <= 3 and not text.startswith("vice versa"):
        return "p"
    if text.endswith(".") and len(text.split()) > 6:
        return "p"
    if cfg["h2_min"] <= max_sz <= cfg["h2_max"] and (not cfg["h2_bold"] or is_bold):
        return "h2"
    if cfg["h3_min"] <= max_sz <= cfg["h3_max"] and (not cfg["h3_bold"] or is_bold):
        return "h3"
    return "p"


def extract_book(cfg: dict) -> dict:
    pdf_path = ROOT / cfg["pdf"]
    doc = pymupdf.open(pdf_path)
    assets_dir = BOOKS_DIR / cfg["id"] / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    img_counter = 0
    raw_items = []  # ordered list of dicts: {type, text/src, page, ...}

    for pno in range(cfg["start_page"] - 1, len(doc)):
        page = doc[pno]
        page_num = pno + 1
        page_h = page.rect.height
        page_w = page.rect.width

        # 1. Collect image regions on this page
        drawings = page.get_drawings()
        page_images = []
        seen_rects = []
        for im in page.get_images(full=True):
            xref = im[0]
            rects = page.get_image_rects(xref)
            for r in rects:
                if r.width < 35 or r.height < 25:
                    continue
                # Deduplicate nearly identical rects
                if any(abs(r.x0 - sr.x0) < 3 and abs(r.y0 - sr.y0) < 3 and abs(r.x1 - sr.x1) < 3 for sr in seen_rects):
                    continue
                seen_rects.append(r)
                page_images.append((xref, r))

        # Check text spans & drawings overlapping images (important for VWAP vector overlays!)
        text_dict = page.get_text("dict")
        img_rects_only = [r for _, r in page_images]

        page_elements = []  # (y0, x0, item_dict)

        for xref, r in page_images:
            # Check if drawings or text annotations overlay this image
            has_overlay = False
            clip_r = pymupdf.Rect(r)
            for d in drawings:
                dr = d["rect"]
                # Ignore pure outer border frame matching exact image rect
                is_exact_border = (
                    abs(dr.x0 - r.x0) < 2 and abs(dr.y0 - r.y0) < 2
                    and abs(dr.x1 - r.x1) < 2 and abs(dr.y1 - r.y1) < 2
                    and d.get("fill") is None
                )
                if not is_exact_border and rect_intersects(r, dr, pad=3.0):
                    has_overlay = True
                    clip_r |= dr

            for b in text_dict["blocks"]:
                if b["type"] != 0:
                    continue
                for line in b["lines"]:
                    lr = pymupdf.Rect(line["bbox"])
                    if span_inside_any(lr, [r]):
                        has_overlay = True
                        clip_r |= lr

            img_counter += 1
            fname = f"p{page_num:03d}_img{img_counter:03d}.png"
            out_path = assets_dir / fname

            if has_overlay:
                # Render region at high DPI so arrows, boxes, and text labels are preserved sharply
                pad_rect = pymupdf.Rect(
                    max(0, clip_r.x0 - 3),
                    max(0, clip_r.y0 - 3),
                    min(page_w, clip_r.x1 + 3),
                    min(page_h, clip_r.y1 + 3),
                )
                pix = page.get_pixmap(clip=pad_rect, dpi=220)
                pix.save(str(out_path))
                w_px, h_px = pix.width, pix.height
            else:
                try:
                    info = doc.extract_image(xref)
                    ext = info.get("ext", "png").lower()
                    if ext in ("jpg", "jpeg"):
                        fname = f"p{page_num:03d}_img{img_counter:03d}.jpg"
                        out_path = assets_dir / fname
                        out_path.write_bytes(info["image"])
                        w_px, h_px = info["width"], info["height"]
                    elif ext == "png":
                        out_path.write_bytes(info["image"])
                        w_px, h_px = info["width"], info["height"]
                    else:
                        pix = pymupdf.Pixmap(doc, xref)
                        if pix.n - pix.alpha > 3:
                            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
                        pix.save(str(out_path))
                        w_px, h_px = pix.width, pix.height
                except Exception:
                    pix = page.get_pixmap(clip=r, dpi=220)
                    pix.save(str(out_path))
                    w_px, h_px = pix.width, pix.height

            page_elements.append((
                r.y0,
                r.x0,
                {
                    "type": "image",
                    "src": f"assets/{fname}",
                    "width": w_px,
                    "height": h_px,
                    "page": page_num,
                    "has_overlay": has_overlay,
                },
            ))

        # 2. Extract text blocks outside image regions
        for b in text_dict["blocks"]:
            if b["type"] != 0:
                continue
            block_lines = []
            for line in b["lines"]:
                lr = pymupdf.Rect(line["bbox"])
                if span_inside_any(lr, img_rects_only):
                    continue
                spans = line["spans"]
                txt = clean_text("".join(s["text"] for s in spans))
                if not txt:
                    continue
                # Skip standalone page numbers at top/bottom margins
                if PAGE_NUM_RE.match(txt) and (lr.y0 < 75 or lr.y1 > page_h - 65):
                    continue
                # Skip leftover TOC dotted lines (e.g. top of VP page 8)
                if TOC_DOT_RE.search(txt):
                    continue

                # Determine dominant font size and boldness (ignoring tiny trailing spaces)
                non_empty = [s for s in spans if s["text"].strip()]
                if not non_empty:
                    continue
                # Weighted by char count so a stray single-char span doesn't skew heading detection
                total_len = sum(len(s["text"].strip()) for s in non_empty)
                max_sz = max(round(s["size"], 1) for s in non_empty)
                # Use majority size if max_sz is only tiny fraction of line
                max_sz_len = sum(len(s["text"].strip()) for s in non_empty if round(s["size"], 1) == max_sz)
                if max_sz_len / max(total_len, 1) < 0.4:
                    dom_sz = max(set(round(s["size"], 1) for s in non_empty),
                                 key=lambda sz: sum(len(s["text"].strip()) for s in non_empty if round(s["size"], 1) == sz))
                else:
                    dom_sz = max_sz
                bold_len = sum(
                    len(s["text"].strip())
                    for s in non_empty
                    if ("bold" in s["font"].lower() or (s["flags"] & 16))
                )
                is_bold = (bold_len / max(total_len, 1)) >= 0.55

                kind = classify_line(cfg, dom_sz, is_bold, txt)
                block_lines.append((lr.y0, lr.x0, kind, txt, is_bold))

            if not block_lines:
                continue

            # Group consecutive lines inside the PDF block by kind (splitting headings & bullets cleanly)
            cur_kind = None
            cur_y0 = None
            cur_x0 = None
            cur_parts = []
            cur_bold_all = True

            def flush():
                if not cur_parts:
                    return
                joined = clean_text(" ".join(cur_parts))
                # Fix hyphenated line-wraps like "full -time" or "appro aches"
                joined = re.sub(r"(\w) -(\w)", r"\1-\2", joined)
                if not joined:
                    return
                page_elements.append((
                    cur_y0,
                    cur_x0,
                    {
                        "type": cur_kind,
                        "text": joined,
                        "page": page_num,
                        "bold": cur_bold_all if cur_kind == "p" else False,
                    },
                ))

            for ly0, lx0, kind, txt, is_bold in block_lines:
                is_bullet = bool(re.match(r"^[•▪▸\-–]\s+", txt))
                if is_bullet and kind == "p":
                    flush()
                    cur_kind = "li"
                    cur_y0, cur_x0 = ly0, lx0
                    cur_parts = [re.sub(r"^[•▪▸\-–]\s+", "", txt)]
                    cur_bold_all = is_bold
                elif kind != cur_kind and not (cur_kind == "li" and kind == "p" and not is_bullet):
                    flush()
                    cur_kind = kind
                    cur_y0, cur_x0 = ly0, lx0
                    cur_parts = [txt]
                    cur_bold_all = is_bold
                else:
                    cur_parts.append(txt)
                    cur_bold_all = cur_bold_all and is_bold
            flush()

        # Sort page elements top-to-bottom
        page_elements.sort(key=lambda t: (round(t[0], 1), round(t[1], 1)))
        for _, _, item in page_elements:
            raw_items.append(item)

    # 3. Post-process: merge consecutive identical heading levels split across PDF blocks (e.g. wrapped 2-line headings)
    merged = []
    for item in raw_items:
        if (
            merged
            and item["type"] in ("h1", "h2", "h3")
            and merged[-1]["type"] == item["type"]
            and merged[-1]["page"] == item["page"]
            and (
                merged[-1]["text"].endswith("(and")
                or merged[-1]["text"].endswith("with")
                or merged[-1]["text"].endswith("should")
                or (len(merged[-1]["text"]) > 30 and (item["text"][0].islower() or len(item["text"].split()) <= 3))
            )
        ):
            merged[-1]["text"] = clean_text(merged[-1]["text"] + " " + item["text"])
            continue
        # Merge cross-page broken paragraph when previous paragraph ended mid-sentence (no terminal punctuation)
        if (
            merged
            and item["type"] == "p"
            and merged[-1]["type"] == "p"
            and item["page"] == merged[-1]["page"] + 1
            and not re.search(r'[.!?:"\'\)\]]$', merged[-1]["text"])
            and not item["text"][0].isupper()
        ):
            merged[-1]["text"] = clean_text(merged[-1]["text"] + " " + item["text"])
            continue
        merged.append(item)

    # 4. Slice into logical chapters based on H1 headings
    chapters = []
    merge_map = cfg.get("merge_short_h1", {})

    def get_chapter_group(h1_title: str) -> str:
        for k, v in merge_map.items():
            if h1_title.strip().lower() == k.strip().lower():
                return v
        return h1_title.strip()

    cur_ch = None
    for item in merged:
        if item["type"] == "h1":
            group_title = get_chapter_group(item["text"])
            if cur_ch is None or cur_ch["title_en"] != group_title:
                cur_ch = {
                    "index": len(chapters) + 1,
                    "title_en": group_title,
                    "start_page": item["page"],
                    "end_page": item["page"],
                    "blocks": [],
                }
                chapters.append(cur_ch)
            # If the H1 was merged into a broader chapter, demote its own title to h2 inside the chapter
            if group_title != item["text"].strip():
                cur_ch["blocks"].append({"type": "h2", "text": item["text"], "page": item["page"]})
        else:
            if cur_ch is None:
                cur_ch = {
                    "index": 1,
                    "title_en": "Introduction",
                    "start_page": item["page"],
                    "end_page": item["page"],
                    "blocks": [],
                }
                chapters.append(cur_ch)
            cur_ch["blocks"].append(item)
            cur_ch["end_page"] = item["page"]

    # Assign clean IDs and filenames to chapters
    for ch in chapters:
        ch["id"] = f"ch-{ch['index']:02d}-{slugify(ch['title_en'])}"
        ch["file"] = f"{ch['index']:02d}-{slugify(ch['title_en'])}.md"
        ch["word_count"] = sum(len(b.get("text", "").split()) for b in ch["blocks"] if b["type"] != "image")
        ch["image_count"] = sum(1 for b in ch["blocks"] if b["type"] == "image")

    result = {
        "id": cfg["id"],
        "slug": cfg["slug"],
        "pdf": cfg["pdf"],
        "title_en": cfg["title_en"],
        "title_cn": cfg["title_cn"],
        "subtitle_cn": cfg["subtitle_cn"],
        "author": cfg["author"],
        "total_pages": len(doc),
        "total_images": img_counter,
        "total_words": sum(c["word_count"] for c in chapters),
        "chapters": chapters,
    }

    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    out_json = EXTRACTED_DIR / f"{cfg['id']}.json"
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main():
    summary = []
    for cfg in BOOK_CONFIGS:
        res = extract_book(cfg)
        print(f"=== {res['id']}: {res['title_en']} ===")
        print(f"  Pages: {res['total_pages']} | Words: {res['total_words']} | Images: {res['total_images']} | Chapters: {len(res['chapters'])}")
        for ch in res["chapters"]:
            print(f"    {ch['index']:02d}. {ch['title_en']} (p.{ch['start_page']}-{ch['end_page']}, {ch['word_count']}w, {ch['image_count']} imgs)")
        summary.append({
            "id": res["id"],
            "title_en": res["title_en"],
            "title_cn": res["title_cn"],
            "chapters": len(res["chapters"]),
            "words": res["total_words"],
            "images": res["total_images"],
        })
    (EXTRACTED_DIR / "manifest.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
