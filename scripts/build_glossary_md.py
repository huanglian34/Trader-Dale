"""Generate human-readable Markdown glossary from trading_glossary.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
g = json.loads((ROOT / "glossary" / "trading_glossary.json").read_text(encoding="utf-8"))

lines = [
    "# Trader Dale 交易三部曲统一术语表（Glossary）",
    "",
    "> 本术语表用于统一《Volume Profile》《VWAP》《Order Flow》三本书的中文译法与实盘英文原词，确保阅读、笔记与看盘软件完全一致。",
    "",
]
cats = []
for item in g:
    if item["category"] not in cats:
        cats.append(item["category"])

for cat in cats:
    lines.append(f"## {cat}")
    lines.append("")
    lines.append("| 英文术语 | 统一中文译法 | 别名 / 缩写 | 核心含义 |")
    lines.append("| :--- | :--- | :--- | :--- |")
    for item in [x for x in g if x["category"] == cat]:
        al = ", ".join(item["aliases"]) if item["aliases"] else "-"
        lines.append(f"| **{item['term']}** | {item['cn']} | {al} | {item['definition']} |")
    lines.append("")

(ROOT / "glossary" / "trading_glossary.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Generated glossary/trading_glossary.md with {len(g)} terms.")
