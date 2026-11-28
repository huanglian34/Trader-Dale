---
book_id: "03-order-flow"
chapter_id: "ch-07-order-flow-trading-setups"
chapter_index: 7
title_cn: "订单流——交易形态"
title_en: "Order Flow – Trading Setups"
start_page: 45
end_page: 78
image_count: 48
summary_cn: "本章系统拆解了作者实战中最核心的五大订单流（Order Flow）独立交易形态：#1 成交量簇（涵盖单边趋势途中与强势价格拒绝两种场景）、#2 多重高成交量节点（Multiple Nodes）、#3 大单过滤器（Trades Filter）、#4 堆叠失衡（Stacked Imbalances），以及 #5 未完成竞价（Unfinished Business 在止盈磁吸、止损避坑、趋势确认与规避逆势交易中的四大实战用法）。"
takeaways_cn:
  - "形态 #1（成交量簇）：无论是在单边趋势途中还是强势价格拒绝内部，巨额成交量簇均代表机构重兵介入，价格回踩该价位时机构护盘与被套盘平仓将形成双重推力。"
  - "形态 #2（多重高成交量节点）与形态 #3（大单过滤器）：相邻多根足迹图 HVN 水平对齐，或大单过滤器捕捉到单笔机构巨单且随后价格强势脱离，回测时均构成高胜率短线 S/R。"
  - "形态 #4（堆叠失衡）：同一根足迹图中连续出现 3 档及以上同向买卖失衡，体现激进机构暴力扫单，标记该区域等待首次回踩顺势入场。"
  - "形态 #5（未完成竞价）：极值点未归零的拍卖瑕疵具有强烈“磁吸效应”——可用作精准止盈目标或趋势延续确认，同时切忌在止损位紧贴未完成竞价前逆势踩坑。"
---

# 07. 订单流——交易形态
###### Order Flow – Trading Setups · 原书第 45–78 页

> [!SUMMARY] 本章导读
> 本章系统拆解了作者实战中最核心的五大订单流（Order Flow）独立交易形态：#1 成交量簇（涵盖单边趋势途中与强势价格拒绝两种场景）、#2 多重高成交量节点（Multiple Nodes）、#3 大单过滤器（Trades Filter）、#4 堆叠失衡（Stacked Imbalances），以及 #5 未完成竞价（Unfinished Business 在止盈磁吸、止损避坑、趋势确认与规避逆势交易中的四大实战用法）。
>
> - 形态 #1（成交量簇）：无论是在单边趋势途中还是强势价格拒绝内部，巨额成交量簇均代表机构重兵介入，价格回踩该价位时机构护盘与被套盘平仓将形成双重推力。
> - 形态 #2（多重高成交量节点）与形态 #3（大单过滤器）：相邻多根足迹图 HVN 水平对齐，或大单过滤器捕捉到单笔机构巨单且随后价格强势脱离，回测时均构成高胜率短线 S/R。
> - 形态 #4（堆叠失衡）：同一根足迹图中连续出现 3 档及以上同向买卖失衡，体现激进机构暴力扫单，标记该区域等待首次回踩顺势入场。
> - 形态 #5（未完成竞价）：极值点未归零的拍卖瑕疵具有强烈“磁吸效应”——可用作精准止盈目标或趋势延续确认，同时切忌在止损位紧贴未完成竞价前逆势踩坑。

<!-- block:p:p045:id=0 -->
在本节中，我将向你展示我最喜欢的五种订单流 (Order Flow) 交易形态。你可以把它们作为独立交易形态来操作，这意味着它们自身就足够强大，完全不需要与其他任何设置组合使用，也不需要寻找任何额外的交易确认信号（你当然可以结合其他确认，但这并非必须）。那我们现在就开始吧！

> *EN:* In this section, I am going to show you five of my favorite Order Flow trading setups. You can trade these as standalone setups, which means that they are strong just on their own. There is no need to combine them with any other setup, nor do you need to look for any additional trading confirmation (you can do that, but it is not a must). Let’s get to it then!

<!-- block:h2:p045:id=1 -->
## 交易形态 #1：成交量簇 (Volume Clusters)
<!-- en: Trading Setup #1: Volume Clusters -->

<!-- block:p:p045:id=2 -->
这一交易形态基于成交量显著放大的关键区域——即成交量簇 (Volume Clusters)，它既可能出现在趋势行情中，也可能出现在对更高/更低价格的强势价格拒绝中。

> *EN:* This setup is based on trading significant areas of heavy volume (Volume Clusters), which occurred either in a trend or in a strong rejection of higher/lower prices.

<!-- block:p:p045:id=3 -->
这些高成交量区域，正是市场中的“大玩家”（机构投资者）及其交易算法投入大量订单的位置。

> *EN:* Such heavy volume areas are places where the BIG guys (institutions) and their trading algorithms placed a large portion of their orders.

<!-- block:p:p045:id=4 -->
我们先来讨论成交量簇出现在趋势行情中的情况。

> *EN:* Let’s first talk about the situation when the Volume Cluster occurred within a trend.

<!-- block:p:p045:id=5 -->
*该策略不使用 Bid x Ask（买盘报价 x 卖盘报价）模式，仅使用 Volume（成交量）设置。正因如此，你也可以在外汇市场上交易这一策略（不过，我仍然建议你在期货上进行订单流分析）。

> *EN:* *This strategy does not use Bid x Ask, only the Volume setting. Because of this, you can trade it also on Forex (still, I recommend doing your analysis on Futures).

<!-- block:h3:p045:id=6 -->
### 成交量簇（趋势行情中）
<!-- en: Volume Clusters (within a TREND) -->

<!-- block:p:p045:id=7 -->
具体操作步骤如下：

> *EN:* The exact steps to follow are:

<!-- block:p:p045:id=8 -->
1. 将你的订单流软件设置为显示成交量（Volumes，而非 Bid x Ask）。这样能让你更轻松地识别高成交量区域。在此模式下，订单流会以不同深浅的灰色来显示成交量，高成交量区域会显得尤为突出。

> *EN:* 1. Set your Order Flow software to show Volumes (not Bid x Ask). This will make it way easier to identify heavy volume zones. This way, the Order Flow will show shades of grey and the heavy volume areas will stand out more.

<!-- block:p:p045:id=9 -->
2. 寻找一段趋势行情，并在其中找出格外显眼的深灰色区域（高成交量簇）。

> *EN:* 2. Find a trend and look for dark grey areas (heavy Volume Clusters) that stand out.

<!-- block:p:p045:id=10 -->
这些区域代表了巨大的成交量（即机构的交易活动）。

> *EN:* Those areas represent heavy volumes (institutional activity).

<!-- block:p:p045:id=11 -->
3. 你需要看到价格脱离该成交量簇，至少在该高成交量区域上方或下方形成一到两根完整的足迹图 (Footprint)（K线）。我个人习惯使用30 分钟足迹图来观察这一信号。

> *EN:* 3. You need to see the price move away from the Volume Cluster, making at least one or two whole footprints (candles) above or below the heavy volume area. I like to use the 30 Minute footprint chart for this.

<!-- block:p:p045:id=12 -->
4. 接下来需要耐心等待价格回踩。当价格重新回到这片高成交量区域时，就是你的入场时机。

> *EN:* 4. Then you need to wait for a pullback. When the price returns back to this heavy volume area, you enter your trade.

<!-- block:p:p046:id=13 -->
5. 你的入场点位应设在该成交量簇的起始边缘，或者设在（该成交量簇内部）成交量最集中的位置。

> *EN:* 5. Your trade entry should be at the beginning of the Volume Cluster or at the place where the volumes were the heaviest (within that Volume Cluster).

<!-- block:p:p046:id=14 -->
6. 如果高成交量区域形成于上升趋势中，你就做多；如果形成于下降趋势中，则寻找机会做空。

> *EN:* 6. If the heavy volume area was formed in an uptrend, then you go Long. If it was formed in a downtrend, you would look to go Short.

<!-- block:image:p046:id=15:w=1458:h=1198 -->
![实盘图表 · 原书第 46 页](assets/p046_img034.png)

<!-- block:p:p046:id=16 -->
背后的交易逻辑：让我结合上图来解释这一交易形态背后的逻辑。首先，市场处于一段上升趋势中，买方不断推高价格。随后，他们开始大规模加仓多单（大约在 1.0880 附近）。我们可以借助订单流 (Order Flow) 清晰地看到这个位置——这就是成交量簇。价格从这里开始继续向上推进。

> *EN:* LOGIC BEHIND THIS Let me describe the logic behind this setup with the picture above. First, there was an uptrend, and Buyers were pushing the price upwards. Then they started to add massively to their Long positions (around 1.0880). We can see this place nicely with the Order Flow—that’s the Volume Cluster. From this place, the price continued to move upwards.

<!-- block:p:p046:id=17 -->
买方依然主导着市场，并持续推高价格。当价格再次回落到这一成交量簇区域时，此前在该区域入场的买方想要捍卫自己的多头仓位。因此，买方再次开始激进买入（使用主动市价单），将价格推离这一关键价位。

> *EN:* The Buyers were still dominating the market and they were pushing the price up. When the price made it back into this Volume Cluster again, those Buyers wanted to defend their Long position, which they entered in the Volume Cluster. As a result, the Buyers began aggressively buying again (with Market Orders) to push the price away from this critical level.

<!-- block:p:p047:id=18 -->
推动价格从成交量簇向上反弹的另一个因素，是卖方平掉手中的空单。当价格回踩至成交量簇时，正是卖方将价格打压到这里的。这些卖方很可能也察觉到了 1.0880 附近的强大成交量簇。他们知道有实力雄厚的买方在这里大举加仓做多，而且这是买方非常看重的关键位置。因此，卖方不愿冒险与强势买方正面交锋，而是在价格触及该成交量簇时选择平仓离场。理解这一点至关重要：当卖方平掉空头仓位时，他们必须通过买入平仓单（多头指令）来完成平仓。在这种情况下，这股买盘进一步叠加到了正在捍卫成交量簇的激进买方多头力量之上。

> *EN:* Another aspect that helped drive the price upwards from the Volume Cluster was Sellers closing out their Short trades. When the price made the pullback to the Volume Cluster, it was the Sellers who drove it there. Likely, those Sellers knew about the strong Volume Cluster around 1.0880. They knew that strong Buyers were adding to their Longs massively there and that it was an important level for them. So, instead of risking a fight with strong Buyers, the Sellers quit their Short trades as the price reached the Volume Cluster. It’s important to understand that when Sellers close their Short trades, they need to close them with a Long order. In this case, this added to the Longs of the aggressive Buyers who were defending the Volume Cluster.

<!-- block:p:p047:id=19 -->
双重驱动因素：归根结底，共有两个因素共同推动价格从 1.0880 成交量簇处向上运行：

> *EN:* TWO FACTORS In the end, two factors drove the price upwards from the 1.0880 Volume Cluster:

<!-- block:p:p047:id=20 -->
因素 #1：买方捍卫其多头仓位；因素 #2：卖方平仓或了结其空头仓位。我们其实无法判断这两个因素究竟哪个起了更大的作用（因为买方和卖方使用的都是市价买单——本质上是同一种订单）。重要的是，这两个因素都在朝着同一个方向推动价格——即向上运行。

> *EN:* #1 factor: Buyers defending their Long Position #2 factor: Sellers quitting or closing out their Short Position We can’t really tell which of these factors played a bigger role (because both Buyers and Sellers used Buy Market Orders—the same orders). The important thing is that both these factors were pushing the price the same way—upwards.

<!-- block:p:p047:id=21 -->
这种交易逻辑同样适用于我的其他订单流交易形态，而不仅仅局限于成交量簇交易形态。

> *EN:* This kind of logic is also used in my other Order Flow trading setups. It does not apply only to the Volume Cluster setup.

<!-- block:h3:p048:id=22 -->
### 实战案例：成交量簇（趋势行情中）
<!-- en: EXAMPLES: Volume Clusters (within a TREND) -->

<!-- block:p:p048:id=23 -->
下面我通过几个案例来演示成交量簇交易形态的实际应用：

> *EN:* Let me follow with a couple of examples of the Volume Cluster setup:

<!-- block:p:p048:id=24 -->
案例 #1：成交量簇（趋势行情中）

> *EN:* Example #1: Volume Cluster (within a trend)

<!-- block:image:p048:id=25:w=1558:h=895 -->
![实盘图表 · 原书第 48 页](assets/p048_img035.png)

<!-- block:p:p048:id=26 -->
案例 #2：成交量簇（趋势行情中）

> *EN:* Example #2: Volume Cluster (within a trend)

<!-- block:image:p048:id=27:w=1429:h=737 -->
![实盘图表 · 原书第 48 页](assets/p048_img036.jpg)

<!-- block:p:p049:id=28 -->
案例 #3：成交量簇（趋势行情中）

> *EN:* Example #3: Volume Cluster (within a trend)

<!-- block:image:p049:id=29:w=1458:h=803 -->
![实盘图表 · 原书第 49 页](assets/p049_img037.png)

<!-- block:p:p049:id=30 -->
案例 #4：成交量簇（趋势行情中）

> *EN:* Example #4: Volume Cluster (within a trend)

<!-- block:image:p049:id=31:w=1167:h=776 -->
![实盘图表 · 原书第 49 页](assets/p049_img038.png)

<!-- block:h3:p050:id=32 -->
### 成交量簇（价格拒绝行情中）
<!-- en: Volume Cluster (within a REJECTION) -->

<!-- block:p:p050:id=33 -->
这一交易形态与上一个非常相似。唯一的区别在于（在第 2 步中），你需要在对高位或低位价格的强势价格拒绝走势中寻找显著的成交量簇（而不是在趋势行情中）。

> *EN:* This is very similar to the previous trading setup. The only difference is that (in step 2) you look for the significant Volume Cluster in a strong rejection of lower or higher prices (not in a trend).

<!-- block:p:p050:id=34 -->
对高位价格的强势价格拒绝，指的是价格先激进冲高，随后突然反转并出现快速抛售（即高位价格遭到拒绝）。对低位价格的拒绝原理完全相同，只是方向相反。

> *EN:* A strong rejection of higher prices is when the price goes aggressively upwards and then it suddenly turns and goes into a rapid sell-off (= higher prices got rejected). A rejection of lower prices is the same, only reversed.

<!-- block:p:p050:id=35 -->
下图展示了一次对高位价格的强势价格拒绝：

> *EN:* The picture below shows a strong rejection of higher prices:

<!-- block:image:p050:id=36:w=1023:h=597 -->
![实盘图表 · 原书第 50 页](assets/p050_img039.png)

<!-- block:p:p050:id=37 -->
以下是完整的分步操作指南：

> *EN:* Here is the complete guide step by step:

<!-- block:p:p050:id=38 -->
1. 将你的订单流软件设置为显示成交量（Volumes，而非 Bid x Ask）。这样会更容易识别大成交量区域。设置后，订单流图会以不同深浅的灰色显示，从而让高成交量区域更加突出醒目。

> *EN:* 1. Set your Order Flow software to show Volumes (not Bid x Ask). This will make it way easier to identify heavy volume zones. This way, the Order Flow will show in shades of grey and the heavy volume areas will stand out more.

<!-- block:p:p050:id=39 -->
2. 找到对高位或低位价格的强势价格拒绝走势，并寻找其中显眼的深灰色区域（即成交量簇，Volume Clusters）。这些区域代表巨额成交量（机构交易活动）。

> *EN:* 2. Find a strong rejection of higher or lower prices and look for dark grey areas (Volume Clusters) that stand out. Those show heavy volumes (institutional activity).

<!-- block:p:p050:id=40 -->
3. 你需要看到价格脱离该成交量簇，并在该区域上方或下方至少走出一两根完整的足迹图（Footprint）K 线。在这一步中，我个人习惯使用 30 分钟（30 Minute）足迹图来进行观察。

> *EN:* 3. You need to see the price move away from the Volume Cluster making at least one or two whole footprints (candles) above or below this area. I like to use the 30 Minute footprint chart for this.

<!-- block:p:p050:id=41 -->
4. 接下来需要耐心等待价格回踩。当价格重新回到该成交量簇区域时，即可进场交易。

> *EN:* 4. Then you need to wait for a pullback. When the price returns back to the Volume Cluster, you enter your trade.

<!-- block:p:p051:id=42 -->
5. 如果该成交量簇形成于对低位价格的拒绝走势中，则寻找做多机会（顺着拒绝后反转的方向）；如果形成于对高位价格的拒绝走势中，则寻找做空机会。

> *EN:* 5. If the Volume Cluster got formed in a rejection of lower prices, you look to go Long (in the direction of the rejection). If there was a rejection of higher prices, you look to take a Short trade.

<!-- block:image:p051:id=43:w=1458:h=799 -->
![实盘图表 · 原书第 51 页](assets/p051_img040.png)

<!-- block:p:p051:id=44 -->
这一交易形态背后的逻辑与前文提到的趋势行情中的成交量簇完全相同。在这个案例中，强势买方在最初那波价格拒绝期间形成的成交量簇内建立了大量仓位。当价格随后回踩测试该区域时，这些买方会全力护盘守卫自己的多头仓位，而卖方则会放弃空头头寸（平空离场）。

> *EN:* The logic behind this setup is the same as with the Volume Clusters in a trend mentioned earlier. In this case, the strong Buyers entered much of their position in the Volume Cluster created during the initial rejection. As the price later retested this area, those Buyers were defending their Longs and Sellers abandoned their Shorts.

<!-- block:h3:p052:id=45 -->
### 实战案例：成交量簇（价格拒绝行情中）
<!-- en: EXAMPLES: Volume Clusters (within a REJECTION) -->

<!-- block:p:p052:id=46 -->
案例 #1：成交量簇（价格拒绝行情中）

> *EN:* Example #1: Volume Cluster (within a rejection)

<!-- block:image:p052:id=47:w=1359:h=910 -->
![实盘图表 · 原书第 52 页](assets/p052_img041.png)

<!-- block:p:p052:id=48 -->
案例 #2：成交量簇（价格拒绝行情中）

> *EN:* Example #2: Volume Cluster (within a rejection)

<!-- block:image:p052:id=49:w=1458:h=771 -->
![实盘图表 · 原书第 52 页](assets/p052_img042.png)

<!-- block:p:p053:id=50 -->
案例 #3：成交量簇（价格拒绝行情中）

> *EN:* Example #3: Volume Cluster (within a rejection)

<!-- block:image:p053:id=51:w=1458:h=803 -->
![实盘图表 · 原书第 53 页](assets/p053_img043.png)

<!-- block:p:p053:id=52 -->
案例 #4：成交量簇（价格拒绝行情中）

> *EN:* Example #4: Volume Cluster (within a rejection)

<!-- block:image:p053:id=53:w=1234:h=657 -->
![实盘图表 · 原书第 53 页](assets/p053_img044.jpg)

<!-- block:h2:p054:id=54 -->
## 交易形态 #2：多重高成交量节点 (Multiple Nodes)
<!-- en: Trading Setup #2: Multiple Nodes -->

<!-- block:p:p054:id=55 -->
这一交易形态旨在利用高成交量节点 (HVN) 来追踪机构的交易活动。在单根足迹图 (Footprint) 中，HVN 会通过在对应价位格外围标出黑色边框，来标示该根 K 线内成交量最密集的位置。

> *EN:* This setup is designed to track institutional trading activity using the High Volume Nodes (HVN). The HVN shows where the heaviest volumes were traded within one footprint by creating a black outline around that cell.

<!-- block:image:p054:id=56:w=422:h=405 -->
![实盘图表 · 原书第 54 页](assets/p054_img045.png)

<!-- block:p:p054:id=57 -->
该设定的核心在于寻找两根连续的足迹图，且它们的 HVN 恰好位于同一价格水平上——我称之为“多重高成交量节点”（Multiple Node）。这表明在这两根足迹图中，最关键的成交价位完全一致。因此，我们可以合理推断这一价位具有重要意义。

> *EN:* This setup focuses on finding two consecutive footprints that have their HVNs at the same price level—this is what I call the “Multiple Node.” This tells us that in both these footprints the most important price level was the same. Therefore, we can assume that this level is important.

<!-- block:p:p054:id=58 -->
在这一设定中，HVN 相邻出现在同一价位上的足迹图数量最少为两根；如果出现更多根，则说明该价位的强度更高。

> *EN:* In this setup, the minimum number of footprints with HVNs next to each other is two. If there are more, then the level is even stronger.

<!-- block:p:p054:id=59 -->
我通常会在以下关键区域中寻找多重高成交量节点 (Multiple Nodes)：

> *EN:* I look for the Multiple Nodes in these significant areas:

<!-- block:li:p054:id=60 -->
- 趋势行情中
  > *EN:* Within a trend

<!-- block:li:p054:id=61 -->
- 趋势启动前
  > *EN:* Before a trend

<!-- block:li:p054:id=62 -->
- 对高位或低位价格的强势价格拒绝走势中
  > *EN:* In a strong rejection of higher/lower prices

<!-- block:p:p054:id=63 -->
这一交易形态并不依赖 Bid x Ask 数据，因此你也可以将其应用于现货外汇市场（不过我依然更推荐在期货市场中使用）。

> *EN:* This trading setup does not use Bid x Ask, so you can apply it to spot Forex as well (I still recommend Futures though).

<!-- block:p:p054:id=64 -->
交易多重高成交量节点 (Multiple Nodes) 设定的具体步骤如下：

> *EN:* The concrete steps to trading the Multiple Nodes setup are:

<!-- block:p:p054:id=65 -->
1. 将订单流图表的显示模式设为成交量（Volumes，这只是我个人的偏好，你也可以选择Bid x Ask 买/卖盘模式）。我个人偏好的时间周期是 30 分钟图。

> *EN:* 1. Set your Order Flow so it shows Volumes (this is only my preference. You can also use Bid x Ask setting). My preferred time frame is the 30 Minute chart.

<!-- block:p:p055:id=66 -->
2. 寻找多个高成交量节点（HVN）彼此紧邻的位置（即多重高成交量节点，Multiple Nodes）。这一区域必须形成于趋势启动之前、趋势运行之中，或是强势价格拒绝更高/更低价位之时。

> *EN:* 2. Identify a place where there are more HVNs next to each other (= Multiple Node). This place needs to form before the start of the trend, within a trend, or in a strong rejection of higher/lower prices.

<!-- block:p:p055:id=67 -->
3. 在多重高成交量节点（Multiple Nodes）形成之后，必须至少走完两根完整的足迹图（Footprint）K线，且这些足迹图必须完全位于该多重高成交量节点的上方或下方。

> *EN:* 3. There need to be at least two whole footprints formed AFTER the Multiple Node was formed. Those footprints need to be completely above or below the Multiple Node.

<!-- block:p:p055:id=68 -->
4. 等待价格回踩至该多重高成交量节点。

> *EN:* 4. Wait for a pullback to the Multiple Node.

<!-- block:p:p055:id=69 -->
5. 进场交易。如果价格从上方触及该多重高成交量节点，则做多；如果价格从下方触及该多重高成交量节点，则做空。仅交易首次触及（首次测试）。

> *EN:* 5. Enter a trade. If the price hits the Multiple Node from above, then go Long. If the price hits the Multiple Node from below, then go Short. Trade only the first touch (first test).

<!-- block:image:p055:id=70:w=1458:h=821 -->
![实盘图表 · 原书第 55 页](assets/p055_img046.png)

<!-- block:h3:p056:id=71 -->
### 实战图例：多重高成交量节点 (Multiple Nodes)
<!-- en: EXAMPLES: Multiple Nodes -->

<!-- block:p:p056:id=72 -->
示例 #1：多重高成交量节点（趋势运行中）

> *EN:* Example #1: Multiple Nodes (in a Trend)

<!-- block:image:p056:id=73:w=1715:h=924 -->
![实盘图表 · 原书第 56 页](assets/p056_img047.png)

<!-- block:p:p056:id=74 -->
示例 #2：多重高成交量节点（趋势运行中）

> *EN:* Example #2: Multiple Nodes (in a Trend)

<!-- block:image:p056:id=75:w=1458:h=817 -->
![实盘图表 · 原书第 56 页](assets/p056_img048.png)

<!-- block:p:p057:id=76 -->
示例 #3：多重高成交量节点（趋势启动前）

> *EN:* Example #3: Multiple Nodes (before a Trend)

<!-- block:image:p057:id=77:w=1458:h=844 -->
![实盘图表 · 原书第 57 页](assets/p057_img049.png)

<!-- block:p:p057:id=78 -->
示例 #4：多重高成交量节点（趋势启动前）

> *EN:* Example #4: Multiple Nodes (before a Trend)

<!-- block:image:p057:id=79:w=1180:h=970 -->
![实盘图表 · 原书第 57 页](assets/p057_img050.png)

<!-- block:p:p058:id=80 -->
示例 #5：多重高成交量节点（强势价格拒绝更高/更低价位时）

> *EN:* Example #5: Multiple Nodes (in a strong rejection of higher/lower prices)

<!-- block:image:p058:id=81:w=1458:h=849 -->
![实盘图表 · 原书第 58 页](assets/p058_img051.png)

<!-- block:p:p058:id=82 -->
示例 #6：多重高成交量节点（强势价格拒绝更高/更低价位时）

> *EN:* Example #6: Multiple Nodes (in a strong rejection of higher/lower prices)

<!-- block:image:p058:id=83:w=1519:h=867 -->
![实盘图表 · 原书第 58 页](assets/p058_img052.png)

<!-- block:h2:p059:id=84 -->
## 交易形态 #3：大单过滤器 (Trades Filter)
<!-- en: Trading setup #3: Trades Filter -->

<!-- block:p:p059:id=85 -->
大单过滤器（Trades Filter）设置是我所用订单流软件的一项独特功能。它能够帮你过滤掉市场中的杂波噪音，只显示体量最大的成交订单（即主力大单）。这套简单的策略正是基于跟随这些大单来进行交易。

> *EN:* The Trades Filter setting is a unique feature of my Order Flow software. It enables you to filter out the market's noise and display only the largest trading orders (the BIG guys). This simple strategy is based on following those big orders.

<!-- block:p:p059:id=86 -->
你可以在指标设置中调整大单过滤器，使其仅显示大于 X 手的成交订单。

> *EN:* You can set the Trades Filter in the indicator settings to show only trades bigger than X lots.

<!-- block:p:p059:id=87 -->
在下图中，我将过滤阈值设为 25，这意味着它只会显示单笔订单成交超过25 手的交易（正如我前面提到的，该功能无法捕捉到冰山订单[Iceberg Orders]）。

> *EN:* In the picture below, I put the filter to 25, which means it will only show trades with more than 25 lots executed with ONE order (as I mentioned earlier, it won’t catch the Iceberg orders).

<!-- block:p:p059:id=88 -->
我目前在货币期货（主要是欧元期货——6E）上使用这一参数设置：

> *EN:* I currently use this setting with currency Futures (mainly EUR futures – 6E):

<!-- block:image:p059:id=89:w=541:h=139 -->
![实盘图表 · 原书第 59 页](assets/p059_img053.png)

<!-- block:p:p059:id=90 -->
每个交易品种都有各自的特性和不同的成交量规模。25 手的设置适用于货币期货，但并不适用于诸如 ES（标普 500 指数期货）等品种。在 ES 上，该数值需要设得高出许多——大约在 300 或以上。此外，大成交量仅出现在美盘时段，因此在欧盘或亚盘时段你不会收到任何信号。

> *EN:* Every trading instrument has its own specifics and different volumes. The 25 lot setting suits currency Futures, but it does not work, for example, on the ES (S&P 500 futures). There the number needs to be significantly higher—around 300 or more. Also, heavy volumes are traded only in the US session, so you won’t get any signals during the EU or Asian session.

<!-- block:p:p059:id=91 -->
你需要根据自己交易的品种来调整这一数值，在某些情况下，还需结合你的交易时段来调整。这里的一条经验法则是：将该数值设为每天大约能为你提供5–10 个交易信号的水平。

> *EN:* You need to adjust this number to the instrument you’re trading and, in some cases, the time of day you’re trading as well. A rule of thumb here is to set it to a number that gives you around 5–10 trading signals per day.

<!-- block:p:p059:id=92 -->
现在让我们具体讲讲这套交易形态，好让上述内容更加清晰明了。

> *EN:* Let’s now talk about the setup so all this becomes clearer.

<!-- block:p:p060:id=93 -->
这套交易形态与「交易形态 #1：成交量簇 (Volume Clusters)」非常相似。具体步骤如下：

> *EN:* The setup is very similar to Setup #1: Volume Clusters. Here are the steps:

<!-- block:p:p060:id=94 -->
1. 将订单流设为显示 Bid x Ask（主动卖出 x 主动买入）。接着在指标设置中启用大单过滤器（Trades Filter），并设定最小成交手数（对于欧元期货，我使用的是 25 手）。

> *EN:* 1. Set your Order Flow to show Bid x Ask. Then enable the Trades Filter in the Indicator settings and set the minimum trade size (for EUR Futures, I use 25 lots).

<!-- block:p:p060:id=95 -->
2. 在大单过滤器中寻找高亮显示的数值（红色/绿色）——即非 0 的数值。

> *EN:* 2. Look for highlighted values (red/green) on the Trades Filter—values that are not 0.

<!-- block:p:p060:id=96 -->
这些正是能够充当强支撑位与阻力位（S/R）区域的大额成交订单。

> *EN:* Those are big trading orders that work as strong Support and Resistance zones.

<!-- block:p:p060:id=97 -->
3. 你需要先看到价格脱离该区域，并在该区域上方或下方形成至少一到两根完整的足迹图（K线）。在这一点上，我习惯使用 30 分钟足迹图来观察。

> *EN:* 3. You need to see the price move away from such an area first, making at least one or two whole footprints (candles) above or below this area. I like to use the 30 Minute footprint for this.

<!-- block:p:p060:id=98 -->
4. 接下来需要等待价格回踩。当价格重新回到这一大单区域时，即可进场交易。

> *EN:* 4. Then you need to wait for a pullback. When the price returns to this big order area, you enter your trade.

<!-- block:p:p060:id=99 -->
5. 如果价格从上方触及该区域，则做多；如果价格从下方回抽触及该区域，则做空。切记：绿色并不代表要做多，红色也并不代表要做空！

> *EN:* 5. If the price hits this area from above, then you enter Long. If it makes a pullback from below, then you go Short. Green does not mean you go Long and red does not mean you go Short!

<!-- block:p:p060:id=100 -->
6. 仅交易首次触及（首次测试）。切勿尝试对同一个交易价位反复交易超过一次，因为同一价位第二次产生有效反应的概率会明显降低。

> *EN:* 6. Trade only the first hit (first test). Don’t attempt to trade one trading level more than once, as the probability of a 2nd successful reaction to the same level is smaller.

<!-- block:image:p060:id=101:w=1469:h=746 -->
![实盘图表 · 原书第 60 页](assets/p060_img054.png)

<!-- block:p:p060:id=102 -->
你可以将这一交易形态作为独立策略单独使用，也可以在看到入场点位获得本书所讲授的任意一种“交易确认”形态确认之后再进场操作。

> *EN:* You can trade this setup as a standalone setup, or you can decide to trade it after you see the entry point gets confirmed by any of the “trade confirmation” setups taught in this book.

<!-- block:p:p060:id=103 -->
*顺便一提——如果你决定使用我的订单流软件，你还会获赠我本人使用的交易工作区模板（workspaces）。这样一来，你实际上就不需要自己手动配置大单过滤器了。

> *EN:* *BTW – If you decide to use my Order Flow software, you will also receive my trading workspaces. This way, you actually won’t need to set the Trades Filter yourself.

<!-- block:h3:p061:id=104 -->
### 实战图例：大单过滤器 (Trades Filter)
<!-- en: EXAMPLES: Trades Filter -->

<!-- block:p:p061:id=105 -->
示例 #1：大单过滤器

> *EN:* Example #1: Trades Filter

<!-- block:image:p061:id=106:w=1458:h=752 -->
![实盘图表 · 原书第 61 页](assets/p061_img055.png)

<!-- block:p:p061:id=107 -->
示例 #2：大单过滤器 (Trades Filter)

> *EN:* Example #2: Trades Filter

<!-- block:image:p061:id=108:w=1473:h=745 -->
![实盘图表 · 原书第 61 页](assets/p061_img056.png)

<!-- block:p:p062:id=109 -->
示例 #3：大单过滤器 (Trades Filter)

> *EN:* Example #3: Trades Filter

<!-- block:image:p062:id=110:w=1511:h=793 -->
![实盘图表 · 原书第 62 页](assets/p062_img057.png)

<!-- block:p:p062:id=111 -->
示例 #4：大单过滤器 (Trades Filter)

> *EN:* Example #4: Trades Filter

<!-- block:image:p062:id=112:w=1509:h=793 -->
![实盘图表 · 原书第 62 页](assets/p062_img058.png)

<!-- block:p:p063:id=113 -->
示例 #5：大单过滤器 (Trades Filter)

> *EN:* Example #5: Trades Filter

<!-- block:image:p063:id=114:w=1512:h=795 -->
![实盘图表 · 原书第 63 页](assets/p063_img059.png)

<!-- block:p:p063:id=115 -->
示例 #6：大单过滤器 (Trades Filter)

> *EN:* Example #6: Trades Filter

<!-- block:image:p063:id=116:w=1458:h=780 -->
![实盘图表 · 原书第 63 页](assets/p063_img060.png)

<!-- block:h2:p064:id=117 -->
## 交易形态 #4：堆叠失衡 (Stacked Imbalances)
<!-- en: Trading setup #4: Stacked Imbalances -->

<!-- block:p:p064:id=118 -->
买卖失衡 (Imbalance) 意味着市场中某一方的力量远强于另一方。要么是买方远强于卖方，要么是卖方远强于买方。

> *EN:* An Imbalance means that one side of the market is way stronger than the other. Either the Buyers are way stronger than the Sellers or the Sellers are much stronger than the Buyers.

<!-- block:p:p064:id=119 -->
这种“强弱对比”是通过比较买盘报价 / 主动卖出成交 (Bid) 与卖盘报价 / 主动买入成交 (Ask) 来衡量的。我所用软件的默认设置是：如果 Bid 达到 Ask 的 300% 或以上，就会被标记（以蓝色显示）为卖出失衡 (Selling Imbalance)。如果Ask 达到 Bid 的 300% 或以上，则为买入失衡 (Buying Imbalance)（同样以蓝色显示）。

> *EN:* This “strength” is measured by comparing the Bid and Ask. The default setting of my software is that if Bid is 300% or more than the Ask, it is marked (in blue color) as Selling Imbalance. If the Ask is 300% or more than the Bid, it is a Buying Imbalance (also in blue).

<!-- block:p:p064:id=120 -->
卖出失衡通常出现在下跌趋势中，而买入失衡则经常出现在上涨趋势中。

> *EN:* Selling Imbalances often occur in a downtrend and Buying Imbalances often show in an uptrend.

<!-- block:p:p064:id=121 -->
卖出失衡发生在 Bid 端；买入失衡发生在 Ask 端。

> *EN:* Selling Imbalances occur at the Bid; Buying Imbalances occur at the Ask.

<!-- block:image:p064:id=122:w=1458:h=771 -->
![实盘图表 · 原书第 64 页](assets/p064_img061.png)

<!-- block:p:p064:id=123 -->
你可以在我的订单流 (Order Flow) 软件设置中自由开启/关闭买卖失衡显示，并修改触发失衡的百分比阈值。

> *EN:* You have the option to turn on/off the imbalances as well as change the trigger percentage in my Order Flow software settings.

<!-- block:image:p065:id=124:w=1041:h=712 -->
![实盘图表 · 原书第 65 页](assets/p065_img062.png)

<!-- block:p:p065:id=125 -->
如果出现多个连续叠加的堆叠失衡 (Stacked Imbalances)，这便代表一个强劲的支撑位 / 阻力位 (S/R) 区域。这表明买方或卖方曾在该价位极为活跃且力量强大。同时这也意味着，当价格再次回到该区域时，这些强势的买方或卖方很可能再次活跃起来。我们可以预期价格将在该处产生反应。

> *EN:* If there are multiple Stacked Imbalances on top of each other, this represents a strong Support/Resistance zone. It indicates that either Buyers or Sellers were really active and strong at this place. It also implies that when the price comes back into this area again, it is likely that those Strong Buyers/Sellers will become active again. We can expect that there will be a reaction.

<!-- block:p:p065:id=126 -->
该策略的交易方法与前面几种设置非常相似：

> *EN:* The way to trade this is very similar to the previous setups:

<!-- block:p:p065:id=127 -->
1. 将你的订单流图表设置为显示 Bid x Ask。确保你已在指标设置中将买卖失衡 (Imbalances)功能设为“开启”。

> *EN:* 1. Set your Order Flow to show Bid x Ask. Make sure you have the Imbalances turned “on” in the Indicator settings.

<!-- block:p:p065:id=128 -->
2. 如果有超过三个买入失衡或卖出失衡连续堆叠在一起（此为默认设置，你也可以自行修改），即构成一个堆叠失衡 (Stacked Imbalance)，该区域会自动高亮显示。由买入堆叠失衡形成的支撑区 (Support)会以绿色高亮显示；由卖出堆叠失衡形成的阻力区 (Resistance)则会以红色高亮显示。

> *EN:* 2. If there are more than three Buying or Selling Imbalances stacked on top of each other (default setting, which you can change), then it represents a Stacked Imbalance and this zone will automatically get highlighted. A Support zone created by Stacked Buying Imbalances gets highlighted in green. A Resistance zone created by Stacked Selling Imbalances gets highlighted in red.

<!-- block:p:p065:id=129 -->
3. 你首先需要看到价格先远离这些高亮区域，至少在上方或下方走出一两根完整的足迹图 (Footprint) K 线。我个人习惯使用 30 分钟足迹图来进行这一观察。

> *EN:* 3. You need to see the price move away from these highlighted areas first, making at least one or two whole footprints (candles) above or below it. I like to use the 30 Minute footprint chart for this.

<!-- block:p:p066:id=130 -->
4. 随后你需要等待回调。当价格回撤至这一堆叠失衡 (Stacked Imbalance)区域时，便可入场交易。

> *EN:* 4. Then you need to wait for a pullback. When the price returns back to this Stacked Imbalance zone, then you enter your trade.

<!-- block:p:p066:id=131 -->
5. 如果价格从上方回落触及该区域，则顺势做多；如果价格从下方反弹回抽该区域，则顺势做空。红色高亮区域 = 阻力位；绿色高亮区域 = 支撑位。

> *EN:* 5. If the price hit this zone from above, then you enter Long. If it makes a pullback from below, then you go Short. An area highlighted in red = Resistance. An area highlighted in green = Support.

<!-- block:p:p066:id=132 -->
6. 仅交易第一次触及（首次测试）。不要试图对同一个交易价位反复交易超过一次，因为同一价位第二次产生有效反应的概率会大幅降低。

> *EN:* 6. Trade only the first hit (first test). Don’t attempt to trade one trading level more than once as the probability of a second successful reaction to the same level is much lower.

<!-- block:p:p066:id=133 -->
7. 最好在趋势运行过程中，或者在一段趋势即将启动前寻找堆叠失衡。

> *EN:* 7. It is best to look for Stacked Imbalances within a trend or before a trend begins.

<!-- block:p:p066:id=134 -->
此外，这并不要求必须是强势大趋势；只要有一段强劲的单向价格波动即可。

> *EN:* Additionally, it does not need to be a strong trend; a strong one-way price movement will do.

<!-- block:image:p066:id=135:w=1479:h=826 -->
![实盘图表 · 原书第 66 页](assets/p066_img063.png)

<!-- block:h3:p067:id=136 -->
### 实战案例：堆叠失衡 (Stacked Imbalances)
<!-- en: EXAMPLES: Stacked Imbalances -->

<!-- block:p:p067:id=137 -->
示例 #1：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #1: Stacked Imbalances

<!-- block:image:p067:id=138:w=974:h=534 -->
![实盘图表 · 原书第 67 页](assets/p067_img064.jpg)

<!-- block:p:p067:id=139 -->
示例 #2：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #2: Stacked Imbalances

<!-- block:image:p067:id=140:w=1458:h=854 -->
![实盘图表 · 原书第 67 页](assets/p067_img065.png)

<!-- block:p:p068:id=141 -->
示例 #3：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #3: Stacked Imbalances

<!-- block:image:p068:id=142:w=1074:h=602 -->
![实盘图表 · 原书第 68 页](assets/p068_img066.jpg)

<!-- block:p:p068:id=143 -->
示例 #4：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #4: Stacked Imbalances

<!-- block:image:p068:id=144:w=1458:h=831 -->
![实盘图表 · 原书第 68 页](assets/p068_img067.png)

<!-- block:p:p069:id=145 -->
示例 #5：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #5: Stacked Imbalances

<!-- block:image:p069:id=146:w=1458:h=826 -->
![实盘图表 · 原书第 69 页](assets/p069_img068.png)

<!-- block:p:p069:id=147 -->
示例 #6：堆叠失衡 (Stacked Imbalances)

> *EN:* Example #6: Stacked Imbalances

<!-- block:image:p069:id=148:w=1458:h=827 -->
![实盘图表 · 原书第 69 页](assets/p069_img069.png)

<!-- block:h2:p070:id=149 -->
## 交易形态 #5：未完成竞价 (Unfinished Business)
<!-- en: Trading setup #5: Unfinished Business -->

<!-- block:p:p070:id=150 -->
未完成竞价 (Unfinished Business) 代表着市场结构中的一种不完美状态。它表明当价格发生转向时，其所形成的高点或低点并未正常完成构筑。

> *EN:* Unfinished Business represents a market imperfection. It shows that when the price changed its direction, the high or low it created did not form properly.

<!-- block:p:p070:id=151 -->
当市场创出新高或新低时，会经历一个竞价过程，而这一过程需要以特定方式结束。一个正常构筑的高点在 Bid 端必须为 0 手成交，而一个正常构筑的低点在 Ask 端必须为 0 手成交。

> *EN:* There is an Auction process when a new high/low is formed, and this process needs to end in a certain way. A properly formed high needs to have 0 contracts traded at Bid, and a properly formed Low needs to have 0 contracts traded at Ask.

<!-- block:p:p070:id=152 -->
当市场在创出新高或新低后反转，却未出现上述情形时（即买盘报价/主动卖出成交 Bid 与卖盘报价/主动买入成交 Ask均大于 0），这就被称为未完成竞价（Unfinished Business，或称失败拍卖 Failed Auction）。

> *EN:* When the market turns from a new low or high without this happening (Bid AND Ask are both more than 0), it is called an Unfinished Business (or a Failed Auction).

<!-- block:p:p070:id=153 -->
我的软件通过在此处绘制绿色或红色虚线，让这一现象一目了然：

> *EN:* My software makes this easy to spot by drawing a dotted green or red line there:

<!-- block:image:p070:id=154:w=823:h=938 -->
![实盘图表 · 原书第 70 页](assets/p070_img070.png)

<!-- block:p:p070:id=155 -->
接下来，我将向你展示几个运用未完成竞价（Unfinished Business）的实用技巧。我并没有单纯依靠未完成竞价进行交易的独立策略；相反，我主要用它来辅助验证其他交易形态。

> *EN:* Now I am going to show you a few tips for how you can use Unfinished Business. I don’t have a trading setup based solely on trading Unfinished Business; instead, I use it primarily to support other trade setups.

<!-- block:p:p070:id=156 -->
关于未完成竞价，最需要记住的一点是它就像一块磁铁。价格会被它吸引，一旦价格接近该位置，就很可能会直接穿越过去。

> *EN:* The main thing to remember about Unfinished Business is that it works like a magnet. The price is drawn towards it, and if it comes close, it is likely to move through it.

<!-- block:p:p071:id=157 -->
那么，既然未完成竞价具有磁铁般的吸引效应，我们该如何利用这一信息呢？主要有以下几种方法：

> *EN:* So, if Unfinished Business works as a magnet, how do we use this information? There are several ways:

<!-- block:li:p071:id=158 -->
- 止盈（Take Profit）
  > *EN:* Take Profit

<!-- block:li:p071:id=159 -->
- 止损（Stop Loss）
  > *EN:* Stop Loss

<!-- block:li:p071:id=160 -->
- 趋势确认（Confirmation）
  > *EN:* Confirmation

<!-- block:li:p071:id=161 -->
- 规避糟糕交易的警示（Warning against bad trades）
  > *EN:* Warning against bad trades

<!-- block:h3:p071:id=162 -->
### 止盈
<!-- en: Take Profit -->

<!-- block:p:p071:id=163 -->
如果你正持有一笔盈利单并考虑获利了结，可以先检查一下价格是否正在朝未完成竞价的位置移动。如果是，那么你可以将持仓时间稍微延长一点，直到价格测试该未完成竞价位置——因为它理应起到磁吸效应。这有助于你将止盈目标多延伸几个点（pips）。不过也要注意，如果未完成竞价距离当前位置过远，市场并不能保证一定会去测试它。这种延伸止盈目标的技巧，在价格已经靠近未完成竞价区域时效果最佳。

> *EN:* If you are in a profitable trade and you are thinking about taking your profit, you can check if the price is moving towards Unfinished Business. If it is, then you might remain in your position a little bit longer until the price tests the Unfinished Business—because it should work as a magnet. This can help you to stretch your Take Profit by a few pips. Be careful, though, as there is no guarantee the market will test the Unfinished Business if it is too far away. This technique for extending your take profit works best if the price is already close to the Unfinished Business.

<!-- block:image:p071:id=164:w=1458:h=785 -->
![实盘图表 · 原书第 71 页](assets/p071_img071.png)

<!-- block:p:p071:id=165 -->
我在一段实盘交易视频中使用过这个方法，你可以在我为你准备的网页上找到它（https://www.trader-dale.com/of-book/）。

> *EN:* I was using this method in a live trading video, which you can find on the webpage I made for you (https://www.trader-dale.com/of-book/)

<!-- block:p:p072:id=166 -->
这段视频的标题是“LIVE: Trading JPY Futures - Trailing Position and Delta Divergence”（《实盘：日元期货交易——移动持仓管理与 Delta 背离》）。

> *EN:* This particular video is called “LIVE: Trading JPY Futures - Trailing Position and Delta Divergence.”

<!-- block:h3:p072:id=167 -->
### 止损
<!-- en: Stop Loss -->

<!-- block:p:p072:id=168 -->
在决定将止损（Stop Loss）放在哪里时，请牢记未完成竞价就像一块磁铁。如果你设置的止损位（SL）使得未完成竞价正好位于其后方，那么一旦价格接近你的止损位，极有可能会直接打穿它——去测试后方的未完成竞价位置。

> *EN:* When you are deciding where to place your Stop Loss, bear in mind that Unfinished Business works like a magnet. If you place your SL in a way that the Unfinished Business is behind it, then if the price comes close to your SL, it will most likely shoot past it—to test the Unfinished Business.

<!-- block:image:p072:id=169:w=1407:h=769 -->
![实盘图表 · 原书第 72 页](assets/p072_img072.png)

<!-- block:p:p072:id=170 -->
我并不是说自己总是严格遵守这些关于未完成竞价的规则，因为这并不是我的核心交易策略。我使用未完成竞价，主要是为了读懂图表、感知盘面正在发生什么，并尽可能完整地构建我对后市走势的预期。没有哪笔交易是完美无缺的，盘面上总会出现一些你不希望看到的情况。但你需要权衡利弊，并最终决定这笔交易是否值得承担风险。

> *EN:* I am not saying I always stick to these rules regarding the Unfinished Business as this is not my main trading strategy. I use Unfinished Business mostly to read the charts, feel what is going on, and make the best picture of what I expect to occur. No trade is perfect, and there will always be something you won’t like. But you need to weigh the pros and cons and decide in the end whether the trade is worth taking the risk.

<!-- block:h3:p072:id=171 -->
### 趋势确认
<!-- en: Confirmation -->

<!-- block:p:p072:id=172 -->
牢记未完成竞价具有磁吸效应，你还可以用它来确认趋势。设想你持有一笔多单，价格向上运行后出现反转，开始朝对你不利的方向移动。未完成竞价可以帮助你判断这大概率只是一次回调，还是趋势已经发生改变。如果你在反转顶部看到了未完成竞价，那么价格很可能只是暂时转向，之后大概率会继续向上运行，去测试该未完成竞价位置（磁铁）。

> *EN:* Bearing in mind that Unfinished Business works as a magnet, you can also use it to confirm a trend. Imagine you are in a Long position and the price goes upwards but then it reverses and it starts going against you. Unfinished Business can help you identify whether this is most likely just a pullback or if this is a change of a trend. If you see Unfinished Business at the top of the reversal, then the price probably turned temporarily. It will likely continue upwards again to test the Unfinished Business (magnet).

<!-- block:image:p073:id=173:w=1454:h=810 -->
![实盘图表 · 原书第 73 页](assets/p073_img073.png)

<!-- block:p:p073:id=174 -->
我也在名为“LIVE: Trading JPY Futures -Trailing Position and Delta Divergence”（《实盘：日元期货交易——移动持仓管理与 Delta 背离》）的实盘交易视频中使用了这一方法（https://www.trader-dale.com/of-book/）。

> *EN:* I also used this approach in the live trading session video called “LIVE: Trading JPY Futures - Trailing Position and Delta Divergence.” (https://www.trader-dale.com/of-book/)

<!-- block:h3:p073:id=175 -->
### 规避糟糕入场的警示
<!-- en: Warning against Entering a Bad Trade -->

<!-- block:p:p073:id=176 -->
未完成竞价同样可以警示你避免介入糟糕的交易。其背后的逻辑依然是：未完成竞价就像一块磁铁，一旦价格靠近，就极有可能去测试它。

> *EN:* The Unfinished Business can also warn you against entering a bad trade. Again, the logic is that Unfinished Business works as a magnet, and if the price comes close, it will most likely test it.

<!-- block:p:p073:id=177 -->
简而言之，当下方存在未完成竞价时，你不希望入场做多；同样，当你的入场位上方存在未完成竞价时，你也不希望入场做空。

> *EN:* Simply put, you don’t want to enter a Long trade when there is the Unfinished Business below and you don’t want to enter a Short trade when there is the Unfinished Business above your entry.

<!-- block:p:p073:id=178 -->
为什么？因为未完成竞价具有磁吸效应，贸然入场做这样的交易，你将面临价格直接穿透入场位、前去测试未完成竞价的风险。

> *EN:* Why? Because Unfinished Business works as a magnet, and by entering such a trade you would risk the price shooting past your trade entry to test the Unfinished Business.

<!-- block:image:p074:id=179:w=1407:h=772 -->
![实盘图表 · 原书第 74 页](assets/p074_img074.png)

<!-- block:p:p074:id=180 -->
下方还有更多未完成竞价的实战案例。请留意价格是如何倾向于触及这些区域，并修复未完成竞价所代表的市场结构缺陷的。

> *EN:* Below are some more examples of Unfinished Business. Notice how the price has the tendency to hit those areas and fix the market imperfection that Unfinished Business represents.

<!-- block:h3:p075:id=181 -->
### 实战案例：未完成竞价
<!-- en: EXAMPLES: Unfinished Business -->

<!-- block:p:p075:id=182 -->
案例 #1：未完成竞价

> *EN:* Example #1: Unfinished Business

<!-- block:image:p075:id=183:w=1406:h=768 -->
![实盘图表 · 原书第 75 页](assets/p075_img075.png)

<!-- block:p:p075:id=184 -->
示例 #2：未完成竞价 (Unfinished Business)

> *EN:* Example #2: Unfinished Business

<!-- block:image:p075:id=185:w=1404:h=772 -->
![实盘图表 · 原书第 75 页](assets/p075_img076.png)

<!-- block:p:p076:id=186 -->
示例 #3：未完成竞价 (Unfinished Business)

> *EN:* Example #3: Unfinished Business

<!-- block:image:p076:id=187:w=1403:h=773 -->
![实盘图表 · 原书第 76 页](assets/p076_img077.png)

<!-- block:p:p076:id=188 -->
示例 #4：未完成竞价 (Unfinished Business)

> *EN:* Example #4: Unfinished Business

<!-- block:image:p076:id=189:w=1407:h=768 -->
![实盘图表 · 原书第 76 页](assets/p076_img078.png)

<!-- block:p:p077:id=190 -->
示例 #5：未完成竞价 (Unfinished Business)

> *EN:* Example #5: Unfinished Business

<!-- block:image:p077:id=191:w=1406:h=770 -->
![实盘图表 · 原书第 77 页](assets/p077_img079.png)

<!-- block:p:p077:id=192 -->
示例 #6：未完成竞价 (Unfinished Business)

> *EN:* Example #6: Unfinished Business

<!-- block:image:p077:id=193:w=1410:h=775 -->
![实盘图表 · 原书第 77 页](assets/p077_img080.png)

<!-- block:p:p078:id=194 -->
示例 #7：未完成竞价 (Unfinished Business)

> *EN:* Example #7: Unfinished Business

<!-- block:image:p078:id=195:w=1458:h=817 -->
![实盘图表 · 原书第 78 页](assets/p078_img081.png)

<!-- block:p:p078:id=196 -->
尽管我花了相当大的篇幅来讨论未完成竞价 (Unfinished Business) 的各种用法，但我依然建议你首先把精力放在其他交易形态上。那些才是独立且经过实战验证的交易形态。未完成竞价只是一种额外参考——算是一个加分项。这种方法仅用于帮助你解读市场并辅助你的交易决策。你的交易应当建立在其他策略之上，而未完成竞价只应作为其中的补充工具来使用。

> *EN:* Even though I spent quite a lot of space talking about various uses of Unfinished Business, I would still advise you to focus on the other setups first. Those are standalone and proven trading setups. Unfinished Business is something extra—a bonus. It is an approach that only helps you read the market and helps with your decision-making. Your trading should be based on other strategies, and Unfinished Business should be used as an addition to that.
