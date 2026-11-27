---
book_id: "03-order-flow"
chapter_id: "ch-05-td-order-flow-special-features"
chapter_index: 5
title_cn: "TD 订单流——特色功能"
title_en: "TD Order Flow – Special Features"
start_page: 32
end_page: 42
image_count: 12
summary_cn: "本章重点介绍了作者专属订单流（Order Flow）软件的特色功能，包括适配外汇市场的订单流视图、通过颜色深浅凸显机构大资金活动的成交量簇（Volume Clusters），以及自动黄色高亮标注的多重高成交量节点（Multiple HVN）。此外，本章还详细讲解了基于对角线对比原理的买卖失衡（Imbalance）判定标准与堆叠失衡（Stacked Imbalance）的基本概念，帮助交易者更直观地识别关键支撑位/阻力位（S/R）及市场激进动能。"
takeaways_cn:
  - "外汇订单流应用：虽然外汇数据源（如 NinjaTrader）通常只提供总成交量而不拆分买卖盘（Bid/Ask）成交量，但配合订单流展示依然能带来显著的实战优势。"
  - "成交量簇（Volume Clusters）可视化：软件依据成交量大小采用深浅着色，颜色越深代表成交越密集，往往是大型机构及算法积极交投的强支撑位/阻力位（S/R）区域。"
  - "多重高成交量节点（Multiple HVNs）：当连续足迹图（Footprint）在同一价位重合出现两个或更多高成交量节点（双节点、三节点等）时，软件会自动以黄色高亮标出，形成高强度的关键价位。"
  - "买卖失衡（Imbalances）的对角线判读：足迹图采用对角线对比 Bid 与 Ask；当主动买入成交（Ask）或主动卖出成交（Bid）达到对角线另一侧成交量的 300% 及以上时，该数值以蓝色标注，常见于强势趋势的起点与行进途中。"
  - "堆叠失衡（Stacked Imbalances）：当三个或更多连续价位的单元格出现纵向叠加的买卖失衡时，即构成堆叠失衡。"
---

# 05. TD 订单流——特色功能
###### TD Order Flow – Special Features · 原书第 32–42 页

> [!SUMMARY] 本章导读
> 本章重点介绍了作者专属订单流（Order Flow）软件的特色功能，包括适配外汇市场的订单流视图、通过颜色深浅凸显机构大资金活动的成交量簇（Volume Clusters），以及自动黄色高亮标注的多重高成交量节点（Multiple HVN）。此外，本章还详细讲解了基于对角线对比原理的买卖失衡（Imbalance）判定标准与堆叠失衡（Stacked Imbalance）的基本概念，帮助交易者更直观地识别关键支撑位/阻力位（S/R）及市场激进动能。
>
> - 外汇订单流应用：虽然外汇数据源（如 NinjaTrader）通常只提供总成交量而不拆分买卖盘（Bid/Ask）成交量，但配合订单流展示依然能带来显著的实战优势。
> - 成交量簇（Volume Clusters）可视化：软件依据成交量大小采用深浅着色，颜色越深代表成交越密集，往往是大型机构及算法积极交投的强支撑位/阻力位（S/R）区域。
> - 多重高成交量节点（Multiple HVNs）：当连续足迹图（Footprint）在同一价位重合出现两个或更多高成交量节点（双节点、三节点等）时，软件会自动以黄色高亮标出，形成高强度的关键价位。
> - 买卖失衡（Imbalances）的对角线判读：足迹图采用对角线对比 Bid 与 Ask；当主动买入成交（Ask）或主动卖出成交（Bid）达到对角线另一侧成交量的 300% 及以上时，该数值以蓝色标注，常见于强势趋势的起点与行进途中。
> - 堆叠失衡（Stacked Imbalances）：当三个或更多连续价位的单元格出现纵向叠加的买卖失衡时，即构成堆叠失衡。

<!-- block:p:p032:id=0 -->
接下来，我将继续介绍更多实用的订单流（Order Flow）功能。不过这一次，这些功能并非市面上常见的标准配置，而是我专属的订单流软件所独有的。

> *EN:* Here I will continue describing more useful Order Flow features. But this time, the features won’t be standard; instead, they are unique to my Order Flow software.

<!-- block:h2:p032:id=1 -->
## 外汇市场的订单流应用
<!-- en: Order Flow for Forex -->

<!-- block:p:p032:id=2 -->
我的订单流软件最独特的功能之一，就是你可以将其直接应用于外汇交易。

> *EN:* One of my Order Flow software's most unique features is that you can use it for trading Forex.

<!-- block:p:p032:id=3 -->
这在市场上并不多见，因为订单流主要用于具有集中交易所数据的品种（如期货市场）。

> *EN:* This is not very common because Order Flow is primarily used with centralized data (Futures).

<!-- block:p:p032:id=4 -->
不过，NinjaTrader 拥有优质的外汇数据源，能够提供可靠的成交量信息。正因如此，我们得以利用这一数据源对订单流工具进行适配调整，使其在外汇市场中同样适用！

> *EN:* Still, NinjaTrader has a good Forex data feed with reliable volume information. We were able to use this and adjust the Order Flow to work even with Forex!

<!-- block:p:p032:id=5 -->
他们提供的外汇数据并不拆分买盘（Bid）与卖盘（Ask）成交量，而只提供总成交量（即 Bid 成交量与Ask 成交量之和）。因此，在交易外汇时，你无法使用订单流的全部功能（即那些依赖 Bid 和 Ask 独立数据的功能）。尽管如此，总成交量数据依然极具实战价值，订单流即便在没有独立买卖盘成交量数据的情况下，也能为你带来巨大的交易优势。

> *EN:* The Forex data they prove does not give Bid and Ask volume, only Total Volume (= sum of Bid and Ask). For this reason, you cannot use all the Order Flow functions when trading Forex (functions using Bid and Ask). Still, the Volume data is extremely useful, and the Order Flow gives you a tremendous edge even without separate Bid and Ask volume.

<!-- block:p:p032:id=6 -->
结合外汇成交量数据的订单流图表显示如下：

> *EN:* Order Flow used with Forex Volume data looks like this:

<!-- block:image:p032:id=7:w=1046:h=567 -->
![实盘图表 · 原书第 32 页](assets/p032_img021.png)

<!-- block:p:p032:id=8 -->
每个单元格均显示对应价位的成交量；某一价位上的成交量越大，其底色阴影就越深。

> *EN:* Every cell shows volumes that were traded at the given price level; the heavier the volume at a given price point the darker the shade.

<!-- block:h2:p033:id=9 -->
## 成交量簇（Volume Clusters）
<!-- en: Volume Clusters -->

<!-- block:p:p033:id=10 -->
在利用订单流进行交易时，密切关注高成交量区域以及低成交量区域至关重要。但如果你仅仅盯着各个单元格里的数字看，而不借助任何视觉辅助工具，这几乎是不可能完成的。为此，我在设计软件时加入了高成交量自动识别功能，通过更深的颜色将大成交量区域凸显出来。这样一来，你就能一眼迅速定位高成交量区域。

> *EN:* When trading with the Order Flow, it is very important to pay attention to heavy volume areas as well as low volume areas. This would be almost impossible if you just looked at the numbers in each cell without having any visual help. For this reason, I designed my software to recognize heavy volumes and use darker colors to make the heavy volume areas stand out. This way, you can immediately identify heavy volume areas at a glance.

<!-- block:p:p033:id=11 -->
当某个区域的颜色明显深于周围区域时，这就标记出了大型交易机构及其交易算法极有可能正在积极博弈成交的位置。

> *EN:* When there is an area that is way darker than the surrounding areas, it marks a place where the BIG trading institutions and their algorithms were most likely actively trading.

<!-- block:p:p033:id=12 -->
这些位置是需要重点追踪的关键区域，因为它们往往代表着强力的支撑位与阻力位（S/R）区间。

> *EN:* Those are critical areas to keep track of as they often represent strong Support and Resistance zones.

<!-- block:image:p033:id=13:w=950:h=499 -->
![实盘图表 · 原书第 33 页](assets/p033_img022.png)

<!-- block:p:p033:id=14 -->
这种深浅渐变的着色机制同样应用于 Bid x Ask（买卖盘对比）视图中，正如你在下方图表中所看到的那样。

> *EN:* Those darker and lighter shades are also used on the Bid x Ask visualization as you can see in the chart that follows.

<!-- block:p:p034:id=15 -->
成交量越大，单元格颜色就越深：

> *EN:* The heavier the volumes the darker the color:

<!-- block:image:p034:id=16:w=940:h=552 -->
![实盘图表 · 原书第 34 页](assets/p034_img023.png)

<!-- block:h2:p034:id=17 -->
## 多重高成交量节点（Multiple HVN）
<!-- en: Multiple High Volume Nodes (HVN) -->

<!-- block:p:p034:id=18 -->
在每一根足迹图（Footprint）K线中，有一个极其重要的位置，那就是高成交量节点（HVN）。它是绝大多数成交量（买盘 Bid 与卖盘 Ask 之和）集中成交的价位。

> *EN:* A very important place in every footprint is the High Volume Node. It is the place where most of the volumes got traded (Bid and Ask combined).

<!-- block:p:p034:id=19 -->
当连续多根足迹图中，有两个或更多的高成交量节点（HVN）恰好重合在同一价位时，就会形成一个极其强力的关键位。两个节点重合时，我称之为“双节点（Double Node）”；三个节点重合时，则称为“三节点（Triple Node）”，以此类推……我的软件会自动检测这些多重高成交量节点（Multiple HVNs），并用黄色将其高亮标出。这样一来，你第一眼就能快速将它们识别出来。

> *EN:* An extremely strong level is formed when two or more High Volume Nodes meet at the same price in consecutive footprints. When two nodes meet, I call it a Double Node, when it is three nodes, then a Triple Node, etc… My software automatically detects those Multiple HVNs and highlights them in yellow. This way, you can quickly identify them at first sight.

<!-- block:p:p034:id=20 -->
在我的订单流分析体系中，这些多重高成交量节点意义重大，因为它们往往构成了强有力的支撑位与阻力位（S/R）区域。

> *EN:* Those Multiple HVNs are very significant in my Order Flow analysis because they often represent strong Support and Resistance zones.

<!-- block:image:p035:id=21:w=1053:h=517 -->
![实盘图表 · 原书第 35 页](assets/p035_img024.png)

<!-- block:h2:p035:id=22 -->
## 买卖失衡（Imbalances）
<!-- en: Imbalances -->

<!-- block:p:p035:id=23 -->
买卖失衡（Imbalances）是追踪市场情绪的绝佳工具。唯有借助订单流，你才能洞悉如此精细的市场微观结构细节！

> *EN:* Imbalances are a great way of tracking market sentiment. Only with Order Flow will you be able to see this type of market detail!

<!-- block:p:p035:id=24 -->
所谓买卖失衡，是指买方比卖方明显更加激进，或者卖方比买方明显更加激进的状态。

> *EN:* An Imbalance is when Buyers are way more aggressive than Sellers or when Sellers are more aggressive than Buyers.

<!-- block:p:p035:id=25 -->
如果买方远比卖方激进（即主动买入成交 Ask 达到主动卖出成交 Bid 的 300% 或以上），那么Ask 一侧的数字就会以蓝色显示。

> *EN:* If Buyers are way more aggressive than Sellers (Ask is 300% or larger than the Bid), then the number on the Ask is printed in BLUE.

<!-- block:p:p035:id=26 -->
如果卖方远比买方激进（即主动卖出成交 Bid 达到主动买入成交 Ask 的 300% 或以上），那么Bid 一侧的数字就会以蓝色显示。

> *EN:* If Sellers are more aggressive than Buyers (Bid is 300% or larger than the Ask), then the number on the Bid is printed in BLUE.

<!-- block:p:p035:id=27 -->
Bid x Ask 订单流是沿对角线方向进行对比的，这意味着买卖失衡的比较方式如下图所示（这也是阅读订单流足迹图的标准方式——对角线读法）：

> *EN:* Bid x Ask Order Flow is compared diagonally, which means that Imbalances are compared as shown below (this is also how you read the Order Flow footprint—diagonally):

<!-- block:image:p036:id=28:w=814:h=562 -->
![实盘图表 · 原书第 36 页](assets/p036_img025.png)

<!-- block:p:p036:id=29 -->
上图展示了两处买卖失衡（Imbalances）。一处位于第二行，另一处位于第三行。原因在于：13 是 2 的 300% 以上，而 61 也是 14 的 300% 以上。

> *EN:* The picture above shows two Imbalances. One Imbalance is in the second row and the other one is in the third. The reason is: 13 is 300% or more than 2, and 61 is 300% or more than 14.

<!-- block:p:p036:id=30 -->
你经常会在一段强劲且激进的趋势启动初期，以及趋势延续的运行过程中看到买卖失衡的出现。

> *EN:* You will often see Imbalances at the start of a strong and aggressive trend and within the trend itself.

<!-- block:image:p036:id=31:w=1458:h=829 -->
![实盘图表 · 原书第 36 页](assets/p036_img026.png)

<!-- block:h2:p036:id=32 -->
## 堆叠失衡（Stacked Imbalances）
<!-- en: Stacked Imbalances -->

<!-- block:p:p036:id=33 -->
堆叠失衡（Stacked Imbalances）是指三个或更多出现买卖失衡的单元格在纵向上连续叠加排列。学会识别出这些区域对我们交易员来说极为重要，因为它们往往代表着强有力的支撑位与阻力位（S/R）区域。

> *EN:* Stacked Imbalances are three or more cells with imbalances on top of each other. Learning to spot these areas is extremely important to us traders because they often represent strong Support and Resistance zones.

<!-- block:p:p037:id=34 -->
堆叠失衡（Stacked Imbalance）是市场中某一方（买方或卖方）占据主导并掌握控制权的信号。这些买方或卖方力量非常强大、态度激进，并且下定决心要推动价格朝他们期望的方向运行。

> *EN:* Stacked Imbalances are a sign that one side of the market (Buyers or Sellers) is dominating and in control. Those Buyers or Sellers are really strong, aggressive, and determined to push the price their way.

<!-- block:p:p037:id=35 -->
我的订单流软件会自动高亮标出出现堆叠失衡的区域。这些区域代表着强有力的支撑位与阻力位区域。

> *EN:* My Order Flow software automatically highlights areas with Stacked Imbalances. Those areas represent strong Support and Resistance zones.

<!-- block:image:p037:id=36:w=1469:h=925 -->
![实盘图表 · 原书第 37 页](assets/p037_img027.png)

<!-- block:h2:p037:id=37 -->
## 未完成竞价（Unfinished Business）
<!-- en: Unfinished Business -->

<!-- block:p:p037:id=38 -->
我的订单流软件的另一项独特功能是，它能够自动检测未完成竞价（Unfinished Business，即失败拍卖）。

> *EN:* Another unique feature of my Order Flow software is that it automatically detects Unfinished Businesses (Failed Auctions).

<!-- block:p:p037:id=39 -->
未完成竞价代表一种市场瑕疵。它表明刚刚形成的高点或低点并未以规范、完整的方式形成。

> *EN:* Unfinished Business represents a market imperfection. It shows that the high or low, which was just formed, was not formed properly.

<!-- block:p:p037:id=40 -->
我所说的“规范形成”是什么意思呢？

> *EN:* What do I mean by “formed properly”?

<!-- block:p:p037:id=41 -->
每一根足迹图（Footprint）K 线都代表一个竞价过程。这个过程需要以特定的方式结束。一个规范形成的高点需要在买盘报价（Bid，主动卖出）一侧的成交量为 0 手合约，而一个规范形成的低点则需要在卖盘报价（Ask，主动买入）一侧的成交量为 0 手合约。

> *EN:* Every footprint represents an auction process. This process needs to end in a certain way. A properly formed high needs to have 0 contracts traded at the Bid, and a properly formed Low needs to have 0 contracts traded on the Ask.

<!-- block:p:p038:id=42 -->
当市场在未出现上述情况时就从新高或新低处反转，这就被称为未完成竞价（Unfinished Business，或称为失败拍卖）。

> *EN:* When the market turns from a new low or high without this happening, it is called Unfinished Business (or a Failed Auction).

<!-- block:p:p038:id=43 -->
这是市场倾向于去修复的一种瑕疵。价格往往会再次回到这些位置“完成未竟的竞价”。你可以把这些区域看作对价格具有某种磁吸效应的位置。

> *EN:* It is an imperfection that the market tends to fix. The price has a tendency to revisit such places and “finish the business.” You can think of these areas as a sort of magnet to the price.

<!-- block:p:p038:id=44 -->
我的订单流软件会自动识别这些区域并在那里画一条线。这条线会一直保留在图表上，直到价格重新回测该位置并修复这一市场瑕疵为止。

> *EN:* My Order Flow automatically detects these areas and draws a line there. This line is left in place until the price revisits it and fixes this market imperfection.

<!-- block:image:p038:id=45:w=1451:h=807 -->
![实盘图表 · 原书第 38 页](assets/p038_img028.png)

<!-- block:p:p038:id=46 -->
让我给你举一个我近期在欧元期货（EUR Futures）上进行的实盘交易案例。

> *EN:* Let me give you a live trading example from one of my recent trades on EUR Futures.

<!-- block:h3:p038:id=47 -->
### 案例：未完成竞价（Unfinished Business）
<!-- en: EXAMPLE: Unfinished Business -->

<!-- block:p:p038:id=48 -->
当时我持有一笔空单，正在决定是直接赚取 10 个点（pip）平仓止盈，还是分别在盈利 10 个点和20 个点时各平掉一半仓位。由于图表此前反转的位置存在一个未完成竞价，我决定只落袋这 10 个点的利润。如果试图博取更多利润，风险会很大，因为该未完成竞价可能会像磁铁一样把价格向上吸引（朝不利于我空单的方向运行）。

> *EN:* I was in a Short trade, and I was deciding whether to take a 10 pip profit or take a half profit at both 10 and 20 pips. Because there was Unfinished Business where the chart had previously turned, I decided to take just the 10 pip profit. It would have been risky to try to go for more because the Unfinished Business could work like a magnet and drive the price upwards (against my Short).

<!-- block:p:p039:id=49 -->
以下是来自实盘交易视频的截图：

> *EN:* Here is a screenshot from the live session video:

<!-- block:image:p039:id=50:w=1445:h=876 -->
![实盘图表 · 原书第 39 页](assets/p039_img029.png)

<!-- block:p:p039:id=51 -->
图中显示了未完成竞价（绿色虚线）以及一个红色箭头，那是我画出来用于演示该位置接下来可能发生的情况。

> *EN:* The picture shows the Unfinished Business (the green dotted line) and a red arrow, which I drew to demonstrate what could happen there.

<!-- block:p:p039:id=52 -->
随后，该未完成竞价果然起到了磁铁般的作用，价格向上运行并对其进行了回测，如下图所示：

> *EN:* Later, the Unfinished Business did end up working as a magnet, and the price went upwards to test it as shown here:

<!-- block:image:p039:id=53:w=1449:h=565 -->
![实盘图表 · 原书第 39 页](assets/p039_img030.png)

<!-- block:p:p039:id=54 -->
这使我得以在价格反转、开始对我不利之前，带着利润顺利离场。

> *EN:* This allowed me to quit the trade with a profit before the price would have turned against me.

<!-- block:p:p040:id=55 -->
许多人在听说“未完成竞价”时，第一反应就是把它当成交易的“圣杯”。遗憾的是，事实并非如此。原因在于，价格完全有可能远离未完成竞价走出一大段距离，而根本不去回测它。

> *EN:* The first thing many people think when they hear about Unfinished Business is that this is the Holy Grail. Unfortunately, it does not work like that. The reason is that the price could move quite a significant distance away from the Unfinished Business without actually testing it.

<!-- block:p:p040:id=56 -->
在我的交易中，我并不会过度依赖未完成竞价指标。我并不把它视作圣杯，而是将其视为制定交易决策时的一个小帮手，正如上面展示的这笔交易一样。

> *EN:* In my trading, I don’t rely on the Unfinished Business indicator too much. Instead of a Holy Grail, I consider it a small helper when making trading decisions as in the trade illustrated above.

<!-- block:h2:p040:id=57 -->
## 大单过滤器（Trades Filter）
<!-- en: Trades Filter -->

<!-- block:p:p040:id=58 -->
这项独特的功能会过滤掉市场中的所有噪音，只保留最大规模的成交（即我们想要追踪的机构大资金的交易）。

> *EN:* This unique feature filters out all the noise from the market and leaves only the biggest trades (trades of the BIG guys we want to track).

<!-- block:p:p040:id=59 -->
它让订单流（Order Flow）变得易于解读，而且你可以确保自己不会错过任何重大的市场异动！只要有机构大资金入场，大单过滤器（Trades Filter）上就会显示出来。

> *EN:* It makes the Order Flow easy to read, and you can be sure you won’t miss any significant market action! When the BIG guys are present, it will show on the Trades Filter.

<!-- block:p:p040:id=60 -->
你可以按自己的喜好任意设置该过滤器，具体取决于你想过滤掉多少“噪音”。我个人更倾向于将其设置为仅显示最具分量的交易订单。

> *EN:* You can set the Filter anyway you like—depending on how much “noise” you want to filter out. I personally prefer to set it in a way that only the most significant trading orders show.

<!-- block:p:p040:id=61 -->
这意味着在欧元期货（EUR Futures，我最喜欢的日内交易品种）上，我将大单过滤器设为 25。也就是说，它只显示成交量达到 25 手及以上合约的实际成交记录。

> *EN:* This means that on EUR Futures (my favorite day trading instrument) I have the Trades Filter set to 25. This means it only shows executed trades that were 25+ contracts.

<!-- block:p:p040:id=62 -->
你可能会说 25 手合约并不算多，你说得没错。但你需要考虑到这一点：机构投资者更倾向于使用冰山订单（Iceberg Order）来建仓。这意味着他们会通过多笔拆分的订单来开仓，而不是像散户交易员那样只下单一的一笔订单。

> *EN:* You may say that 25 contracts are not that much and you are right. But you need to consider this: Institutions prefer to enter their trading positions using Iceberg orders. This means that they open positions with multiple orders rather than with one single order like a retail trader.

<!-- block:p:p040:id=63 -->
但是，当时间紧迫、机构需要迅速进场交易时，他们没有条件使用冰山订单（Iceberg Order），因此必须以更大的仓位规模入场交易。这些大额订单正是我们用大单过滤器（Trades Filter）追踪的目标。

> *EN:* But when there is not much time, and the institutions need to get into their trade quickly, they don’t have the luxury of Iceberg orders and they need to enter their trades using bigger position sizes. Those larger orders are the ones we track with the Trades Filter.

<!-- block:p:p040:id=64 -->
在本书后面的内容中，我将向你展示一套完全基于大单过滤器（Trades Filter）的绝佳交易策略。

> *EN:* Later in this book, I will show you an excellent trading strategy based solely on the Trades Filter.

<!-- block:image:p041:id=65:w=1458:h=726 -->
![实盘图表 · 原书第 41 页](assets/p041_img031.png)

<!-- block:h2:p041:id=66 -->
## 累积 Delta (CD)
<!-- en: Cumulative Delta -->

<!-- block:p:p041:id=67 -->
这是一个独立指标，通常并不包含在订单流软件中。但它与订单流配合得如此默契，若不将两者结合使用未免太可惜了！正因如此，我决定将这个独立指标添加到我的订单流软件中，以便你能够将两者搭配使用。

> *EN:* This is a separate indicator, which is usually not a part of Order Flow software. But it works so nicely with the Order Flow that it would be a shame not to use these two together! For this reason, I decided to add this standalone indicator to my Order Flow software so you can use them together.

<!-- block:p:p041:id=68 -->
累积 Delta（CD）会绘制出主动卖出成交（Bid）与主动买入成交（Ask）之间的差值。你可以这样理解它（尽管正如你之前学到的，这种说法并非 100% 严谨）：累积 Delta反映的是买方与卖方力量之间的差值。

> *EN:* The Cumulative Delta prints the difference between the Bid and Ask. You can think of it this way (even though it is not 100% correct, as you have already learned): Cumulative Delta identifies the difference between Buyers and Sellers.

<!-- block:p:p041:id=69 -->
如果入场的激进买方更多，那么累积 Delta 就会上升；如果激进卖方多于买方，那么它就会下降。

> *EN:* If there are more aggressive Buyers jumping in, then the Cumulative Delta is rising. If there are more aggressive Sellers than Buyers, then it is falling.

<!-- block:p:p041:id=70 -->
最佳做法是在强支撑位和阻力位（S/R）区域附近观察累积 Delta。如果强力的买方或卖方开始在那里建仓，净主动成交差（Delta）就会为你揭示出来！

> *EN:* It is best to watch the Cumulative Delta around strong Support and Resistance zones. If strong Buyers or Sellers start to enter their trading positions there, then Delta will show you!

<!-- block:p:p041:id=71 -->
我个人非常喜欢在 1 分钟图（1 Minute）上寻找价格与 Delta 之间的背离。

> *EN:* What I really like is to look for divergences between price and Delta on the 1 Minute chart.

<!-- block:h3:p042:id=72 -->
### 示例：累积 Delta
<!-- en: EXAMPLE: Cumulative Delta -->

<!-- block:p:p042:id=73 -->
价格正在向下运行，但累积 Delta 却在走高。这告诉我，即使价格仍在下跌，但已有买方正在入场做多，价格很可能会反转并掉头向上。

> *EN:* The price is heading downwards, but the Cumulative Delta is going up. This tells me that even though the price is going down, there are Buyers entering Long and the price will most likely reverse and turn upwards.

<!-- block:p:p042:id=74 -->
最佳做法是在支撑位和阻力位（S/R）区域附近寻找价格与 Delta 之间的背离。

> *EN:* It is best to look for price x Delta divergences around Support and Resistance zones.

<!-- block:image:p042:id=75:w=1089:h=477 -->
![实盘图表 · 原书第 42 页](assets/p042_img032.png)
