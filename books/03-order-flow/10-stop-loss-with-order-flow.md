---
book_id: "03-order-flow"
chapter_id: "ch-10-stop-loss-with-order-flow"
chapter_index: 10
title_cn: "利用订单流设置止损"
title_en: "Stop Loss with Order Flow"
start_page: 114
end_page: 119
image_count: 9
summary_cn: "本章系统介绍了在订单流交易中确定止损（SL）位置的三种核心方法：固定止损、支撑位 / 阻力位（S/R）区域高点/低点止损，以及高成交量区域外侧的低成交量区域止损。同时，作者结合平均真实波幅（ATR）提出了 10–20% 日均波幅的止损宽度准则，以确保止损既符合盘面结构逻辑，又能兼顾良好的盈亏比（RRR）。"
takeaways_cn:
  - "确定止损位置有三种方法：固定止损（Fixed SL）、支撑位 / 阻力位（S/R）区域的高点/低点止损，以及高成交量区域后方的低成交量区域止损，实战中首选 30 分钟图表。"
  - "采用低成交量区域法设置止损时，只需在 30 分钟足迹图上查看总成交量（Volume），无需区分买盘报价（Bid）与卖盘报价（Ask）；一旦价格穿透高成交量保护区进入低成交量区，即应果断平仓。"
  - "无论采用哪种止损方法，止损幅度都应大致控制在交易品种日均波动幅度（通过平均真实波幅 ATR 衡量）的 10–20% 区间内（如 EUR/USD 日均波幅 100 点时，止损设在 10–20 点左右）。"
  - "若结构性止损超出该合理范围（过宽会显著拉低盈亏比 RRR，过窄则极易被扫损），最佳做法是放弃该笔交易，或改用 10–20% 区间内的固定止损。"
---

# 10. 利用订单流设置止损
###### Stop Loss with Order Flow · 原书第 114–119 页

> [!SUMMARY] 本章导读
> 本章系统介绍了在订单流交易中确定止损（SL）位置的三种核心方法：固定止损、支撑位 / 阻力位（S/R）区域高点/低点止损，以及高成交量区域外侧的低成交量区域止损。同时，作者结合平均真实波幅（ATR）提出了 10–20% 日均波幅的止损宽度准则，以确保止损既符合盘面结构逻辑，又能兼顾良好的盈亏比（RRR）。
>
> - 确定止损位置有三种方法：固定止损（Fixed SL）、支撑位 / 阻力位（S/R）区域的高点/低点止损，以及高成交量区域后方的低成交量区域止损，实战中首选 30 分钟图表。
> - 采用低成交量区域法设置止损时，只需在 30 分钟足迹图上查看总成交量（Volume），无需区分买盘报价（Bid）与卖盘报价（Ask）；一旦价格穿透高成交量保护区进入低成交量区，即应果断平仓。
> - 无论采用哪种止损方法，止损幅度都应大致控制在交易品种日均波动幅度（通过平均真实波幅 ATR 衡量）的 10–20% 区间内（如 EUR/USD 日均波幅 100 点时，止损设在 10–20 点左右）。
> - 若结构性止损超出该合理范围（过宽会显著拉低盈亏比 RRR，过窄则极易被扫损），最佳做法是放弃该笔交易，或改用 10–20% 区间内的固定止损。

<!-- block:p:p114:id=0 -->
确定止损（Stop Loss，简称 SL）位置的方法有三种。

> *EN:* There are three methods of determining your Stop Loss location.

<!-- block:p:p114:id=1 -->
1. 固定止损（Fixed SL）：这是设置止损最简单的方法。之所以说它最简单，是因为你的止损幅度始终相同（例如 10 点）。在所有交易中，你只需使用相同的止损即可。这样做的优势在于，你不必针对每一笔交易及其止损位置单独费心考量；而劣势则在于，这种方法无法根据不断变化的市场环境做出调整。当市场状况发生剧烈变化时，你也可以不时调整这个固定止损，但即便如此，它依然不够灵活，也无法像另外两种方法那样准确反映当前的市场状况。

> *EN:* 1. Fixed SL: This is the simplest way to place your Stop Loss. It is the simplest because your SL is always the same (for example, 10 pips). For all your trades, you just use the same SL. An advantage of this is that you don’t need to think about each trade and its SL separately. A disadvantage is that this method does not adjust to changing market conditions. You can alter this Fixed SL from time to time when the market conditions change dramatically. But still, it is not as flexible and does not reflect the current market conditions as well as the other two approaches.

<!-- block:p:p114:id=2 -->
2. 支撑位 / 阻力位（S/R）区域的高点/低点：这种方法是指将止损设在你所交易的支撑位 / 阻力位（S/R）区域的高点或低点处。这一点通过下方的实战图例能说明得最清楚。

> *EN:* 2. High/low of the Support/Resistance area: This means placing your SL at the high/low of the S/R resistance area you are trading. I best explain this using the examples below.

<!-- block:p:p114:id=3 -->
3. 低成交量区域：这种方法是指将止损设在低成交量区域内，该区域位于高成交量区域的外侧（后方）。其背后的逻辑在于，高成交量区域会起到支撑位 / 阻力位（S/R）的作用，价格理应不会突破这些区域。一旦价格穿透了高成交量区域，就说明市场动能非常强劲，此时就没有任何理由继续持有一笔逆着这股动能方向的仓位了。如果高成交量区域未能守住价格，导致价格突破并进入低成交量区域，那么就到了平仓离场的时候。采用这种方法时，我使用 30 分钟图表，并将单元格内容设置为：成交量（Volume）。

> *EN:* 3. Low volume area: This means placing your SL in a low volume area, which is located behind a heavy volume area. The reason behind this is that heavy volume areas work as zones of Support/Resistance. The price should not go past them. If it does go past a heavy volume area, then it is a sign of strong market momentum and there is no reason for staying in a trade that would go against that momentum. If a heavy volume zone fails to hold the price and it goes past it into the low volume area, it is time to quit your trade. For this approach, I use the 30 Minute chart with cell content: Volume.

<!-- block:p:p114:id=4 -->
我不需要查看买盘报价 x 卖盘报价（Bid x Ask）。此时，成交量究竟是成交在买盘报价（Bid，主动卖出成交）还是卖盘报价（Ask，主动买入成交）并不重要，真正重要的是总成交量。

> *EN:* I don’t need to see Bid x Ask. At this point it is not important whether the volumes were placed at Bid or Ask. What matters here is the total volume.

<!-- block:p:p114:id=5 -->
对于上述这三种方法，我最偏好的时间周期（TF）都是 30 分钟图。

> *EN:* My preferred time frame for all these three approaches is the 30 Minute TF.

<!-- block:p:p114:id=6 -->
那么在这三种方法中该如何选择呢？我建议你要么始终坚持使用第一种方法（固定止损），要么在每笔交易中根据具体市况，从其余两种方法（第二种或第三种）中择一使用（因为在实际行情中，有时会出现其中某一种方法不适用的情况）。

> *EN:* Which of the three approaches to choose though? I suggest you either stick with the first one (Fixed SL) or for each trade you pick one of the two remaining—the second or third depending on the market situation (as there will be scenarios where you will be unable to use one of them).

<!-- block:p:p114:id=7 -->
对于止损空间大致该设多宽，你心里始终应该有个底。无论采用上述哪种方法，我都建议将止损幅度大致控制在所交易品种日均波动幅度的 10–20% 范围内。你可以通过平均真实波幅（ATR）指标来衡量这一平均波动率（各大交易平台都自带这款免费指标）。

> *EN:* You always should have some rough idea of how wide your SL should be. With each of these approaches I suggest using your SL somewhere (roughly) within the 10–20% of average daily volatility of the instrument you trade. You can measure the average volatility by ATR indicator (a free indicator is available in every trading platform).

<!-- block:p:p115:id=8 -->
举例来说，如果 EUR/USD 的日均波动率为 100 点，那么你的止损空间就应该大致控制在 10 到 20 点之间。我这里指的不只是第一种方法（固定止损），同样也适用于另外两种方法。通过第二种或第三种方法定位出的止损位置，也应当大致落在这个 10–20 点的区间内。如果这两种止损定位方法给出的止损位置超出了该范围（要么过窄，要么过宽），那么最好要么放弃这笔交易，要么改用处于 10–20% 区间内的固定止损。

> *EN:* For example, if the average daily volatility of EUR/USD is 100 pips, then you want your SL somewhere (roughly) between 10 and 20 pips. I am not talking just about the first approach here (Fixed SL) but also about the other two. The place which the second or third approach points you to should also be somewhere roughly within the 10–20 pip range. If your SL method points you to a SL that would be outside of this range (either too tight or too wide), then it is best to either skip the trade or use a fixed SL somewhere within the 10–20% range.

<!-- block:p:p115:id=9 -->
原因很简单：止损设得过宽是极其不明智的（这会大幅拉低你的盈亏比 (RRR)），而止损设得过窄同样不可取（被扫损的风险极高）。

> *EN:* The reason for this is that it would be crazy having too wide an SL (this would lower your RRR significantly) or one that is too tight (high risk of SL being hit).

<!-- block:p:p115:id=10 -->
你应当追求的目标，是将止损放在既符合盘面逻辑、又处于日均波幅 10–20% 区间内的合理位置。

> *EN:* What you should aim for is having an SL in a place that makes logical sense and that is also within 10–20% of the daily average range.

<!-- block:image:p115:id=11:w=1458:h=964 -->
![实盘图表 · 原书第 115 页](assets/p115_img130.png)

<!-- block:h3:p116:id=12 -->
### 实战图例：利用订单流设置止损
<!-- en: EXAMPLES: Stop Loss with Order Flow -->

<!-- block:p:p116:id=13 -->
以下是更多止损设置的实战图例（均基于第二种和第三种方法）：

> *EN:* Here are some more examples of SL placement (all based on the second and third approach)

<!-- block:p:p116:id=14 -->
图例 #1：止损位置设置

> *EN:* Example #1: SL Placement

<!-- block:image:p116:id=15:w=1139:h=616 -->
![实盘图表 · 原书第 116 页](assets/p116_img131.png)

<!-- block:p:p116:id=16 -->
图例 #2：止损位置设置

> *EN:* Example #2: SL Placement

<!-- block:image:p116:id=17:w=1143:h=612 -->
![实盘图表 · 原书第 116 页](assets/p116_img132.png)

<!-- block:p:p117:id=18 -->
图例 #3：止损位置设置

> *EN:* Example #3: SL Placement

<!-- block:image:p117:id=19:w=1137:h=646 -->
![实盘图表 · 原书第 117 页](assets/p117_img133.png)

<!-- block:p:p117:id=20 -->
图例 #4：止损位置设置

> *EN:* Example #4: SL Placement

<!-- block:image:p117:id=21:w=1137:h=647 -->
![实盘图表 · 原书第 117 页](assets/p117_img134.png)

<!-- block:p:p118:id=22 -->
图例 #5：止损位置设置

> *EN:* Example #5: SL Placement

<!-- block:image:p118:id=23:w=1458:h=844 -->
![实盘图表 · 原书第 118 页](assets/p118_img135.png)

<!-- block:p:p118:id=24 -->
图例 #6：止损位置设置

> *EN:* Example #6: SL Placement

<!-- block:image:p118:id=25:w=1458:h=840 -->
![实盘图表 · 原书第 118 页](assets/p118_img136.png)

<!-- block:p:p119:id=26 -->
图例 #7：止损位置设置

> *EN:* Example #7: SL Placement

<!-- block:image:p119:id=27:w=1458:h=844 -->
![实盘图表 · 原书第 119 页](assets/p119_img137.png)

<!-- block:p:p119:id=28 -->
图例 #8：止损位置设置

> *EN:* Example #8: SL Placement

<!-- block:image:p119:id=29:w=1139:h=647 -->
![实盘图表 · 原书第 119 页](assets/p119_img138.png)
