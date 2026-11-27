---
book_id: "03-order-flow"
chapter_id: "ch-09-take-profit-with-order-flow"
chapter_index: 9
title_cn: "利用订单流进行止盈"
title_en: "Take Profit with Order Flow"
start_page: 104
end_page: 113
image_count: 13
summary_cn: "本章主要介绍如何运用订单流（Order Flow）工具精准把握盈利仓位的离场时机与止盈点位。全章分为基于高成交量区域的静态止盈法与利用买卖失衡（Imbalance）识别激进（主动）参与者从而进行移动止损追踪的动态持仓技巧，帮助交易者在最大化利润的同时提前规避行情反转风险。"
takeaways_cn:
  - "核心止盈原则是在高成交量区域附近止盈，因为这些区域往往充当潜在的支撑位或阻力位（S/R），价格触及后容易出现反向反应。"
  - "稳妥做法是将止盈位略微提前至高成交量区域之前，以防价格提前反转而错失止盈；若最近的高成交量区域导致盈亏比（RRR）过低，可选择放弃交易或瞄准下一个高成交量区域。"
  - "使用 30 分钟足迹图（Footprint）从更高时间周期的全局视角识别高成交量区域，且该方法不依赖 Bid x Ask 数据，同样适用于外汇交易。"
  - "移动止损追踪的核心在于只在看到同向激进（主动）参与者时才继续持有并追踪仓位，具体信号表现为多单对应买方失衡（Buying Imbalance）、空单对应卖方失衡（Selling Imbalance）。"
---

# 09. 利用订单流进行止盈
###### Take Profit with Order Flow · 原书第 104–113 页

> [!SUMMARY] 本章导读
> 本章主要介绍如何运用订单流（Order Flow）工具精准把握盈利仓位的离场时机与止盈点位。全章分为基于高成交量区域的静态止盈法与利用买卖失衡（Imbalance）识别激进（主动）参与者从而进行移动止损追踪的动态持仓技巧，帮助交易者在最大化利润的同时提前规避行情反转风险。
>
> - 核心止盈原则是在高成交量区域附近止盈，因为这些区域往往充当潜在的支撑位或阻力位（S/R），价格触及后容易出现反向反应。
> - 稳妥做法是将止盈位略微提前至高成交量区域之前，以防价格提前反转而错失止盈；若最近的高成交量区域导致盈亏比（RRR）过低，可选择放弃交易或瞄准下一个高成交量区域。
> - 使用 30 分钟足迹图（Footprint）从更高时间周期的全局视角识别高成交量区域，且该方法不依赖 Bid x Ask 数据，同样适用于外汇交易。
> - 移动止损追踪的核心在于只在看到同向激进（主动）参与者时才继续持有并追踪仓位，具体信号表现为多单对应买方失衡（Buying Imbalance）、空单对应卖方失衡（Selling Imbalance）。

<!-- block:p:p104:id=0 -->
在本章中，我将探讨如何利用订单流（Order Flow）来判断何时以及在何处平掉盈利仓位。订单流是一种非常实用的工具，它能帮你找到理想的止盈位置，助力你最大化收益并辅助进行移动追踪持仓。此外，它还能提前向你发出预警，提示市场即将出现反向运行的风险。

> *EN:* In this chapter, I am going to talk about using Order Flow to determine when and where to quit your winning trade. Order Flow is a very useful tool as it allows you to identify a good Take Profit, helps you maximize your gain and assists in trailing your position. It can also warn you in advance if there is an impending risk that the market could turn against you.

<!-- block:h2:p104:id=1 -->
## 基于成交量的止盈策略
<!-- en: Volume-Based Take Profit -->

<!-- block:p:p104:id=2 -->
首先，我想先点出本章最核心、你务必牢记的一条原则：在高成交量区域进行止盈。

> *EN:* Let me start by pointing out the most important message you should remember from this chapter: Take your profit in a heavy volume area.

<!-- block:p:p104:id=3 -->
原因在于，高成交量区域往往会充当支撑位与阻力位（S/R）区域。

> *EN:* The reason for this is that heavy volume areas often work as Support and Resistance zones.

<!-- block:p:p104:id=4 -->
每当价格触及支撑位或阻力位区域时，都有可能对其产生反应并朝相反方向反转。正因如此，你才应当在这类风险真正出现之前先行止盈离场。

> *EN:* Whenever the price reaches a Support or Resistance zone, there is a risk that it will react to it and turn in the opposite direction. This is the reason why you should take your profit before such risk arises.

<!-- block:p:p104:id=5 -->
技巧 #1：更稳妥的做法是稍微提前一点止盈——就在价格即将进入高成交量区域之前一点点平仓。这样可以降低行情在最后一刻对你不利并反转的风险，避免你错过止盈。因为根据我的实战经验，价格有时会在尚未真正触及高成交量区域前就提前略微做出反应。

> *EN:* Tip #1: It is safer to take your profit a bit sooner—just a little bit before the heavy volume area. This reduces the risk that the market will turn against you at the last moment, causing you to miss your Take Profit. This is because, in my experience, the price sometimes reacts a bit before it actually reaches the heavy volume area.

<!-- block:p:p104:id=6 -->
技巧 #2：如果距离你入场点最近的高成交量区域太近，导致这笔交易的风险不值得去冒（盈亏比（RRR）过小），那么你有两个选择。第一个选择是干脆不做这笔交易。第二个选择则更激进一些——你可以入场交易，但当价格触及最近的高成交量区域时并不离场，而是选择在价格即将触及下一个高成交量区域之前平仓。

> *EN:* Tip #2: If the closest heavy volume area is too close to your trade entry and the risk would not be worth it (too small Risk/Reward Ratio), then you have two options. The first option is not to take the trade. The second option is bolder—you take the trade, but you don’t quit it when it hits the closest heavy volume area. Instead, you close it just before it hits the next one.

<!-- block:p:p104:id=7 -->
我通常使用 30 分钟足迹图（Footprint）来确定应当利用哪些高成交量区域来平掉我的仓位。这个更大的时间周期能让我看清整体大局，从而更轻松地识别出高成交量区域。

> *EN:* I use 30 Minute footprints to determine which heavy volume zones I should use to close my position. This higher time frame allows me to see the bigger picture, which helps identify heavy volume zones easier.

<!-- block:p:p104:id=8 -->
由于这一方法不需要 Bid x Ask（主动买卖成交）数据，你同样可以将这套止盈设置策略用于外汇交易。

> *EN:* Since you don’t need Bid x Ask data, you can use this Take Profit placement strategy for Forex trading as well.

<!-- block:p:p105:id=9 -->
下面以一笔空单为例，说明如何确定止盈位：

> *EN:* Here is an example of how to determine a Take Profit for a Short trade:

<!-- block:image:p105:id=10:w=1145:h=739 -->
![实盘图表 · 原书第 105 页](assets/p105_img117.png)

<!-- block:p:p105:id=11 -->
从上图中可以看到，基于成交量的理想止盈位在 1.0800 附近。

> *EN:* In the picture above, you can see that the ideal volume-based Take Profit would be at 1.0800.

<!-- block:p:p105:id=12 -->
此前这里曾出现过大量成交，因此该区域可能会充当支撑位。

> *EN:* This is where heavy volumes were traded before; therefore, this area could work as a Support.

<!-- block:p:p105:id=13 -->
当你持有空头仓位时，绝不希望冒价格在该支撑位受阻反弹的风险。

> *EN:* When you are in a Short trade, you don’t want to risk that the price will react to such Support.

<!-- block:p:p105:id=14 -->
最稳妥的做法，就是在价格即将触及这一水平前略微提前止盈。正如你所见，价格确实对该支撑位做出了反应并转而向上。如果你没有在价格抵达高成交量区域时平掉空单，这波反弹就会把这笔交易的利润毁掉。

> *EN:* The best thing to do is to take your profit just a bit before the price reaches this level. As you can see, the price reacted to this Support and turned upwards. If you didn’t close your Short trade when it reached the heavy volume area, this would have ruined it.

<!-- block:h3:p106:id=15 -->
### 实战图例：基于成交量的止盈
<!-- en: EXAMPLES: Volume-Based Take Profit -->

<!-- block:p:p106:id=16 -->
示例 #1：基于成交量的止盈

> *EN:* Example #1: Volume-Based Take Profit

<!-- block:image:p106:id=17:w=1458:h=853 -->
![实盘图表 · 原书第 106 页](assets/p106_img118.png)

<!-- block:p:p106:id=18 -->
示例 #2：基于成交量的止盈

> *EN:* Example #2: Volume-Based Take Profit

<!-- block:image:p106:id=19:w=1141:h=646 -->
![实盘图表 · 原书第 106 页](assets/p106_img119.png)

<!-- block:p:p107:id=20 -->
示例 #3：基于成交量的止盈

> *EN:* Example #3: Volume-Based Take Profit

<!-- block:image:p107:id=21:w=1137:h=687 -->
![实盘图表 · 原书第 107 页](assets/p107_img120.png)

<!-- block:p:p107:id=22 -->
示例 #4：基于成交量的止盈

> *EN:* Example #4: Volume-Based Take Profit

<!-- block:image:p107:id=23:w=1458:h=890 -->
![实盘图表 · 原书第 107 页](assets/p107_img121.png)

<!-- block:p:p108:id=24 -->
示例 #5：基于成交量的止盈

> *EN:* Example #5: Volume-Based Take Profit

<!-- block:image:p108:id=25:w=1135:h=692 -->
![实盘图表 · 原书第 108 页](assets/p108_img122.png)

<!-- block:p:p108:id=26 -->
示例 #6：基于成交量的止盈

> *EN:* Example #6: Volume-Based Take Profit

<!-- block:image:p108:id=27:w=1458:h=885 -->
![实盘图表 · 原书第 108 页](assets/p108_img123.png)

<!-- block:h2:p109:id=28 -->
## 止盈技巧 —— 移动止损追踪
<!-- en: Take Profit – Trailing -->

<!-- block:p:p109:id=29 -->
如果你喜欢通过移动止损来追踪盈利，那么这一节正是为你准备的。在交易中贪婪通常没有好结果，但如果你掌握了这项订单流技巧，它就能帮你识别出何时可以“名正言顺”地贪心一把。

> *EN:* For those who like to trail their Stop Loss, this section is for you. Being greedy does not usually pay off in trading, but if you learn this Order Flow technique, it will help you recognize when you can afford to be greedy.

<!-- block:p:p109:id=30 -->
利用订单流进行移动止损追踪的核心理念在于：只有当你看到站在你这一方的激进（主动）市场参与者时，才去移动止损。

> *EN:* The main idea behind trailing your Stop Loss using Order Flow is to trail it only when you see aggressive market participants on your side.

<!-- block:p:p109:id=31 -->
因此，要想追踪多单，你需要看到激进买方的出现。试想一下，既然激进买方正在不断推高价格，又何必急着平掉多单呢，对吧？

> *EN:* So, to trail your Long position, you want to see aggressive Buyers. Why quit a Long trade when aggressive Buyers are pushing the price higher and higher, right?

<!-- block:p:p109:id=32 -->
空单的逻辑完全相同，只是方向相反：如果市场中存在正在主动发力打压价格的激进卖方，你就可以对空单进行移动止损追踪。

> *EN:* The same, only reversed, goes for a Short position: You can trail your Short if there are aggressive Sellers actively pushing the price downward.

<!-- block:p:p109:id=33 -->
那么，如何判断市场中某一方的激进程度远胜于另一方呢？最简单的方法就是观察买卖失衡（Imbalance）。当你做多时，你希望看到买方失衡（Buying Imbalance）；当你做空时，你希望看到卖方失衡（Selling Imbalance）。

> *EN:* How can you tell if one side of the market is way more aggressive than the other? The easiest way is to look for Imbalances. When you are Long, you want to see Buying Imbalances. When you are Short, you want to see Selling Imbalances.

<!-- block:p:p109:id=34 -->
如果价格持续快速推进，并在行进过程中不断形成买卖失衡（Imbalance），那么你就可以继续进一步跟进移动你的仓位止损。

> *EN:* If the price continues to move rapidly and it creates an Imbalance on the way, then you can trail your position some more.

<!-- block:p:p109:id=35 -->
买卖失衡（Imbalance） = 激进买方 / 卖方入场的信号。

> *EN:* Imbalance = Sign of aggressive Buyers/Sellers.

<!-- block:p:p109:id=36 -->
*顺便帮你回顾一下：如果主动卖出成交（Bid）大于或等于主动买入成交（Ask）的 300%，则说明出现了卖方失衡（Imbalance）。它会以蓝色标记并显示在买盘报价（Bid）一侧。如果卖盘报价（Ask）大于或等于买盘报价（Bid）的 300%，那么这就是买入失衡（Buying Imbalance）。它同样会以蓝色标记，并显示在卖盘报价（Ask）一侧。

> *EN:* *Just to freshen up your memory: If the Bid is 300% or larger than the Ask, then it is a Selling Imbalance. It is marked in blue and shows on Bid. If the Ask is 300% or larger than the Bid, then it is a Buying Imbalance. This would also be marked blue and it shows on Ask.

<!-- block:p:p110:id=37 -->
我喜欢使用 5 分钟 Bid x Ask 足迹图（Footprint）来移动追踪我的交易：

> *EN:* I like to trail my trades using 5 Minute Bid x Ask footprints:

<!-- block:image:p110:id=38:w=1137:h=739 -->
![实盘图表 · 原书第 110 页](assets/p110_img124.png)

<!-- block:p:p110:id=39 -->
我还在一段实盘交易视频中运用了这种移动追踪方法，你可以在我为你制作的网页（https://www.trader-dale.com/of-book/）上找到它。

> *EN:* I also use this trailing method in a live trading video, which you can find on the webpage I made for you (https://www.trader-dale.com/of-book/).

<!-- block:p:p110:id=40 -->
这段视频名为《LIVE: Trading JPY Futures - Trailing Position and Delta Divergence》（实盘：交易日元期货——移动追踪持仓与净主动成交差（Delta）背离）。

> *EN:* This particular video is called “LIVE: Trading JPY Futures - Trailing Position and Delta Divergence.”

<!-- block:h3:p110:id=41 -->
### 移动止盈（Trailing TP）——警示信号
<!-- en: Trailing TP - Warning Signals -->

<!-- block:p:p110:id=42 -->
你应该在什么时候停止移动追踪持仓呢？最好的时机是在你看到表明市场动能可能已经发生转变的警示信号时。那么究竟什么是警示信号？本质上，它就是与你当前持仓方向相反的交易信号。举例来说，假设你持有的是多头（Long）仓位，但此时其中一个订单流（Order Flow）交易形态提示你现在应该做空（Short）。

> *EN:* When should you stop trailing your position? It is best to stop trailing your position when you see a warning signal that says the market momentum may have changed. What exactly is the warning signal? It is essentially a trading signal that goes against your position. As an example, imagine you are in a Long position but one of the Order Flow setups says you should now go Short.

<!-- block:p:p110:id=43 -->
这些信号包括：限价单（Limit orders，被动参与者）、筹码吸收（Absorption）、对你持仓不利的主动（激进）订单（Aggressive orders），或者价格与净主动成交差（Delta）之间的背离。听起来很熟悉吧？没错——这些正是我之前向你展示过的订单流交易形态。如果你发现上述任何一种与你持仓方向相反的形态出现，就到了果断平仓离场的时候了。尤其是当它们出现在强支撑位 / 阻力位（S/R）附近，或者高成交量区域时，更是如此。

> *EN:* Those signals are: Limit orders, Absorption, Aggressive orders going against you, or a divergence between Price and Delta. Sounds familiar? Yea—those are the Order Flow setups I showed you before. If you spot any of those setups going against your position, it is high time to quit your trade. This is especially true if you see any of them appear around a strong level of Support/Resistance or in a heavy volume zone.

<!-- block:image:p111:id=44:w=1458:h=955 -->
![实盘图表 · 原书第 111 页](assets/p111_img125.png)

<!-- block:h3:p112:id=45 -->
### 实战案例：移动追踪止盈（Take Profit - Trailing）
<!-- en: EXAMPLES: Take Profit - Trailing -->

<!-- block:p:p112:id=46 -->
案例 #1：移动追踪止盈

> *EN:* Example #1: Take Profit - Trailing

<!-- block:image:p112:id=47:w=1137:h=650 -->
![实盘图表 · 原书第 112 页](assets/p112_img126.png)

<!-- block:p:p112:id=48 -->
案例 #2：移动追踪止盈

> *EN:* Example #2: Take Profit - Trailing

<!-- block:image:p112:id=49:w=1143:h=649 -->
![实盘图表 · 原书第 112 页](assets/p112_img127.png)

<!-- block:p:p113:id=50 -->
案例 #3：移动追踪止盈

> *EN:* Example #3: Take Profit - Trailing

<!-- block:image:p113:id=51:w=1458:h=867 -->
![实盘图表 · 原书第 113 页](assets/p113_img128.png)

<!-- block:p:p113:id=52 -->
案例 #4：移动追踪止盈

> *EN:* Example #4: Take Profit - Trailing

<!-- block:image:p113:id=53:w=1458:h=895 -->
![实盘图表 · 原书第 113 页](assets/p113_img129.png)
