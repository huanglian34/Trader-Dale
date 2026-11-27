---
book_id: "03-order-flow"
chapter_id: "ch-08-order-flow-confirmations"
chapter_index: 8
title_cn: "订单流 —— 确认信号"
title_en: "Order Flow – Confirmations"
start_page: 79
end_page: 103
image_count: 35
summary_cn: "本章主要介绍如何利用订单流（Order Flow）作为主交易策略的辅助确认工具。确认形态不能单独作为交易策略，其核心价值在于当价格到达通过成交量分布（Volume Profile）等主策略标定的支撑位/阻力位（S/R）区域时，帮助交易者捕捉大资金（机构）开始入场反应的信号。本章围绕四大核心确认信号展开——大额限价单（Big Limit Orders）、筹码吸收（Absorption）、主动（激进）买方/卖方迹象以及累积 Delta（CD）确认，并详细讲解了首个确认形态“大额限价单”在 Bid 与 Ask 上的呈现逻辑与实战操作步骤。"
takeaways_cn:
  - "确认形态不是独立交易策略，需先通过成交量分布（Volume Profile）等主策略标定支撑位/阻力位（S/R）区域，待价格进入区域后再用订单流寻找确认信号。"
  - "支撑位和阻力位是“区域”而非“精确点位”；当行情急速逆向波动或对关键价位拿不准时，订单流确认信号可帮助决定进场或观望。"
  - "核心的四种订单流确认信号为：大额限价单（Big Limit Orders）、筹码吸收（Absorption）、主动（激进）买方/卖方迹象以及累积 Delta（CD）确认。"
  - "被动机构使用限价单在 S/R 区域等待成交：做空确认需在 Ask（卖盘报价/主动买入成交）一侧出现异常巨量，做多确认需在 Bid（买盘报价/主动卖出成交）一侧出现异常巨量，通常在 5 分钟 Bid x Ask 图表上观察。"
  - "不同交易品种和不同交易时段的“异常巨量”标准各不相同，因此应先专精一个品种再逐步拓展；此外大额限价单可能需要数分钟才逐步挂出并显现。"
---

# 08. 订单流 —— 确认信号
###### Order Flow – Confirmations · 原书第 79–103 页

> [!SUMMARY] 本章导读
> 本章主要介绍如何利用订单流（Order Flow）作为主交易策略的辅助确认工具。确认形态不能单独作为交易策略，其核心价值在于当价格到达通过成交量分布（Volume Profile）等主策略标定的支撑位/阻力位（S/R）区域时，帮助交易者捕捉大资金（机构）开始入场反应的信号。本章围绕四大核心确认信号展开——大额限价单（Big Limit Orders）、筹码吸收（Absorption）、主动（激进）买方/卖方迹象以及累积 Delta（CD）确认，并详细讲解了首个确认形态“大额限价单”在 Bid 与 Ask 上的呈现逻辑与实战操作步骤。
>
> - 确认形态不是独立交易策略，需先通过成交量分布（Volume Profile）等主策略标定支撑位/阻力位（S/R）区域，待价格进入区域后再用订单流寻找确认信号。
> - 支撑位和阻力位是“区域”而非“精确点位”；当行情急速逆向波动或对关键价位拿不准时，订单流确认信号可帮助决定进场或观望。
> - 核心的四种订单流确认信号为：大额限价单（Big Limit Orders）、筹码吸收（Absorption）、主动（激进）买方/卖方迹象以及累积 Delta（CD）确认。
> - 被动机构使用限价单在 S/R 区域等待成交：做空确认需在 Ask（卖盘报价/主动买入成交）一侧出现异常巨量，做多确认需在 Bid（买盘报价/主动卖出成交）一侧出现异常巨量，通常在 5 分钟 Bid x Ask 图表上观察。
> - 不同交易品种和不同交易时段的“异常巨量”标准各不相同，因此应先专精一个品种再逐步拓展；此外大额限价单可能需要数分钟才逐步挂出并显现。

<!-- block:p:p079:id=0 -->
确认形态并不是标准的交易形态。你不应该仅凭它们就构建自己的交易策略。它们的优势在于，当市场开始对你使用主交易形态所找到的支撑位/阻力位 (S/R) 区域做出反应时，为你提供提示。这里的主交易形态可以是基于成交量分布 (Volume Profile) 的形态，也可以是我在上一章中为你展示的某一种形态。

> *EN:* Confirmation setups are not standard trading setups. You should not base your trading strategy on them alone. Their strength lies in giving you a hint when the market is starting to react to a Support/Resistance zone you found using one of your main trading setups. That would be a setup based on Volume Profile or one of the setups I showed you in the previous chapter.

<!-- block:p:p079:id=1 -->
它的具体运作方式如下：

> *EN:* This is how it works:

<!-- block:p:p079:id=2 -->
首先，浏览图表并识别出支撑位和阻力位 (S/R) 区域。你可以通过成交量分布、订单流 (Order Flow) 主交易形态，或者使用你熟悉的其他方法来识别这些 S/R 区域。

> *EN:* First, go through the chart and identify the Support and Resistance zones. You can do this with Volume Profile, Order Flow main setups, or identify S/R zones another way you are familiar with.

<!-- block:p:p079:id=3 -->
之后，在图表上标记出这些 S/R 区域，然后耐心等待价格运行到该位置。当价格到达时，切换到订单流图表，等待确认信号出现。

> *EN:* After that, mark those S/R zones in your chart. Then wait until the price makes it there. When it does, switch to Order Flow, and wait for a confirmation.

<!-- block:p:p079:id=4 -->
需要特别注意的是，支撑位和阻力位是“区域”，而不是“精确点位”。当价格抵达这样的区域时，你要观察的是该区域内的某处是否出现确认信号。

> *EN:* It is important to note that Support and Resistance are ZONES, NOT EXACT levels. When the price reaches such a zone, you want to see a confirmation there, somewhere within that zone.

<!-- block:p:p079:id=5 -->
这样的确认信号会告诉你，大资金（机构）正在该位置开始介入并做出反应。

> *EN:* Such a confirmation tells you that the BIG guys (institutions) are starting to react there.

<!-- block:p:p079:id=6 -->
我常用的确认信号共有四种。它们能为你提供扣动扳机、进场交易的最后一把推力。

> *EN:* There are four confirmations I like to use. These can give you the final push to enter your trade.

<!-- block:p:p079:id=7 -->
当我拿不准是否该做某笔交易时，也很喜欢使用这些确认信号。例如，有时价格会非常迅速且强势地向不利于我预设交易价位的方向运行，或者该交易价位本身并不十分明确（不确定具体该画在哪里）。此外，当我的交易价位支撑/阻力力度不算特别强、不确定是否值得入场时，我也会使用确认信号。

> *EN:* I also like to use these confirmations when I am unsure whether or not to take a trade. This can be, for example, because the price moves very quickly and aggressively against my trading level or the trading level is not really clear (not clear where exactly to place it). I also use confirmations when my trading level is not particularly strong and I am not sure whether to trade it or not.

<!-- block:p:p079:id=8 -->
在所有这些情况下，订单流确认信号都能帮助你决定是果断入场，还是放弃这笔交易。

> *EN:* In all such situations, Order Flow confirmation can help you decide whether to take the trade or skip it.

<!-- block:p:p079:id=9 -->
当价格到达重要的支撑位或阻力位区域时，我会重点寻找四种确认信号。它们分别是：大额限价单 (Big Limit Orders)、筹码吸收 (Absorption)、主动（激进）买方/卖方的迹象，以及累积 Delta (CD) 上的确认信号。

> *EN:* There are four confirmations I look for when the price reaches a significant Support or Resistance zone. I look for: Big Limit Orders, Absorption, a sign of Aggressive Buyers/Sellers, and confirmation on the Cumulative Delta.

<!-- block:h2:p080:id=10 -->
## 确认形态 #1：大额限价单 (Big Limit Orders)
<!-- en: Confirmation Setup #1: Big Limit Orders -->

<!-- block:p:p080:id=11 -->
当价格到达强支撑位/阻力位区域时，你需要先看到市场产生反应的迹象。这种迹象可能是某家大型机构开始大举入场。

> *EN:* When the price reaches a strong Support/Resistance zone, you need to see a sign of a reaction first. This sign could be a BIG institution jumping into the market.

<!-- block:p:p080:id=12 -->
你希望看到的，是某个一直在该 S/R 区域附近守株待兔的大玩家（就像你一样）果断进场接单。

> *EN:* You want to see somebody big who has been waiting around the S/R zone (like you have been) to jump in the trade.

<!-- block:p:p080:id=13 -->
等待价格主动找上门来的被动交易者使用的正是限价单。他们不会用激进的市价单去追单。限价单对他们更为合适，因为这能确保他们在自己想要的价格上成交。

> *EN:* Passive traders who wait for the price to come to them use Limit orders. They don’t chase the market with aggressive Market orders. A Limit order is more suitable because they get filled for the price THEY want.

<!-- block:p:p080:id=14 -->
限价单确认策略非常简单。首先，你先识别出一个重要的 S/R 区域（例如，借助成交量分布）。然后耐心等待，观察是否有大资金在那里进场交易。

> *EN:* The Limit Confirmation Strategy is quite simple. First, you identify a significant S/R zone (for example, with Volume Profile). Then you wait and look for somebody big to jump in a trade there.

<!-- block:li:p080:id=15 -->
- 要确认阻力位区域有效，你需要看到限价卖单出现。
  > *EN:* To get a Resistance zone confirmed, you need to see a Limit Sell order appear.

<!-- block:li:p080:id=16 -->
- 要确认支撑位区域有效，你需要看到限价买单出现。
  > *EN:* To get a Support zone confirmed, you need to see a Limit Buy order appear.

<!-- block:p:p080:id=17 -->
重要提示：限价卖单显示在卖盘报价/主动买入成交 (Ask) 一侧，而限价买单显示在买盘报价/主动卖出成交 (Bid) 一侧。

> *EN:* Important: a Limit Sell shows on the Ask and a Limit Buy shows on the Bid.

<!-- block:image:p080:id=18:w=1294:h=762 -->
![实盘图表 · 原书第 80 页](assets/p080_img082.png)

<!-- block:p:p081:id=19 -->
限价单确认形态的操作步骤：

> *EN:* Steps to Limit Orders Confirmation Setup:

<!-- block:p:p081:id=20 -->
1. 使用你的主交易策略（可以是成交量分布、订单流、价格行为等）识别出一个强支撑位/阻力位 (S/R) 区域。

> *EN:* 1. Identify a strong Support/Resistance zone using your primary strategy (this could be Volume Profile, Order Flow, Price Action, etc.).

<!-- block:p:p081:id=21 -->
2. 当价格到达该区域时，打开你的订单流图表，等待大额限价单（异常巨大的成交量）出现。对于做空交易的确认，你需要在Ask 一侧看到巨大的成交数字；而对于做多交易的确认，它则需要出现在Bid 一侧。

> *EN:* 2. When the price gets to that zone, open your Order Flow and wait for a big Limit order (unusually large volumes) to appear. For a Short trade confirmation, you want to see a large number on the Ask. For a Long trade confirmation, it needs to appear on the Bid.

<!-- block:p:p081:id=22 -->
3. 我个人更倾向于在 5 分钟（5 Minute）Bid x Ask 订单流图表上寻找这类确认信号。

> *EN:* 3. I prefer to look for such confirmations on a 5 Minute Bid x Ask Order Flow chart.

<!-- block:p:p081:id=23 -->
4. 需要牢记的一个重要事实是，不同交易品种以及不同交易时段的“异常巨大成交量”标准各不相同！正因如此，刚开始交易时务必只专注于一个交易品种。只有当你彻底掌握了它的特性之后，才应该考虑再增加另一个品种。

> *EN:* 4. An important fact to remember is that unusually large volume is different for each trading instrument and each trading session! That’s why it is essential to start trading with just one trading instrument. After you have mastered it, only then should you look to add another.

<!-- block:p:p081:id=24 -->
5. 一旦识别出大额限价单，就立即进场交易。有时它并不会一次性全部显现出来，整个订单完全挂出并成交可能需要几分钟的时间。

> *EN:* 5. Enter your trade as soon as you identify the big Limit order. Sometimes it does not appear all at once, and it may take a few minutes until the whole order is placed.

<!-- block:p:p081:id=25 -->
下面是一张欧元期货（EUR Futures）5 分钟（5 Minute）图表，展示了做多交易的确认信号。如果这一幕发生在支撑区域，这就构成了立即入场做多的确认信号。

> *EN:* Below is a EUR Futures, 5 Minute chart showing a Long trade confirmation. If this occurred in a Support zone, it would be a confirmation to enter a Long trade immediately.

<!-- block:image:p081:id=26:w=1458:h=914 -->
![实盘图表 · 原书第 81 页](assets/p081_img083.png)

<!-- block:p:p082:id=27 -->
下方是一张欧元期货（EUR Futures）5 分钟图，展示了做空的确认信号。如果这种情况出现在阻力区域，这就构成了立即入场做空的确认信号。

> *EN:* Below is a EUR Futures, 5 Minute chart showing a Short trade confirmation. If this occurred in a Resistance zone, it would be a confirmation to enter a Short trade immediately.

<!-- block:image:p082:id=28:w=1074:h=664 -->
![实盘图表 · 原书第 82 页](assets/p082_img084.png)

<!-- block:p:p082:id=29 -->
下文提供了更多限价单确认信号的案例。再次强调一遍，确认信号必须出现在支撑位/阻力位（S/R）区域附近，绝不能随处乱用！我将在本书稍后向你展示如何利用成交量分布来识别支撑位/阻力位（S/R）区域。

> *EN:* More examples of the Limit order confirmation are below. To reiterate for emphasis, the confirmation must appear around a Support/Resistance zone, NOT just anywhere! I will show you how to identify S/R zones using Volume Profile later in this book.

<!-- block:h3:p083:id=30 -->
### 实战案例：大额限价单（Big Limit Orders）
<!-- en: EXAMPLES: Big Limit Orders -->

<!-- block:p:p083:id=31 -->
案例 1：大额限价单

> *EN:* Example #1: Big Limit Orders

<!-- block:image:p083:id=32:w=1073:h=601 -->
![实盘图表 · 原书第 83 页](assets/p083_img085.png)

<!-- block:p:p083:id=33 -->
案例 2：大额限价单

> *EN:* Example #2: Big Limit Orders

<!-- block:image:p083:id=34:w=1458:h=908 -->
![实盘图表 · 原书第 83 页](assets/p083_img086.png)

<!-- block:p:p084:id=35 -->
案例 3：大额限价单

> *EN:* Example #3: Big Limit Orders

<!-- block:image:p084:id=36:w=1435:h=899 -->
![实盘图表 · 原书第 84 页](assets/p084_img087.png)

<!-- block:p:p084:id=37 -->
案例 4：大额限价单

> *EN:* Example #4: Big Limit Orders

<!-- block:image:p084:id=38:w=1385:h=863 -->
![实盘图表 · 原书第 84 页](assets/p084_img088.png)

<!-- block:p:p085:id=39 -->
案例 5：大额限价单

> *EN:* Example #5: Big Limit Orders

<!-- block:image:p085:id=40:w=1458:h=876 -->
![实盘图表 · 原书第 85 页](assets/p085_img089.png)

<!-- block:p:p085:id=41 -->
案例 6：大额限价单

> *EN:* Example #6: Big Limit Orders

<!-- block:image:p085:id=42:w=1458:h=909 -->
![实盘图表 · 原书第 85 页](assets/p085_img090.png)

<!-- block:h2:p086:id=43 -->
## 确认交易策略 #2：筹码吸收（Absorption）
<!-- en: Confirmation Setup #2: Absorption -->

<!-- block:p:p086:id=44 -->
这一确认策略与限价单策略类似，只是更为简单一些。

> *EN:* This confirmation setup is similar to the Limit order setup, only a bit simpler.

<!-- block:p:p086:id=45 -->
在这种情形下，你希望在支撑位/阻力位（S/R）区域看到的确认信号，是买方或卖方将市场的所有动能全部吸收。

> *EN:* In this case, the confirmation you want to see in a Support/Resistance zone is Buyers or Sellers who absorb all the market momentum.

<!-- block:p:p086:id=46 -->
举例来说，假设卖方正使用主动（激进）的市价卖单将价格向下压低。但此时强力买方出现，吸收了所有的抛压——即全部的下跌动能。卖方卖出多少，他们就买进多少。价格不再下跌，且巨大的成交量开始显现。这些巨量同时出现在 Bid（即激进卖方的主动卖出成交）和 Ask（即激进买方的主动买入成交）两侧。

> *EN:* Imagine, for example, that Sellers are pushing the price downwards using aggressive Market Sell orders. But then strong Buyers appear, and they absorb all the selling pressure—all the selling momentum. They buy everything the Sellers are selling. The price does not drop anymore, and heavy volumes start to appear. Those heavy volumes appear on the BID (aggressive Sellers) and ASK (aggressive Buyers).

<!-- block:p:p086:id=47 -->
因此，当你在某个支撑位/阻力位（S/R）区域附近看到 Bid 和 Ask（两者同时！）出现巨额成交量时，这里极有可能正在发生筹码吸收（Absorption）。当时市场正在发生的是：抛压或买盘压力（动能）正在被完全吸收，这使得价格极有可能发生反转。这正是你想要看到的确认信号！

> *EN:* So, when you see huge volumes traded on the Bid and Ask (both!) around some S/R zone, then it is most likely the Absorption taking place. What is happening there is that the Selling or Buying pressure (momentum) is getting absorbed, making a price reversal likely. That’s the confirmation you want to see!

<!-- block:image:p086:id=48:w=1069:h=487 -->
![实盘图表 · 原书第 86 页](assets/p086_img091.png)

<!-- block:p:p086:id=49 -->
此外，很难对“异常巨大的成交量”给出一个精确的数值定义，因为它在不同的交易品种和不同的交易时段中各不相同。话虽如此，你可以采用一个简单技巧，那就是观察近期的订单流足迹图（Order Flow Footprint），确定单个价格格（cell）的平均成交量。

> *EN:* It is also hard to provide an exact definition of the term “unusually large volumes” as they are different for every trading instrument and trading session. With that said, a simple technique you can use is to look at recent Order Flow footprints and determine an average cell volume.

<!-- block:p:p086:id=50 -->
所谓“异常巨大”或“巨额”的成交量，就是远高于这一平均值的成交量。

> *EN:* An “unusually large” or “huge” volume would be volume way above this average.

<!-- block:p:p087:id=51 -->
需要牢记的一个要点是，这种巨额成交量并不会一下子全部出现。通常需要等待一段时间，你才能有把握地判断眼前涌入的成交量确实属于异常巨大（相对于平均水平而言）。

> *EN:* An important thing to keep in mind is that this large volume doesn’t appear all at once. It can take a while before you can safely tell that the volumes you see jumping in are unusually large compared to the average.

<!-- block:p:p087:id=52 -->
筹码吸收（Absorption）策略的操作步骤：

> *EN:* Steps of the Absorption Setup:

<!-- block:p:p087:id=53 -->
1. 使用你的核心交易策略识别出一个强支撑位/阻力位（S/R）区域（这可以是成交量分布策略、价格行为策略等）。

> *EN:* 1. Identify a strong Support/Resistance zone using your main strategy (this could be Volume Profile strategies, Price Action strategy, etc.).

<!-- block:p:p087:id=54 -->
2. 当价格接近该支撑位/阻力位（S/R）区域时，打开你的订单流图表，等待异常庞大的成交量同时出现在 Bid 和 Ask（两侧都要有！）上。这种筹码吸收必须出现在支撑位/阻力位（S/R）区域附近。一旦出现，该支撑位/阻力位（S/R）区域就得到了确认。

> *EN:* 2. When the price gets near that S/R zone, open your Order Flow chart and wait for unusually heavy volumes to appear on Bid and Ask (both!). The absorption needs to appear around the S/R zone. If it does, then the S/R zone is confirmed.

<!-- block:p:p087:id=55 -->
3. 一旦识别出筹码吸收（Absorption），立即入场交易。在 Bid 和 Ask 上所有的订单挂出并成交之前，可能需要等待几分钟，你才能有把握地判断市场正在吸收买盘/卖盘压力。

> *EN:* 3. Enter your trade as soon as you identify the Absorption. It may take a few minutes until all the orders on Bid and Ask are placed before you can safely tell that the market is absorbing the Buying/Selling pressure.

<!-- block:p:p087:id=56 -->
我更倾向于在 5 分钟图或 30 分钟图上寻找筹码吸收（Absorption）信号。

> *EN:* I prefer to look for the Absorption on the 5 Minute chart or on a 30 Minute chart.

<!-- block:image:p087:id=57:w=1071:h=528 -->
![实盘图表 · 原书第 87 页](assets/p087_img092.png)

<!-- block:h3:p088:id=58 -->
### 实战案例：筹码吸收（Absorption）
<!-- en: EXAMPLES: Absorption -->

<!-- block:p:p088:id=59 -->
案例 1：筹码吸收

> *EN:* Example #1: Absorption

<!-- block:image:p088:id=60:w=1074:h=608 -->
![实盘图表 · 原书第 88 页](assets/p088_img093.png)

<!-- block:p:p088:id=61 -->
案例 2：筹码吸收

> *EN:* Example #2: Absorption

<!-- block:image:p088:id=62:w=1039:h=598 -->
![实盘图表 · 原书第 88 页](assets/p088_img094.png)

<!-- block:p:p089:id=63 -->
案例 3：筹码吸收

> *EN:* Example #3: Absorption

<!-- block:image:p089:id=64:w=1458:h=904 -->
![实盘图表 · 原书第 89 页](assets/p089_img095.png)

<!-- block:p:p089:id=65 -->
案例 4：筹码吸收

> *EN:* Example #4: Absorption

<!-- block:image:p089:id=66:w=1078:h=667 -->
![实盘图表 · 原书第 89 页](assets/p089_img096.png)

<!-- block:p:p090:id=67 -->
案例 5：筹码吸收

> *EN:* Example #5: Absorption

<!-- block:image:p090:id=68:w=1458:h=863 -->
![实盘图表 · 原书第 90 页](assets/p090_img097.png)

<!-- block:p:p090:id=69 -->
案例 6：筹码吸收

> *EN:* Example #6: Absorption

<!-- block:image:p090:id=70:w=1071:h=657 -->
![实盘图表 · 原书第 90 页](assets/p090_img098.png)

<!-- block:h2:p091:id=71 -->
## 确认交易策略 #3：主动（激进）订单与净主动成交差（Delta）
<!-- en: Confirmation Setup #3: Aggressive Orders and Delta -->

<!-- block:p:p091:id=72 -->
另一种非常有效的确认信号，是当你发现主动（激进）市场参与者开始大举入场，且位置正处于强支撑位/阻力位（S/R）区域附近时。

> *EN:* A really nice confirmation is when you spot aggressive market participants joining the party around a strong Support/Resistance zone.

<!-- block:p:p091:id=73 -->
例如，想象价格一路上涨，进入一个阻力区域，随后主动（激进）卖方开始涌现。这是一个典型的迹象，表明价格极有可能发生反转向下推动。

> *EN:* For example, imagine the price moving upwards, entering a Resistance zone, and then aggressive Sellers start to appear. This is a typical indication that the price will most likely turn downwards.

<!-- block:p:p091:id=74 -->
如果价格进入阻力位区域，并且你看到买盘报价/主动卖出成交 (Bid) 一侧开始出现大额成交量，那么这就确认了主动（激进）卖方正在进场。

> *EN:* If the price enters a Resistance zone and you see big volumes starting to appear on Bid, then it is a confirmation that aggressive Sellers are jumping in.

<!-- block:p:p091:id=75 -->
如果价格进入支撑位区域，并且你看到卖盘报价/主动买入成交 (Ask) 一侧开始出现大额成交量，那么这就确认了主动（激进）买方正在进场。

> *EN:* If the price enters a Support zone and you see big volumes starting to appear on Ask, then it is confirmation that aggressive Buyers are jumping in.

<!-- block:p:p091:id=76 -->
主动（激进）买方体现在卖盘报价 (Ask) 一侧，主动（激进）卖方体现在买盘报价 (Bid) 一侧。

> *EN:* Aggressive Buyers show on Ask and aggressive Sellers show on Bid.

<!-- block:p:p091:id=77 -->
具体如下所示：

> *EN:* It looks like this:

<!-- block:image:p091:id=78:w=1209:h=566 -->
![实盘图表 · 原书第 91 页](assets/p091_img099.png)

<!-- block:p:p091:id=79 -->
这些主动（激进）买方/卖方向你表明，他们和你一样看到了这个支撑位/阻力位 (S/R)，并且也想在此交易。他们不想错过这次交易机会。为了不错失良机，他们必须使用市价单 (Market order) 入场。通过市价单，他们可以 100% 确保自己的交易订单能够成交。

> *EN:* Those aggressive Buyers/Sellers reveal to you that they see the Support/Resistance as well as you do and that they want to trade it. They don’t want to miss this trading opportunity. In order not to miss it, they need to enter their trade with a Market order. With a Market order they can be 100% sure their trading order will get filled.

<!-- block:p:p092:id=80 -->
你可以通过读取每根足迹图 (Footprint) 内部各个单元格的数据，来寻找主动（激进）买方或卖方（为此，我更偏好使用 5 分钟足迹图）。另一种快速了解足迹图内部动态的方法是观察净主动成交差 (Delta)。

> *EN:* You can look for aggressive Buyers or Sellers by reading individual cells within each footprint (for this, I prefer 5 Minute footprints). Another way to get a quick picture of what is going on in the footprint is the Delta.

<!-- block:p:p092:id=81 -->
净主动成交差 (Delta)

> *EN:* Delta

<!-- block:p:p092:id=82 -->
净主动成交差 (Delta) 显示的是每根足迹图中 Bid 与 Ask 成交量的总和差值。

> *EN:* Delta shows a sum of Bid and Ask for each footprint.

<!-- block:p:p092:id=83 -->
如果足迹图下方的 Delta 为负值，说明在 Bid 一侧成交的量更大。这意味着主动（激进）卖方主导了该根足迹图。反之亦然，正值 Delta 则告诉我们 Ask 一侧的成交量更大，主动（激进）买方主导了该根足迹图。

> *EN:* If the Delta below the footprint is negative, then more volumes were traded at the Bid. This means that aggressive Sellers dominated in that given footprint. The opposite goes for a positive Delta. A positive Delta tells us that there were more volumes traded on the Ask and that aggressive Buyers dominated that footprint.

<!-- block:p:p092:id=84 -->
在我的订单流 (Order Flow) 指标中，每根足迹图下方都会显示 Delta，要么显示为红色的负值数字，要么显示为绿色的正值数字。

> *EN:* Delta shows below each footprint with my Order Flow indicator either as a negative red number or as a positive green number.

<!-- block:image:p092:id=85:w=1458:h=698 -->
![实盘图表 · 原书第 92 页](assets/p092_img100.png)

<!-- block:p:p093:id=86 -->
“主动订单 + 净主动成交差 (Delta)”交易设置的执行步骤：

> *EN:* Steps to Aggressive Orders + Delta Setup:

<!-- block:p:p093:id=87 -->
1. 使用你的主要交易策略识别出一个强支撑位/阻力位 (S/R) 区域（可以是成交量分布 (Volume Profile) 策略、价格行为策略等）。

> *EN:* 1. Identify a strong Support/Resistance zone using your main strategy (this could be a Volume Profile strategy, Price Action, etc.).

<!-- block:p:p093:id=88 -->
2. 当价格接近该支撑位/阻力位 (S/R) 区域时，打开你的订单流 (Order Flow) 图表（单元格内容设为 Bid x Ask，时间周期设为 5 分钟），并寻找主动（激进）订单。

> *EN:* 2. When the price gets near that S/R zone, open your Order Flow chart (with Bid x Ask cell content and 5 Minute time frame) and look for aggressive orders.

<!-- block:p:p093:id=89 -->
如果价格进入了阻力位区域，你需要看到主动卖出订单（即Bid 上的成交量远大于 Ask）。如果价格到达了支撑位，你需要看到主动买入订单（即 Ask 上的成交量远大于 Bid）。

> *EN:* If the price entered a Resistance zone, you want to see aggressive Sell orders (way larger volumes on the Bid than the Ask). If the price reached Support, you want to see aggressive Buy orders (way larger volumes on the Ask as compared to the Bid).

<!-- block:p:p093:id=90 -->
如果 Bid 变得大于 Ask，或者反过来，这也会反映在 Delta 上。这意味着主动（激进）买方或卖方已经开始进场。

> *EN:* If Bid grows bigger than Ask or the other way around, it will also show on the Delta. It means that aggressive Buyers or Sellers started to jump in.

<!-- block:p:p093:id=91 -->
对于做空交易的确认，你需要看到负值 Delta。对于做多交易的确认，你需要看到正值 Delta。

> *EN:* For a Short trade confirmation, you want to see a negative Delta. For a Long trade confirmation, you want to see a positive Delta.

<!-- block:p:p093:id=92 -->
3. 当你识别出主动（激进）买方或卖方已经开始进场并确认了你的支撑位/阻力位 (S/R) 区域时，就可以立即入场交易。

> *EN:* 3. When you recognize that aggressive Buyers or Sellers have started to jump in and confirmed your Support/Resistance zone, you can immediately enter your trade.

<!-- block:image:p093:id=93:w=1458:h=936 -->
![实盘图表 · 原书第 93 页](assets/p093_img101.png)

<!-- block:p:p094:id=94 -->
进阶技巧：确认信号 #1 或 #2 与确认信号 #3 的结合使用你能期待的最理想情景是两种确认信号同时组合出现。你最先看到的确认信号要么是确认信号 #1（限价单），要么是确认信号 #2（筹码吸收 Absorption）。紧随其后出现的确认信号，正是我刚刚向你展示的——“主动订单”确认信号。

> *EN:* BONUS: Confirmation #1 or #2 Combined with Confirmation #3 The best scenario you can ask for is when there is a combination of two confirmations. The first confirmation you will see is either confirmation #1 (Limit order) or confirmation #2 (Absorption). The confirmation that comes after is the one I have just shown you—the “Aggressive orders” confirmation.

<!-- block:p:p094:id=95 -->
这基本上意味着，某位大型被动市场参与者一直在等待价格触及支撑位/阻力位 (S/R)。随后这位大资金方进场了（通过限价单或筹码吸收），这引发了滚雪球效应，更多交易者开始跟进，而这一次他们表现得更加主动（激进）（使用市价单），因为他们不想错过这次机会。

> *EN:* This basically means that some large passive market participant was waiting for the Support/Resistance to get hit. Then this big guy jumped in (Limit order or Absorption), which caused a snowball effect and more people started to join in, this time more aggressively (with Market orders) as they did not want to miss the opportunity.

<!-- block:p:p094:id=96 -->
下面是一个示例：

> *EN:* Here is an example:

<!-- block:image:p094:id=97:w=1474:h=938 -->
![实盘图表 · 原书第 94 页](assets/p094_img102.png)

<!-- block:h3:p095:id=98 -->
### 实战案例：主动订单与净主动成交差 (Delta)
<!-- en: EXAMPLES: Aggressive Orders and Delta -->

<!-- block:p:p095:id=99 -->
案例 #1：主动订单与净主动成交差 (Delta)

> *EN:* Example #1: Aggressive Orders and Delta

<!-- block:image:p095:id=100:w=1458:h=926 -->
![实盘图表 · 原书第 95 页](assets/p095_img103.png)

<!-- block:p:p095:id=101 -->
案例 #2：主动订单与净主动成交差 (Delta)

> *EN:* Example #2: Aggressive Orders and Delta

<!-- block:image:p095:id=102:w=1458:h=831 -->
![实盘图表 · 原书第 95 页](assets/p095_img104.png)

<!-- block:p:p096:id=103 -->
案例 #3：主动订单与净主动成交差 (Delta)

> *EN:* Example #3: Aggressive Orders and Delta

<!-- block:image:p096:id=104:w=1173:h=705 -->
![实盘图表 · 原书第 96 页](assets/p096_img105.png)

<!-- block:p:p096:id=105 -->
案例 #4：主动订单与净主动成交差 (Delta)

> *EN:* Example #4: Aggressive Orders and Delta

<!-- block:image:p096:id=106:w=1458:h=886 -->
![实盘图表 · 原书第 96 页](assets/p096_img106.png)

<!-- block:p:p097:id=107 -->
案例 #5：主动订单与净主动成交差 (Delta)

> *EN:* Example #5: Aggressive Orders and Delta

<!-- block:image:p097:id=108:w=1458:h=927 -->
![实盘图表 · 原书第 97 页](assets/p097_img107.png)

<!-- block:h2:p098:id=109 -->
## 确认交易设置 #4：累积 Delta 背离 (Cumulative Delta Divergence)
<!-- en: Confirmation Setup #4: Cumulative Delta Divergence -->

<!-- block:p:p098:id=110 -->
在介绍这个策略之前，我先向你说明净主动成交差 (Delta) 与累积 Delta (CD) 之间的区别。

> *EN:* Before I describe this strategy, let me first tell you the distinction between Delta and Cumulative Delta.

<!-- block:p:p098:id=111 -->
净主动成交差（Delta）= 卖盘报价/主动买入成交（Ask）– 买盘报价/主动卖出成交（Bid）。

> *EN:* Delta = Ask – Bid.

<!-- block:p:p098:id=112 -->
简单来说，净主动成交差（Delta）就是每根足迹图（Footprint）中买方与卖方之间的差值。

> *EN:* Simply put, Delta is the difference between Buyers and Sellers in each footprint.

<!-- block:p:p098:id=113 -->
累积 Delta（CD）是自当日开盘以来所有 Delta 的总和。例如，如果第 1 根足迹图的 Delta = 30，第 2 根足迹图的 Delta = 100，第 3 根足迹图的 Delta = -50，那么到第 3 根足迹图打印完成时，累积 Delta 将为 +80（30+100-50）。

> *EN:* Cumulative Delta is a sum of all Deltas since the beginning of the day. For example, if the 1st footprint has Delta = 30, the 2nd footprint has Delta = 100, and the 3rd footprint has Delta = - 50, then by the time the 3rd footprint finishes printing, the Cumulative Delta will be +80 (30+100-50).

<!-- block:p:p098:id=114 -->
下面是一个示例：

> *EN:* Here is an example:

<!-- block:image:p098:id=115:w=1394:h=849 -->
![实盘图表 · 原书第 98 页](assets/p098_img108.png)

<!-- block:p:p098:id=116 -->
正如你在上图中看到的，订单流软件会自动计算图表下方汇总面板中的累积 Delta。这是大多数订单流软件自带的标准功能。

> *EN:* As you can see in the picture above, the Order Flow software automatically calculates the Cumulative Delta in the summary panel below the chart. This is a standard feature included with most Order Flow software.

<!-- block:p:p099:id=117 -->
不过，还有一种更简单的方式来显示累积 Delta。在我的订单流软件中，你可以将累积 Delta 绘制在 1 分钟折线图上，效果如下所示：

> *EN:* However, there is an easier way to display the Cumulative Delta. In my Order Flow software, you can print Cumulative Delta on a 1 Minute line chart, and this is how it looks:

<!-- block:image:p099:id=118:w=1458:h=945 -->
![实盘图表 · 原书第 99 页](assets/p099_img109.png)

<!-- block:p:p099:id=119 -->
我建议在累积 Delta折线图上方打开一个简单的价格图表（1 分钟时间周期）。这样，你就可以轻松对比价格与累积 Delta 的走势，从而更加容易地发现两者之间的背离。它看起来像这样：

> *EN:* I recommend opening a simple Price chart (1 Minute time frame) atop the Cumulative Delta line chart. This way, you can easily compare price and Cumulative Delta movement, allowing you to spot divergences between the two much more easily. It looks like this:

<!-- block:image:p099:id=120:w=1064:h=813 -->
![实盘图表 · 原书第 99 页](assets/p099_img110.png)

<!-- block:p:p100:id=121 -->
现在，我们来聊聊我最喜欢配合累积 Delta 使用的交易策略！

> *EN:* Let’s now talk about the strategy I like to use with the Cumulative Delta!

<!-- block:p:p100:id=122 -->
策略说明该策略是一种确认策略——我只会在强势支撑位/阻力位（S/R）区域附近使用它来确认我的入场时机。我不会将其作为独立策略使用（尽管我知道有些人用这种方式做单也相当成功）。

> *EN:* Strategy Description This strategy is a confirmation strategy—I use it only around strong Support/Resistance zones to confirm my trade entries. I do not use it as a standalone strategy (even though I know people who quite successfully use it this way).

<!-- block:p:p100:id=123 -->
这一策略的一大显著优势在于其信号非常直观易懂，因此极易上手。正是因为它的简洁与可靠，才让它在我的学员中备受欢迎。

> *EN:* A significant advantage of this strategy is that it is straightforward to interpret and, therefore, very easy to use. Its simplicity and reliability is the reason why it’s so popular among my students.

<!-- block:p:p100:id=124 -->
累积 Delta 确认交易设置的操作步骤：

> *EN:* Steps to Cumulative Delta Confirmation Setup:

<!-- block:p:p100:id=125 -->
1. 使用你的核心交易策略识别出一个强势支撑位/阻力位（S/R）区域（这可以是成交量分布（Volume Profile）策略、价格行为（Price Action）等）。

> *EN:* 1. Identify a strong Support/Resistance zone using your primary strategy (this could be a Volume Profile strategy, Price Action, etc.).

<!-- block:p:p100:id=126 -->
2. 当价格接近该 S/R 区域时，打开你的累积 Delta 折线图（它在NinjaTrader 8 平台中是一个独立的指标）。将其与 1 分钟价格图表结合使用。

> *EN:* 2. When the price gets near that S/R zone, open your Cumulative Delta line chart (it is a separate indicator in NinjaTrader 8 platform). Use it together with the 1 Minute Price chart.

<!-- block:p:p100:id=127 -->
3. 等待价格与累积 Delta 之间出现背离，然后入场交易。

> *EN:* 3. Wait for a divergence between Price and Cum. Delta to appear and then enter your trade.

<!-- block:p:p100:id=128 -->
在做空交易确认中，你需要看到价格向上走，而累积Delta 却在向下走。这表明，尽管价格正在上涨，但买盘报价/主动卖出成交（Bid）一侧的活动更为活跃（可能是卖方主导），价格最终应当会掉头向下——与不断走低的累积 Delta 保持一致。

> *EN:* For a Short trade confirmation, you want to see the price heading upwards whilst Cumulative Delta is heading down. This tells you that, even though the price is heading up, there is more activity on the Bid (possibly Sellers) and that the price should turn downwards eventually— to correspond with the dropping Cumulative Delta.

<!-- block:image:p101:id=129:w=1058:h=510 -->
![实盘图表 · 原书第 101 页](assets/p101_img111.png)

<!-- block:p:p101:id=130 -->
在做多交易确认中，你需要看到价格向下走，而累积 Delta 却在向上走。这表明，尽管价格正在下跌，但卖盘报价/主动买入成交（Ask）一侧的活动更为活跃（可能是买方主导），价格最终应当会掉头向上——与不断走高的累积 Delta 保持一致。

> *EN:* For a Long trade confirmation, you want to see the price heading downwards while Cumulative Delta is heading up. This tells you that, even though the price is going down, there is more activity on Ask (possibly Buyers) and that the price should turn upwards eventually— to correspond with the rising Cumulative Delta.

<!-- block:image:p101:id=131:w=1062:h=522 -->
![实盘图表 · 原书第 101 页](assets/p101_img112.png)

<!-- block:p:p101:id=132 -->
以下是更多关于价格与累积 Delta 背离的示例。如果S/R 区域附近出现类似情况，这就是你入场交易的确认信号。

> *EN:* Here are some more examples of Price and Cumulative Delta divergence. If something like this appears around an S/R zone, it is a confirmation to enter your trade.

<!-- block:h3:p102:id=133 -->
### 实战示例：累积 Delta 背离
<!-- en: EXAMPLES: Cumulative Delta Divergence -->

<!-- block:p:p102:id=134 -->
示例 #1：累积 Delta 背离

> *EN:* Example #1: Cumulative Delta Divergence

<!-- block:image:p102:id=135:w=1458:h=807 -->
![实盘图表 · 原书第 102 页](assets/p102_img113.png)

<!-- block:p:p102:id=136 -->
示例 #2：累积 Delta 背离

> *EN:* Example #2: Cumulative Delta Divergence

<!-- block:image:p102:id=137:w=1058:h=574 -->
![实盘图表 · 原书第 102 页](assets/p102_img114.png)

<!-- block:p:p103:id=138 -->
示例 #3：累积 Delta 背离

> *EN:* Example #3: Cumulative Delta Divergence

<!-- block:image:p103:id=139:w=1458:h=803 -->
![实盘图表 · 原书第 103 页](assets/p103_img115.png)

<!-- block:p:p103:id=140 -->
示例 #4：累积 Delta 背离

> *EN:* Example #4: Cumulative Delta Divergence

<!-- block:image:p103:id=141:w=1458:h=808 -->
![实盘图表 · 原书第 103 页](assets/p103_img116.png)
