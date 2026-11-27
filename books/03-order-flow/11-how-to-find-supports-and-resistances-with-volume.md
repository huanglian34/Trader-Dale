---
book_id: "03-order-flow"
chapter_id: "ch-11-how-to-find-supports-and-resistances-with-volume"
chapter_index: 11
title_cn: "如何利用成交量分布寻找支撑位与阻力位"
title_en: "How to Find Supports and Resistances with Volume Profile"
start_page: 120
end_page: 129
image_count: 8
summary_cn: "本章介绍了成交量分布（Volume Profile）的核心概念及其在识别强势支撑位与阻力位（S/R）中的关键作用。作者阐述了成交量分布“按价格展示成交量”与 MT4 等传统按时间周期统计成交量指标的本质区别，并结合实例解析了机构资金在高成交量区域建仓、在瘦长型分布区域快速推动价格以及随后平仓或加仓的运作逻辑。此外，本章还引入了常见的成交量分布基本形态（如 D 型分布与 P 型分布），为后续结合订单流确认信号进行实战交易奠定基础。"
takeaways_cn:
  - "宏观与微观互补：成交量分布用于描绘市场宏观结构并定位关键支撑位与阻力位（S/R），订单流则用于提供微观细节确认，判断价格对 S/R 区域的真实反应或潜在失效。"
  - "“量在价上”的核心优势：与仅反映“何时”放量的 MT4 标准成交量指标不同，成交量分布按价格水平统计成交量，能够精准定位大型金融机构重点布局的关键价位。"
  - "洞察机构操作轨迹：分布图厚实的区域往往是机构集中建仓、了结或加仓的核心区（如示例中的 1.1230–1.1240 与 1.1205–1.1215），而单薄的瘦长型分布则表明价格迅速脱离、机构无意在该区间过多交投。"
  - "掌握基本形态语言：D 型分布表明市场处于暂时的平衡状态，机构正在积蓄仓位准备迎接大行情；P 型分布则反映激进买方推升价格后在高位找到公允价值并展开轮动，是上涨趋势的显著信号。"
---

# 11. 如何利用成交量分布寻找支撑位与阻力位
###### How to Find Supports and Resistances with Volume Profile · 原书第 120–129 页

> [!SUMMARY] 本章导读
> 本章介绍了成交量分布（Volume Profile）的核心概念及其在识别强势支撑位与阻力位（S/R）中的关键作用。作者阐述了成交量分布“按价格展示成交量”与 MT4 等传统按时间周期统计成交量指标的本质区别，并结合实例解析了机构资金在高成交量区域建仓、在瘦长型分布区域快速推动价格以及随后平仓或加仓的运作逻辑。此外，本章还引入了常见的成交量分布基本形态（如 D 型分布与 P 型分布），为后续结合订单流确认信号进行实战交易奠定基础。
>
> - 宏观与微观互补：成交量分布用于描绘市场宏观结构并定位关键支撑位与阻力位（S/R），订单流则用于提供微观细节确认，判断价格对 S/R 区域的真实反应或潜在失效。
> - “量在价上”的核心优势：与仅反映“何时”放量的 MT4 标准成交量指标不同，成交量分布按价格水平统计成交量，能够精准定位大型金融机构重点布局的关键价位。
> - 洞察机构操作轨迹：分布图厚实的区域往往是机构集中建仓、了结或加仓的核心区（如示例中的 1.1230–1.1240 与 1.1205–1.1215），而单薄的瘦长型分布则表明价格迅速脱离、机构无意在该区间过多交投。
> - 掌握基本形态语言：D 型分布表明市场处于暂时的平衡状态，机构正在积蓄仓位准备迎接大行情；P 型分布则反映激进买方推升价格后在高位找到公允价值并展开轮动，是上涨趋势的显著信号。

<!-- block:h2:p120:id=0 -->
## 成交量分布简介
<!-- en: Volume Profile Introduction -->

<!-- block:p:p120:id=1 -->
订单流是一种非常出色的工具，如果你能将其配合强势支撑位与阻力位（S/R）区域使用，效果会尤为出色。你可以利用订单流确认策略来判断价格究竟是在 S/R 区域产生了真实反应，还是该 S/R 区域极有可能失效。

> *EN:* Order Flow is a fantastic tool that works great if you use it around strong Support and Resistance zones. You can use the Order Flow confirmation strategies to tell whether the price is really reacting to the S/R zone or if the S/R zone is most likely to fail.

<!-- block:p:p120:id=2 -->
在本章中，我将向你展示如何利用我最喜欢的工具——成交量分布（Volume Profile），来识别这类强势的支撑位与阻力位区域。

> *EN:* In this section, I would like to show you how to identify such strong Support and Resistance zones using my favorite tool—Volume Profile.

<!-- block:p:p120:id=3 -->
成交量分布之所以是我寻找强势 S/R 区域的首选工具，是因为它能为你揭示图表背后的宏观全貌。这恰好与展示更多微观颗粒细节的订单流形成了完美互补。

> *EN:* Volume Profile is my favorite tool for identifying strong S/R zones because it can show you the bigger picture of what is going on in the chart. This complements the Order Flow, which shows more of the granular detail.

<!-- block:p:p120:id=4 -->
在接下来的章节中，我将为你讲解成交量分布的基础知识，并向你展示我最常用的成交量分布交易形态。你可以借助这些形态识别出强势的 S/R 区域，随后再结合订单流确认形态，在这些关键位置展开交易。

> *EN:* In the next chapters, I am going to teach you the Volume Profile basics and show you my favorite Volume Profile setups. Those are setups that you can use to identify strong S/R zones from which you can later trade using the Order Flow confirmation setups.

<!-- block:p:p120:id=5 -->
成交量分布的定义：成交量分布是一种按价格水平显示成交量（Volume at Price）的交易指标。它有助于识别大型金融机构将资金部署在何处，并帮助我们洞悉其真实意图。

> *EN:* VOLUME PROFILE DEFINITION: Volume Profile is a trading indicator that shows Volume at Price. It helps to identify where the big financial institutions put their money and helps to reveal their intentions.

<!-- block:h2:p121:id=6 -->
## 成交量分布长什么样？
<!-- en: What Does Volume Profile Look Like? -->

<!-- block:p:p121:id=7 -->
根据全天成交量的分布方式不同，成交量分布可以呈现出多种形态。它由水平柱状线绘制而成（本质上是一个直方图）。在某一价位上，分布图越厚实，说明该价位的成交量越大；如果分布图在某些位置显得单薄，则意味着该处没有多少成交量。

> *EN:* Volume Profile can have many shapes depending on how the volumes get distributed throughout the day. It is created using horizontal lines (it is a histogram). The thicker the profile is the more volume was traded at the given level. If a profile is thin in some places, it means that there was not much volume traded there.

<!-- block:p:p121:id=8 -->
以下是成交量分布形态的一个示例：

> *EN:* Here is an example of what Volume Profile can look like:

<!-- block:image:p121:id=9:w=500:h=500 -->
![实盘图表 · 原书第 121 页](assets/p121_img139.jpg)

<!-- block:h2:p121:id=10 -->
## 成交量分布与 MT4 中的标准成交量指标有何不同？
<!-- en: How is Volume Profile Different to Standard Volume Indicators in MT4? -->

<!-- block:p:p121:id=11 -->
成交量分布展示的是按价格划分的成交量。而 MT4（或任何其他交易软件）中的标准成交量指标展示的则是特定时间周期内的成交量。

> *EN:* Volume Profile shows volume at price. Standard volume indicators from MT4 (or any other software) show volume during a specific time period.

<!-- block:p:p121:id=12 -->
这两者有着天壤之别！

> *EN:* That is a big difference!

<!-- block:p:p122:id=13 -->
成交量分布向你揭示了哪些价格水平对大型交易机构至关重要，

> *EN:* Volume Profile shows you what price levels are important for the big trading institutions.

<!-- block:p:p122:id=14 -->
因此，它能够直接为你指明强势的支撑位与阻力位区域。

> *EN:* Therefore, it points you to strong Support and Resistance zones.

<!-- block:p:p122:id=15 -->
标准成交量指标只会告诉你“何时”出现了巨额成交量。这完全无法向你透露任何关于关键价格水平（支撑位/阻力位区域）的信息。

> *EN:* Standard volume indicators only show WHEN there were big volumes traded. This tells you nothing about essential price levels (Support/Resistance zones).

<!-- block:p:p122:id=16 -->
下面这张图对比了按价格显示的成交量（成交量分布）与按特定时间周期显示的成交量（标准成交量指标）。

> *EN:* Here is a picture that compares volume at price (Volume Profile) and volume over a specific time period (standard volume indicator).

<!-- block:image:p122:id=17:w=1211:h=1123 -->
![实盘图表 · 原书第 122 页](assets/p122_img140.png)

<!-- block:h2:p122:id=18 -->
## 成交量分布能告诉我们什么？
<!-- en: What does Volume Profile Tell Us? -->

<!-- block:p:p122:id=19 -->
成交量分布告诉我们成交量在给定价格区间内是如何分布的。这是一项非常有用的信息。让我通过一个实例来为你演示。

> *EN:* Volume Profile tells us how the volume was distributed over a given price range. This is very useful information. Let me demonstrate with an example.

<!-- block:p:p123:id=20 -->
在下图中，你可以看到两个高成交量区域，以及一个成交量分布呈现单薄状态的区域。

> *EN:* You can see two heavy volume zones in the picture below and one zone where the Volume Profile is thin.

<!-- block:image:p123:id=21:w=1013:h=1120 -->
![实盘图表 · 原书第 123 页](assets/p123_img141.png)

<!-- block:p:p123:id=22 -->
这张特定的图表告诉了我们什么？它表明，大型金融机构对在这两个高成交量区域内进行交易非常感兴趣。另一方面，他们并不太愿意在中间那段成交量稀薄的区域里过多地进行交易。

> *EN:* What does this particular picture tell us? It tells us that big financial institutions were interested in trading in those two heavy volume zones. On the other hand, they did not really care for trading too much in the middle zone where the volumes were weak.

<!-- block:p:p123:id=23 -->
这种情景可能意味着大型机构正在：

> *EN:* This scenario could be a sign that big institutions were:

<!-- block:p:p123:id=24 -->
1. 在高成交量区域（1.1230 – 1.1240）累积建立庞大的空头头寸。

> *EN:* 1. Building up their huge selling positions in the heavy volume zone (1.1230 –1.1240).

<!-- block:p:p123:id=25 -->
2. 推动价格进入抛售下跌阶段（即中间那段瘦长型分布区域）。

> *EN:* 2. Manipulating the price to go into a sell-off (that’s the thin profile).

<!-- block:p:p123:id=26 -->
3. 最后，在高成交量区域了结头寸（或继续加仓），该区域位于 1.1205–1.1215 附近。

> *EN:* 3. And, finally, quitting their positions (or adding to them) in the heavy volume zone around 1.1205–1.1215.

<!-- block:h2:p124:id=27 -->
## 不同的成交量分布形态
<!-- en: Different Volume Profile Shapes -->

<!-- block:p:p124:id=28 -->
成交量分布直方图可以走出许多不同的形态，背后也能讲述许多不同的市场故事。不过，这些形态及其背后的故事往往会不断重复上演，归根结底，成交量分布主要可以归纳为以下几种基本形态：

> *EN:* There are many shapes a Volume Profile histogram can print and many different stories it can tell. However, the shapes and the stories behind them tend to repeat themselves, and in the end, it comes down to just a few basic shapes the Volume Profile can take:

<!-- block:h3:p124:id=29 -->
### D 型分布
<!-- en: D-Shaped Profile -->

<!-- block:p:p124:id=30 -->
它的形状酷似字母“D”，这是最常见的一种形态。它表明市场当前处于暂时的平衡状态。大型金融机构正在积极建仓，为接下来的一波大行情蓄势准备。

> *EN:* It corresponds with the letter “D” and this is the most common shape. It tells us that there is a temporary balance in the market. Big financial institutions are building up their trading positions and they are getting ready for a big move.

<!-- block:image:p124:id=31:w=1206:h=1207 -->
![实盘图表 · 原书第 124 页](assets/p124_img142.png)

<!-- block:h3:p125:id=32 -->
### P 型分布
<!-- en: P-Shaped Profile -->

<!-- block:p:p125:id=33 -->
它的形状酷似字母“P”，这是上涨趋势的标志。激进的机构买方持续将价格向上推升；随后价格找到了公允价值，并开始进入震荡轮动。

> *EN:* It corresponds with the letter “P” and this is a sign of an uptrend. Aggressive institutional buyers were pushing the price upwards; then the price found fair value and a rotation started.

<!-- block:p:p125:id=34 -->
在这段盘整轮动中，市场交投了巨额成交量，并为下一波大行情做好了准备。P 型分布通常出现在上升趋势中，或下降趋势的末端。

> *EN:* In this rotation, heavy volumes were traded, and the market was getting ready for the next big move. P-shaped profiles are usually seen in an uptrend or at the end of a downtrend.

<!-- block:image:p125:id=35:w=400:h=400 -->
![实盘图表 · 原书第 125 页](assets/p125_img143.jpg)

<!-- block:p:p126:id=36 -->
b 型分布它的形态对应字母“b”，与 P 型分布完全相反。b 型分布通常出现在下降趋势中，或上升趋势的末端。

> *EN:* b-Shaped Profile It corresponds with the letter “b” and is the exact opposite of P-shaped profile. b-shaped profiles are usually seen in a downtrend or at the end of an uptrend.

<!-- block:image:p126:id=37:w=1272:h=1271 -->
![实盘图表 · 原书第 126 页](assets/p126_img144.png)

<!-- block:h3:p127:id=38 -->
### 瘦长型分布
<!-- en: Thin Profile -->

<!-- block:p:p127:id=39 -->
它的形态对应字母“I”（上面带有些许小凸起）。

> *EN:* It corresponds with the letter “I” (with little bumps in it).

<!-- block:p:p127:id=40 -->
瘦长型分布意味着强劲的趋势。没有太多时间来建立交易仓位——面对激进的价格单边推进，只会形成小型的成交量簇（类似“小凸起”）出现在这种分布中。

> *EN:* A thin profile means a strong trend. There is not much time for building up trading positions in an aggressive price movement. Only small Volume Clusters (sort of “bumps”) are created in this kind of profile.

<!-- block:p:p127:id=41 -->
我最喜欢的交易策略之一，正是基于这些成交量簇！

> *EN:* One of my favorite trading strategies is based on those Volume Clusters!

<!-- block:image:p127:id=42:w=400:h=400 -->
![实盘图表 · 原书第 127 页](assets/p127_img145.jpg)

<!-- block:h2:p128:id=43 -->
## 是什么让成交量分布有别于其他交易指标？
<!-- en: What Makes Volume Profile Different to Other Trading Indicators? -->

<!-- block:p:p128:id=44 -->
没有任何其他指标（当然，订单流除外）能够向你展示大型交易机构最有可能在哪里买入或卖出！为什么？因为 99% 的常规指标都仅基于两个变量计算：价格与时间。而成交量分布则使用三个变量来计算——价格、时间与成交量。

> *EN:* No other indicator (apart from Order Flow, of course) can show you where the big trading institutions were likely buying/selling! Why? Because 99% of all standard indicators are calculated only from two variables: Price and Time. Volume Profile gets calculated using three variables—Price, Time, and Volume.

<!-- block:p:p128:id=45 -->
换句话说，99% 的常规交易指标只告诉你价格过去是如何波动的。那成千上万种指标之间唯一的区别，仅仅在于它们如何将历史走势可视化。无论是 EMA、布林带（Bollinger bands）、RSI、MACD 还是其他任何指标，都毫无区别……所有这些指标都只是过去价格走势的不同可视化形式（它们都是滞后的——它们展示的都是已经发生过的事情）。

> *EN:* In other words, 99% of standard trading indicators only show you how the price was moving in the past. The only difference between those thousands of indicators is how they visualize it. It does not matter whether it is EMA, Bollinger bands, RSI, MACD, or any other indicator… All those only show a different visualization of a price movement in the past (they are delayed—they visualize something that has already happened).

<!-- block:p:p128:id=46 -->
没错——它们几乎毫无用处，这也正是交易员们不断从一个指标跳到另一个指标，却始终无法取得真正成功的原因。

> *EN:* YES – they are pretty useless, which is the reason traders keep jumping from one to the other without having any real success.

<!-- block:p:p128:id=47 -->
相反，成交量分布能够为你指出那些过去以及未来都对大型交易机构至关重要的区域。简而言之——成交量分布能够向你揭示未来将会发生什么！

> *EN:* On the other hand, Volume Profile points you to zones that were and will be important for big trading institutions. Simply put – Volume Profile can show you what will happen in the future!

<!-- block:h2:p128:id=48 -->
## 为什么要关注成交量以及大型机构的动向？
<!-- en: Why Care about Volumes and What the Big Institutions Are Doing? -->

<!-- block:p:p128:id=49 -->
我们需要了解大型金融机构在做什么，原因非常直接：因为正是它们主导、推动并操纵着市场。决定价格接下来走向何方的是它们，而不是你或我。我们的体量实在太小了。

> *EN:* There is a straightforward reason why we need to know what the big financial institutions are doing. The reason is that they dominate, move, and manipulate the markets. It is they who decide where the price will go, not you or I. We are too small.

<!-- block:p:p128:id=50 -->
请看下面这张图。它展示了全球最大的 10 家银行及其所掌控的成交量份额。它们合计占到了整个市场的近 65%。仅仅 10 家银行！

> *EN:* Take a look at following picture. It shows the 10 biggest banks and how much volume they control. Together it is almost 65% of the market. Just 10 banks!

<!-- block:p:p128:id=51 -->
正是这些巨头掌控着这场游戏。他们才是我们需要追踪和追随的对象。那么，我们如何追随他们呢？答案就是利用成交量分布来追踪他们的成交量。

> *EN:* It is those guys who own this game. Those are the guys we need to track and follow. And how do we follow them? By using Volume Profile to track their volumes.

<!-- block:image:p129:id=52:w=445:h=381 -->
![实盘图表 · 原书第 129 页](assets/p129_img146.png)
