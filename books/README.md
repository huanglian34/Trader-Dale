# Trader Dale 交易三部曲 · 双语知识库（Markdown + 交互式学习站）

> 本目录为可直接导入 **Obsidian / Typora / Notion** 的双语 Markdown 原件库；交互式阅读器请直接双击打开 [`../site/index.html`](../site/index.html)。

## 推荐学习路线

1. **第一册 · 定位关键位（Where）**：[成交量分布：交易内幕指南（Volume Profile）](01-volume-profile/_index.md)
2. **第二册 · 追踪机构趋势与共振（Context）**：[VWAP：成交量加权平均价实战指南](02-vwap/_index.md)
3. **第三册 · 精准进场与过滤（When）**：[订单流：交易形态与进场确认（Order Flow）](03-order-flow/_index.md)
4. **统一术语词典**：[Trader Dale 三部曲统一术语表](../glossary/trading_glossary.md)

## 修改与重新生成网站

如果你在 Obsidian 或编辑器中修改了任意章节的 `.md` 译文或添加了笔记，只需在项目根目录运行：

```powershell
.venv\Scripts\python scripts/build_site.py
```

即可将最新 Markdown 内容重新编译到 `site/` 交互式 HTML 学习站。
