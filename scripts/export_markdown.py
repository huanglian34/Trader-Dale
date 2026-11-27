r"""
Export translated structured JSON into canonical bilingual Markdown files under d:\Desktop\tbook\books\.
These Markdown files are both:
  1. Immediately readable & editable in Obsidian / Typora / VS Code (with clean frontmatter & relative assets/).
  2. The canonical source parsed by scripts/build_site.py to generate the interactive HTML learning portal.
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Desktop\tbook")
TRANSLATED_DIR = ROOT / "data" / "translated"
BOOKS_DIR = ROOT / "books"

BOOK_IDS = ["01-volume-profile", "02-vwap", "03-order-flow"]


def yaml_escape(s: str) -> str:
    s = (s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return f'"{s}"'


def join_cn(a: str, b: str) -> str:
    a = a.rstrip()
    b = b.lstrip()
    if not a:
        return b
    if not b:
        return a
    # Add space only when ASCII word/number meets ASCII word/number
    if re.search(r"[A-Za-z0-9]$", a) and re.match(r"^[A-Za-z0-9]", b):
        return a + " " + b
    return a + b


def join_en(a: str, b: str) -> str:
    a = a.rstrip()
    b = b.lstrip()
    if a.endswith("-") and not a.endswith(" -"):
        return a[:-1] + b
    return a + " " + b


def ends_sentence_en(s: str) -> bool:
    s = s.strip()
    if not s:
        return True
    # Common abbreviations that don't end a sentence
    if re.search(r"(?:e\.g\.|i\.e\.|vs\.|etc\.|Fig\.|No\.|p\.)$", s, re.I):
        return False
    return bool(re.search(r'[.!?:"\u201d\)\]]$', s))


def ends_sentence_cn(s: str) -> bool:
    s = s.strip()
    if not s:
        return True
    return bool(re.search(r'[。！？：”"\)\）\]\.!?]$', s))


def merge_split_blocks(raw_blocks: list[dict]) -> list[dict]:
    """Merge PDF line-wrapped consecutive text blocks back into complete natural paragraphs."""
    merged = []
    for b in raw_blocks:
        btype = b["type"]
        if btype == "image":
            merged.append(dict(b))
            continue

        en = (b.get("text_en") or b.get("text") or "").strip()
        cn = (b.get("text_cn") or en).strip()
        page = b.get("page", 1)

        item = {
            "type": btype,
            "page": page,
            "text_en": en,
            "text_cn": cn,
        }

        if merged and merged[-1]["type"] in ("p", "li") and btype == "p":
            prev = merged[-1]
            prev_en = prev["text_en"]
            prev_cn = prev["text_cn"]
            # Don't merge across a >1 page gap, after formulas/URLs, or into standalone labels like "Example #1:"
            is_label = bool(re.match(r"^(Example|Setup|Strategy|Tip|Phase|Note|Formula|SMA|VWAP|Adress|Address|Password)\b", en))
            prev_is_formula_or_url = bool(
                re.match(r"^(SMA|VWAP|RRR|Formula|Adress|Address|Password|http|www\.)", prev_en)
                or (" = " in prev_en and len(prev_en) < 85)
            )
            page_ok = (page - prev["page"]) <= 1
            starts_lower = bool(en and en[0].islower())
            en_unfinished = not ends_sentence_en(prev_en)
            cn_unfinished = not ends_sentence_cn(prev_cn)

            if page_ok and not is_label and not prev_is_formula_or_url and (starts_lower or (en_unfinished and cn_unfinished) or (en_unfinished and len(prev_en) > 45)):
                prev["text_en"] = join_en(prev_en, en)
                prev["text_cn"] = join_cn(prev_cn, cn)
                continue

        merged.append(item)
    return merged


def export_book(book_id: str):
    data = json.loads((TRANSLATED_DIR / f"{book_id}.json").read_text(encoding="utf-8"))
    book_dir = BOOKS_DIR / book_id
    book_dir.mkdir(parents=True, exist_ok=True)

    index_lines = [
        "---",
        f"book_id: {yaml_escape(data['id'])}",
        f"title_en: {yaml_escape(data['title_en'])}",
        f"title_cn: {yaml_escape(data['title_cn'])}",
        f"subtitle_cn: {yaml_escape(data['subtitle_cn'])}",
        f"author: {yaml_escape(data['author'])}",
        f"pages: {data['total_pages']}",
        f"images: {data['total_images']}",
        "---",
        "",
        f"# {data['title_cn']}",
        f"### {data['title_en']}",
        "",
        f"> {data['subtitle_cn']} · 共 {data['total_pages']} 页 · {len(data['chapters'])} 章 · {data['total_images']} 张高清图表",
        "",
        "## 目录（Chapters）",
        "",
        "| # | 中文标题 | 英文原题 | 页码 | 图表 |",
        "| :---: | :--- | :--- | :---: | :---: |",
    ]

    for ch in data["chapters"]:
        title_cn = ch.get("title_cn") or ch["title_en"]
        index_lines.append(
            f"| {ch['index']:02d} | [{title_cn}]({ch['file']}) | {ch['title_en']} | p.{ch['start_page']}-{ch['end_page']} | {ch['image_count']} |"
        )

        # Build chapter Markdown
        lines = [
            "---",
            f"book_id: {yaml_escape(data['id'])}",
            f"chapter_id: {yaml_escape(ch['id'])}",
            f"chapter_index: {ch['index']}",
            f"title_cn: {yaml_escape(title_cn)}",
            f"title_en: {yaml_escape(ch['title_en'])}",
            f"start_page: {ch['start_page']}",
            f"end_page: {ch['end_page']}",
            f"image_count: {ch['image_count']}",
            f"summary_cn: {yaml_escape(ch.get('summary_cn', ''))}",
            "takeaways_cn:",
        ]
        for tk in ch.get("takeaways_cn", []):
            lines.append(f"  - {yaml_escape(tk)}")
        lines.extend([
            "---",
            "",
            f"# {ch['index']:02d}. {title_cn}",
            f"###### {ch['title_en']} · 原书第 {ch['start_page']}–{ch['end_page']} 页",
            "",
        ])

        if ch.get("summary_cn"):
            lines.append(f"> [!SUMMARY] 本章导读")
            lines.append(f"> {ch['summary_cn']}")
            if ch.get("takeaways_cn"):
                lines.append(">")
                for tk in ch["takeaways_cn"]:
                    lines.append(f"> - {tk}")
            lines.append("")

        blocks = merge_split_blocks(ch["blocks"])
        for idx, b in enumerate(blocks):
            btype = b["type"]
            page = b.get("page", ch["start_page"])

            if btype == "image":
                src = b["src"]
                w = b.get("width", 0)
                h = b.get("height", 0)
                lines.append(f"<!-- block:image:p{page:03d}:id={idx}:w={w}:h={h} -->")
                lines.append(f"![实盘图表 · 原书第 {page} 页]({src})")
                lines.append("")
                continue

            en = (b.get("text_en") or b.get("text") or "").strip()
            cn = (b.get("text_cn") or en).strip()

            if btype == "h2":
                lines.append(f"<!-- block:h2:p{page:03d}:id={idx} -->")
                lines.append(f"## {cn}")
                lines.append(f"<!-- en: {en} -->")
                lines.append("")
            elif btype == "h3":
                lines.append(f"<!-- block:h3:p{page:03d}:id={idx} -->")
                lines.append(f"### {cn}")
                lines.append(f"<!-- en: {en} -->")
                lines.append("")
            elif btype == "li":
                lines.append(f"<!-- block:li:p{page:03d}:id={idx} -->")
                lines.append(f"- {cn}")
                lines.append(f"  > *EN:* {en}")
                lines.append("")
            else:
                lines.append(f"<!-- block:p:p{page:03d}:id={idx} -->")
                lines.append(cn)
                lines.append("")
                lines.append(f"> *EN:* {en}")
                lines.append("")

        (book_dir / ch["file"]).write_text("\n".join(lines), encoding="utf-8")

    (book_dir / "_index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    print(f"Exported {book_id}: {len(data['chapters'])} bilingual Markdown chapters -> {book_dir}")


def export_root_readme():
    lines = [
        "# Trader Dale 交易三部曲 · 双语知识库（Markdown + 交互式学习站）",
        "",
        "> 本目录为可直接导入 **Obsidian / Typora / Notion** 的双语 Markdown 原件库；交互式阅读器请直接双击打开 [`../site/index.html`](../site/index.html)。",
        "",
        "## 推荐学习路线",
        "",
        "1. **第一册 · 定位关键位（Where）**：[成交量分布：交易内幕指南（Volume Profile）](01-volume-profile/_index.md)",
        "2. **第二册 · 追踪机构趋势与共振（Context）**：[VWAP：成交量加权平均价实战指南](02-vwap/_index.md)",
        "3. **第三册 · 精准进场与过滤（When）**：[订单流：交易形态与进场确认（Order Flow）](03-order-flow/_index.md)",
        "4. **统一术语词典**：[Trader Dale 三部曲统一术语表](../glossary/trading_glossary.md)",
        "",
        "## 修改与重新生成网站",
        "",
        "如果你在 Obsidian 或编辑器中修改了任意章节的 `.md` 译文或添加了笔记，只需在项目根目录运行：",
        "",
        "```powershell",
        r".venv\Scripts\python scripts/build_site.py",
        "```",
        "",
        "即可将最新 Markdown 内容重新编译到 `site/` 交互式 HTML 学习站。",
        "",
    ]
    (BOOKS_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    for book_id in BOOK_IDS:
        export_book(book_id)
    export_root_readme()


if __name__ == "__main__":
    main()
