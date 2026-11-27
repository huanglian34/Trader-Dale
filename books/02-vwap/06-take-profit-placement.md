---
book_id: "02-vwap"
chapter_id: "ch-06-take-profit-placement"
chapter_index: 6
title_cn: "止盈位设置"
title_en: "Take Profit placement"
start_page: 86
end_page: 95
image_count: 9
summary_cn: "本章阐述了交易中设置止盈位的核心原则：始终在价格触及可能阻挡行情并引发反转的重要支撑位或阻力位之前提前平仓离场。文中首先通过实例讲解了如何利用价格行为中“支撑与阻力互换”的关键区域确定止盈位置；随后进一步演示了如何借助 VWAP 线、VWAP 一倍标准差带以及锚定在关键趋势起点或波段高低点的锚定 VWAP (AVWAP) 来精准规划多空交易的出场点。"
takeaways_cn:
  - "止盈核心原则：无论采用价格行为、VWAP 还是成交量分布交易，都应在价格到达强支撑位或阻力位前几个点（pips）提前平仓，避免反转吞噬利润。"
  - "价格行为止盈法：在 VWAP 趋势形态或轮动形态中，前期支撑位转化而成的阻力位（多单出场）以及前期阻力位被突破后转化而成的支撑位（空单出场）均为理想止盈点。"
  - "VWAP 与标准差带止盈：当采用 VWAP 轮动形态入场（如价格从下方测试 VWAP 一倍标准差带）时，主 VWAP 线往往是最佳止盈目标。"
  - "锚定 VWAP (AVWAP) 止盈：结合不同波段高低点或强势趋势起点绘制的 AVWAP 可互为入场与出场依据，价格触及对侧关键 AVWAP 支撑位或阻力位时应及时平仓。"
  - "保持图表简洁：切勿在图表上绘制过多 VWAP 和 AVWAP，否则过多的潜在障碍位会造成心理干扰，导致过早平仓。"
---

# 06. 止盈位设置
###### Take Profit placement · 原书第 86–95 页

> [!SUMMARY] 本章导读
> 本章阐述了交易中设置止盈位的核心原则：始终在价格触及可能阻挡行情并引发反转的重要支撑位或阻力位之前提前平仓离场。文中首先通过实例讲解了如何利用价格行为中“支撑与阻力互换”的关键区域确定止盈位置；随后进一步演示了如何借助 VWAP 线、VWAP 一倍标准差带以及锚定在关键趋势起点或波段高低点的锚定 VWAP (AVWAP) 来精准规划多空交易的出场点。
>
> - 止盈核心原则：无论采用价格行为、VWAP 还是成交量分布交易，都应在价格到达强支撑位或阻力位前几个点（pips）提前平仓，避免反转吞噬利润。
> - 价格行为止盈法：在 VWAP 趋势形态或轮动形态中，前期支撑位转化而成的阻力位（多单出场）以及前期阻力位被突破后转化而成的支撑位（空单出场）均为理想止盈点。
> - VWAP 与标准差带止盈：当采用 VWAP 轮动形态入场（如价格从下方测试 VWAP 一倍标准差带）时，主 VWAP 线往往是最佳止盈目标。
> - 锚定 VWAP (AVWAP) 止盈：结合不同波段高低点或强势趋势起点绘制的 AVWAP 可互为入场与出场依据，价格触及对侧关键 AVWAP 支撑位或阻力位时应及时平仓。
> - 保持图表简洁：切勿在图表上绘制过多 VWAP 和 AVWAP，否则过多的潜在障碍位会造成心理干扰，导致过早平仓。

<!-- block:p:p086:id=0 -->
在交易中，有几种方法可以确定止盈（Take Profit）的设置位置，而且它们都遵循着一条基本原则。这条原则不仅适用于成交量加权平均价 (VWAP)，也同样适用于成交量分布、订单流，或是纯粹的价格行为交易。

> *EN:* There are several methods for determining where to place your Take Profit in trading, and they all share a fundamental rule that applies not only to VWAP but also to Volume Profile, Order Flow, or simple Price Action trading.

<!-- block:p:p086:id=1 -->
这条原则就是：始终在价格触及重要关口之前提前一点平仓离场，因为这些关口可能会阻止价格进一步推进。这些关口就是强支撑位或阻力位，它们可以通过价格行为、VWAP 或成交量分布分析来识别。

> *EN:* Here's the rule: Always exit your trade a bit before it reaches a significant barrier which could prevent the price moving further. These barriers are strong Support or Resistance levels identified through Price Action, VWAP, or Volume Profile analysis.

<!-- block:p:p086:id=2 -->
我之所以采用这种方法，是因为当价格接近此类关口时，存在这样一种风险：价格可能会在该支撑位或阻力位出现反应并发生反转。我更倾向于在这种潜在反转发生之前就先平仓离场。

> *EN:* I use this approach because when the price approaches such a barrier, there's a risk that it might react and reverse at that Support or Resistance. I prefer to exit my trade before this potential reversal occurs.

<!-- block:h2:p087:id=3 -->
## 基于价格行为的止盈设置
<!-- en: Price Action based Take Profit -->

<!-- block:p:p087:id=4 -->
在本书前面的章节中，我曾讲过一种价格行为交易形态，即支撑位会转化为阻力位，反之亦然。这类形态往往指向价格可能改变方向的关键位置。

> *EN:* Earlier in this book, I talked about a Price Action setup where Support can become Resistance or vice versa. These setups often point to important levels where the price might change direction.

<!-- block:p:p087:id=5 -->
现在，让我通过一个实例来说明我是如何利用这一形态来平仓止盈的。

> *EN:* Now, let me explain how I use this setup to exit my trades using an example.

<!-- block:p:p087:id=6 -->
试想一下：你目前持有一笔处于浮盈状态的多单。但突然间，你注意到价格正非常接近一个此前由价格行为支撑位转化而成的阻力位区域。你肯定不希望冒险让价格在这个阻力位掉头反转从而打掉这笔交易，对吧？因此，稳妥起见，你在到达该阻力位前几个点（pips）的位置就提前平仓离场。

> *EN:* Picture this: You're in a Long trade which is in an open profit. But suddenly, you notice that the price is getting very close to a zone where there was a Price Action Support that has turned into Resistance. You don't want to take the risk of the price turning around at this Resistance level and wiping out your trade, right? So, you exit the trade a couple of pips (just to be sure) before the Resistance.

<!-- block:p:p087:id=7 -->
示例 #1：基于价格行为的止盈设置在下图中，你可以看到价格对灰线所代表的 VWAP 一倍标准差带产生了反应。顺便提一句，这种形态被称为“VWAP 趋势形态”（VWAP Trend Setup）。一个值得考虑的理想止盈位置，正是前期支撑位如今转化为阻力位的地方。该阻力位会构成一道障碍，它可能会阻挡这笔多单继续上行，并可能导致价格向下反转。

> *EN:* Example #1: Price Action based Take Profit In the picture below, you can see the price reacting to the 1st VWAP Deviation, represented by the grey line. By the way, this setup is known as the VWAP Trend Setup. A good spot to consider taking your profit is at a point where previous Support has now become Resistance. This Resistance level can act as a barrier. It might stop the Long trade from continuing upward and could cause the price to reverse downward.

<!-- block:image:p087:id=8:w=1389:h=772 -->
![实盘图表 · 原书第 87 页](assets/p087_img070.png)

<!-- block:p:p088:id=9 -->
示例 #2：基于价格行为的止盈设置下图展示了价格从下方触及 VWAP 一倍标准差带并对其产生反应（这就是

> *EN:* Example #2: Price Action based Take Profit The picture below shows the price reacting to the 1st VWAP deviation from below (this is the

<!-- block:p:p088:id=10 -->
VWAP 轮动形态，VWAP Rotation setup）。一个理想的平仓位置，是由原有价格行为阻力位被突破后

> *EN:* VWAP Rotation setup). A good place to exit the trade is at the Support level that formed as a

<!-- block:p:p088:id=11 -->
转化形成的支撑位。

> *EN:* result of an old Price Action Resistance being breached.

<!-- block:image:p088:id=12:w=1406:h=692 -->
![实盘图表 · 原书第 88 页](assets/p088_img071.png)

<!-- block:h2:p089:id=13 -->
## 基于 VWAP 的止盈设置
<!-- en: VWAP based Take Profit -->

<!-- block:p:p089:id=14 -->
同样的理念也适用于基于 VWAP 的止盈设置。核心要义都是赶在交易触及障碍之前提前离场。在这种情况下，这道障碍就是基于 VWAP 的支撑位或阻力位。

> *EN:* The same concept applies to VWAP-based Take Profit. It's all about quitting your trade before it hits a barrier. In this case, that barrier is the VWAP-based Support or Resistance.

<!-- block:p:p089:id=15 -->
假设你当前持有一笔空单，且走势非常顺利。现在，你正在考虑在何处平仓并锁定利润。最理想的位置就是在价格抵达 VWAP 支撑位之前。

> *EN:* Let's say you're in a Short trade, and it's going well. Now, you're thinking about where to close the trade and lock in your profit. The ideal spot is before the price gets to the VWAP Support.

<!-- block:p:p089:id=16 -->
无论你使用哪种具体的 VWAP 策略来识别该支撑位都无所谓——它可以是基于波段高低点、成交量、周线 VWAP 等等。但只要你发现了某个 VWAP 支撑位，就在价格触及它之前提前几个点（pips）离场，这才是明智之举。为什么呢？

> *EN:* It doesn't matter which specific VWAP strategy you use to identify that Support – it could be based on swing points, volume, weekly VWAP, and so on. But when you spot a VWAP support, it's a smart move to exit the trade a bit early, just a few pips before the price reaches it. Why?

<!-- block:p:p089:id=17 -->
因为价格存在对该支撑位产生反应并反转的风险，这可能会毁掉你原本盈利的交易。

> *EN:* Because there's a risk that the price will react to this support, reverse, and potentially ruin your trade.

<!-- block:p:p089:id=18 -->
示例 #1：基于 VWAP 的止盈设置下图演示了 VWAP 轮动形态：价格从下方触及 VWAP 一倍标准差带并做出反应。在这种情境下，最佳的止盈位置就在VWAP 线（黄线）处。

> *EN:* Example #1: VWAP-based Take Profit The picture below illustrates the VWAP Rotation setup with the price hitting the 1st VWAP deviation from below and reacting to it. In this scenario, the best place to take your profit is at the VWAP line (yellow line).

<!-- block:image:p089:id=19:w=1399:h=679 -->
![实盘图表 · 原书第 89 页](assets/p089_img072.png)

<!-- block:p:p090:id=20 -->
示例 #2：基于 VWAP 的止盈设置下图展示了锚定在一处重要波段低点的锚定 VWAP (AVWAP)。经过一段时间后，价格回踩至该 VWAP，提供了一个绝佳的多单入场机会。

> *EN:* Example #2: VWAP-based Take Profit The picture below displays the VWAP anchored at a significant swing low. After some time, there is a pullback to this VWAP, providing a nice Long trade entry.

<!-- block:p:p090:id=21 -->
合乎逻辑的平仓位置，则由另一条锚定在关键区域——即一段强势趋势起点——的 VWAP 所决定。在这个例子中，一旦价格触及这个重要的

> *EN:* The logical trade exit is determined by the VWAP anchored at a crucial zone - the beginning of a strong trend. In this case, it was best to close the trade as soon as it reached this significant

<!-- block:p:p090:id=22 -->
VWAP 阻力位，最好立即平仓。

> *EN:* VWAP-based Resistance.

<!-- block:image:p090:id=23:w=1369:h=716 -->
![实盘图表 · 原书第 90 页](assets/p090_img073.png)

<!-- block:p:p091:id=24 -->
示例 #3：基于 VWAP 的止盈设置在这个例子中，空单的入场依据是锚定在一处重要波段高点的 VWAP。

> *EN:* Example #3: VWAP-based Take Profit In this case, the short trade entry is based on VWAP anchored at an important swing high.

<!-- block:p:p091:id=25 -->
而一个理想的平仓止盈点，则是价格遇到另一条锚定在重要波段低点处的 VWAP 的位置，该位置构成了强支撑位。

> *EN:* A good exit point for the trade is where the price encounters another VWAP anchored at a significant swing low, representing strong Support.

<!-- block:image:p091:id=26:w=1400:h=683 -->
![实盘图表 · 原书第 91 页](assets/p091_img074.png)

<!-- block:p:p091:id=27 -->
在这里我想顺便提一个小技巧。如果你开始在图表上画出所有可能的 VWAP 和锚定VWAP (AVWAP)，最终你的图表上会出现大量潜在障碍。这可能会导致你过早平仓过早离场，因为每隔几个点就会看到一道障碍，对吧？因此，我的建议是不要在图表上堆砌过多的成交量加权平均价 (VWAP) 水平。请专注于非常强势的 VWAP 水平（交易信号），以此来寻找平仓离场的潜在障碍。

> *EN:* I'd like to mention a quick tip here. If you start drawing all the possible VWAPs and anchored VWAPs on your charts, you'll end up with a lot of potential barriers. This could lead to exiting your trade prematurely because you'll see barriers every few pips, right? So, my advice is not to clutter your charts with too many VWAP levels. Focus on the very strong VWAP levels (signals) when you're looking for potential barriers to exit your trade.

<!-- block:h2:p092:id=28 -->
## 基于成交量分布的止盈设置
<!-- en: Volume Profile based Take Profit -->

<!-- block:p:p092:id=29 -->
同样，采用这种方法时，我们也是在寻找可能会阻碍当前盈利交易推进的障碍，并在价格触及该障碍之前平仓离场。在这种情景下，这一障碍由高成交量区域来体现，你可以通过成交量分布 (Volume Profile) 来识别它。

> *EN:* Once more, with this method, we're searching for a barrier that might obstruct our successful trade, and we exit the trade before the price reaches this barrier. In this scenario, the barrier is represented by a heavy volume zone, which you can identify using Volume Profile.

<!-- block:p:p092:id=30 -->
这些高成交量区域通常会构成强劲的支撑位和阻力位 (S/R)。正因如此，在价格触及该障碍前几个点提前平仓离场，是一个很好的实战习惯。

> *EN:* These heavy volume zones often serve as strong Supports and Resistances. That's why it's a good practice to exit your trade a few pips before the price reaches this barrier.

<!-- block:p:p092:id=31 -->
示例 1：基于成交量分布的止盈设置下图显示价格对周线 VWAP（黄线）做出了积极反应，随后引发了一波显著的上涨行情。这笔交易的最佳离场点，是当价格接近高成交量区域之时。该高成交量区域充当了阻力位（障碍），因此建议在价格到达该区域前几个点果断平仓。

> *EN:* Example #1: Volume Profile-based Take Profit The picture below shows the price responding positively to a weekly VWAP (yellow line), resulting in a significant upward movement. The optimal point to exit this trade is when the price approaches a heavy volume zone. This heavy-volume zone acts as a Resistance (barrier), which is why it's advisable to exit the trade a few pips before reaching it.

<!-- block:image:p092:id=32:w=1402:h=676 -->
![实盘图表 · 原书第 92 页](assets/p092_img075.png)

<!-- block:p:p093:id=33 -->
示例 2：基于成交量分布的止盈设置下图展示了价格对周线 VWAP（黄线）的成功反应。最佳的止盈位置就在价格触及第一个高成交量区域前几个点，该区域在此充当了一道障碍（支撑位）。

> *EN:* Example #2: Volume Profile-based Take Profit The image below demonstrates a successful reaction to the Weekly VWAP (yellow line). The best spot to take your profit is just a few pips before the price hits the first heavy volume zone, acting as a barrier (Support).

<!-- block:p:p093:id=34 -->
尽管这一支撑位并没有直接推动价格向上反弹，但它确实减缓了市场的动能，导致行情转入横盘震荡。在我看来，此时平仓离场比在没有明确方向的震荡区间里白白耗费数小时要明智得多。

> *EN:* Although this Support didn't exactly push the price upward, it did slow down the market's momentum, resulting in a sideways movement. In my view, it's wiser to exit the trade at this point rather than spending hours in a sideways price range with no clear direction.

<!-- block:image:p093:id=35:w=1396:h=756 -->
![实盘图表 · 原书第 93 页](assets/p093_img076.png)

<!-- block:h2:p094:id=36 -->
## 基于平均真实波幅 (ATR) 的止盈设置
<!-- en: ATR based Take Profit -->

<!-- block:p:p094:id=37 -->
如果出于某种原因，你更倾向于使用固定止盈，而不是我前面提到的那些方法，那么下面这种方法可能会很适合你。它依据的是根据你所交易品种的日均波幅来确定你的止盈位置。

> *EN:* If, for some reason, you prefer a fixed Take Profit rather than the methods I previously mentioned, you might find this approach suitable. It relies on determining your Take Profit using the average daily volatility of the instrument you are trading.

<!-- block:p:p094:id=38 -->
让我们先看一个例子。假设 EUR/USD 的日均波幅为 100 个点。

> *EN:* Let's begin with an example. Suppose EUR/USD exhibits an average daily volatility of 100 pips.

<!-- block:p:p094:id=39 -->
作为一名日内交易员，你可以将日均波幅的 10-20% 设定为你的止盈目标。在这种情况下，你的止盈空间为 10-20 个点。

> *EN:* As an intraday trader, you would aim to use 10-20% of the average daily volatility as your Take Profit. In this case, your Take Profit would range from 10-20 pips.

<!-- block:p:p094:id=40 -->
具体操作方法如下：

> *EN:* Here's how to do it:

<!-- block:p:p094:id=41 -->
使用平均真实波幅 (ATR) 指标来计算日均波幅非常简单，该指标在大多数交易平台上都可以免费直接使用。

> *EN:* Calculating the average daily volatility is a breeze using the ATR (Average True Range) indicator, which is readily available for free in most trading platforms.

<!-- block:p:p094:id=42 -->
将 ATR 的周期参数设置为较长周期（例如 200）。在日线时间周期图表上加载大约 300-500 天的数据，并记下这段时间内的 ATR 平均值。这个数值就代表了该品种的日均波幅。

> *EN:* Set the ATR for an extended period, like 200. Load approximately 300-500 days' worth of data on your charts in the daily timeframe, and note the average ATR value for this period. This value represents the average daily volatility.

<!-- block:p:p094:id=43 -->
要将该数值换算为点数（pips），只需将 ATR 数值乘以 10,000。

> *EN:* To express this value in pips, multiply the ATR number by 10,000.

<!-- block:p:p094:id=44 -->
对于日内交易，我建议将止盈设置在日均 ATR 的10-20% 左右。

> *EN:* For intraday trades, I recommend setting your Take Profit at around 10-20% of the average daily ATR.

<!-- block:image:p094:id=45:w=584:h=302 -->
![实盘图表 · 原书第 94 页](assets/p094_img077.png)

<!-- block:p:p095:id=46 -->
在下面的示例中，图表展示了 EUR/USD 的 500 根日线 K 线，ATR 指标设置为200 周期。当前的 ATR 数值约为 0.0085。要计算出 EUR/USD 以点数计的日均波幅，将该数值乘以 10,000，即可得到 85 个点。在这个例子中，你的日内止盈目标应设定在 8.5 到 17 个点的范围内。

> *EN:* In the example below, there are 500 daily candles for EUR/USD, and the ATR indicator is set to a 200-period timeframe. The ATR value is approximately 0.0085. To find the average daily volatility for EUR/USD in pips, multiply this number by 10,000, resulting in 85 pips. With this example, your intraday Take Profit values should fall within the 8.5 to 17 pip range.

<!-- block:image:p095:id=47:w=1027:h=610 -->
![实盘图表 · 原书第 95 页](assets/p095_img078.png)
