---
book_id: "01-volume-profile"
chapter_id: "ch-08-position-management"
chapter_index: 8
title_cn: "仓位管理"
title_en: "Position management"
start_page: 113
end_page: 123
image_count: 11
summary_cn: "本章系统阐述交易实战中的仓位管理方法，重点对比了基于市场波动率（如平均真实波幅 ATR）的固定止盈/止损策略与基于成交量分布（Volume Profile）关键筹码区的动态止盈/止损布局。通过多组外汇实战案例，说明了如何利用高成交量支撑/阻力区与波段高低点来科学设定离场位、规避止损过窄风险并确保合理的盈亏空间。"
takeaways_cn:
  - "固定止盈/止损法依据市场波动率（如 ATR）为每笔日内交易设定统一的点数标准，能够简化决策流程并提升执行效率。"
  - "基于成交量分布设定止盈目标（PT）时，应将目标放在交易方向前方首个重要高成交量支撑/阻力区之前几个点，避免价格提前反转而无法止盈。"
  - "若最近的成交量阻挡区域距离过近（如小于日均波动率的 10%），则潜在空间不足以覆盖风险，应直接放弃该笔交易。"
  - "基于成交量分布设定止损（SL）时，需将止损置于高成交量支撑/阻力区外侧，并优先参考成交量通常最低的波段高低点。"
  - "若最近成交量区提供的止损空间过窄（如在高波动货币对上仅 5–7 点），应改用固定止损，或退至第二近的重要成交量区域及波段极值外侧设防。"
---

# 08. 仓位管理
###### Position management · 原书第 113–123 页

> [!SUMMARY] 本章导读
> 本章系统阐述交易实战中的仓位管理方法，重点对比了基于市场波动率（如平均真实波幅 ATR）的固定止盈/止损策略与基于成交量分布（Volume Profile）关键筹码区的动态止盈/止损布局。通过多组外汇实战案例，说明了如何利用高成交量支撑/阻力区与波段高低点来科学设定离场位、规避止损过窄风险并确保合理的盈亏空间。
>
> - 固定止盈/止损法依据市场波动率（如 ATR）为每笔日内交易设定统一的点数标准，能够简化决策流程并提升执行效率。
> - 基于成交量分布设定止盈目标（PT）时，应将目标放在交易方向前方首个重要高成交量支撑/阻力区之前几个点，避免价格提前反转而无法止盈。
> - 若最近的成交量阻挡区域距离过近（如小于日均波动率的 10%），则潜在空间不足以覆盖风险，应直接放弃该笔交易。
> - 基于成交量分布设定止损（SL）时，需将止损置于高成交量支撑/阻力区外侧，并优先参考成交量通常最低的波段高低点。
> - 若最近成交量区提供的止损空间过窄（如在高波动货币对上仅 5–7 点），应改用固定止损，或退至第二近的重要成交量区域及波段极值外侧设防。

<!-- block:h2:p113:id=0 -->
## 止盈目标
<!-- en: Profit Target -->

<!-- block:p:p113:id=1 -->
确定止盈目标（Profit Target，简称 PT）的位置主要有两种方式：既可以采用固定止盈目标，也可以采用基于成交量的止盈目标。

> *EN:* There are two primary ways to determine where your Profit Target should be. It can either be a Fixed Profit Target or Volume-based Profit Target.

<!-- block:h3:p113:id=2 -->
### 固定止盈目标：
<!-- en: Fixed Profit Target: -->

<!-- block:p:p113:id=3 -->
采用这种方式时，你需要根据所交易市场的波动率来调整止盈目标。例如，你可以使用前文介绍过的平均真实波幅（ATR）来设定。这样一来，你在所有日内交易中都会使用相同的止盈点数——例如每笔交易均设定为 10 点（pip）的止盈目标。

> *EN:* This way you adapt your PT to the volatility of the market that you trade. You do it, for example, using the ATR as I showed you earlier in this book. This way you use the same Profit Target pip value for all your intraday trades – for example 10 pip PT for every trade.

<!-- block:p:p113:id=4 -->
这种方法能大幅简化你的交易执行和决策流程，因为你无需在每一笔交易中都反复斟酌如何设定止盈目标。

> *EN:* This method makes your trading and your decision making the process easier because you don't need to think about your PT setting in every single trade.

<!-- block:h3:p113:id=5 -->
### 基于成交量的止盈目标：
<!-- en: Volume-based Profit Target: -->

<!-- block:p:p113:id=6 -->
在这种方式下，每笔交易的止盈目标各不相同。你需要借助成交量分布（Volume Profile）来确定具体位置。其背后的逻辑在于，高成交量区域本身就是强力的支撑位/阻力位（S/R）。正因如此，你需要将止盈目标设在这类支撑位/阻力位之前，因为价格很可能会在触及该 S/R 区域时发生反转，从而导致你的止盈目标无法成交。

> *EN:* In this case, your Profit Target is different for each trade. You determine it by using the Volume Profile. The logic behind this is that heavy volume zones are strong support/resistances. For that reason, you want to place your Profit Target in front of such support/resistance, because there is a risk that the price will turn at the S/R zone and your Profit Target won’t get reached.

<!-- block:p:p113:id=7 -->
请看几天前我做的一笔多单交易实例：

> *EN:* Have a look at an example of a long trade that I took a few days back:

<!-- block:image:p114:id=8:w=1024:h=607 -->
![实盘图表 · 原书第 114 页](assets/p114_img088.png)

<!-- block:p:p114:id=9 -->
从图中可以看到，基于成交量形成的阻力位（1.1934 附近）如何将价格重新打压回抛售走势。这笔交易最理想的平仓离场位置就在 1.1930–1.1934 一带。

> *EN:* In the picture, you can see how the volume-based resistance (around 1.1934) turned the price back into a selling activity. The ideal place to quit this trade was around 1.1930-1.1934.

<!-- block:p:p114:id=10 -->
下面再看一个例子，以便更清晰地理解：

> *EN:* Here is another example to make it more clear:

<!-- block:image:p114:id=11:w=1025:h=606 -->
![实盘图表 · 原书第 114 页](assets/p114_img089.png)

<!-- block:p:p115:id=12 -->
就在我撰写这一章节的此刻，我刚刚平掉了一笔 USD/JPY 的多头仓位，这笔交易正是完全依照上述方法操作的。真是相当巧合，不是吗？请看下方的交易图示（这笔多单基于交易模型 #2：趋势形态）：

> *EN:* Right now, as I am writing about this topic, I have just quit a long position on the USD/JPY which was based exactly on this approach. Pretty nice coincidence, don’t you think? Have a look at the trade below (my long trade was based on the Setup #2: Trend setup):

<!-- block:image:p115:id=13:w=1126:h=669 -->
![实盘图表 · 原书第 115 页](assets/p115_img090.png)

<!-- block:p:p115:id=14 -->
设定基于成交量的止盈目标时，通用法则是将止盈点位放在交易方向前方遇到的第一个重要成交量区域之前几个点（pips）的位置。如果最近的筹码密集区距离过近（比如不足日均波动率的 10%），那就放弃这笔交易。否则你的止盈空间会显得过于局促，交易的潜在收益根本不足以覆盖所承担的风险。

> *EN:* The general rule for the Volume-based Profit Target is to place the PT a few pips before the first significant volume area that stands in the way of your trade. If the closest area is too close (let’s say that less than 10 % of average daily volatility), then don’t take the trade. Your PT would be just too close and the potential gain from the trade wouldn’t be worth the risk.

<!-- block:h2:p115:id=15 -->
## 止损位设置
<!-- en: Stop-loss placement -->

<!-- block:h3:p115:id=16 -->
### 固定止损
<!-- en: Fixed Stop-loss -->

<!-- block:p:p115:id=17 -->
采用这种方式时，你需要根据所交易市场的波动率来调整止损（Stop-loss，简称 SL）。例如，你可以使用前文演示过的平均真实波幅（ATR）来确定。这样一来，你在所有日内交易中都会采用相同的固定止损幅度——例如 10 个点。

> *EN:* This way you adapt your SL to the volatility of the market that you trade. You do it, for example, using the ATR as I showed you earlier. This way, you will use the same Stop-loss for all your intraday trades – for example 10 pips.

<!-- block:p:p115:id=18 -->
这种方法能让你的交易和决策过程更加轻松，因为你不用在每一笔交易中都重新考虑止损该如何设置。

> *EN:* This method makes your trading and your decision making the process easier because you don't need to think about your SL setting in every single trade.

<!-- block:h3:p116:id=19 -->
### 基于成交量的止损
<!-- en: Volume-based Stop-loss -->

<!-- block:p:p116:id=20 -->
在这种情况下，每笔交易的止损位置各不相同。你需要通过成交量分布（Volume Profile）来确定止损位。其背后的逻辑同样是：重要成交量区域会形成强力的支撑位/阻力位。正因如此，你应该将止损放在这类支撑位/阻力位的外侧（背后），因为成交量密集区实际上能够阻挡价格触及你的止损单。这类止损的理想位置通常位于成交量往往最低的波段高低点（swing points）外侧。

> *EN:* In this case, your Stop-loss is different for each trade. You determine it by using the Volume Profile. The logic behind this is that significant volume zones are strong support/resistances. For that reason, you want to place your Stop-loss behind such support/resistance because the volume zone could actually prevent the price from reaching your SL. Good places for such SL are for example at swing points where the volumes are usually the lowest.

<!-- block:p:p116:id=21 -->
运用这种方法时，你还必须将市场波动率纳入考量。有时按此方法计算出的止损空间会过于狭窄，价格瞬间冲破止损的风险就会过高。因此，该方法并非适用于所有行情。例如，在一个日均波动率高达 150 点的外汇货币对上，如果基于成交量确定的止损仅有 5 个点，那你的交易表现恐怕很难理想；此时采用固定止损（例如 20 点）反而更契合当前市场环境。遇到这种情况时，另一种妥善的解决方案是，改用距离入场点第二近的重要成交量区域作为支撑位/阻力位，并将止损设置在它的外侧。

> *EN:* With this approach, you also need to take into consideration volatility of the market. Sometimes your SL would be too tight with this method and the risk of the price shooting past it would be too great. Because of that, using this method is not fitting in all cases. For example, if your volumebased SL would only be 5 pips on a forex pair that has daily volatility around 150 pips, you wouldn't be very successful and in such case a fixed SL of for example 20 pips would suit the situation better. In such a case a good solution would be to use for example the 2nd closest significant volume area as the support/resistance behind which you place your SL.

<!-- block:p:p116:id=22 -->
请看一个基于成交量设置止损的实例：

> *EN:* Have a look at an example of a volume-based SL:

<!-- block:image:p116:id=23:w=1027:h=609 -->
![实盘图表 · 原书第 116 页](assets/p116_img091.png)

<!-- block:p:p117:id=24 -->
在下面这个例子中，你有两种止损位置可选。方案 #1 是将止损设在重要成交量区域的边缘。不过，这样止损距离只有 7 个点，空间相当狭窄，因此你可能会更倾向于方案 #2。第二种方案将止损设在波段高点的上方，距离做空入场位有 18 个点。具体选择哪一种方案，取决于市场的波动率以及你个人的交易偏好：

> *EN:* In the next example, there are two options for you to place your SL. Option #1 is to place the SL at the place where the significant volume ends. This would, however, be only 7 pips which is quite small so that you may prefer option #2. The second option has the SL at the top of a swing point and it is 18 pips distant from the short level. Which one of those you choose should depend on the volatility of the market and your preference:

<!-- block:image:p117:id=25:w=1028:h=609 -->
![实盘图表 · 原书第 117 页](assets/p117_img092.png)

<!-- block:p:p117:id=26 -->
下一个例子展示的是我在 EUR/USD 上做的一笔波段交易。我在成交量最密集的位置建立了多头仓位（交易模型 #1：成交量累积 / 筹码吸筹形态）。我的止损设在高成交量区域的下方，同时刚好位于该波段低点处。止损距离入场点共有 78 个点，大约相当于日均波动率的 100%。

> *EN:* The next example shows a swing trade that I took on the EUR/USD. I entered my long position at the place with the heaviest volumes (Setup #1: Volume accumulation setup). My SL was below the heavy volume zone and in the same time at the low of the swing point. It was 78 pips from the entry point, which was around 100 % of the average daily volatility.

<!-- block:image:p118:id=27:w=1026:h=611 -->
![实盘图表 · 原书第 118 页](assets/p118_img093.png)

<!-- block:h3:p118:id=28 -->
### 基于成交量的止损：替代止损法
<!-- en: Volume-based Stop-loss: Alternative SL approach -->

<!-- block:p:p118:id=29 -->
采用替代止损法时，当价格触及止损（SL）位时，你并不会立刻平仓，而是仅当 K 线收盘越过你的“常规止损位”时才离场。之所以这样做，是因为有时尽管你对该关键位背后的原始交易逻辑判断正确，但价格仍可能短暂刺穿你的价位。这可能是由剧烈波动、扫止损（止损挤压）引起的，或者仅仅是因为你没有给持仓留出足够的演变空间。我敢打赌这种事你遇到过很多次：你刚刚被止损扫出局，没过多久价格就彻底反转，你的这笔交易原本完全可以盈利收场。替代止损法正是为了应对这类情况。

> *EN:* With the Alternative SL approach, you don't quit your position when it hits the SL level but you exit it only when a candle CLOSES past your “normal SL“. The reason for that is that sometimes the price overshoots your level even though the original idea behind the level was right. This could be caused by strong volatility, SL hunt (SL squeeze), or because you simply didn’t give enough room for the position to develop. I bet it happened to you many times, that you took a SL and few moments after that the price completely changed direction and your trade would end up in a profit. Alternative SL approach takes care of situations like that.

<!-- block:p:p118:id=30 -->
不过，这种方法也有一个缺点。缺点在于你无法事先知道最终的实际止损位置会在哪里。

> *EN:* However, there is also a downside to this. The downside is that you don’t know in advance what your final SL is going to be.

<!-- block:p:p118:id=31 -->
从资金管理的角度来看，管理这类仓位并不容易。出于这个原因，我会设置一个“极端情景止损”（catastrophic scenario SL），其幅度为“常规止损”的 150%。一旦价格触及“极端情景止损”——我会立即平仓离场。这样一来，你至少能清楚在绝对最糟糕的情况下，这笔交易最多会让你亏损多少。

> *EN:* It is not easy to manage such positions from the money management point of view. For this reason, I use "catastrophic scenario SL" which is 150 % of the "normal SL". If the price hits “catastrophic scenario SL” – I quit the position immediately. With this, you can at least tell how much the absolute worst scenario will cost you.

<!-- block:p:p118:id=32 -->
根据我的经验，极端情景止损并不常被触发，它主要起到安全保险栓的作用。

> *EN:* In my experience, the Catastrophic SL doesn't get hit too often. It is there mostly as a safety pin.

<!-- block:p:p119:id=33 -->
下面让我用昨天刚刚平仓的一笔交易，来演示替代止损法是如何运作的。

> *EN:* Let me demonstrate how the Alternative SL approach works on a trade that I closed yesterday.

<!-- block:p:p119:id=34 -->
下方是 AUD/NZD 的日线图。我在图上标出了一个波段做多关键位，该价位基于成交量累积形态。“常规止损”位于 1.0659 附近——恰好在图表左侧那根 Pin Bar 影线的最低点。这是一个合理且符合逻辑的止损位置，因为它位于主要支撑区下方——即成交量簇（蓝色圆圈内）的下方，且处于低成交量区域。我入场做多后，价格走势与预期相反，触及了“常规止损位”。我想当时可能有很多人都把止损单设在那里，市场正是顺势下去扫掉这些止损单的。此后，价格终于掉头向上。

> *EN:* Below, you can see a Daily chart of AUD/NZD. I had there a long swing level which was based on Volume accumulation setup. The "normal SL" would be around 1.0659 - exactly at the low of the pin bar wick you can see on the left side of the chart. This is a good and a logical place for a SL because it is below the main support zone = below the volume cluster (in the blue circle) and in a low volume area. After I entered the long trade, the price went against me and it hit the "normal SL". I think that probably lot of people had their SL orders there and the market just went there to take them. After that, the price finally turned upwards.

<!-- block:p:p119:id=35 -->
当价格触及“常规止损位”时，我并没有平仓，因为我采用了替代止损法。只有在以下两种情况下我才会平仓：1. 某根日线 K 线收盘跌破“常规止损”线；2. 价格触及极端情景止损。这两种情况都没有发生，所以我继续持有仓位，并在第二天顺利拿下了全额止盈。

> *EN:* I didn't close my position when the price hit the "normal SL" because I used the Alternative SL approach. I would have closed my position only in two cases - 1. If a Daily candle closed below the "normal SL" line or 2. If the price hit the Catastrophic SL. Neither of these two scenarios happened so I held the position and I was able to take a full profit the next day.

<!-- block:image:p119:id=36:w=1013:h=651 -->
![实盘图表 · 原书第 119 页](assets/p119_img094.png)

<!-- block:p:p119:id=37 -->
再给你举一个例子，这次是一笔 EUR/USD 的波段交易。当时价格并没有真正尊重我设定的做空关键位，而是径直冲向了止损位。不过，日线 K 线并未收在止损位上方，价格也没有触及 150% 的极端情景止损。因此，我没有离场，而是继续持仓。最终价格反转，我成功止盈。

> *EN:* Let me give you one more example, this time of a swing trade on the EUR/USD. The price didn’t really respect a short level that I had there and went into the SL. However, the Daily candle didn’t close above the SL and it also didn’t hit the catastrophic 150 % SL. For that reason, I didn’t quit the trade and held it. Eventually, the price turned and I was able to take a profit.

<!-- block:image:p120:id=38:w=1021:h=609 -->
![实盘图表 · 原书第 120 页](assets/p120_img095.png)

<!-- block:p:p120:id=39 -->
*在波段交易中，我更倾向于使用替代止损法，并且配合日线 K 线来执行。我不会将替代止损法用于日内交易。

> *EN:* *I prefer to use the Alternative SL approach in my swing trading and I use it with daily candles. I don’t apply the Alternative SL method to my intraday trades.

<!-- block:h2:p120:id=40 -->
## 止损管理
<!-- en: Stop-loss management -->

<!-- block:p:p120:id=41 -->
止损管理是指通过移动止损单（SL）来管理潜在亏损。我将止损管理方法分为三种：

> *EN:* Stop-loss management is when you manage your potential losses by moving the SL order. I distinguish three SL management approaches:

<!-- block:li:p120:id=42 -->
- 激进型方案：交易过程中不移动初始止损。例如，如果你设置了 12点（pips）的止损，那么无论发生什么都不要移动它。这笔交易只会有两种结果：全额止损（SL），或者全额止盈（PT）。
  > *EN:* Aggressive approach: You trade without moving your initial SL. If you used for example 12 pips SL then don’t move it no matter what happens. There are only two outcomes of the trade: full SL or full PT.

<!-- block:p:p120:id=43 -->
尽管这种做法看似过于简单，但实际上非常有效。

> *EN:* Even though this approach may seem too simple to work, it is in fact, pretty effective.

<!-- block:p:p120:id=44 -->
不过，有时也会出现这种情况：价格在距离止盈目标（Profit Target）仅有一步之遥时突然反转，随后一路打掉全额止损。遗憾的是，这种方法无法应对这类情况。

> *EN:* However, sometimes there are cases when the position turns just a tiny bit before the Profit Target and then runs into a full SL. Unfortunately, this approach doesn't deal with such cases.

<!-- block:p:p121:id=45 -->
我个人在交易亚洲盘时段时会采用这种方案（因为那时我在睡觉，无法手动管理仓位）。

> *EN:* I personally use this approach when I trade the Asian session (because I am asleep and unable to manage my positions manually).

<!-- block:li:p121:id=46 -->
- 中性方案：当价格推进至止盈目标的 70%-80% 时，你将止损移动至反应起点（即价格实际发生反转的位置）。
  > *EN:* Neutral approach: you move your SL to the reaction point (the place where the price actually turned) when the price makes it to 70-80 % of your Profit Target.

<!-- block:p:p121:id=47 -->
以 10 点（pip）的止盈目标为例，具体情况如下所示：

> *EN:* With 10 pip Profit Target, the situation would look like this:

<!-- block:image:p121:id=48:w=984:h=610 -->
![实盘图表 · 原书第 121 页](assets/p121_img096.png)

<!-- block:p:p121:id=49 -->
这样做可以避免价格仅差几个点就触及止盈目标、随后却掉头打掉全额止损的局面。通常来说，当价格已经走出了 70%-80% 的空间时，你基本可以确定这正是市场对你所选关键位的真实反应。如果价格在走出 70%-80% 的行情后又退回到反应起点，最好直接平仓离场，因为该有的价格反应已经发生过了，只是力度不如你期望的那样强劲。

> *EN:* This way, you can prevent the scenario when you miss your Profit Target by few pips and then the price turns and hits your full Stop-loss. Usually, when the price has made the 7080 % move you can be pretty sure that this was the actual reaction to your level. If the price returns back to the reaction point after the 70-80 % move, it is best to quit the trade because the reaction was already there, only not as strong as you would like.

<!-- block:p:p121:id=50 -->
*我在交易欧洲盘和美国盘时段时，更倾向于采用这种方案。

> *EN:* *I prefer this approach when I trade the EU and the US trading sessions.

<!-- block:li:p121:id=51 -->
- 保守型方案：当价格推进至止盈目标的 70%-80% 时，将止损移动至你的入场价位（盈亏平衡点），从而确保这笔交易不会以亏损收场。
  > *EN:* Conservative approach: When the price makes 70-80 % of your Profit Target move your SL to your entry point (Break-even point) so the trade can’t end up as a loss.

<!-- block:p:p121:id=52 -->
以 10 点（pip）的止盈目标为例，具体情况如下所示：

> *EN:* With 10 pip Profit Target, the situation would look like this:

<!-- block:image:p122:id=53:w=976:h=604 -->
![实盘图表 · 原书第 122 页](assets/p122_img097.png)

<!-- block:p:p122:id=54 -->
我并不喜欢这种做法。原因在于，价格在出现第一波冲动反应后，重新回踩入场位是非常常见的现象。然而，真正的主波段行情有时恰恰是在回踩入场点之后才展开。这样一来，许多原本具备盈利潜力的仓位就会过早平仓出局。

> *EN:* I am not a fan of this approach. The reason is that it is quite usual for the price to return back to the entry level after the first impulsive reaction. The main reaction, however, sometimes happens only after a pullback to the entry point. This way lot of potentially profitable positions would end up too soon.

<!-- block:p:p122:id=55 -->
许多人之所以偏爱这种做法，是因为将仓位设在保本位（Break-even）会让他们觉得安全。在这种情况下，意味着他们要么盈利，要么不亏钱离场。但在实战交易中，这类交易者往往会提前平掉大量最终本可以获利了结的交易。

> *EN:* The reason why a lot of people like this approach is that they feel safe when they secure the position at Break-even. In such case, it means that they can either win or quit without a loss. In real trading though, such people quit a lot of trades that would eventually end up as winners.

<!-- block:h3:p122:id=56 -->
### 提前离场
<!-- en: Quitting the position earlier -->

<!-- block:p:p122:id=57 -->
我前面提到的三种止损管理方法都可以套用这条规则。其核心思路是，当你发现价格在关键位没有反应，且价格在浮亏区间内长时间盘整（多单位于入场位下方，或空单位于入场位上方）却始终没有出现任何明显的拒绝反应时，尽量争取在保本位平仓离场。例如下面这种情况：

> *EN:* You can apply this rule in all three Stop-loss management approaches I mentioned. The idea is to quit the position at the Break-even point when you see no reaction to the level and when the price makes a long rotation in red numbers (below your long entry or above your short entry) without any significant rejection. In such case, you try to get out ideally at Break-even. For example like this:

<!-- block:image:p123:id=58:w=480:h=281 -->
![实盘图表 · 原书第 123 页](assets/p123_img098.png)

<!-- block:p:p123:id=59 -->
在我看来，提前离场的最佳位置恰恰就是入场价位（即保本位），因为该价位通常本身就起到支撑位 / 阻力位区域的作用。

> *EN:* In my opinion, the best place to quit your position early is exactly at the entry level (at Breakeven) because the level usually works as a support/resistance zone.

<!-- block:p:p123:id=60 -->
如果价格并未尊重该关键位、直接越过它，且该价位开始起到阻力区（做空时）或支撑区（做多时）的作用，那么最好在保本位（BE）离场并寻找下一个交易机会。务必精准地在保本位（BE）离场。通常情况下，价格对基于成交量的关键位的反应都非常精准，因此心存贪念而不在保本位（BE）平仓，只会让你白白错失从一笔糟糕交易中脱身的机会。

> *EN:* If the price doesn‘t respect the level, goes past it and the level starts to work as a resistance zone (when you are short) or as a support (when you are long), then it is a good idea to get out at BE and look for the next setup. It is essential to get out exactly at BE. Usually, the reactions to the volume-based levels are really precise so being greedy and not quitting the trade at BE would just cause you to lose an opportunity to get out of a bad trade.

<!-- block:p:p123:id=61 -->
此外，根据我的经验，这种（在保本位离场的）机会往往不会持续太久。事实上，它们通常只会持续几秒钟或几分钟。正因如此，最好不要试图手动平仓，而是将止盈挂单移动至保本位（BE）水平，让系统自动触发成交。

> *EN:* Also, such opportunities (to get out at BE), in my experience, don't last long. In fact, they usually take only a few seconds or minutes. For this reason, it is best not to try to quit the position manually, but to move your Profit Target order at the BE level so it gets triggered automatically.

<!-- block:p:p123:id=62 -->
是否采用这种方式管理仓位完全取决于你自己，这并非强制要求。这倒不是一个坏方法，但有时对持仓保持耐心，比动不动就想在入场后每两笔交易中就提前平掉一笔更划算。我个人也曾使用这种方法几年，但后来我决定简化自己的交易流程。于是，我不再在保本位（BE）提前离场，绝大多数情况下，我都会无论发生什么都一直持仓到底。

> *EN:* Whether you will manage your positions this way or not is optional and solely up to you. It is not a bad method but sometimes being patient with your position pays off more than trying to get out of every second trade you enter. I was personally using this method few years but then I decided I would simplify my trading. So, I stopped getting out of trades at BE and in most cases, I hold my positions until the end no matter what happens.
