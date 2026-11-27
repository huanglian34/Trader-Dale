---
book_id: "03-order-flow"
chapter_id: "ch-06-order-flow-trading-workspace"
chapter_index: 6
title_cn: "订单流——交易工作区"
title_en: "Order Flow – Trading Workspace"
start_page: 43
end_page: 44
image_count: 1
summary_cn: "本章详细介绍了作者本人用于实战的订单流（Order Flow）四联动图表工作区布局。通过将 30 分钟宏观足迹图（含大单过滤器与日级别成交量分布）、5 分钟进出场精细 Bid×Ask 足迹图以及 1 分钟价格与累积 Delta 图表有机结合，交易者可以兼顾市场全局结构与微观订单成交细节。"
takeaways_cn:
  - "四图表联动布局：订单流屏幕上的四个图表相互联动，始终同步显示同一交易品种，实现多维度协同分析。"
  - "左上角 30 分钟全局足迹图：采用“总成交量”（Bid + Ask）模式呈现宏观背景，配合足迹图下方净主动成交差 (Delta)、左侧日级别成交量分布以及底部汇总栏，快速把握大局。"
  - "右上角 5 分钟精细进出场图：在单元格中分别展示主动卖出成交 (Bid) 与主动买入成交 (Ask)，专用于精准捕捉实时成交订单并执行进出场。"
  - "左下角 30 分钟大单过滤图：叠加使用大单过滤器 (Trades Filter) 与日级别成交量分布，有效过滤市场噪音，锁定机构与主力的大额订单。"
  - "右下角 1 分钟价格与累积 Delta (CD) 图：以上下分栏对比 1 分钟价格走势与 1 分钟累积 Delta，辅助实时研判短期量价关系与动能变化。"
---

# 06. 订单流——交易工作区
###### Order Flow – Trading Workspace · 原书第 43–44 页

> [!SUMMARY] 本章导读
> 本章详细介绍了作者本人用于实战的订单流（Order Flow）四联动图表工作区布局。通过将 30 分钟宏观足迹图（含大单过滤器与日级别成交量分布）、5 分钟进出场精细 Bid×Ask 足迹图以及 1 分钟价格与累积 Delta 图表有机结合，交易者可以兼顾市场全局结构与微观订单成交细节。
>
> - 四图表联动布局：订单流屏幕上的四个图表相互联动，始终同步显示同一交易品种，实现多维度协同分析。
> - 左上角 30 分钟全局足迹图：采用“总成交量”（Bid + Ask）模式呈现宏观背景，配合足迹图下方净主动成交差 (Delta)、左侧日级别成交量分布以及底部汇总栏，快速把握大局。
> - 右上角 5 分钟精细进出场图：在单元格中分别展示主动卖出成交 (Bid) 与主动买入成交 (Ask)，专用于精准捕捉实时成交订单并执行进出场。
> - 左下角 30 分钟大单过滤图：叠加使用大单过滤器 (Trades Filter) 与日级别成交量分布，有效过滤市场噪音，锁定机构与主力的大额订单。
> - 右下角 1 分钟价格与累积 Delta (CD) 图：以上下分栏对比 1 分钟价格走势与 1 分钟累积 Delta，辅助实时研判短期量价关系与动能变化。

<!-- block:p:p043:id=0 -->
既然你现在已经了解订单流所展示的内容，并且熟悉了它的主要功能，接下来让我向你展示我的交易工作区布局。你可以将自己的工作区设置得与我完全一致。如果你给我发一封电子邮件 (contact@trader-dale.com)，我也可以直接把我的工作区配置文件发给你，这样你就无需自己动手设置了。

> *EN:* Since you now know what the Order Flow shows and you are familiar with its major features, let me show you what my trading workspace looks like. You can set yours up exactly the same way as I have it. If you shoot me an email (contact@trader-dale.com) I can also send you my workspaces so you don’t need to set them up yourself.

<!-- block:p:p043:id=1 -->
现在，让我为你展示我的订单流交易界面具体是什么样的：

> *EN:* Let me now show you what my Order Flow screen looks like:

<!-- block:image:p043:id=2:w=1297:h=668 -->
![实盘图表 · 原书第 43 页](assets/p043_img033.png)

<!-- block:p:p043:id=3 -->
我的订单流屏幕上共显示四个图表。这些图表相互联动，因此它们始终显示同一个交易品种。

> *EN:* My Order Flow screen shows four charts. Those charts are linked together so they always show the same trading instrument.

<!-- block:p:p043:id=4 -->
左上角图表：该图表用于展示宏观全局。它显示的是 30 分钟足迹图 (Footprint)。每根足迹图中的单元格显示的是“单元格总成交量”（主动卖出成交 Bid + 主动买入成交 Ask）。在每根足迹图下方（绿色或红色的数字）显示的则是该足迹图的净主动成交差 (Delta)。

> *EN:* Top left chart: This one shows the bigger picture. It shows the 30 Minute footprint. The cells in each footprint show “total cell volume” (Bid + Ask). Below each footprint (the green or red number) is the footprint’s Delta.

<!-- block:p:p043:id=5 -->
图表左侧配有日级别成交量分布 (Daily Volume Profile)。在下方的汇总栏中，我设置了净主动成交差 (Delta)、累积 Delta (CD) 以及总成交量 (Volume)。

> *EN:* On the left side, there is the Daily Volume Profile. In the summary below, I have Delta, Cumulative Delta, and Volume.

<!-- block:p:p043:id=6 -->
右上角图表：这是一个细节更丰富的图表，用于捕捉市场中正在实时成交的订单。我用它来寻找进场和出场时机。它是一个 5 分钟图表，在每个单元格中分别显示主动卖出成交 (Bid) 与主动买入成交 (Ask)。每根足迹图下方同样标注了净主动成交差 (Delta)。底部的交易汇总栏则显示净主动成交差 (Delta)、累积 Delta (CD) 和总成交量 (Volume)。

> *EN:* Top right chart: This one is a more detailed chart for spotting the orders as they are filled in the market. I use it for trade entries and exits. It is a 5 Minute chart, which shows the Bid and Ask in each cell. Each footprint also has Delta printed below. The trade summary at the bottom shows Delta, Cumulative Delta, and Volume.

<!-- block:p:p044:id=7 -->
左下角图表：30 分钟订单流图表，带有大单过滤器 (Trades Filter)，且其左侧配有日级别成交量分布 (Daily Volume Profile)。我用这个图表来过滤市场噪音并寻找大额交易订单。

> *EN:* Bottom left chart: 30 Minute Order Flow chart with Trades Filter and Daily Volume Profile on the left. I use this chart to filter out the noise and to look for the big trading orders.

<!-- block:p:p044:id=8 -->
右下角图表：上方显示 1 分钟价格走势图，下方显示 1 分钟累积 Delta (CD)图表。

> *EN:* Bottom right chart: Shows 1 Minute price chart at the top and 1 Minute Cumulative Delta chart at the bottom.

<!-- block:p:p044:id=9 -->
这套工作区布局让我能够洞察市场中正在发生的一切重要动向。

> *EN:* This workspace allows me to see all the important things that are going on in the market.

<!-- block:p:p044:id=10 -->
我既可以通过 30 分钟成交量图表与大单过滤器 (Trades Filter) 把握整体大局，又能通过5 分钟主动卖出 (Bid) × 主动买入 (Ask) 图表以及累积 Delta (CD) 图表清晰捕捉更细微的盘口细节。

> *EN:* I can see the big picture with the 30 Minute Volume chart and Trades Filter as well as the more granular details on the 5 Minute Bid x Ask chart and on the Cumulative Delta chart.
