---
book_id: "02-vwap"
chapter_id: "ch-09-start-simple"
chapter_index: 9
title_cn: "从简单开始"
title_en: "Start simple"
start_page: 109
end_page: 111
image_count: 3
summary_cn: "本章针对书中介绍的多种进出场与风控方法，建议交易员不要急于求成，而应遵循“从简单开始”的原则，先挑选一两种方法反复练习直至熟练自然。作者随后给出了一套最适合新手入门的标准化实战框架（反应后进场、反应点设止损、1:1 盈亏比止盈），并通过三个锚定 VWAP 的空头与多头回踩案例详细演示了具体执行过程。"
takeaways_cn:
  - "切忌一次性套用过多交易技巧，先专注掌握 1 到 2 种进出场方式并形成肌肉记忆，再逐步拓展其他方法。"
  - "推荐入门进场确认：采用“在有效价格反应后进场”策略，观察价格在支撑位 / 阻力位 (S/R) 或 VWAP 附近出现确认 K 线（如空头回踩时阴线收盘在 VWAP 下方）后再入场。"
  - "标准化风控与盈亏比 (RRR)：将止损直接设置在价格产生反应的波段极值点位，并按 1:1 的盈亏比 (RRR) 等距设置止盈目标（例如 15 点止损对应 15 点止盈）。"
  - "锚定 VWAP (AVWAP) 可用于捕捉不同节奏的交易机会：既能抓快进快出的短线回踩单，也能依托重要波段高低点捕捉耗时更长的大波段行情。"
---

# 09. 从简单开始
###### Start simple · 原书第 109–111 页

> [!SUMMARY] 本章导读
> 本章针对书中介绍的多种进出场与风控方法，建议交易员不要急于求成，而应遵循“从简单开始”的原则，先挑选一两种方法反复练习直至熟练自然。作者随后给出了一套最适合新手入门的标准化实战框架（反应后进场、反应点设止损、1:1 盈亏比止盈），并通过三个锚定 VWAP 的空头与多头回踩案例详细演示了具体执行过程。
>
> - 切忌一次性套用过多交易技巧，先专注掌握 1 到 2 种进出场方式并形成肌肉记忆，再逐步拓展其他方法。
> - 推荐入门进场确认：采用“在有效价格反应后进场”策略，观察价格在支撑位 / 阻力位 (S/R) 或 VWAP 附近出现确认 K 线（如空头回踩时阴线收盘在 VWAP 下方）后再入场。
> - 标准化风控与盈亏比 (RRR)：将止损直接设置在价格产生反应的波段极值点位，并按 1:1 的盈亏比 (RRR) 等距设置止盈目标（例如 15 点止损对应 15 点止盈）。
> - 锚定 VWAP (AVWAP) 可用于捕捉不同节奏的交易机会：既能抓快进快出的短线回踩单，也能依托重要波段高低点捕捉耗时更长的大波段行情。

<!-- block:p:p109:id=0 -->
正如你从我前面展示的内容中所看到的，交易的处理方式有很多种，从决定何时进场，到设置止盈目标与止损位置，皆是如此。我理解这在一开始可能会让人觉得有些不知所措。不妨把它看作是我根据自身经验分享给你的一份备选清单。你不必立刻把所有方法都用上。先挑选一两种进场和出场的方法，反复打磨熟练，直到它们成为你的本能反应。之后，如果你愿意，再去探索我提到的更多其他可能性。

> *EN:* As you can see from what I've shown you, there are many ways to handle your trades, from deciding when to enter a trade to setting your profit target and stop loss. I understand it might feel a bit overwhelming. Think of it as a list of options I can share based on my experience. You don't have to use them all right away. Start by choosing one or two methods for entering and exiting trades. Get really good at them until they feel natural to you. Then, if you want, you can explore more of the possibilities I mentioned.

<!-- block:p:p109:id=1 -->
如果让我给你推荐一个入门起点，我会建议这样做：

> *EN:* If I were to suggest a starting point, it would be this:

<!-- block:p:p109:id=2 -->
进场确认：采用“在有效价格反应后进场”的方法。这意味着当你看到市场在支撑位 / 阻力位 (S/R) 附近出现反应时再进场（例如K 线收于支撑位上方或阻力位下方）。

> *EN:* Trade Entry confirmation: Use the "Entering a trade after a successful reaction" approach. This means entering a trade when you see the market reacting to Support/Resistance levels (like when a candle closes above Support or below Resistance).

<!-- block:p:p109:id=3 -->
止损设置：我前面提到的这种进场方法，总能在价格产生反应的位置提供一个清晰的波段高低点。这正是放置止损的理想位置。

> *EN:* Stop Loss placement: The entry method I mentioned earlier always provides a good swing point at the place where the price reacted. This is the right place for your Stop Loss.

<!-- block:p:p109:id=4 -->
止盈设置：以 1:1 的盈亏比 (RRR) 作为目标。举例来说，如果你的止损设为15 个点（pips），那就把止盈也设在 15 个点。就这么简单！

> *EN:* Take Profit Placement: Aim for a Risk Reward Ratio (RRR) of 1. If your Stop Loss is, for example, 15 pips, set your Take Profit at 15 pips as well. It's easy!

<!-- block:p:p109:id=5 -->
下面举一个这类交易在实际盘面中的示例：

> *EN:* Here's an example of how a trade like this could look like:

<!-- block:p:p109:id=6 -->
进场位：这笔空头交易始于价格回踩至成交量加权平均价 (VWAP)，该 VWAP 锚定在标志着一段显著下跌趋势开启的那根 K 线上。

> *EN:* Entry Level: This short trade begins with a pullback to VWAP, which is anchored at the candle that marked the start of a significant downtrend.

<!-- block:p:p109:id=7 -->
进场确认：为确认进场信号，需观察是否有一根阴线收盘在 VWAP 下方（译注：原书此处笔误作 bullish candle，结合第 5 章空头确认规则及原图所示实为阴线）。

> *EN:* Confirmation for Entry: To confirm the trade entry, look for a bullish candle closing below VWAP.

<!-- block:p:p109:id=8 -->
止损：设置在反应点位处。

> *EN:* Stop Loss: Set at the reaction point.

<!-- block:p:p109:id=9 -->
止盈：根据止损距离进行测算，以保持 1:1 的盈亏比 (RRR)。

> *EN:* Take Profit: Calculate it based on the Stop Loss to maintain a Risk Reward Ratio (RRR) of 1.

<!-- block:image:p110:id=10:w=1404:h=752 -->
![实盘图表 · 原书第 110 页](assets/p110_img091.png)

<!-- block:p:p110:id=11 -->
再看另一个示例：

> *EN:* Another example:

<!-- block:p:p110:id=12 -->
进场位：这笔空头交易始于价格回踩至 VWAP，该 VWAP 锚定在一个重要的波段高点上。

> *EN:* Entry Level: This short trade begins with a pullback to VWAP, which is anchored at a significant swing high.

<!-- block:p:p110:id=13 -->
进场确认：为确认进场信号，需观察是否有一根阴线收盘在 VWAP 下方（译注：原书此处笔误作 bullish candle，结合第 5 章空头确认规则及原图所示实为阴线）。

> *EN:* Confirmation for Entry: To confirm the trade entry, look for a bullish candle closing below VWAP.

<!-- block:p:p110:id=14 -->
止损：设置在反应点位处。

> *EN:* Stop Loss: Set at the reaction point.

<!-- block:p:p110:id=15 -->
止盈：根据止损距离进行测算，以保持 1:1 的盈亏比 (RRR)。

> *EN:* Take Profit: Calculate it based on the Stop Loss to maintain a Risk Reward Ratio (RRR) of 1.

<!-- block:image:p110:id=16:w=1408:h=656 -->
![实盘图表 · 原书第 110 页](assets/p110_img092.png)

<!-- block:p:p111:id=17 -->
最后一个示例：

> *EN:* One last example:

<!-- block:p:p111:id=18 -->
在下图中，有三次可行的交易机会。它们全部始于价格回踩至 VWAP，该 VWAP 锚定在形成重要波段低点的那根 K 线上。

> *EN:* In the picture below, there are three viable trades. All of them start with a pullback to VWAP, which is attached to a candle that created an important swing low.

<!-- block:p:p111:id=19 -->
第一笔和第三笔交易都是快进快出的短线单，而第二笔交易则是一波幅度更大的行情，需要更多时间来演变成型。进场确认条件、止损设置以及止盈设置都与前面两个示例相同。

> *EN:* The first and third trades are fast, in-and-out trades, while the second trade is a larger one that takes more time to develop. The confirmation for trade entry, placement of Stop Loss, and setting Take Profit are the same as in the two earlier examples.

<!-- block:image:p111:id=20:w=1425:h=732 -->
![实盘图表 · 原书第 111 页](assets/p111_img093.png)
