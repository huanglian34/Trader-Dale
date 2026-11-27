---
book_id: "03-order-flow"
chapter_id: "ch-04-order-flow-basic-chart-description"
chapter_index: 4
title_cn: "订单流——基础图表详解"
title_en: "Order Flow – Basic Chart Description"
start_page: 24
end_page: 31
image_count: 9
summary_cn: "本章介绍了标准订单流（Order Flow）软件的基础图表界面与核心构成要素，重点讲解了足迹图（Footprint）中 Bid/Ask 成交分布、红绿单元格的含义以及高成交量节点（HVN）对支撑与阻力区域的指示作用。同时，文章深入剖析了净主动成交差（Delta）在趋势与盘整行情中的不同表现，并结合欧元期货实战案例说明了价格与 Delta 背离对捕捉反转时机的重要预警价值。"
takeaways_cn:
  - "足迹图（Footprint）不仅展示开盘价、最高价、最低价和收盘价，还能揭示每根K线内部主动买入（Ask）与主动卖出（Bid）的实际成交量分布。"
  - "单元格的颜色由 Ask 与 Bid 的成交量大小对比决定，但单靠红绿分布并非绝对的多空信号，在盘整行情中机构常会结合市价单与挂单来隐藏意图。"
  - "高成交量节点（HVN）代表机构交投最活跃的价位；若连续多根足迹图在同一价位出现 HVN，该位置通常会形成关键的支撑位/阻力位（S/R）区域。"
  - "净主动成交差（Delta）反映整根足迹图内主动买卖力量的净对比；当出现“阳线伴随负 Delta”或“阴线伴随正 Delta”的背离时，往往是价格即将反转跟随 Delta 方向的重要预警。"
---

# 04. 订单流——基础图表详解
###### Order Flow – Basic Chart Description · 原书第 24–31 页

> [!SUMMARY] 本章导读
> 本章介绍了标准订单流（Order Flow）软件的基础图表界面与核心构成要素，重点讲解了足迹图（Footprint）中 Bid/Ask 成交分布、红绿单元格的含义以及高成交量节点（HVN）对支撑与阻力区域的指示作用。同时，文章深入剖析了净主动成交差（Delta）在趋势与盘整行情中的不同表现，并结合欧元期货实战案例说明了价格与 Delta 背离对捕捉反转时机的重要预警价值。
>
> - 足迹图（Footprint）不仅展示开盘价、最高价、最低价和收盘价，还能揭示每根K线内部主动买入（Ask）与主动卖出（Bid）的实际成交量分布。
> - 单元格的颜色由 Ask 与 Bid 的成交量大小对比决定，但单靠红绿分布并非绝对的多空信号，在盘整行情中机构常会结合市价单与挂单来隐藏意图。
> - 高成交量节点（HVN）代表机构交投最活跃的价位；若连续多根足迹图在同一价位出现 HVN，该位置通常会形成关键的支撑位/阻力位（S/R）区域。
> - 净主动成交差（Delta）反映整根足迹图内主动买卖力量的净对比；当出现“阳线伴随负 Delta”或“阴线伴随正 Delta”的背离时，往往是价格即将反转跟随 Delta 方向的重要预警。

<!-- block:p:p024:id=0 -->
在本章中，我将介绍标准的订单流（Order Flow）软件及其主界面。你可以将这些知识套用到绝大多数常见的订单流软件上，因为它们的核心机制基本都是相通的。

> *EN:* In this chapter, I am going to describe standard Order Flow software and describe its primary interface. You can apply this to most of the common Order Flow software as the core should be the same for each of them.

<!-- block:h2:p024:id=1 -->
## 足迹图（Footprint）
<!-- en: Footprints -->

<!-- block:p:p024:id=2 -->
订单流图表显示的并不是传统K线，而是足迹图（Footprint）。

> *EN:* The Order Flow does not show standard candles, but it shows FOOTPRINTS.

<!-- block:p:p024:id=3 -->
足迹图不仅像传统K线那样展示开盘价、最高价、最低价和收盘价，还能显示这根K线内部实际成交的订单详情。

> *EN:* A footprint shows not only Open, High, Low, Close as standard candles do, but it also shows orders that got traded within that candle.

<!-- block:p:p024:id=4 -->
订单分为成交于 Bid（买盘报价 / 主动卖出成交）或 Ask（卖盘报价 / 主动买入成交）。当买方（使用市价单）开立多单时，其成交仓位会显示在足迹图的 Ask 一侧。而当卖方（使用市价单）开立空单时，其成交仓位则会显示在 Bid 一侧。

> *EN:* Orders are placed on Bid or on Ask. When a BUYER enters a Long trade (with a market order), then his position shows on the ASK side of the footprint. When a SELLER enters a Short trade (with a market order), his position shows on BID.

<!-- block:p:p024:id=5 -->
订单流图表的绘制方式如下：

> *EN:* This is how the Order Flow chart is drawn:

<!-- block:image:p024:id=6:w=1264:h=609 -->
![实盘图表 · 原书第 24 页](assets/p024_img012.png)

<!-- block:h2:p025:id=7 -->
## 绿色与红色单元格
<!-- en: Green/Red Cells -->

<!-- block:p:p025:id=8 -->
每根足迹图内部都包含绿色或红色的单元格。

> *EN:* Inside every footprint there are green or red cells.

<!-- block:p:p025:id=9 -->
当 Ask 一侧的成交数值大于 Bid 一侧时，单元格显示为绿色。

> *EN:* The cell is GREEN if the number on the Ask is larger than the number on the Bid.

<!-- block:p:p025:id=10 -->
当 Bid 一侧的成交数值大于 Ask 一侧时，则显示为红色。

> *EN:* It is RED when the Bid is larger than the Ask.

<!-- block:p:p025:id=11 -->
简单来说，这代表了买方与卖方之间的力量对比。

> *EN:* Simply put, this represents the strength of Buyers versus Sellers.

<!-- block:p:p025:id=12 -->
不过，正如你在上一章所学到的，事实并不总是这么简单，背后还有更深层的含义。但为了保持本节内容清晰易懂，我们先暂且这样理解，等之后讨论订单流交易策略时再深入探讨。

> *EN:* However, as you learned in the previous chapter, this is not always true, and there is much more to it. But for the sake of keeping this part simple, let’s leave it at that and revisit it when we talk about Order Flow strategies.

<!-- block:p:p025:id=13 -->
通常情况下（并非绝对），看涨的足迹图以绿色为主（买方力量更强），而看跌的足迹图则以红色为主（卖方力量更强）。

> *EN:* Usually (not always), the bullish footprints are primarily green (stronger Buyers) and the bearish footprints are primarily red (stronger Sellers).

<!-- block:image:p025:id=14:w=762:h=311 -->
![实盘图表 · 原书第 25 页](assets/p025_img013.png)

<!-- block:h2:p025:id=15 -->
## 高成交量节点（HVN）
<!-- en: High Volume Nodes (HVN) -->

<!-- block:p:p025:id=16 -->
在任何一根足迹图中，最重要的位置或许就是高成交量节点（HVN）。它代表成交量最集中的价位，也就是机构资金交投最活跃的区域。它带有黑色外框标记，让人一眼就能轻松识别。

> *EN:* Possibly, the most important place in any footprint is the High Volume Node. It represents the place where the heaviest volumes were traded, a place where the institutions were the most active. It is marked by a black outline, making it easily visible at first sight.

<!-- block:p:p025:id=17 -->
如果在连续两根或更多根足迹图的同一价位上出现多个高成交量节点（HVN），我专用的订单流软件就会将其标示为黄色。像这样的价位往往代表着关键的支撑位/阻力位（S/R）区域。

> *EN:* If there are more Heavy Volume Nodes at the same price, in two or more consecutive footprints, then my proprietary Order Flow software will make it in yellow. Price levels like these represent Support/Resistance zones.

<!-- block:image:p026:id=18:w=934:h=553 -->
![实盘图表 · 原书第 26 页](assets/p026_img014.png)

<!-- block:h2:p026:id=19 -->
## 净主动成交差（Delta）
<!-- en: Delta -->

<!-- block:p:p026:id=20 -->
在每根足迹图的下方（具体位置可能因你使用的软件而异），都有一个绿色或红色的数字。

> *EN:* Below each footprint (the place could vary depending on the software you use) there is a number that is either green or red.

<!-- block:p:p026:id=21 -->
当整根足迹图中成交在 Ask 一侧的总量更大时，该数值为绿色（正值）。

> *EN:* It is GREEN (positive) when more volume is executed at the Ask (in that whole footprint).

<!-- block:p:p026:id=22 -->
当整根足迹图中成交在 Bid 一侧的总量更大时，该数值为红色（负值）。

> *EN:* It is RED (negative) when more volume is executed at the Bid (in that whole footprint).

<!-- block:p:p026:id=23 -->
这本质上告诉你在这根足迹图中谁占主导——是买方还是卖方。看涨的足迹图通常具有正 Delta（绿色），而看跌的足迹图通常具有负 Delta（红色）。这一规律主要适用于趋势行情中。

> *EN:* This essentially tells you who is stronger in that footprint—Buyers or Sellers. Bullish footprints have a positive Delta (GREEN). Bearish footprints typically have a negative delta (RED). This holds true primarily in trending markets.

<!-- block:p:p026:id=24 -->
如果市场处于盘整震荡状态，你就不能过于依赖这一点。原因在于，在盘整区间内，大型机构通常会同时使用市价单和挂单来建仓。他们将这两种订单结合使用，以掩盖自己的真实意图。

> *EN:* If there is a rotation, then you cannot rely on this as much. The reason is that in a rotation, big institutions usually enter their trades both with market and pending orders. They combine these two types of orders in an effort to mask their true intentions.

<!-- block:image:p027:id=25:w=541:h=339 -->
![实盘图表 · 原书第 27 页](assets/p027_img015.png)

<!-- block:p:p027:id=26 -->
真正应该引起你高度警觉的，是出现阳线足迹图却伴随着负 Delta，或者出现阴线足迹图却伴随着正 Delta 的情况。

> *EN:* What should grab your attention is when you see a bullish footprint with a negative Delta or a bearish footprint with a positive Delta.

<!-- block:p:p027:id=27 -->
阳线足迹图搭配负 Delta 向你传递了这样一个信号：价格虽然在上涨，但卖方正在积极建立空头仓位，而且他们的力量强于买方。

> *EN:* A bullish footprint with a negative Delta tells you this: The price is rising, but Sellers are entering their Shorts and they are stronger than the Buyers.

<!-- block:p:p027:id=28 -->
阴线足迹图搭配正 Delta 向你传递的信号则是：价格虽然在下跌，但买方正在积极建立多头仓位，而且他们的力量强于卖方。

> *EN:* A bearish footprint with a positive Delta tells you this: The price is falling, but Buyers are entering their Longs and they are stronger than the sellers.

<!-- block:p:p027:id=29 -->
这两种情况都发出了价格可能反转的预警信号（价格往往会反转以跟随 Delta 的方向）。

> *EN:* Both those scenarios represent a warning that a price reversal might happen (price reverses to follow Delta).

<!-- block:h3:p027:id=30 -->
### 实战案例：价格与净主动成交差（Delta）背离
<!-- en: EXAMPLE: Price and Delta Divergence -->

<!-- block:p:p027:id=31 -->
下面我举一个几天前我在欧元期货（EUR Futures）上做的一笔交易为例：

> *EN:* Let me give you an example of a trade I had a couple of days ago on EUR Futures:

<!-- block:p:p027:id=32 -->
1. 我利用成交量分布（Volume Profile）在 EUR/USD 上识别出了一个强阻力位。大约一周前，我就在我的网站上公开发布了这个阻力位。

> *EN:* 1. I had identified a strong level of Resistance on the EUR/USD using Volume Profile. I published this Resistance level a week ago publicly on my website.

<!-- block:p:p027:id=33 -->
2. 我耐心地等了将近一周，直到价格终于触及这个阻力位。

> *EN:* 2. I waited almost a week until the price reached this Resistance.

<!-- block:p:p028:id=34 -->
3. 当价格到达该位置时，全天正处于一轮强势上涨趋势中。如果逆着这股强上升趋势直接在该阻力位做空，风险会非常大。因此，我借助订单流软件，精准捕捉卖方何时开始在该位置附近进场阻力位。

> *EN:* 3. When it did, there was a strong uptrend the whole day. It would be risky to enter a Short trade from Resistance against this strong uptrend. For this reason, I used my Order Flow software to identify precisely when Sellers started showing up around this Resistance.

<!-- block:p:p028:id=35 -->
4. 在订单流图表中，我观察的是 6E 12-20 合约，即欧元期货。它与我实际下单交易的 EUR/USD（外汇）品种保持 100% 相关性。我之所以看期货图表，是因为我需要分别查看买盘报价与卖盘报价 (Bid x Ask) 的成交量以及净主动成交差 (Delta)（这些在外汇市场上是看不到的）。

> *EN:* 4. In the Order Flow, I looked at 6E 12-20 instrument, which is EUR futures. It 100% correlates with EUR/USD (Forex), where I place my trades. The reason I looked at Futures was that I needed to see the separate Bid x Ask volumes and Delta (which Forex does not show).

<!-- block:p:p028:id=36 -->
5. 当价格到达这个基于成交量的阻力位时，价格与净主动成交差 (Delta) 之间出现了显著背离——价格在上涨，但 Delta 却在下降！这意味着尽管价格还在走高，但强大且主动（激进）的卖方正不断大量涌入！这是我最喜欢的交易确认信号之一，于是我果断进场做空。

> *EN:* 5. When the price reached the volume-based Resistance, there was a significant divergence between price and Delta. Price was rising, but Delta was falling! This meant that even though the price was going up, strong and aggressive Sellers were jumping in more and more! This is one of my favorite trade confirmations, so I jumped in the Short trade.

<!-- block:p:p028:id=37 -->
6. 我相当轻松地拿下了 10 点 (pip) 的止盈目标。当时我不想在这笔交易里贪图更多利润，因为当时欧元正处于强势上涨趋势中。在强势上涨趋势中逆势做空风险较高，因此见好就收、小赚离场才是上策。

> *EN:* 6. I took a 10 pip Take Profit quite easily. I didn’t want to try to take more out of this because the EUR was in a strong uptrend. Trading Shorts against a strong uptrend is risky, so it was better to take a smaller profit and quit the trade.

<!-- block:p:p028:id=38 -->
以下是我进场做空时看到的盘面情况（价格上涨，Delta 为负值）。

> *EN:* This is what I saw when I entered the short trade (price rising, Delta negative).

<!-- block:p:p028:id=39 -->
* 顺便一提，这张图展示的是总成交量模式的足迹图 (Footprint)（即买盘报价 Bid 与卖盘报价 Ask 成交量之和）。

> *EN:* * BTW. This picture shows footprints with Total Volumes (sum of Bid + Ask).

<!-- block:image:p028:id=40:w=966:h=554 -->
![实盘图表 · 原书第 28 页](assets/p028_img016.png)

<!-- block:p:p029:id=41 -->
随后的市场反应如下：

> *EN:* This was the reaction:

<!-- block:image:p029:id=42:w=965:h=546 -->
![实盘图表 · 原书第 29 页](assets/p029_img017.jpg)

<!-- block:p:p029:id=43 -->
关于这笔交易其实还有一些细节，为了保持简洁，这里就不展开细说了。

> *EN:* There was a bit more to this trade, which I will not mention here for the sake of simplicity.

<!-- block:p:p029:id=44 -->
我希望你重点关注的是价格上涨与 Delta 下降之间的背离。正是这一信号提前预示了价格的反转。

> *EN:* What I want you to focus on is the divergence between rising prices and falling Delta. That was what predicted the turning of the price.

<!-- block:p:p029:id=45 -->
如果你想观看这笔交易的完整过程以及实盘实时走势，可以查看我录制的全程交易视频。视频就在我的网站上，你可以使用本书开头提供给你的链接和密码进行观看。祝观看愉快！

> *EN:* If you would like to see the whole trade and how it went in real-time, then you can watch the video where I recorded it all. It is on my website, and you can access it using the link and password I gave you at the beginning of this book. Enjoy!

<!-- block:h2:p029:id=46 -->
## 足迹图 (Footprint) 汇总面板
<!-- en: Footprint Summary -->

<!-- block:p:p029:id=47 -->
订单流图表底部的面板显示了每根足迹图 (Footprint) 的汇总数据。

> *EN:* The panel at the bottom of the Order Flow chart shows a summary of each footprint.

<!-- block:p:p029:id=48 -->
你可以按自己的需求进行设置，只显示你交易策略所需的信息。

> *EN:* You can set it in any way you want to show only the information you need for your strategy.

<!-- block:p:p029:id=49 -->
最好不要在那里堆砌太多汇总信息，只需专注于最核心的数据即可。

> *EN:* It is best not to have too much summary info there and solely focus on the most important things.

<!-- block:p:p029:id=50 -->
下面这张图展示了完整的汇总面板：

> *EN:* Here is a picture that shows the whole summary panel:

<!-- block:image:p030:id=51:w=986:h=537 -->
![实盘图表 · 原书第 30 页](assets/p030_img018.png)

<!-- block:p:p030:id=52 -->
这种面板在许多订单流软件中都相当常见。软件开发者喜欢炫耀它能显示多少有用的数据。但事实是，你并不需要所有这些功能，因为它们反而会分散你对更关键要素的注意力。我个人只使用净主动成交差 (Delta)、累积 Delta (CD) 和成交量 (Volume)。这能让我一目了然地掌握以下核心概览信息：

> *EN:* Such a panel is quite standard for much Order Flow software. Developers like to boast of how many useful things it shows. The truth is you won’t need all those features as they distract from the more critical aspects. I personally only use Delta, Cumulative Delta, and Volume. It gives me this quick overview info:

<!-- block:p:p030:id=53 -->
净主动成交差 (Delta)：显示买方还是卖方力量更强。

> *EN:* Delta: Shows whether there were stronger Buyers or Sellers.

<!-- block:p:p030:id=54 -->
累积 Delta (CD)：显示全天 Delta 的累计变化。

> *EN:* Cumulative Delta: Shows Delta changes throughout the whole day.

<!-- block:p:p030:id=55 -->
成交量 (Volume)：显示每根足迹图 (Footprint) 的累计成交量。

> *EN:* Volume: Shows the accumulative volume of each footprint.

<!-- block:p:p030:id=56 -->
下方截图展示了我的汇总面板设置：

> *EN:* The screenshot below shows my summary settings:

<!-- block:image:p030:id=57:w=1198:h=533 -->
![实盘图表 · 原书第 30 页](assets/p030_img019.png)

<!-- block:h2:p031:id=58 -->
## 成交量分布
<!-- en: Volume Profile -->

<!-- block:p:p031:id=59 -->
我使用的订单流软件自带成交量分布功能。它是一个日内成交量分布，能够显示全天的成交量分布情况。

> *EN:* My Order Flow software has its own Volume Profile. It is a Daily Volume Profile that shows the volume distribution throughout the whole day.

<!-- block:p:p031:id=60 -->
这是一个非常重要的功能，因为它能帮你把握整体大局，这在使用订单流进行交易时至关重要！

> *EN:* This is a significant feature because it shows you the bigger picture, which is critical when trading with Order Flow!

<!-- block:p:p031:id=61 -->
成交量分布上的蓝绿色代表在卖盘报价 (Ask) 上主动买入成交的订单，红色代表在买盘报价 (Bid) 上主动卖出成交的订单。

> *EN:* The BLUEISH/GREEN color on the Volume Profile represents orders traded on the Ask, and the RED color represents orders traded on the Bid.

<!-- block:p:p031:id=62 -->
将成交量分布与订单流结合使用，是我最喜欢的日内交易方法。在本书后面的内容中，我会对此做进一步详细介绍。

> *EN:* Combining Volume Profile with Order Flow is my favorite intraday trading approach. I will talk more about it later in this book.

<!-- block:image:p031:id=63:w=1458:h=826 -->
![实盘图表 · 原书第 31 页](assets/p031_img020.png)
