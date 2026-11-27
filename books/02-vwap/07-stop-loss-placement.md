---
book_id: "02-vwap"
chapter_id: "ch-07-stop-loss-placement"
chapter_index: 7
title_cn: "止损位设置"
title_en: "Stop Loss placement"
start_page: 95
end_page: 104
image_count: 9
summary_cn: "本章系统阐述了交易中设置止损位的核心原则：始终将止损置于代表支撑位或阻力位（S/R）的“屏障”后方，以在趋势可能反转时保护交易。重点讲解了如何结合价格行为（波段转折点与关键高低点）、成交量加权平均价（VWAP）及其标准差带、锚定 VWAP（AVWAP）进行动态移动止损，并引出利用成交量分布（Volume Profile）高成交量区域构筑止损防线的思路。"
takeaways_cn:
  - "止损设置铁律：始终将止损放在支撑位或阻力位（S/R）构成的“屏障”后方，一旦屏障被突破即果断离场。"
  - "基于价格行为设止损：在 VWAP 轮动或 VWAP 趋势形态中，可将止损置于最近的波段转折点或前高/前低之外。"
  - "基于 VWAP 设动态止损：利用锚定在关键波段高低点的 VWAP（AVWAP）作为移动止损屏障，当价格大幅脱离后，切换至周线 VWAP 及其标准差带逐级跟踪止损。"
  - "止损触发的信号意义：当空单价格向上突破在下跌起点锚定的 VWAP 时，说明抛压已消退，应立即停止持仓。"
---

# 07. 止损位设置
###### Stop Loss placement · 原书第 95–104 页

> [!SUMMARY] 本章导读
> 本章系统阐述了交易中设置止损位的核心原则：始终将止损置于代表支撑位或阻力位（S/R）的“屏障”后方，以在趋势可能反转时保护交易。重点讲解了如何结合价格行为（波段转折点与关键高低点）、成交量加权平均价（VWAP）及其标准差带、锚定 VWAP（AVWAP）进行动态移动止损，并引出利用成交量分布（Volume Profile）高成交量区域构筑止损防线的思路。
>
> - 止损设置铁律：始终将止损放在支撑位或阻力位（S/R）构成的“屏障”后方，一旦屏障被突破即果断离场。
> - 基于价格行为设止损：在 VWAP 轮动或 VWAP 趋势形态中，可将止损置于最近的波段转折点或前高/前低之外。
> - 基于 VWAP 设动态止损：利用锚定在关键波段高低点的 VWAP（AVWAP）作为移动止损屏障，当价格大幅脱离后，切换至周线 VWAP 及其标准差带逐级跟踪止损。
> - 止损触发的信号意义：当空单价格向上突破在下跌起点锚定的 VWAP 时，说明抛压已消退，应立即停止持仓。

<!-- block:p:p095:id=0 -->
设置止损时要牢记的核心原则是：始终将止损置于“屏障”后方，即支撑位或阻力位（S/R）区域之后。这道屏障可以通过价格行为（Price Action）、成交量加权平均价（VWAP）或成交量分布（Volume Profile）分析来识别。

> *EN:* The key rule to remember when setting your Stop Loss is to always position it BEHIND a barrier, which is represented by a Support or Resistance zone. This barrier can be identified through Price Action, VWAP, or Volume Profile analysis.

<!-- block:p:p095:id=1 -->
将止损放在屏障后方是为了保护交易安全。所谓屏障，是指价格不应突破或跌破的关键区域。一旦价格越过这道屏障，往往意味着趋势正在发生改变。你可以把这道屏障视为交易的安全网；如果它被突破，明智的做法是果断离场，因为一旦屏障失守，价格接下来会走向何方就难以预料了。

> *EN:* The reason for putting your Stop Loss behind a barrier is to keep your trade safe. A barrier is a zone that the price should not cross. If the price goes past it, it could mean the trend is changing. Think of the barrier as a safety net for your trade. If it gets crossed, it's a good idea to exit your trade because once it's crossed, we don't know where the price might go next.

<!-- block:h2:p096:id=2 -->
## 基于价格行为的止损位设置
<!-- en: Price Action based Stop Loss placement -->

<!-- block:p:p096:id=3 -->
当使用价格行为来设置止损时，合乎逻辑的选择是将其放在波段转折点或重要的高点/低点处。这样做之所以合理，是因为这些点位在过去曾起过关键作用，价格正是在那里改变了方向。其背后的假设是，这些价位在未来仍将保持重要意义；理想情况下，只要趋势得以延续，价格就不应该再度触及这些位置。

> *EN:* When you set your Stop Loss using Price Action, a logical choice is to place it at a swing point or a significant high/low. This makes sense because those points were crucial in the past, and the price changed direction there. The assumption is that these levels will continue to be important in the future, and ideally, the price shouldn't reach them if the trend is to continue.

<!-- block:p:p096:id=4 -->
示例 #1：基于价格行为的止损位设置下图展示了一个 VWAP 轮动（VWAP Rotation）交易形态，以及价格对 VWAP 一倍标准差带（1st VWAP Deviation）的有效反应。这笔交易的止损应当设置在最近的波段转折点上方。

> *EN:* Example #1: Price Action Stop Loss placement The picture below shows a VWAP Rotation setup and a successful reaction to the 1st VWAP deviation. Stop Loss for this trade should be placed above the nearest swing point.

<!-- block:image:p096:id=5:w=1406:h=744 -->
![实盘图表 · 原书第 96 页](assets/p096_img079.png)

<!-- block:p:p097:id=6 -->
示例 #2：基于价格行为的止损位设置下图展示了多笔可行的做空交易机会——它们均基于 VWAP 趋势（VWAP Trend）交易形态。在每一种情况下，止损都应当放在前一个高点处。

> *EN:* Example #2: Price Action Stop Loss placement The picture below shows multiple viable short trades – all based on the VWAP Trend setup. In each case, Stop Loss should go at the previous high.

<!-- block:image:p097:id=7:w=1423:h=793 -->
![实盘图表 · 原书第 97 页](assets/p097_img080.png)

<!-- block:h2:p098:id=8 -->
## 基于 VWAP 的止损位设置
<!-- en: VWAP based Stop Loss placement -->

<!-- block:p:p098:id=9 -->
VWAP 及其标准差带（Deviations）如同强有力的支撑位或阻力位（S/R）区域，可以被视作

> *EN:* VWAP and its Deviations act like strong Support or Resistance zones, which can be thought of

<!-- block:p:p098:id=10 -->
关键屏障。将止损设置在其中某一道屏障的后方，是一种非常明智的做法。

> *EN:* as barriers. It's a wise approach to place your Stop Loss behind one of these barriers.

<!-- block:p:p098:id=11 -->
示例 #1：基于 VWAP 的止损位设置下图展示了一个极佳的做多交易机会，其入场依据是价格回踩至

> *EN:* Example #1: VWAP Stop Loss placement The image below displays a good opportunity for a Long trade. This is based on a pullback to a

<!-- block:p:p098:id=12 -->
锚定在重要波段低点处的 VWAP（AVWAP）。

> *EN:* VWAP that's anchored at an important swing low.

<!-- block:p:p098:id=13 -->
尽管这条 VWAP 此前已被测试过，但它依然能提供可靠的支撑。随着价格持续上涨，这条 VWAP 也随之抬升，构成一道稳固的屏障。你可以将止损放在它的后方，并随着价格走高逐步上调止损位置。正如你所看到的，价格最终会大幅拉升至该 VWAP 上方。在这种情况下，我建议寻找其他支撑位来移动你的止损，因为此时的 VWAP距离当前价格已经过远，再把止损放在它后方会导致止损空间过大。

> *EN:* Even though this VWAP has been tested before, it still acts as a reliable support. As the price continues to rise, the VWAP also rises and serves as a solid barrier. You can place your Stop Loss behind it and adjust it higher as the price goes up. As you can observe, the price eventually moves significantly above the VWAP. In such a case, I recommend searching for other Support levels to move your Stop Loss to because the VWAP is now too far away, and having the Stop Loss behind it would be too distant.

<!-- block:image:p098:id=14:w=1403:h=729 -->
![实盘图表 · 原书第 98 页](assets/p098_img081.png)

<!-- block:p:p099:id=15 -->
示例 #2：基于 VWAP 的止损位设置下图中有两条线：一条蓝色线——锚定在重要波段低点处的 VWAP（AVWAP），以及一条黄色线——周线 VWAP（Weekly VWAP）。这条黄色线会从本周开盘起自动开始计算，图中还有两条灰色线，分别代表它的标准差带。

> *EN:* Example #2: VWAP Stop Loss placement The picture below shows two lines: a blue line - VWAP, anchored at an important swing low, and a yellow line - Weekly VWAP. The yellow line is automatically calculated from the beginning of the week, and there are also two grey lines representing its deviations.

<!-- block:p:p099:id=16 -->
为了入场交易，我会等待价格回踩至锚定在该波段转折点的 VWAP。此时，我建议将止损放在蓝色 VWAP 线下方。

> *EN:* To enter a trade, I look for a pullback to the VWAP anchored at the swing point. At this point I recommend placing Stop Loss below the blue VWAP line.

<!-- block:p:p099:id=17 -->
然而，随着价格不断攀升，最初设在 VWAP（蓝色线）下方的止损会变得距离过远。在这种情况下，最好另找一个价位来作为止损位置。

> *EN:* However, as the price keeps going up, the Stop Loss initially placed below the VWAP (blue line) becomes too far away. In this situation, it's a good idea to find another level to use as a Stop Loss.

<!-- block:p:p099:id=18 -->
此时我建议使用第一个 VWAP 及其标准差带。最初，你可以将止损放在下侧标准差带下方。当价格继续上涨时，你可以将其上移至黄色周线 VWAP 线下方。随着价格进一步走高，你还可以继续调整止损至上侧标准差带下方。最终，价格在该位置触发止损，标志着一笔成功交易的圆满离场。

> *EN:* I recommend using the first VWAP and its deviations at this point. Initially, you can place the Stop Loss below the lower deviation. When the price continues to rise, you can then move it up below the yellow Weekly VWAP line. As the price goes even higher, you can further adjust the Stop Loss below the upper deviation. Eventually, the Stop Loss at this level is hit, marking a successful trade exit.

<!-- block:image:p099:id=19:w=1409:h=741 -->
![实盘图表 · 原书第 99 页](assets/p099_img082.png)

<!-- block:p:p100:id=20 -->
示例 #2：基于 VWAP 的止损位设置下图展示了一个运用 VWAP 趋势（VWAP Trend）交易形态的做空示例。在这个例子中，价格呈下跌趋势，并跌破了下侧 VWAP 标准差带（由灰色线表示）。为了做空入场，我们等待价格反弹并从下方回测这条下侧标准差带。

> *EN:* Example #2: VWAP Stop Loss placement The picture below shows a short trade example using the VWAP Trend setup. Here, the price is trending downwards, going below a lower VWAP deviation (represented by a grey line). To enter a short trade, we wait for the price to pull back and touch this lower deviation from below.

<!-- block:p:p100:id=21 -->
一旦这一幕发生，强劲的下跌趋势便随之展开。在这波跌势的起点，我锚定了这条蓝色 VWAP 作为我设置止损的参考位。如果价格向上穿越该水平，我就不再愿意继续持有此前建立的空单。这次突破意味着抛售压力已经消退，不再有理由继续持有这笔交易。

> *EN:* Once this happens, a strong downtrend begins. At the start of this downtrend, I anchor the blue VWAP as a reference point for my Stop Loss. If the price crosses this level, I no longer want to stay in the short trade I entered earlier. This breach would signal that the selling pressure has subsided, and there's no reason to continue with the trade.

<!-- block:image:p100:id=22:w=1415:h=739 -->
![实盘图表 · 原书第 100 页](assets/p100_img083.png)

<!-- block:h2:p101:id=23 -->
## 基于成交量分布的止损位设置
<!-- en: Volume Profile based Stop Loss placement -->

<!-- block:p:p101:id=24 -->
如前所述，高成交量区域是强有力的屏障。合乎逻辑的做法是将你的将止损设置在这些屏障之后。如果该屏障被突破，通常意味着这笔交易可能不会按预期方向发展，此时最好离场。

> *EN:* As mentioned earlier, heavy volume zones are powerful barriers. It's logical to place your Stop Loss behind these barriers. If the barrier gets breached, it's usually a sign that the trade might not go as expected, and it's best to exit.

<!-- block:p:p101:id=25 -->
示例 #1：基于成交量分布设置止损下图展示了一笔基于 VWAP 趋势交易模型的做多交易。价格处于上升趋势中，随后回踩至周线 VWAP 的上方标准差带。这正是我们决定入场做多的位置。

> *EN:* Example #1: Volume Profile Stop Loss placement The image below displays a Long trade based on the VWAP Trend setup. The price is in an uptrend, and then it makes a pullback to the upper deviation of the Weekly VWAP. This is where we decide to enter the trade.

<!-- block:p:p101:id=26 -->
基于成交量的止损位设置在密集筹码区之后，该区域形成于上升趋势之中。一旦这道屏障被跌破，就表明空方已掌握主导权，此时便不再有任何充分理由继续持有多头仓位。

> *EN:* The volume-based Stop Loss is placed behind a heavy volume zone which formed within the uptrend. If this barrier is breached, it signifies that sellers have taken control, and there's no good reason to stay in a Long trade anymore.

<!-- block:image:p101:id=27:w=1418:h=802 -->
![实盘图表 · 原书第 101 页](assets/p101_img084.png)

<!-- block:p:p102:id=28 -->
示例 #2：基于成交量分布设置止损下图展示了一笔从周线 VWAP 处启动的可行做空交易。止损的理想位置应设在密集筹码区之后，该区域形成于下降趋势之中。

> *EN:* Example #2: Volume Profile Stop Loss placement The picture below shows a viable short trade starting at the Weekly VWAP. A suitable location for the Stop Loss is behind a heavy volume zone that formed during the downtrend.

<!-- block:p:p102:id=29 -->
理想的止盈位置则设在下方 VWAP 标准差带处，因为它可能会起到支撑位的作用并推动价格向上反弹。

> *EN:* A good place to take profit is at the lower VWAP deviation because it might act as Support and cause the price to move upward.

<!-- block:image:p102:id=30:w=1418:h=708 -->
![实盘图表 · 原书第 102 页](assets/p102_img085.png)

<!-- block:h2:p103:id=31 -->
## 止损设置——组合屏障
<!-- en: Stop Loss placement – combined barriers -->

<!-- block:p:p103:id=32 -->
你应当力求将止损设置在非常坚固的屏障之后。这道屏障可以是多种要素的组合，例如密集筹码区与波段高低点的结合，或是密集筹码区与 VWAP 的结合。屏障越稳固越好。

> *EN:* You should aim to place your Stop Loss behind a very strong barrier. This barrier could be a combination of elements like a heavy volume zone and a swing point or a heavy volume zone and VWAP. The stronger the barrier, the better.

<!-- block:p:p103:id=33 -->
不过，切勿将止损设得过远，因为如果你在趋势行情中移动追踪仓位而行情突然反转，你肯定不希望把所有利润都回吐掉。因此，如果附近没有极其稳固的屏障，选择一个距离更近但相对较弱的屏障也就足够了。

> *EN:* However, don't set your Stop Loss too far away because if you're trailing your trade in a trend and it reverses, you don't want to lose all your profits. So, if there isn't a super strong barrier nearby, a weaker one that's closer will suffice.

<!-- block:p:p103:id=34 -->
以下是几个此类组合屏障的实战示例：

> *EN:* Here are some examples of these combined barriers:

<!-- block:p:p103:id=35 -->
示例 #1：止损设置——组合屏障下图展示了一个 VWAP 趋势交易模型。在此情境下，价格运行在周线 VWAP 标准差带下方，随后反弹回测该标准差带，从而创造了极佳的做空机会。

> *EN:* Example #1: Stop Loss placement – combined barriers The image below shows a VWAP Trend setup. In this scenario, the price is moving below the Weekly VWAP deviation, then it pulls back to it, creating a nice opportunity for a short trade.

<!-- block:p:p103:id=36 -->
止损的理想位置应设在密集筹码区之后，同时也要位于一个小波段点之后，该波段点恰好处于这片大成交量区域的后方。

> *EN:* A suitable location for a Stop Loss is behind a heavy volume zone, and also behind a small swing point, which is positioned just after this area with heavy volumes.

<!-- block:image:p103:id=37:w=1397:h=775 -->
![实盘图表 · 原书第 103 页](assets/p103_img086.png)

<!-- block:p:p104:id=38 -->
示例 #2：止损设置——组合屏障下图展示了一个 VWAP 震荡轮动交易模型。在此处，价格运行在一个横向通道内，该通道由周线 VWAP 的上方和下方标准差带共同构成。入场做空的信号出现在价格从下方触及上方标准差带之时。

> *EN:* Example #2: Stop Loss placement – combined barriers The image below displays a VWAP Rotation setup. Here, the price is moving inside a sideways corridor formed by the upper and lower deviations of the Weekly VWAP. A signal to enter a short trade occurs when the price touches the upper deviation from below.

<!-- block:p:p104:id=39 -->
设置止损的明智位置是在密集筹码区之后。该区域起到了屏障的作用。此外，该止损位也位于一个波段点的上方——如果价格要继续向下运行，就不应该越过该波段点。

> *EN:* A smart spot to set a Stop Loss is behind a heavy volume zone. This zone acts as a barrier. Also, it is positioned above a swing point that the price should not cross if it is to continue moving downward.

<!-- block:image:p104:id=40:w=1404:h=794 -->
![实盘图表 · 原书第 104 页](assets/p104_img087.png)

<!-- block:h2:p104:id=41 -->
## 基于平均真实波幅 (ATR) 的止损
<!-- en: ATR based Stop Loss -->

<!-- block:p:p104:id=42 -->
另一种设置止损的方法是采用基于平均真实波幅 (ATR) 的固定止损法，我在前文讲解止盈设置时曾介绍过该方法。对于日内交易而言，合理的止损幅度通常约为所交易品种日均波动率的10%-20%。

> *EN:* An alternative approach to Stop Loss placement is to use a fixed Stop Loss based on the ATR method, which I previously discussed when explaining Take Profit placement. For intraday trades, a reasonable Stop Loss size is typically around 10-20% of the average daily volatility of the instrument you're trading.

<!-- block:p:p104:id=43 -->
当找不到任何其他可行参考位（无论是基于价格行为、

> *EN:* You can also apply this approach when there isn't any other viable level (based on Price Action,

<!-- block:p:p104:id=44 -->
VWAP 还是成交量分布）来放置止损时，你也可以采用这一方法。

> *EN:* VWAP, or Volume Profile) to position your Stop Loss.
