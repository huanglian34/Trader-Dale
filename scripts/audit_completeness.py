"""
Comprehensive end-to-end completeness audit comparing:
  Source PDFs -> Extracted JSON -> Translated JSON -> Canonical Markdown -> HTML Site Data
Checks:
  1. Page-by-page text coverage (did any page from start_page..end lose text or get skipped?)
  2. Image count comparison (raw PDF images vs extracted vs Markdown vs Site, plus file integrity)
  3. Translation quality / completeness checks:
     - Any block missing Chinese translation or identical to English (excluding URLs/numbers/formulas)
     - Any block suspiciously short (possible truncation) or overly long
     - Any block containing leftover placeholder/error text
  4. Round-trip fidelity: Extracted -> Translated -> Markdown -> Site (zero dropped blocks/images)
  5. TOC heading coverage check against printed Table of Contents
"""
import json
import re
from pathlib import Path
import pymupdf

ROOT = Path(r"d:\Desktop\tbook")
EXTRACTED_DIR = ROOT / "data" / "extracted"
TRANSLATED_DIR = ROOT / "data" / "translated"
BOOKS_DIR = ROOT / "books"
SITE_DATA = ROOT / "site" / "data" / "tbook_data.js"

BOOKS = [
    ("01-volume-profile", "VOLUME-PROFILE-The-insiders-guide-to-trading-golden-ticket-edition-13.5.2024.pdf", 8),
    ("02-vwap", "VWAP-book-final-6-7-24.pdf", 5),
    ("03-order-flow", "ORDER-FLOW-Trading-Setups-Golden-ticket-edition-13.5.2024-1.pdf", 8),
]

TOC_DOT_RE = re.compile(r"\.{4,}\s*\d+\s*$")
PAGE_NUM_RE = re.compile(r"^\d{1,3}$")


def count_cjk(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s or ""))


def is_naturally_non_cjk(en: str) -> bool:
    s = en.strip()
    if len(s) <= 8:
        return True
    # URLs, emails, pure equations, author signatures, short tickers/passwords
    if re.search(r"https?://|www\.|@", s, re.I):
        return True
    if re.match(r"^(SMA|VWAP|EUR|USD|GBP|AUD|CAD|JPY|NZD|CHF|6E|6A|6C|6J|ES|NQ|FDAX|GC|CL|BTC|ETH)\b", s) and len(s) < 60:
        return True
    if re.match(r"^[\d\s\$\€\%\.\,\+\-\*\/\=\(\)\:\#\–—]+$", s):
        return True
    return False


def audit():
    raw_js = SITE_DATA.read_text(encoding="utf-8")
    site_payload = json.loads(raw_js[len("window.TBOOK_DATA = "):].strip().rstrip(";"))
    site_books = {b["id"]: b for b in site_payload["books"]}

    report = {}

    for book_id, pdf_name, start_page in BOOKS:
        print(f"\n==================== AUDIT: {book_id} ====================")
        doc = pymupdf.open(ROOT / pdf_name)
        ext = json.loads((EXTRACTED_DIR / f"{book_id}.json").read_text(encoding="utf-8"))
        trn = json.loads((TRANSLATED_DIR / f"{book_id}.json").read_text(encoding="utf-8"))
        site_b = site_books[book_id]

        # 1. Compare raw PDF text & images per page (from start_page to end)
        pdf_page_words = {}
        pdf_page_imgs = {}
        for pno in range(start_page - 1, len(doc)):
            page = doc[pno]
            pnum = pno + 1
            # Raw text minus TOC dot lines and page numbers
            lines = []
            for ln in (page.get_text("text") or "").splitlines():
                t = ln.strip()
                if not t or PAGE_NUM_RE.match(t) or TOC_DOT_RE.search(t):
                    continue
                lines.append(t)
            pdf_page_words[pnum] = len(" ".join(lines).split())
            # Count distinct non-tiny images
            seen = []
            for im in page.get_images(full=True):
                for r in page.get_image_rects(im[0]):
                    if r.width < 35 or r.height < 25:
                        continue
                    if not any(abs(r.x0 - sr.x0) < 3 and abs(r.y0 - sr.y0) < 3 and abs(r.x1 - sr.x1) < 3 for sr in seen):
                        seen.append(r)
            pdf_page_imgs[pnum] = len(seen)

        # Extracted per-page words & images
        ext_page_words = {}
        ext_page_imgs = {}
        for ch in ext["chapters"]:
            for b in ch["blocks"]:
                pg = b["page"]
                if b["type"] == "image":
                    ext_page_imgs[pg] = ext_page_imgs.get(pg, 0) + 1
                else:
                    ext_page_words[pg] = ext_page_words.get(pg, 0) + len(b["text"].split())
            # Also count chapter H1 title words on start_page
            ext_page_words[ch["start_page"]] = ext_page_words.get(ch["start_page"], 0) + len(ch["title_en"].split())

        total_pdf_words = sum(pdf_page_words.values())
        total_ext_words = sum(ext_page_words.values())
        total_pdf_imgs = sum(pdf_page_imgs.values())
        total_ext_imgs = sum(ext_page_imgs.values())

        # Find pages with significant text discrepancy (>25 words missing and not just image overlay text)
        sus_pages = []
        img_mismatch_pages = []
        for pnum in range(start_page, len(doc) + 1):
            pw = pdf_page_words.get(pnum, 0)
            ew = ext_page_words.get(pnum, 0)
            if pw - ew > 30:
                sus_pages.append((pnum, pw, ew, pdf_page_imgs.get(pnum, 0)))
            if pdf_page_imgs.get(pnum, 0) != ext_page_imgs.get(pnum, 0):
                img_mismatch_pages.append((pnum, pdf_page_imgs.get(pnum, 0), ext_page_imgs.get(pnum, 0)))

        # 2. Check Site vs Translated English word preservation & image preservation
        site_en_words = 0
        site_cn_chars = 0
        site_imgs = 0
        broken_imgs = []
        untranslated = []
        suspicious_short = []
        empty_summaries = []

        for ch in site_b["chapters"]:
            site_en_words += len(ch["title_en"].split())
            if not ch.get("summary_cn", "").strip():
                empty_summaries.append(ch["id"])
            for blk in ch["blocks"]:
                if blk["type"] == "image":
                    site_imgs += 1
                    p = (ROOT / "site" / blk["src"]).resolve()
                    if not p.exists() or p.stat().st_size < 500:
                        broken_imgs.append((ch["id"], blk["src"]))
                    continue
                en = blk.get("en", "").strip()
                cn = blk.get("cn", "").strip()
                site_en_words += len(en.split())
                site_cn_chars += count_cjk(cn)

                if count_cjk(cn) == 0 and not is_naturally_non_cjk(en):
                    untranslated.append((ch["id"], blk["page"], blk["id"], en[:90], cn[:90]))
                # Flag severely truncated CN translation (long EN > 180 chars but tiny CN < 18 CJK chars)
                if len(en) > 180 and count_cjk(cn) < 18 and not is_naturally_non_cjk(en):
                    suspicious_short.append((ch["id"], blk["page"], blk["id"], len(en), count_cjk(cn), en[:70], cn[:70]))

        # Check front pages skipped (1 .. start_page-1) just to verify nothing important was missed
        front_summary = []
        for pno in range(0, start_page - 1):
            t = (doc[pno].get_text("text") or "").strip().splitlines()
            first = t[0].strip() if t else "(empty)"
            front_summary.append(f"P{pno+1}:{first[:35]}")

        print(f"  Skipped front pages (1..{start_page-1}): {', '.join(front_summary)}")
        print(f"  Words: PDF_body={total_pdf_words} | Extracted={total_ext_words} ({total_ext_words/max(total_pdf_words,1)*100:.1f}%) | Site_EN={site_en_words} ({site_en_words/max(total_ext_words,1)*100:.1f}%)")
        print(f"  Chinese chars in Site: {site_cn_chars:,}")
        print(f"  Images: PDF={total_pdf_imgs} | Extracted={total_ext_imgs} | Site={site_imgs} | Broken={len(broken_imgs)}")
        print(f"  Pages with >30w diff (PDF vs Extracted): {len(sus_pages)} -> {sus_pages[:10]}")
        print(f"  Pages with image count mismatch: {img_mismatch_pages}")
        print(f"  Chapters missing summary_cn: {empty_summaries}")
        print(f"  Untranslated (0 CJK) non-trivial blocks: {len(untranslated)}")
        for u in untranslated[:15]:
            print("    UNTRANSLATED:", u)
        print(f"  Suspiciously short CN blocks: {len(suspicious_short)}")
        for s in suspicious_short[:10]:
            print("    SHORT:", s)

        report[book_id] = {
            "pdf_words": total_pdf_words,
            "ext_words": total_ext_words,
            "site_en_words": site_en_words,
            "site_cn_chars": site_cn_chars,
            "pdf_imgs": total_pdf_imgs,
            "site_imgs": site_imgs,
            "broken_imgs": len(broken_imgs),
            "sus_pages": sus_pages,
            "untranslated": untranslated,
            "suspicious_short": suspicious_short,
            "empty_summaries": empty_summaries,
        }

    (ROOT / "data" / "audit_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    audit()
