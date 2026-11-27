---
book_id: "02-vwap"
chapter_id: "ch-03-vwap-trading-strategies"
chapter_index: 3
title_cn: "VWAP 交易策略"
title_en: "VWAP Trading strategies"
start_page: 11
end_page: 57
image_count: 44
summary_cn: "本章系统讲解了基于成交量加权平均价 (VWAP) 的实战交易策略，开篇重点介绍第一类策略——“对 VWAP 的价格反应”，即利用价格偏离后回踩 VWAP 时形成的支撑或阻力效应进行入场，并阐明机构与普通交易者如何将其作为建仓基准以及锚定 VWAP (AVWAP) 的关键起点选择。"
takeaways_cn:
  - "策略普适性强：VWAP 策略适用于主流外汇货币对（如 EUR/USD、AUD/USD、GBP/USD）、股指（如标普 500）及股票，日内常用 5 分钟或 30 分钟周期，波段交易常用日线周期。"
  - "回踩反应原理：VWAP 代表特定周期内市场平均交易者的持仓成本，价格回踩测试 VWAP 时常会触发机构与交易者的集中入场，从而形成有效的支撑位或阻力位。"
  - "锚定 VWAP (AVWAP) 核心原则：锚定点应选在市场情绪转变或博弈规则改变的关键位置，包括日/周/年开盘起点、重要波段高低点、趋势起点以及重大宏观消息发布时刻。"
---

# 03. VWAP 交易策略
###### VWAP Trading strategies · 原书第 11–57 页

> [!SUMMARY] 本章导读
> 本章系统讲解了基于成交量加权平均价 (VWAP) 的实战交易策略，开篇重点介绍第一类策略——“对 VWAP 的价格反应”，即利用价格偏离后回踩 VWAP 时形成的支撑或阻力效应进行入场，并阐明机构与普通交易者如何将其作为建仓基准以及锚定 VWAP (AVWAP) 的关键起点选择。
>
> - 策略普适性强：VWAP 策略适用于主流外汇货币对（如 EUR/USD、AUD/USD、GBP/USD）、股指（如标普 500）及股票，日内常用 5 分钟或 30 分钟周期，波段交易常用日线周期。
> - 回踩反应原理：VWAP 代表特定周期内市场平均交易者的持仓成本，价格回踩测试 VWAP 时常会触发机构与交易者的集中入场，从而形成有效的支撑位或阻力位。
> - 锚定 VWAP (AVWAP) 核心原则：锚定点应选在市场情绪转变或博弈规则改变的关键位置，包括日/周/年开盘起点、重要波段高低点、趋势起点以及重大宏观消息发布时刻。

<!-- block:p:p011:id=0 -->
在接下来的这一章中，我将讲解我的成交量加权平均价 (VWAP) 交易策略。你可以将这些策略应用于任何类型的交易、任何交易品种以及任何时间周期。

> *EN:* In the next chapter, I'll explain my VWAP trading strategies. You can use these strategies for any type of trading, with any kind of trading instrument and timeframe.

<!-- block:p:p011:id=1 -->
在日内交易中，我最喜欢的交易品种是主流外汇货币对，例如 EUR/USD、AUD/USD、GBP/USD，以及标普 500 等股指。而在做长线或波段交易时，我还会纳入股票。

> *EN:* My favorite trading instruments for intraday trading are major forex pairs like EUR/USD, AUD/USD, GBP/USD, and also indexes like the S&P 500. When it comes to longer-term or swing trading, I also include stocks.

<!-- block:p:p011:id=2 -->
对于日内交易，我偏好使用 5 分钟或 30 分钟周期；而对于波段交易，我更倾向于使用日线周期。

> *EN:* For intraday trading, I prefer using 5 or 30-minute timeframes, and for swing trading, I prefer the Daily timeframe.

<!-- block:p:p011:id=3 -->
你不必一口气学完所有策略，那样可能会让人应接不暇。我建议挑选一两个你喜欢且用着顺手的策略，先从它们开始实践。

> *EN:* You don't have to learn all of these strategies at once; it might be too overwhelming. I suggest choosing a couple that you like and feel comfortable with, and starting with those.

<!-- block:h2:p011:id=4 -->
## 策略 #1 – 对 VWAP 的价格反应
<!-- en: Strategy #1 – Reactions to VWAP -->

<!-- block:p:p011:id=5 -->
策略概述这套 VWAP 交易策略的核心思路，就是交易价格向 VWAP 的回调（回踩）。简单来说——我会等待价格先远离 VWAP，而当价格折返并再次测试它时，我预期 VWAP 将充当支撑位或阻力位。例如，正如下图所示：

> *EN:* Strategy description The main idea behind my VWAP trading strategy is trading pullbacks to VWAP. Simply put – I wait for the price to move away from VWAP, and when it comes back to test it again, I anticipate that VWAP will work as either a Support or Resistance level. For example, as shown here:

<!-- block:image:p012:id=6:w=1399:h=784 -->
![实盘图表 · 原书第 12 页](assets/p012_img002.png)

<!-- block:p:p012:id=7 -->
在上图中，你会看到一条蓝线——即 VWAP。当价格运行至该线下方随后反弹回踩测试该线时，VWAP 往往会起到阻力位的作用。

> *EN:* In the picture above, you'll notice a blue line - VWAP. When the price moves below this line and then retraces to test it, VWAP often acts as a Resistance level.

<!-- block:p:p012:id=8 -->
为什么会出现这种情况？因为 VWAP 代表了市场上普通交易者的平均持仓成本，许多市场参与者都会将其作为自己进场交易的参考基准。

> *EN:* Why does this happen? It's because VWAP represents the trading position of an average trader, and many market participants use it as a reference point for their trade entries.

<!-- block:p:p012:id=9 -->
设想一下，你想在 EUR/USD 上开立一笔空单。此时市场处于下跌趋势，价格正在走低。那么，建立空头头寸的最佳位置在哪里？随意进场或在当日最低点追空显然不明智。合乎逻辑的入场点，正是市场平均参与者卖出的位置，这通常就在 VWAP 附近。作为大资金的机构交易员也遵循着相似的原则。在对冲基金或银行中，主管可能会向交易员下达指令：“今天在 EUR/USD 上做空 X手，成交价必须达到 VWAP 或更优价格”，这里的“更优价格”指的就是高于 VWAP 的价位。当价格触及 VWAP 时，交易员们开始集中建立空头头寸，从而推动价格再次脱离 VWAP。这就是市场的运作方式，也是 VWAP 经常充当支撑或阻力区域的原因。

> *EN:* Imagine you want to enter a Short trade on the EUR/USD. The market is in a downtrend, and prices are dropping. Where's the best place to enter your Short position? It's not wise to enter randomly or at the current daily low. The logical entry point is where the average market participant sold, which is typically around VWAP. Institutional traders, the big players, follow a similar principle. In a hedge fund or a bank, supervisors might instruct traders to "Short X amount of lots on EUR/USD today, and do it at VWAP or better," with "better" meaning a price above VWAP. When the price reaches VWAP, traders start entering their Short positions, causing the price to move away from VWAP once again. This is how markets operate and why VWAP often functions as a Support or Resistance zone.

<!-- block:p:p012:id=10 -->
回到上面的图表，当价格从下方触及 VWAP 时，主动（激进）卖方开始大举开立空头头寸，进而引发了价格的下跌。

> *EN:* Returning to the image above, when the price hit VWAP from below, aggressive sellers began opening their Short positions, leading to a downward movement in the price.

<!-- block:h3:p013:id=11 -->
### 锚定 VWAP (AVWAP)
<!-- en: Anchoring VWAP -->

<!-- block:p:p013:id=12 -->
到目前为止，我已经解释了 VWAP 代表普通市场参与者的平均成本，但我尚未说明这个平均值究竟是基于哪段时间周期计算的。这里会略微有些讲究，因为这个计算周期是由你自己来决定的。

> *EN:* Until now, I've explained that VWAP represents an average market participant, but I haven't clarified over what time period this average is calculated. This is where it can get a bit tricky because it's your choice to determine that period.

<!-- block:p:p013:id=13 -->
如果你把 VWAP 的起点设定在交易日开盘之初，它反映的便是自当日开盘以来市场平均交易者的持仓情况。

> *EN:* If you set the VWAP's starting point at the beginning of the trading day, it will reflect the average trader's position since the start of that day.

<!-- block:image:p013:id=14:w=1404:h=764 -->
![实盘图表 · 原书第 13 页](assets/p013_img003.png)

<!-- block:p:p013:id=15 -->
上图展示的是 ES（标普 500 指数期货）的 5 分钟周期图表。在这张图中，你可以看到锚定在交易日开盘起点的 VWAP，它代表了自当日开盘以来市场交易者的平均持仓成本。

> *EN:* The chart displayed above shows ES (S&P 500 futures) on a 5-minute timeframe. In this chart, you can see VWAP anchored at the beginning of the trading day, representing the average trader's position since the start of the day.

<!-- block:p:p013:id=16 -->
这种锚定在日内开盘起点的 VWAP，通常被称为“日内

> *EN:* This particular VWAP, anchored at the start of the day, is commonly referred to as the "Daily

<!-- block:p:p013:id=17 -->
VWAP”（Daily VWAP），在实盘交易中应用极其广泛。

> *EN:* VWAP" and is widely used in trading.

<!-- block:p:p013:id=18 -->
不过需要指出的是，VWAP 的锚定方式多种多样。所有这些锚定方法的共同之处，在于它们都放置在市场的关键节点上——在这些节点，市场参与者做出重要决策、市场情绪发生转变、博弈规则随之改变。这些正是锚定 VWAP 最核心的位置，因为它们能够提供宝贵的市场洞察，揭示出普通交易者是如何看待自那些重要转折点以来的行情局势的。

> *EN:* However, it's important to note that VWAP can be anchored in various ways. What all these anchoring methods share in common is their placement at crucial points in the market – points where market participants make crucial decisions, where sentiments shift, and the rules of the game change. These are the most critical locations to anchor your VWAP, as they provide valuable insights into how the average trader perceives the situation since those significant turning points.

<!-- block:p:p014:id=19 -->
首先，我先为你列出这些关键的锚定点，随后我们再逐一深入剖析，以便更透彻地理解。

> *EN:* First, let's provide you with a list of these crucial anchoring points, and then we'll delve deeper into each one of them for a better understanding.

<!-- block:p:p014:id=20 -->
最重要的 VWAP 锚定位置包括：

> *EN:* The most important places to anchor the VWAP:

<!-- block:li:p014:id=21 -->
- 时间周期的起点：日开盘、周开盘、年开盘
  > *EN:* Beginning of: Day, Week, Year

<!-- block:li:p014:id=22 -->
- 重要的波段高低点
  > *EN:* Important swing point

<!-- block:li:p014:id=23 -->
- 趋势的起点
  > *EN:* Start of a trend

<!-- block:li:p014:id=24 -->
- 重大宏观经济消息发布点
  > *EN:* Strong macro news

<!-- block:li:p014:id=25 -->
- 高成交量区域
  > *EN:* Heavy volume zone

<!-- block:li:p014:id=26 -->
- 跳空缺口
  > *EN:* Gap

<!-- block:li:p014:id=27 -->
- 财报公布
  > *EN:* Earnings

<!-- block:h3:p014:id=28 -->
### 交易策略
<!-- en: The strategy -->

<!-- block:p:p014:id=29 -->
使用锚定 VWAP (AVWAP) 交易的基本逻辑非常简单。你只需等待价格偏离 VWAP 线运行，而当它再次回触 VWAP 时，这就是你的入场交易信号。

> *EN:* The basic idea behind trading with Anchored VWAP is easy to understand. You just wait for the price to move away from the VWAP line, and when it touches the VWAP again, that's your signal to enter a trade.

<!-- block:p:p014:id=30 -->
做多交易：

> *EN:* For a Long trade:

<!-- block:p:p014:id=31 -->
如果价格位于 VWAP 上方（意味着买方占据主导），随后从上方回落触及 VWAP，那么在价格触及 VWAP 的那一刻，便是你建立多头仓位的时机。

> *EN:* If the price is above VWAP (meaning buyers are in control) and it comes back down to VWAP from above, that's when you enter a Long position as the price touches VWAP.

<!-- block:image:p015:id=32:w=1407:h=794 -->
![实盘图表 · 原书第 15 页](assets/p015_img004.png)

<!-- block:p:p015:id=33 -->
做空交易：

> *EN:* For a Short trade:

<!-- block:p:p015:id=34 -->
如果价格位于 VWAP 下方（表明卖方占据主导），随后从下方反弹触及 VWAP，那么在价格触及 VWAP 时，这就是你建立空头仓位的信号。

> *EN:* If the price is under VWAP (showing that sellers are in charge) and it comes back up to VWAP from below, that's your signal to enter a Short position as the price touches VWAP.

<!-- block:image:p015:id=35:w=1397:h=720 -->
![实盘图表 · 原书第 15 页](assets/p015_img005.png)

<!-- block:p:p015:id=36 -->
这是运用 VWAP 最基础的交易方法。就我个人而言，在动手交易前，我更希望看到多一点确认依据，例如交易确认信号以及与其他交易策略的共振配合。这些内容我会在后文详细讲解，但现在让我们先专注于基础原理，以免你从一开始就感到信息过载。

> *EN:* This is the most basic way to trade with VWAP. Personally, I like to see a bit more before making a trade, such as trade confirmation and alignment with other trading strategies. I'll explain these later, but for now, let's focus on the fundamentals so you don't feel overwhelmed right from the beginning.

<!-- block:h3:p016:id=37 -->
### 将 VWAP 锚定到特定日期
<!-- en: Anchoring VWAP to dates -->

<!-- block:p:p016:id=38 -->
交易日开盘（Start of the Day）

> *EN:* Start of the Day

<!-- block:p:p016:id=39 -->
这是最传统、也是应用最广泛的 VWAP 锚定方法。当 VWAP 锚定在每个交易日的起点时，它被称为“日内 VWAP（Daily VWAP）”。

> *EN:* This is the most traditional and widely used method of anchoring the VWAP. When VWAP is anchored at the start of the trading day, it's referred to as the "Daily VWAP."

<!-- block:p:p016:id=40 -->
日内交易员尤其觉得这种用法十分实用，因为他们会在全天盘中寻找多个交易机会。

> *EN:* Day traders, in particular, find this useful as they seek multiple trading opportunities throughout the day.

<!-- block:p:p016:id=41 -->
你可以选择从 1 分钟（1-minute）到 1 小时（1-hour）之间的任意时间周期，但我个人在使用日内 VWAP 进行交易时，最偏好 5 分钟（5-minute）图表周期。

> *EN:* You can choose a time frame anywhere from 1-minute to 1-hour, but my personal preference for trading with the Daily VWAP is the 5-minute time frame.

<!-- block:p:p016:id=42 -->
该 VWAP 的计算从亚洲交易时段开盘开始，直到美国交易时段收盘结束。

> *EN:* The VWAP calculation begins at the start of the Asian trading session and concludes at the end of the US trading session.

<!-- block:p:p017:id=43 -->
示例 #1（日内 VWAP）

> *EN:* Example #1 (Daily VWAP)

<!-- block:p:p017:id=44 -->
请看这张加载了日内 VWAP 的 EUR/USD 5 分钟（5-minute）图表示例。你会注意到，在当天大部分时间里，价格都维持在 VWAP 线上方运行，这表明买方始终占据主导地位。

> *EN:* Take a look at this example of EUR/USD on a 5-minute chart with the Daily VWAP. You'll notice that for most of the day, the market stayed above the VWAP line, indicating that buyers were in charge.

<!-- block:p:p017:id=45 -->
在多个节点上，价格都曾回踩 VWAP 线——它起到了稳固支撑位（Support）的作用，并且价格在触及后均做出了良好的反弹反应。

> *EN:* At various points, the price came back to the VWAP line, which acted like a solid Support level, and the price responded well to it.

<!-- block:image:p017:id=46:w=1412:h=726 -->
![实盘图表 · 原书第 17 页](assets/p017_img006.png)

<!-- block:p:p017:id=47 -->
上图展示的日内 VWAP 从亚洲时段开始计算，并终止于美国时段结束之时。在此之后，我就不再使用这条 VWAP 进行交易了。相反，我会转向使用随着新一轮亚洲时段开启而开始生成的全新日内 VWAP来进行交易。

> *EN:* The image above displays the Daily VWAP, which begins during the Asian session and stops at the end of the US session. After that, I don't use this VWAP for trading anymore. Instead, I transition to trading with the new Daily VWAP that starts forming as the new Asian session kicks off.

<!-- block:p:p018:id=48 -->
示例 #2（日内 VWAP）

> *EN:* Example #2 (Daily VWAP)

<!-- block:p:p018:id=49 -->
再来看一个 GBP/USD 5 分钟（5-minute）图表的示例。当天大部分时间里，价格都运行在日内 VWAP 上方，表明买方掌控着市场。每当价格回撤至 VWAP 时，都提供了一次潜在的做多机会，而买方也频频抓住这些机会在 VWAP 处介入买入。当你使用 VWAP 进行日内交易时，必须明白一点：价格并不一定每次都在精准触及 VWAP 线的那一刻就立刻做出反应。价格有时会略微穿过 VWAP 线一点点之后才出现反应，这完全正常。

> *EN:* Let's look at an example on GBP/USD, using a 5-minute chart. The price spent most of the day above the Daily VWAP, indicating that buyers were in charge. Whenever the price pulled back to VWAP, it presented a potential opportunity for a Long trade, and buyers often took advantage of these chances to buy at VWAP. When you're trading intraday with VWAP, it's important to understand that the price may not always react exactly when it touches the VWAP line. It might go a bit past VWAP before responding, and that's perfectly normal.

<!-- block:p:p018:id=50 -->
有时价格甚至会直接穿过 VWAP 而不产生任何明显反应。这正是交易的一部分，因为没有任何一种策略能够永远百分之百奏效。

> *EN:* It can also happen for the price to simply pass by VWAP without any significant reaction. This is part of trading, as there's no strategy that works perfectly all the time.

<!-- block:image:p018:id=51:w=1350:h=695 -->
![实盘图表 · 原书第 18 页](assets/p018_img007.png)

<!-- block:p:p019:id=52 -->
示例 #3（日内 VWAP）

> *EN:* Example #3 Daily VWAP

<!-- block:p:p019:id=53 -->
请看这张 GBP/USD 5 分钟（5-Minute）图表。我想向你展示一条“被跌破”的 VWAP 是如何依然能发挥作用的。

> *EN:* Take a look at this 5-Minute chart of GBP/USD. I want to show you how a "broken" VWAP can still be useful.

<!-- block:p:p019:id=54 -->
在这个例子中，当天的上半场完全属于买方。价格始终位于 VWAP 上方，并且每次触及 VWAP 时都会出现支撑反应。

> *EN:* In this example, the first part of the day belonged to the buyers. The price was above VWAP, and whenever it touched VWAP, there was a reaction.

<!-- block:p:p019:id=55 -->
但随后，局势发生了变化。价格跌破了 VWAP，将原本的支撑位（Support）转化成了阻力位（Resistance）。这对我们交易员意味着什么？

> *EN:* But then, something changed. The price broke through VWAP, turning what used to be a Support into a Resistance. What does this mean for us as traders?

<!-- block:p:p019:id=56 -->
我们不再寻找做多机会，而是转而寻找做空机会。我们希望看到价格从下方反抽触及

> *EN:* Instead of seeking Long trades, we now search for Short trades. We want to see the price touch

<!-- block:p:p019:id=57 -->
VWAP，并在那里顺势做空。

> *EN:* VWAP from below and go short from there.

<!-- block:p:p019:id=58 -->
不过，如果价格随后再次向上突破 VWAP，且买方重新夺回控制权，那么我们就开始再次寻找做多机会。

> *EN:* However, if the price breaks above VWAP again, and the Buyers regain control, then we start looking for Long trades once more.

<!-- block:p:p019:id=59 -->
简单来说，如果价格位于成交量加权平均价 (VWAP) 上方，它就充当支撑位；如果价格位于 VWAP 下方，它就会变成阻力位。这种情况在一天之内可能会发生好几次！就我个人而言，我更喜欢它不要太频繁发生，而是市场沿着一个方向走得清晰流畅的时候，但在交易中，行情很少会如此完美。

> *EN:* In simple terms, if the price is above VWAP, it acts as Support. If the price is below VWAP, it becomes a Resistance. This can happen several times in a day! Personally, I prefer when it doesn't happen too often and when markets are trending clearly in one direction, but in trading, things are rarely perfect.

<!-- block:image:p019:id=60:w=1363:h=702 -->
![实盘图表 · 原书第 19 页](assets/p019_img008.png)

<!-- block:p:p020:id=61 -->
每周伊始从交易周伊始（即周一亚洲时段开盘时）开始计算的 VWAP 被称为周线 VWAP（Weekly VWAP）。这是我最常用的指标之一，尤其是当我进行30 分钟时间周期的日内交易时。

> *EN:* Start of the week A VWAP that starts at the beginning of the trading week (at the start of the Asian Session on Monday) is known as the Weekly VWAP. It's one of my favorites, especially when I'm trading intraday with a 30-minute time frame.

<!-- block:p:p020:id=62 -->
我发现它比日线 VWAP（Daily VWAP）更有效，因为根据我的经验，它能提供更好的交易信号——至少在我偏好用于日内交易的 30 分钟时间周期上是如此。

> *EN:* I find it more effective than the Daily VWAP because, in my experience, it provides better trading signals. At least on the 30-minute time frame, which I prefer for intraday trading.

<!-- block:p:p020:id=63 -->
我的交易工作区里总是挂着周线 VWAP，并且我喜欢将它的信号与成交量分布（Volume Profile）的信号结合起来使用（这一点我们稍后会进一步探讨）。

> *EN:* I always have the Weekly VWAP on my trading workspace, and I like to combine its signals with those from Volume Profile (we'll discuss this more later).

<!-- block:p:p020:id=64 -->
现在，让我们来看几个使用周线 VWAP 的交易案例。

> *EN:* Now, let's look at a couple of trade examples using the Weekly VWAP.

<!-- block:p:p020:id=65 -->
案例 #1（周线 VWAP）

> *EN:* Example #1 (Weekly VWAP)

<!-- block:p:p020:id=66 -->
这是一个黄金（Gold）30 分钟图表上的周线 VWAP 案例。黄金价格整周都在下跌，始终保持在 VWAP 下方，这表明卖方掌控着局面。期间有好几次价格反弹回升至 VWAP 附近，除了最后一次之外，每一次都引发了有效的下跌反应。

> *EN:* Here's an example of a Weekly VWAP on a 30-minute chart for Gold. Gold prices have been falling all week, staying below the VWAP. This suggests that sellers were in control. There were a few times when the price went back up to the VWAP, and, except for the last one, each time it led to a successful reaction.

<!-- block:image:p020:id=67:w=1405:h=767 -->
![实盘图表 · 原书第 20 页](assets/p020_img009.png)

<!-- block:p:p020:id=68 -->
根据我的经验，VWAP 在这类趋势行情中表现极为出色，让我们能够利用价格回踩 VWAP 的机会，顺着趋势方向寻找入场点。

> *EN:* Based on my experience, VWAP performs exceptionally well in trending markets like this one, allowing us to use VWAP pullbacks as entry points in the direction of the trend.

<!-- block:p:p021:id=69 -->
案例 #2（周线 VWAP）

> *EN:* Example #2 (Weekly VWAP)

<!-- block:p:p021:id=70 -->
这是一个 EUR/USD 30 分钟图表上的周线 VWAP 案例。起初，买方占据主导地位，当价格从上方回踩触及 VWAP 时，我们寻找做多机会。

> *EN:* Here's an example of Weekly VWAP on a 30-minute EUR/USD chart. Initially, buyers dominated, and we looked for Long trades when the price touched VWAP from above.

<!-- block:p:p021:id=71 -->
然而，一项重大新闻事件扭转了市场情绪。价格迅速下穿

> *EN:* However, a major news event shifted the market sentiment. The price quickly crossed below

<!-- block:p:p021:id=72 -->
VWAP，使 VWAP 转变为阻力位。这一阻力位在周五得到了回测验证。

> *EN:* VWAP, turning VWAP into a Resistance. This Resistance level was tested on Friday.

<!-- block:image:p021:id=73:w=1401:h=766 -->
![实盘图表 · 原书第 21 页](assets/p021_img010.png)

<!-- block:p:p021:id=74 -->
每年伊始从每年第一天开始计算、到年底最后一天结束的 VWAP 被称为年线

> *EN:* Start of the year A VWAP that begins on the first day of the year and ends on the last day is known as the Yearly

<!-- block:p:p021:id=75 -->
VWAP（Yearly VWAP）。它是我在波段交易或长线交易中的首选之一，我通常在

> *EN:* VWAP. It's one of my top choices for swing trading or long-term trading, and I typically use it

<!-- block:p:p021:id=76 -->
日线周期（1 根 K 线代表 1 天）上使用它。

> *EN:* on a Daily timeframe (1 candle represents 1 day).

<!-- block:p:p021:id=77 -->
年线 VWAP 能帮助我们看清自年初以来市场平均交易者的盈亏表现，以及当年的“公允”价格究竟在哪里。

> *EN:* The Yearly VWAP helps us see how the average trader has been performing since the start of the year and where the "fair" price for the year is.

<!-- block:p:p021:id=78 -->
在分析波段交易机会时，我总会在图表上加上年线 VWAP。我喜欢将它与我的成交量分布策略结合使用（这一点我稍后会详细说明）。

> *EN:* I always include the Yearly VWAP on my charts when analyzing swing trades. I like to combine it with my Volume Profile strategies (I'll explain more about that later).

<!-- block:p:p021:id=79 -->
现在，让我们来看几个使用年线 VWAP 的交易案例。

> *EN:* Now, let's take a look at a few trade examples using the Yearly VWAP.

<!-- block:p:p022:id=80 -->
案例 #1（年线 VWAP）

> *EN:* Example #1 (Yearly VWAP)

<!-- block:p:p022:id=81 -->
这是埃克森美孚（Exxon Mobil）股票日线图上的年线 VWAP。从年初开始，股价就一直位于年线 VWAP 上方，表明买方占据主导。该策略非常直接：耐心等待价格回调至 VWAP，当价格从上方触及 VWAP 线时入场做多。

> *EN:* This is a Yearly VWAP on a Daily chart of Exxon Mobil stock. From the beginning of the year, the price has been above the Yearly VWAP, indicating that buyers have been dominating. The strategy is straightforward: wait for price pullbacks to VWAP and enter a Long trade when the price touches the VWAP line from above.

<!-- block:p:p022:id=82 -->
正如你所见，VWAP 不仅适用于外汇交易，也同样适用于其他类型的交易品种。

> *EN:* As you can see, VWAP is useful not only for forex trading but also for other types of instruments.

<!-- block:image:p022:id=83:w=1402:h=766 -->
![实盘图表 · 原书第 22 页](assets/p022_img011.png)

<!-- block:p:p022:id=84 -->
你看，VWAP 作为一条强有力的支撑线发挥得多么出色。如果市场并非处于趋势之中，这套策略交易起来就会困难得多。

> *EN:* See how VWAP works well as a strong Support line. If the market wasn't in a trend, this strategy would be much more challenging to trade.

<!-- block:p:p023:id=85 -->
案例 #2（年线 VWAP）

> *EN:* Example #2 (Yearly VWAP)

<!-- block:p:p023:id=86 -->
有时候，趋势极其强劲且陡峭，以至于 VWAP 线在绝大多数时间里都远离当前价格，交易机会只是偶尔才会出现。下面这个例子就是这种情况，图中总共只有两次价格回踩至 VWAP 的机会。第一次的下跌反应非常理想，让我们能够对空单进行移动追踪止盈。

> *EN:* Sometimes, the trend is so strong and steep that the VWAP line stays far away from the current price most of the time, and trading opportunities come up only occasionally. This is the case in the example below, where there were only two instances of price pulling back to the VWAP. The first reaction was excellent and allowed for trailing the short trade.

<!-- block:p:p023:id=87 -->
第二次反应表面上看起来幅度不大，但别忘了，我们看的是日线周期，实际上那波行情走出了约 200 点（pip）的波动。

> *EN:* The second reaction might appear small, but remember, we're looking at a Daily timeframe, and in reality, it resulted in about a 200-pip movement.

<!-- block:image:p023:id=88:w=1404:h=767 -->
![实盘图表 · 原书第 23 页](assets/p023_img012.png)

<!-- block:p:p023:id=89 -->
你应该也会认同，一年只有两次交易机会实在算不上多。正因如此，我才会同时交易多种外汇货币对、股票及其他金融品种，并且搭配使用不同的交易策略。如果我只专注于寥寥几个品种以及这一套策略，那我一整年下来很可能也就只做到区区两笔交易而已。

> *EN:* As you might agree, having only two trades per year isn't too much. That's why I trade a variety of forex pairs, stocks, and other instruments, and I also use different trading strategies. If I focused solely on a few instruments and this strategy, I could easily end up with just a couple of trades for the entire year.

<!-- block:h3:p024:id=90 -->
### 将 VWAP 锚定在波段转折点上
<!-- en: Anchoring VWAP to swing points -->

<!-- block:p:p024:id=91 -->
我最喜欢的高效运用成交量加权平均价 (VWAP) 的方法之一，就是将其锚定在市场中的关键波段转折点上。这些波段转折点代表着市场情绪发生重大转变的时刻，从本质上改变了市场博弈的规则。虽然这些点位并没有精确的定义，但一旦你熟悉了它们的特征，通常就很容易识别，多加练习也会帮助你在图表上准确找出它们。

> *EN:* One of my favorite ways to use VWAP effectively is by anchoring it at key swing points in the market. These swing points are moments where the market sentiment shifted significantly, essentially changing the rules of the game. While there isn't an exact definition for these points, they are typically easy to spot once you're familiar with them, and practice will help you identify them on a chart.

<!-- block:p:p024:id=92 -->
这些重要的高点和低点是交易员做出决策的关键参考位。它们被市场上绝大多数交易员广泛认可并据此采取行动，因此是绝佳的锚定 VWAP (AVWAP) 参考基准点。简单来说，你可以把重要的高点或低点看作是一个引起市场众多交易员高度关注的关键事件。随后，VWAP 就能告诉你当前价格是处于这一改变局面的时刻以来的“公允”或“平均”价格之上还是之下，从而帮助交易员做出明智的交易决策。下面我们来看几个实战案例，以更直观地说明这一概念。

> *EN:* These important highs and lows serve as pivotal decision-making points for traders. They are widely recognized and acted upon by majority of traders in the market, making them excellent reference points for anchoring VWAP. In simple terms, think of a significant high or low as a crucial event that many traders in the market takes note of. VWAP then tells you whether the price is currently above or below the "fair" or "average" price since that game-changing moment, helping traders make informed decisions. Let's explore a couple of examples to illustrate this concept.

<!-- block:p:p025:id=93 -->
案例 1：锚定在波段转折点上的 VWAP在下面的示例中，你将看到一张标普 500（S&P 500）期货的 30 分钟图表。我选择将

> *EN:* Example #1: VWAP anchored at swing point In the example below, you'll see a 30-minute chart of S&P 500 futures. I chose to anchor the

<!-- block:p:p025:id=94 -->
VWAP 锚定在图表上的最低点，该位置标志着

> *EN:* VWAP at the lowest point on the chart, which marked the pivotal moment when the

<!-- block:p:p025:id=95 -->
下跌趋势反转并开启上涨趋势的关键转折时刻。这个特定的波段转折点正是锚定 VWAP 的理想参考位置。从那一刻起，价格曾先后三次触及这条锚定 VWAP (AVWAP)，且每一次都给出了精准而积极的反应。在所有这三次测试中，这条 VWAP 都起到了可靠支撑位的作用。

> *EN:* downtrend reversed, giving way to an uptrend. This specific swing point is the ideal reference for anchoring your VWAP. From that point onward, the price interacted with this anchored VWAP on three occasions, each time yielding a precise and favorable response. In all these instances, this VWAP acted as a reliable Support level.

<!-- block:image:p025:id=96:w=1398:h=780 -->
![实盘图表 · 原书第 25 页](assets/p025_img013.png)

<!-- block:p:p025:id=97 -->
将 VWAP 锚定在波段转折点上的一大优势在于，它适用于不同的交易时间周期。你可以在日线图上寻找关键波段转折点，利用 VWAP 进行日线级别的波段交易；也可以在 5 分钟图表上用它来进行日内交易。

> *EN:* The great thing about anchoring VWAP at a swing point is that it works well with different timeframes in trading. You can find key swing points on a daily chart and use VWAP for daily swing trading. Or, you can use it for intraday trading on a 5-minute chart.

<!-- block:p:p025:id=98 -->
只需记住，如果你在日线图上进行分析并将 VWAP 锚定在那里，就要坚持在日线时间周期内执行交易。使用与该周期相匹配的止损和止盈水平，以保持你交易策略的一致性与有效性。

> *EN:* Just remember, if you analyze on a daily chart and anchor VWAP there, stick to trading on the daily time frame. Use Stop Loss and Take Profit levels suitable for that timeframe to keep your strategy consistent and effective.

<!-- block:p:p026:id=99 -->
案例 2：锚定在波段转折点上的 VWAP这是一张苹果公司（Apple）股票的日线图。2023 年初，市场出现了一个重要的低点（波段转折点）。这标志着下跌趋势正式转为上涨趋势，是一个深刻影响投资者决策的关键事件。

> *EN:* Example #2: VWAP anchored at swing point This is a daily chart of Apple stock. At the beginning of 2023, there was a significant low point (swing point). This marked the moment when a downtrend changed into an uptrend, a crucial event that influenced investors' decisions.

<!-- block:p:p026:id=100 -->
在随后的上涨趋势中，价格大部分时间都维持在 VWAP 上方，表明买方占据了主导地位。然而，当价格最终出现回调并触及 VWAP 时，有趣的事情发生了：VWAP 发挥了强力支撑位的作用，价格随即对该支撑位做出了反应。

> *EN:* During the uptrend that followed, the price mostly remained above the VWAP, indicating that buyers were in control. However, when it eventually pulled back and touched the VWAP, something interesting happened. The VWAP acted as strong Support, and the price immediately responded to this Support level.

<!-- block:p:p026:id=101 -->
当价格触及 VWAP 时，吸引了寻求理想入场价位的买方力量。他们主动（激进）的买入行为再次推动价格走高。

> *EN:* When the price hit the VWAP, it attracted buyers looking for a good price. Their aggressive buying activity helped push the price higher once again.

<!-- block:image:p026:id=102:w=1417:h=752 -->
![实盘图表 · 原书第 26 页](assets/p026_img014.png)

<!-- block:p:p027:id=103 -->
案例 3：锚定在波段转折点上的 VWAP这个案例相当特别，因为它涉及一个剧烈的波段转折点。当时，USD/JPY 货币对出现了一波突如其来的大幅下跌——日元（JPY）货币经常会出人意料地出现这类行情。然而，当主动（激进）买方介入后，这波急跌迅速发生反转，推动价格再度回升。这一连串的价格行为形成了一个非常显眼且至关重要的波段低点，让人一眼就能认出来。

> *EN:* Example #3: VWAP anchored at swing point This example is quite unusual because it involves a dramatic swing point. There was a sudden and large drop in the USD/JPY currency pair, which can happen unexpectedly with the JPY currency. However, this sharp drop was quickly reversed when aggressive buyers stepped in, causing the price to rise again. All of this price action resulted in a very noticeable and significant swing low, one that's hard to miss.

<!-- block:p:p027:id=104 -->
在这种情况下，明智的做法是使用 VWAP 工具，并将其锚定在标志着这一强低点的那根 K 线上。随后你会看到，从该点引出的 VWAP 线起到了支撑位的作用，且价格多次对其做出反应。下方是一张 5 分钟图表，直观展示了这一过程。

> *EN:* In such cases, it's a good idea to use the VWAP tool and anchor it at the candle that marked this strong low point. Later on, you'll see that the VWAP line drawn from this point acted as a Support level, and the price reacted to it multiple times. Below, you can see a 5-minute chart illustrating this.

<!-- block:image:p027:id=105:w=1404:h=743 -->
![实盘图表 · 原书第 27 页](assets/p027_img015.png)

<!-- block:h3:p027:id=106 -->
### 将 VWAP 锚定在趋势起点上
<!-- en: Anchoring VWAP to start of the trend -->

<!-- block:p:p027:id=107 -->
交易中另一个至关重要的时刻是趋势的开端。当一波强劲的趋势形成时，每位交易员都需要随机应变。有些人希望找到绝佳时机顺势上车、跟进趋势，而另一些交易员如果发现趋势对自己不利，则会为亏损仓位寻找合适的离场点。

> *EN:* Another crucial moment in trading is the beginning of a trend. When a strong trend emerges, every trader needs to adapt. Some want to find the perfect time to join the trend and jump in, while others, if the trend goes against them, seek a suitable exit point for their losing trades.

<!-- block:p:p027:id=108 -->
这两类交易员的共同点在于，他们都希望在“公允”的价格水平上完成操作，而这一公允价格正是由VWAP 所代表的。这里的难点在于准确找出趋势究竟是从哪里开始的。

> *EN:* What both groups have in common is their desire to do this at the "fair" price, which is represented by the VWAP. The challenge here is pinpointing where the trend actually began.

<!-- block:p:p027:id=109 -->
这往往带有一定的主观性；两位交易员可能会在图表上选择不同的 K 线来锚定各自的 VWAP。通常情况下，这不会导致太大的差异，两条 VWAP 提供的支撑位和阻力位也会非常接近。但是，如果两位交易员锚定 VWAP 的 K 线相距过远，他们的 VWAP 曲线就可能会出现较大的偏离。

> *EN:* It can be somewhat subjective; two traders might choose different candles on the chart to anchor their VWAP. Typically, this doesn't lead to significant differences, and the VWAP provides similar Support and Resistance levels. However, if two traders anchor their VWAPs to candles that are too far apart, their VWAP lines may diverge more.

<!-- block:p:p028:id=110 -->
我的做法是这样的：我会将趋势启动点附近出现的那根大实体 K 线视为趋势的起点位置。这根 K 线越大，对我而言就越具参考意义。下面我们来看几个示例，进一步阐明这一概念。

> *EN:* Here's how I do it: I consider a big candle near the point where the trend started as the starting point. The larger the candle, the more significant it is for me. Let's explore some examples to illustrate this concept.

<!-- block:p:p028:id=111 -->
示例 #1：将 VWAP 锚定在趋势起点在下图中，你可以看到标普 500 指数期货（S&P 500 futures）的 30 分钟图，图中一段明显的下跌趋势正刚刚启动。这段下跌趋势以一根大阴线开局，我决定将VWAP 锚定在这个位置。本例中的交易非常直接明了，因为价格全程都维持在 VWAP 下方（表明卖方占据主导权），而 VWAP也始终充当着强有力的阻力位，无一例外、从未失效。

> *EN:* Example #1: VWAP anchored to start of the trend In the image below, you can see a 30-minute chart of S&P 500 futures, where a significant downtrend is beginning. This downtrend starts with a large red candle, and I decided to anchor my VWAP at this point. The trades in this example were straightforward because the price remained below the VWAP throughout (indicating that sellers were in control), and the VWAP consistently acted as a strong resistance, never failing even once.

<!-- block:image:p028:id=112:w=1400:h=766 -->
![实盘图表 · 原书第 28 页](assets/p028_img016.png)

<!-- block:p:p029:id=113 -->
示例 #2：将 VWAP 锚定在趋势起点在下一个示例中，我们观察的是 NZD/USD 货币对的 30 分钟图。这一情景稍微复杂一些，因为期间发生了趋势转换。起初市场处于下跌趋势中，价格在 VWAP 这一阻力位处出现过两次明显的受阻反应。但随后，有趣的事情发生了——价格强势向上突破 VWAP 线，使其从阻力位转化为新的支撑位。

> *EN:* Example #2: VWAP anchored to start of the trend In this next example, we're looking at the NZD/USD currency pair on a 30-minute chart. This scenario is a bit more complex because there's a change in the trend. Initially, there was a downtrend, and the price had two significant reactions to the VWAP as resistance. But then, something interesting happened—the price surged above the VWAP line, transforming it from a Resistance into a new Support.

<!-- block:p:p029:id=114 -->
在这个支撑位处，此前在下跌趋势中做空的交易员希望以“公允价格”（即 VWAP 所代表的价格）平仓离场。这种以公允价格离场的意愿起到了关键作用，促使价格先后两次在这个新的支撑位上产生反弹反应。

> *EN:* At this Support level, traders who were previously selling in the downtrend wanted to exit their trades at a "fair price" (which is represented by the VWAP). This desire to exit at a fair price played a key role in causing the price to react to this new Support level on two occasions.

<!-- block:image:p029:id=115:w=1404:h=766 -->
![实盘图表 · 原书第 29 页](assets/p029_img017.png)

<!-- block:p:p030:id=116 -->
示例 #3：将 VWAP 锚定在趋势起点在下一个示例中，我们看的是德国 DAX 股指的日线图。我想借此说明，VWAP 交易方法适用于所有类型的交易品种与时间周期。

> *EN:* Example #3: VWAP anchored to start of the trend In this next example, we're looking at the DAX stock index on a daily chart. I want to show that the VWAP trading approach works for all types of trading instruments and timeframes.

<!-- block:p:p030:id=117 -->
下图展示了一段趋势的起点，其标志是一根强势且明确的看涨K 线。这正是我将 VWAP 锚定的位置。在此处锚定之后，VWAP 持续发挥着强支撑位的作用。从这一刻起，后续一共出现了两次绝佳的入场交易机会。

> *EN:* The image below illustrates the beginning of a trend, marked by a strong and clear bullish candle. This is where I anchored my VWAP. After anchoring it there, the VWAP consistently acted as a strong Support level. There were two good opportunities for trade entries from this point onward.

<!-- block:image:p030:id=118:w=1402:h=767 -->
![实盘图表 · 原书第 30 页](assets/p030_img018.png)

<!-- block:p:p031:id=119 -->
示例 #4：将 VWAP 锚定在趋势起点在最后一个示例中，我们看的是比特币（Bitcoin）的 5 分钟图。图中出现了一波强劲而迅猛的上涨行情，其特征是一根巨大的阳线（比特币偶尔就会走出这种行情）。如果你将 VWAP 锚定在这根 K 线上，它会给出一次不错的入场交易机会。遗憾的是，这段新的上涨趋势并没有持续太久。在价格首次回踩 VWAP 期间，发生了两件事：

> *EN:* Example #4: VWAP anchored to start of the trend In this final example, we're looking at Bitcoin on a 5-minute chart. There was a powerful and rapid upward movement, characterized by a massive green candle (which Bitcoin is known for on occasion). If you anchored the VWAP at this candle, it presented one good opportunity for a trade entry. Unfortunately, this new uptrend didn't last long. Two things occurred during the first pullback to the VWAP:

<!-- block:p:p031:id=120 -->
希望顺势加入上涨行情的买方，在他们心目中的“公允价格”

> *EN:* Buyers who wanted to join the rising market jumped in at what they considered the "fair price"

<!-- block:p:p031:id=121 -->
（即 VWAP 所代表的价格）进场做多。这股买盘的涌入助推了价格进一步走高。

> *EN:* (which is represented by the VWAP). This influx of buyers helped push the price higher.

<!-- block:p:p031:id=122 -->
因这波突然的拉升而陷入不利处境的卖方需要平仓离场。他们是如何操作的？通过买入——这是平掉空头头寸所必须执行的动作。这同样助推了价格的上涨。

> *EN:* Sellers who found themselves in an unfavorable position due to the sudden move needed to exit their trades. How did they do it? By buying, which is the action required to close a short trade. This also contributed to driving the price upward.

<!-- block:p:p031:id=123 -->
因此，在这个案例中，共有两股因素共同推动价格从 VWAP 处向上运行。

> *EN:* So, in this case, there are two factors that contributed to the price moving up from the VWAP.

<!-- block:image:p031:id=124:w=1404:h=767 -->
![实盘图表 · 原书第 31 页](assets/p031_img019.png)

<!-- block:p:p031:id=125 -->
但不久之后，此前一直充当支撑位的 VWAP 线被跌破，卖方随即进场。当价格下穿 VWAP 后，该线便转化为了阻力位。

> *EN:* Shortly after that, the VWAP line, which was acting as Support before, was broken, and sellers entered the market. When the price crossed below the VWAP, it transformed into a resistance.

<!-- block:p:p031:id=126 -->
此时，VWAP 成为了卖方愿意做空的位置（按“公允价格”卖出），同时那些意识到上涨趋势即将终结、希望平掉多头头寸的买方，也选择在这一位置离场。这就是本例中 VWAP 起到阻力位作用的原因。

> *EN:* At this moment, the VWAP became a level where sellers wanted to sell (at a "fair price"), and buyers who saw that the uptrend was ending and wanted to exit their long positions did so at this point. That's why the VWAP worked as a Resistance in this case.

<!-- block:h3:p032:id=127 -->
### 将 VWAP 锚定在宏观新闻 K 线上
<!-- en: Anchoring VWAP to macro news candle -->

<!-- block:p:p032:id=128 -->
许多交易决策都会受到重大宏观新闻和重要经济事件的影响。

> *EN:* Many trading decisions are influenced by major macro news and important economic events.

<!-- block:p:p032:id=129 -->
正因如此，我更倾向于将 VWAP 锚定在发布重大且足以改变市场格局的新闻的那根 K 线上。

> *EN:* That's why I prefer to anchor the VWAP at the candle where significant and game-changing news was released.

<!-- block:p:p032:id=130 -->
有两点重要的注意事项需要牢记：

> *EN:* There are two important things to keep in mind:

<!-- block:p:p032:id=131 -->
首先，你必须能够识别哪些宏观新闻才是真正重要的。最简便的方法就是查看 www.forex-factory.com，该网站会用不同颜色来标注宏观新闻事件。

> *EN:* Firstly, you need to be able to identify which macro news is truly important. The easiest way to do this is by checking www.forex-factory.com, which uses colors to mark macro news events.

<!-- block:p:p032:id=132 -->
黄色代表低影响力新闻，橙色代表中等影响力，红色则代表高影响力。我建议主要将这一策略用于高影响力（红色）新闻。

> *EN:* Yellow indicates low-impact news, orange is medium-impact, and red is high-impact. I recommend using this strategy primarily for high-impact (red) news.

<!-- block:image:p032:id=133:w=997:h=171 -->
![实盘图表 · 原书第 32 页](assets/p032_img020.png)

<!-- block:p:p032:id=134 -->
并非所有高影响力新闻事件对市场的推动力度都同样强劲。例如，“初请失业金人数”（Unemployment Claims）虽然被标为高影响力新闻，但对市场的影响可能并不显著。另一方面，“货币政策声明”（Monetary Policy Statement）则是威力极其强大的重磅新闻。

> *EN:* Not all high-impact news events are equally strong in moving the market. For example, "Unemployment Claims" is marked as high-impact news but may not have a significant impact on the market. On the other hand, "Monetary Policy Statement" is extremely powerful news.

<!-- block:p:p032:id=135 -->
遗憾的是，Forex Factory 给它们赋予了相同的重要性等级。因此，不要把你的

> *EN:* Unfortunately, Forex Factory assigns them the same level of importance. So, don't anchor your

<!-- block:p:p032:id=136 -->
VWAP 锚定在“初请失业金人数”（Unemployment Claims）发布时的 K 线上，但务必将其锚定在

> *EN:* VWAP at the candle where "Unemployment Claims" was released, but definitely anchor it

<!-- block:p:p032:id=137 -->
即“货币政策声明（Monetary Policy Statement）”发布之时。

> *EN:* where "Monetary Policy Statement" was released.

<!-- block:p:p032:id=138 -->
我们需要的是能够引发剧烈波动并显著扭转市场情绪的重大宏观经济消息。

> *EN:* We want strong macro news that creates volatility and a significant shift in market sentiment.

<!-- block:p:p032:id=139 -->
以下是最有可能产生这种影响、且非常适合用来锚定 VWAP 的核心新闻事件清单：

> *EN:* Here's a list of the most crucial news events that are likely to do just that and are ideal for anchoring VWAP:

<!-- block:li:p032:id=140 -->
- 利率决议与最低投标利率（包括随后的新闻发布会）
  > *EN:* Rate decision and Minimum Bid Rate (including the following press conference)

<!-- block:li:p032:id=141 -->
- FOMC 会议与货币政策声明（含随后的新闻发布会）
  > *EN:* FOMC Meeting and Monetary Policy Statement (with the following press conference)

<!-- block:li:p032:id=142 -->
- CPI（消费者物价指数）
  > *EN:* CPI (Consumer Price Index)

<!-- block:li:p032:id=143 -->
- GDP（国内生产总值）
  > *EN:* GDP (Gross Domestic Product)

<!-- block:li:p032:id=144 -->
- NFP（非农就业人数变化）
  > *EN:* NFP (Non-Farm Employment Change)

<!-- block:li:p032:id=145 -->
- 失业率
  > *EN:* Unemployment Rate

<!-- block:li:p033:id=146 -->
- 主要经济体领导人发表的、探讨直接影响本国经济与货币议题的讲话。
  > *EN:* Speeches by the leaders of major economies discussing topics directly affecting their economy and currency.

<!-- block:p:p033:id=147 -->
TradingView 平台有一项非常实用的功能，可以在图表下方显示重大宏观经济事件，让你轻松定位与这些事件相对应的 K 线。

> *EN:* The TradingView platform has a useful feature that displays strong macro news events below the chart, making it easy to find the candles associated with these events.

<!-- block:image:p033:id=148:w=720:h=491 -->
![实盘图表 · 原书第 33 页](assets/p033_img021.png)

<!-- block:p:p033:id=149 -->
如果你的图表上未显示此功能，可以在图表设置中勾选“图表上的经济事件（economic events on the chart）”来开启。

> *EN:* If you can't see this feature on your chart, you can enable it in the chart settings by selecting "economic events on the chart."

<!-- block:image:p033:id=150:w=607:h=347 -->
![实盘图表 · 原书第 33 页](assets/p033_img022.png)

<!-- block:p:p033:id=151 -->
其次，务必明白一点：即使是最重磅的消息，也并非总能改变市场情绪。我们要寻找的是能够点燃行情、开启新趋势的宏观消息。如果消息只是让价格短暂上下蹿动，随后又恢复到先前的状态，那么它就不是你要寻找的能够改变市场格局的消息（因此，也就没必要在此处锚定

> *EN:* Secondly, it's essential to understand that even the most significant news may not always alter the market's mood. You're looking for macro news that kickstarts action, like a new trend. If the news only makes the price briefly jump up and down before settling back to its previous state, then it wasn't the game-changing news you were seeking (so, no need to anchor the

<!-- block:p:p034:id=152 -->
VWAP）。

> *EN:* VWAP there).

<!-- block:p:p034:id=153 -->
下面是一个重大宏观消息未能改变市场情绪的例子：

> *EN:* Here's an example of strong macro news that didn't impact the market sentiment:

<!-- block:image:p034:id=154:w=1450:h=788 -->
![实盘图表 · 原书第 34 页](assets/p034_img023.png)

<!-- block:p:p035:id=155 -->
下面是一个重要宏观经济事件彻底改变了市场情绪、非常适合作为锚定 VWAP 起点的例子：

> *EN:* Here's an example of an important macro news event that changed the market sentiment, making it a good choice to anchor your VWAP to:

<!-- block:image:p035:id=156:w=1325:h=1163 -->
![实盘图表 · 原书第 35 页](assets/p035_img024.png)

<!-- block:p:p035:id=157 -->
简而言之，将你的 VWAP 锚定在由强力宏观消息触发、并引发了大幅市场波动的 K 线上。这表明该宏观消息真正改变了市场格局，其他交易员也会以此事件作为决策依据。

> *EN:* In a nutshell, anchor your VWAP to candles that resulted from powerful macro news and led to significant market movements. This shows that the macro news was truly a game-changer, and other traders will base their decisions on this event.

<!-- block:p:p035:id=158 -->
我个人将这种交易方法用于短线交易，这意味着我主要关注5 分钟到 30 分钟的时间周期。以下是几个实战示例：

> *EN:* I personally use this trading method for my short-term trades, which means I focus on timeframes ranging from 5 minutes to 30 minutes. Here are a few examples:

<!-- block:p:p036:id=159 -->
示例 1：锚定在宏观消息 K 线上的 VWAP在下方图表中，你可以看到 EUR/USD 外汇货币对的 30 分钟周期走势图。该货币对深受欧盟和美国两地宏观经济消息的影响。其中最具影响力的消息之一便是利率决议。这类宏观消息有可能彻底重塑趋势与市场情绪，不仅影响日内短线交易，更会对长期走势产生深远影响。

> *EN:* Example #1: VWAP anchored to macro news candle In the chart below, you can see a 30-minute timeframe of the EUR/USD forex pair. This currency pair is greatly influenced by macro news from both the EU and US. One of the most impactful pieces of news is the Interest Rate Decision. This macro news has the potential to completely reshape trends and market sentiment, not only in the short-term for intraday trading but also in the long run.

<!-- block:p:p036:id=160 -->
在这个例子中，利率决议引发了一波全新的上涨趋势。我选择将 VWAP 锚定在这一重大宏观经济事件所对应的 K 线上。几天之后，价格回踩至该 VWAP，并在此产生了良好的价格反应和交易机会。

> *EN:* In this case, the Interest Rate Decision sparked a fresh uptrend. I chose to anchor the VWAP at the candle corresponding to this significant macro news event. A few days later, the price retraced back to the VWAP, resulting in some favorable reactions and trade opportunities.

<!-- block:image:p036:id=161:w=1514:h=816 -->
![实盘图表 · 原书第 36 页](assets/p036_img025.png)

<!-- block:p:p037:id=162 -->
示例 2：锚定在宏观消息 K 线上的 VWAP这是 USD/JPY 30 分钟图表上的一个例子。图中显示了一根由“日本央行（BoJ）利率决议”引发的看涨 K 线。这根 K 线标志着一段趋势的起点，无疑是一次改变格局的事件。不久之后，价格首次回调至该 VWAP，提供了顺势介入并捕捉由该宏观消息所激发动能的绝佳机会。

> *EN:* Example #2: VWAP anchored to macro news candle Here's an example on a 30-minute chart of USD/JPY. It shows a bullish candle caused by the "BoJ (Bank of Japan) Interest Rate Decision." This candle marked the beginning of a trend and was a definite game-changer. Shortly after, there was the first pullback to the VWAP, providing a great chance to join the trend and capture the momentum triggered by the macro news.

<!-- block:p:p037:id=163 -->
随后，市场又出现了两次做多机会，但遗憾的是，动能已经衰减。价格虽然仍对该 VWAP 有所反应，但这些只是快进快出的短线交易，不适合用追踪止损继续持有。

> *EN:* Later on, there were two more opportunities for long trades, but unfortunately, the momentum had faded. The price still reacted to the VWAP, but these were just quick in-andout trades with no trailing.

<!-- block:p:p037:id=164 -->
当价格跌破该 VWAP 后，它便转化为阻力位，带来了一次短线做空机会。

> *EN:* When the price dropped below the VWAP, it then acted as resistance, offering a quick opportunity for a short trade.

<!-- block:image:p037:id=165:w=1413:h=778 -->
![实盘图表 · 原书第 37 页](assets/p037_img026.png)

<!-- block:h3:p038:id=166 -->
### 将 VWAP 锚定在高成交量区域
<!-- en: Anchoring VWAP to heavy volume zones -->

<!-- block:p:p038:id=167 -->
高成交量区域（Heavy volume zones）是图表上的关键位置，大型交易机构曾在这里积极部署大量订单。这些区域之所以至关重要，是因为正是这些大型机构玩家有能力影响甚至操纵市场走势。

> *EN:* Heavy volume zones are crucial areas on a chart where large trading institutions have been actively placing many orders. These zones hold significant importance because it's these big players who have the ability to influence and even manipulate the markets.

<!-- block:p:p038:id=168 -->
要有效识别这些高成交量区域，最好的工具就是成交量分布（Volume Profile）。它并非大多数交易平台默认内置的标准功能。你可以获取成交量分布（Volume Profile）工具，请访问我的网站 www.trader-dale.com 或 www.volumeprofile.com。我的成交量分布（Volume Profile）指标兼容 TradingView、NinjaTrader 8 以及 MetaTrader 4 平台。

> *EN:* To identify these heavy volume zones effectively, the best tool to use is Volume Profile. It's not a standard feature found in most trading platforms by default. You can obtain Volume Profile tools from my website at www.trader-dale.com or www.volumeprofile.com. My Volume Profile indicators are compatible with TradingView, NinjaTrader 8, and MetaTrader 4 platforms.

<!-- block:p:p038:id=169 -->
它们操作便捷、经过了充分测试；如果您遇到任何技术问题，我们的专业支持团队随时为您提供及时协助。

> *EN:* They are user-friendly, extensively tested, and if you encounter any technical issues, our dedicated support team is available to assist you promptly.

<!-- block:p:p038:id=170 -->
成交量分布可以呈现多种形态，下方展示的只是其中一例：

> *EN:* Volume Profile can take on various shapes, and the one shown below is just one example:

<!-- block:image:p038:id=171:w=967:h=815 -->
![实盘图表 · 原书第 38 页](assets/p038_img027.png)

<!-- block:p:p038:id=172 -->
我使用自己的成交量分布指标来识别高成交量区域，这类区域通常出现在价格盘整的地方。这是因为大型机构更倾向于在这些盘整阶段中缓慢而隐蔽地吸筹建仓。

> *EN:* I use my Volume Profile indicator to identify heavy volume zones, typically found in areas where the price was consolidating. This is because major institutions prefer to slowly and discreetly accumulate their positions during these consolidation phases.

<!-- block:p:p038:id=173 -->
这些震荡轮动区间之后通常会走出一波明确的趋势，而这波趋势正揭示了这些大资金玩家的真实意图：

> *EN:* These rotation zones are usually followed by a clear trend, and this trend reveals the intentions of these large players:

<!-- block:p:p039:id=174 -->
如果一个高成交量的震荡轮动区间之后出现了上涨趋势，这表明重要机构买方在盘整期间一直在悄悄累积多头头寸。

> *EN:* If a rotation zone with heavy volumes is followed by an uptrend, it indicates that significant institutional buyers were quietly accumulating their long positions during the consolidation.

<!-- block:p:p039:id=175 -->
反之，如果一个高成交量的震荡轮动区间之后出现了下跌趋势，则说明大型机构卖方在盘整期间一直在隐蔽地建立空头头寸。

> *EN:* On the other hand, if a rotation zone with heavy volumes precedes a downtrend, it suggests that major institutional sellers were discreetly building their short positions during the consolidation.

<!-- block:p:p039:id=176 -->
下图完美展示了我最青睐的交易情景。图中可以看到一个高成交量的震荡轮动区间，随后走出一波趋势，这表明强势的机构买方在盘整区间内累积了多头头寸，随后拉升（操纵）价格走高。

> *EN:* The image below perfectly illustrates the scenario I prefer to trade. It shows a rotation zone with heavy volumes followed by a trend, indicating that strong institutional buyers accumulated their long positions in the consolidation zone and then drove (manipulated) the price upward.

<!-- block:image:p039:id=177:w=1405:h=749 -->
![实盘图表 · 原书第 39 页](assets/p039_img028.png)

<!-- block:p:p039:id=178 -->
这里的交易方法是将 VWAP 锚定在盘整区间的末端，也就是趋势刚刚启动的位置。之后按常规方式交易即可，在价格回踩时入场。

> *EN:* The trading approach here is to anchor the VWAP at the end of the consolidation zone, right where the trend begins. After that, you trade it as usual, jumping in at the pullbacks.

<!-- block:p:p039:id=179 -->
这套策略的精妙之处在于，它适用于任何时间周期和任何交易品种。

> *EN:* The beauty of this strategy is that it's applicable to any timeframe and any trading instrument.

<!-- block:p:p039:id=180 -->
无论你看的是 EUR/USD 的 5 分钟图，还是特斯拉（Tesla）股票的日线图，这套通用方法都同样有效。成交量分布与 VWAP 真正厉害的地方在于它们的普适性——无论你使用什么图表或交易什么品种，策略逻辑始终如一。

> *EN:* It's a universal approach that works whether you're looking at a 5-minute chart of EUR/USD or a daily chart of Tesla stocks. What's really great about Volume Profile and VWAP is their universality—the strategy remains the same regardless of the charts or instruments you use.

<!-- block:p:p039:id=181 -->
现在，让我们来看几个具体案例，以便更清晰地理解这一用法！

> *EN:* Now, let's dive into some examples to clarify things further!

<!-- block:p:p040:id=182 -->
案例 1：将 VWAP 锚定在高成交量区域这是一张比特币（Bitcoin）日线图。图表上有一片区域发生了大量成交，看起来强势买方在该区域非常活跃。他们一直在缓慢买入比特币，为长线布局做准备。

> *EN:* Example #1: VWAP anchored to a heavy volume zone This is a daily chart of Bitcoin. It shows a region on the chart where a lot of trading happened, and it looks like strong buyers were active in that area. They were slowly buying up Bitcoin for the long term.

<!-- block:p:p040:id=183 -->
当他们真正掌控局势并开始推高价格时，就标志着上涨趋势的开始。这正是你应该锚定 VWAP 的位置随着价格持续运行在 VWAP 上方，意味着买方掌握了主导权。随后价格出现回踩，为我们提供了顺应上涨趋势做多的绝佳入场机会。

> *EN:* When they really took charge and started pushing the price higher, it marked the beginning of an upward trend. This is the point where you should anchor the VWAP As the price stayed above the VWAP, it meant that the buyers were in control. Then, there was a pullback, creating a good opportunity to enter a long trade and join the uptrend.

<!-- block:image:p040:id=184:w=1403:h=766 -->
![实盘图表 · 原书第 40 页](assets/p040_img029.png)

<!-- block:p:p041:id=185 -->
案例 2：将 VWAP 锚定在高成交量区域下方是一张 EUR/USD 的 30 分钟图。你可以看到一个震荡轮动区间，而那里正是趋势启动的地方。为了有效运用 VWAP，应从这波趋势的起点开始锚定，即第一根大阳线处。从这一点开始，市场提供了三次极佳的入场机会：在上涨趋势中寻找价格回踩 VWAP 的时机。

> *EN:* Example #2: VWAP anchored to a heavy volume zone The image below displays a 30-minute chart of EUR/USD. You can see a rotation, and it's where a trend begins. To use the VWAP effectively, start at the beginning of this trend, which is the first large bullish candle. From this point, the market offers three chances to enter a good trade: look for price pullbacks to the VWAP during the uptrend.

<!-- block:image:p041:id=186:w=1405:h=766 -->
![实盘图表 · 原书第 41 页](assets/p041_img030.png)

<!-- block:p:p042:id=187 -->
案例 3：将 VWAP 锚定在高成交量区域下方是一张标普 500 指数（期货）的 30 分钟图。图中展示了一个发生大量成交的震荡轮动区间，在此期间，大资金交易员一直在累积空头头寸。

> *EN:* Example #3: VWAP anchored to a heavy volume zone Below is a 30-minute chart of the S&P 500 index (futures). It shows a rotation zone where a lot of trading happened. During this time, big traders were accumulating their short positions.

<!-- block:p:p042:id=188 -->
随后，市场价格开始下跌，这意味着那些大资金交易员正在激进抛售。

> *EN:* After that, the market started to drop in price, which means those big traders were selling aggressively.

<!-- block:p:p042:id=189 -->
为了有效运用 VWAP，最好将其锚定在这波下跌的起点处，也就是当你看到标志着下跌趋势开始的第一根大阴线时。

> *EN:* To use the VWAP effectively, it's best to anchor it at the beginning of this drop. This is when you see the first big red candle that marks the start of the downtrend.

<!-- block:p:p042:id=190 -->
从那一刻起，价格始终运行在 VWAP 线下方，表明卖方占据了主导地位。在此期间，市场共出现了三次价格反弹回踩 VWAP 的机会，让你能够跟随这些大资金交易员顺势做空。

> *EN:* From that point on, the price kept staying below the VWAP line, indicating that the sellers were in control. During this time, there were three chances to enter at the pullback to the VWAP and sell along with these big traders.

<!-- block:image:p042:id=191:w=1404:h=768 -->
![实盘图表 · 原书第 42 页](assets/p042_img031.png)

<!-- block:p:p042:id=192 -->
成交量分布是一种功能强大的交易工具，除了配合 VWAP 之外，还有着广泛的实战用途。它可以用于制定机构级交易策略、确定止盈与止损（Take Profit and Stop Loss）位置、管理持仓等诸多方面。

> *EN:* Volume Profile is a powerful trading tool that has various applications beyond VWAP. It can be used for institutional trading strategies, determining where to set Take Profit and Stop Loss, managing your positions, and more.

<!-- block:p:p042:id=193 -->
如果你想进一步了解如何高效使用成交量分布，我还撰写了一本名为《Volume Profile: The Insider's Guide to Trading》的书。你可以在以下网址免费下载该书：www.volumeprofile.com。

> *EN:* If you want to learn more about using Volume Profile effectively, I've written a book called "Volume Profile: The Insider's Guide to Trading." You can get a free download of the book at www.volumeprofile.com.

<!-- block:h3:p043:id=194 -->
### 将 VWAP 锚定在缺口处
<!-- en: Anchoring VWAP to gaps -->

<!-- block:p:p043:id=195 -->
当一根 K 线的收盘价不同于下一根 K 线的开盘价时，就会出现缺口一根K线之间出现跳空。缺口在股票市场更为常见，因为股市不像其他一些交易品种那样全天候每周5天24小时连续开盘——例如外汇货币，它们都是连续交易的。

> *EN:* A gap occurs when the closing price of one candle is different from the opening price of the next candle. Gaps are more common in stocks because stock markets are not open 24/5 like some other instruments, such as currencies, which are traded continuously.

<!-- block:image:p043:id=196:w=995:h=693 -->
![实盘图表 · 原书第 43 页](assets/p043_img032.png)

<!-- block:p:p043:id=197 -->
这也是为什么这一交易策略主要适用于股票交易。至于时间周期，你可以灵活选择。你可以将其用于日内交易，例如5分钟到30分钟图表，或者用于基于日线图的长线波段持仓交易。

> *EN:* That's why this trading strategy primarily focuses on trading stocks. When it comes to the time frame, you have flexibility. You can use it for intraday trading, like on a 5 to 30-minute chart, or for long-term position trading with daily charts.

<!-- block:p:p043:id=198 -->
无论哪种情况，关键都是寻找大幅跳空缺口。这些缺口是众多交易员和投资者做出交易决策的关键节点。当出现大幅缺口时，所有人的目光都会聚焦于此。交易员们都在评估自己的持仓表现相较于市场平均成交价——换句话说，也就是重大跳空缺口后形成的公允价格——处于什么水平。正因如此，缺口非常适合作为VWAP 的锚定点。要执行这一策略，你需要先分析图表并识别这些跳空缺口。然后，你将 VWAP 锚定到缺口后的第一根K线（即开盘K线）上。之后，你通过寻找价格回踩 VWAP 的机会来执行交易，具体操作方式与我们前面讨论过的其他交易情景完全一致。以下是几个实战示例：

> *EN:* In either case, the key is to look for big gaps. These gaps are key points where many traders and investors base their decisions. When there's a big gap, everyone's attention is on it. Traders are assessing how their trades are performing compared to the average trade or, in other words, the fair price established after the significant gap. That's why a gap makes for a good anchoring point for the VWAP. To implement this strategy, you need to analyze charts and identify these gaps. Then, you anchor the VWAP to the first candle after the gap, which is the opening candle. After that, you execute trades by looking for pullbacks to the VWAP, following the same approach as in the other trading scenarios we've discussed previously. Here are a couple of examples:

<!-- block:p:p044:id=199 -->
示例 #1：锚定于跳空缺口的 VWAP下方示例展示的是苹果公司（Apple）股票的30分钟图表。图中出现了一个大幅开盘跳空缺口，

> *EN:* Example #1: VWAP anchored to a gap The example below shows a 30 Minute chart of Apple stock. There is a big opening gap and

<!-- block:p:p044:id=200 -->
VWAP 锚定在缺口后的第一根K线上。大部分时间里，价格都在

> *EN:* VWAP is anchored to the first candle after the gap. The price is moving most of the time above

<!-- block:p:p044:id=201 -->
VWAP 上方运行，并对其做出了非常清晰的反应。

> *EN:* the VWAP, reacting to it nicely.

<!-- block:image:p044:id=202:w=1402:h=766 -->
![实盘图表 · 原书第 44 页](assets/p044_img033.png)

<!-- block:p:p045:id=203 -->
示例 #2：锚定于跳空缺口的 VWAP这是一张宝洁公司（Procter & Gamble Company）的5分钟图表。尽管开盘时出现了向上跳空缺口，但卖方迅速接管盘面，将价格压低至 VWAP 下方。这使得VWAP 转化为阻力位。

> *EN:* Example #2: VWAP anchored to a gap Here is a 5-minute chart of Procter & Gamble Company. Even though there was an opening gap on the upside, sellers quickly took over and pushed the price below the VWAP. This turned the VWAP into a Resistance level.

<!-- block:p:p045:id=204 -->
这个开盘跳空幅度相当可观，随后价格也多次在 VWAP 处受阻回落。

> *EN:* The opening gap was quite significant, and the price reacted to the VWAP multiple times.

<!-- block:image:p045:id=205:w=1404:h=767 -->
![实盘图表 · 原书第 45 页](assets/p045_img034.png)

<!-- block:h3:p045:id=206 -->
### 将 VWAP 锚定于财报发布点
<!-- en: Anchoring VWAP to earnings -->

<!-- block:p:p045:id=207 -->
将锚定 VWAP (AVWAP) 应用于财报发布点是一种专门针对股票市场的策略。它与我们前面讲到的将 VWAP 锚定于跳空缺口的策略有一定关联。之所以有这种关联，是因为最具分量、影响力最大的跳空缺口往往就出现在财报发布之后。

> *EN:* Anchoring VWAP to earnings is a strategy that applies exclusively to stocks. It's somewhat related to our previous strategy where we anchored the VWAP to gaps. The reason for this connection is that the most significant and impactful gaps often happen right after earnings reports.

<!-- block:p:p045:id=208 -->
该策略的具体用法如下：首先打开你想交易的股票图表，并找到财报发布时间点。如果你使用的是 TradingView 平台，这非常直观，因为图表底部直接标出了财报日期。将 VWAP 锚定在财报发布的位置，然后按照你平时的交易方式，把握价格回踩 VWAP 的机会进行交易即可。

> *EN:* Here's how this strategy works: Start by opening a chart of the stock you want to trade and locate the earnings reports. If you are using the TradingView platform, this is quite straightforward, as earnings dates are displayed at the bottom of the chart. Anchor the VWAP to the point where the earnings report was released, and then trade pullbacks to the VWAP, following your usual approach.

<!-- block:p:p046:id=209 -->
你可以灵活地将这一策略应用于任何时间周期。我个人更偏好日线周期，但如果你是日内交易员，也可以选择更短的时间周期，例如5分钟或30分钟图。

> *EN:* You have the flexibility to apply this strategy on any time frame. I personally prefer the daily time frame, but you can also use it if you're an intraday trader, opting for shorter time frames like 5 or 30 minutes.

<!-- block:p:p046:id=210 -->
下面通过几个例子来说明这一思路：

> *EN:* Here are a couple of examples to illustrate the concept:

<!-- block:p:p046:id=211 -->
示例 #1：锚定于财报发布点的 VWAP下方图表展示的是 Meta 股票的日线图。在一次财报发布后，当日以大幅跳空高开启动。此后买方一直主导市场，价格始终维持在 VWAP 线上方运行。此外，每次价格触及VWAP 时都会产生支撑反应。在我锚定这次回调行情的那份财报之后，其实又发布过两份财报。

> *EN:* Example #1: VWAP anchored to earnings The chart below displays Meta stock on a daily time frame. After an earnings report, the day started with a significant gap. Since then, the buyers were leading the way, as the price consistently stayed above the VWAP line. Additionally, the price reacted each time it touched the VWAP. There have been two more earnings reports after the one where I anchored the pullback.

<!-- block:p:p046:id=212 -->
不过，这两份财报都没有引发如此剧烈的跳空缺口，也没有像这份财报那样大幅超出交易员预期。因此，我认为这次财报及其缺口的重要程度远高于你在图表上看到的其他财报。

> *EN:* However, none of them resulted in such a substantial gap or surprised traders as much as this particular earnings report. That's why I consider this earnings report and gap to be much more significant than the others you can see on the chart.

<!-- block:image:p046:id=213:w=1402:h=766 -->
![实盘图表 · 原书第 46 页](assets/p046_img035.png)

<!-- block:p:p047:id=214 -->
示例 #2：锚定于财报发布点的 VWAP下图展示的是沃尔玛（Walmart）股票的5分钟图表。需要注意的是，在5分钟周期下，价格波动会比日线图之类的长周期更加剧烈。

> *EN:* Example #2: VWAP anchored to earnings The image below displays a 5-minute chart of Walmart stock. It's important to note that in a 5-minute time frame, the chart is more volatile compared to, let's say, a daily chart.

<!-- block:p:p047:id=215 -->
财报发布后，开盘时出现了大幅跳空。当开盘初期的剧烈波动平息后，价格大部分时间都运行在 VWAP 线下方。这表明尽管财报消息偏利好，但卖方仍占据上风，持续压低股价。

> *EN:* Following an earnings report, there was a big gap when the market opened. Once the initial volatility settled, the price mostly remained below the VWAP line. This suggests that even though the earnings news was positive, sellers had the upper hand, driving the price down.

<!-- block:p:p047:id=216 -->
在最初的波动趋于平稳后，盘中出现了三次介入做空交易（空单）的机会，让你能够顺着下跌趋势获利。

> *EN:* After the initial volatility calmed down, there were three chances to enter a Short trade and make money on the downward movement.

<!-- block:image:p047:id=217:w=1402:h=767 -->
![实盘图表 · 原书第 47 页](assets/p047_img036.png)

<!-- block:h2:p047:id=218 -->
## 策略 #2：价格在 VWAP 一倍标准差带处的反应
<!-- en: Strategy #2: Reactions to 1st VWAP deviations -->

<!-- block:p:p047:id=219 -->
到目前为止，我们讨论的都是价格对成交量加权平均价 (VWAP) 线做出反应的策略。现在，我想向你介绍依托 VWAP 标准差的策略。

> *EN:* Until now, we've discussed strategies where the price responds to the VWAP line. Now, I'd like to introduce you to strategies that rely on VWAP standard deviations.

<!-- block:p:p047:id=220 -->
VWAP 标准差带（通常也被称为“通道带”）由两条分别位于

> *EN:* VWAP deviations, often referred to as "bands," consist of two lines positioned both above and

<!-- block:p:p047:id=221 -->
VWAP 线上方和下方的线组成。这两条线随 VWAP 一同移动，并基于 VWAP 计算得出。

> *EN:* below the VWAP line. These lines move alongside the VWAP and are calculated based on it.

<!-- block:p:p047:id=222 -->
利用这些标准差带最简单的方法，就是判断市场当前处于趋势行情还是震荡轮动行情。如果标准差带呈水平走势，说明市场处于震荡轮动状态：

> *EN:* The easiest way to make use of these deviations is to recognize whether the market is in a trend or a rotation. If the deviations are moving horizontally, it indicates that the market is in a rotation:

<!-- block:image:p048:id=223:w=1149:h=593 -->
![实盘图表 · 原书第 48 页](assets/p048_img037.png)

<!-- block:p:p048:id=224 -->
当标准差带（至少其中一条）呈垂直方向陡峭移动时，则表明市场处于趋势行情：

> *EN:* When the deviations move vertically, at least one of them, it signals that the market is in a trend:

<!-- block:image:p048:id=225:w=1146:h=934 -->
![实盘图表 · 原书第 48 页](assets/p048_img038.png)

<!-- block:p:p048:id=226 -->
用这种方法区分震荡轮动与趋势行情虽然直观易用，但并非万无一失。尽管它无法在所有情况下都做到完美无缺，但确实能让我们一眼看清当前市场的运行状态，提供很有价值的参考。

> *EN:* Distinguishing between a rotation and a trend using this method is user-friendly but not foolproof. While it's not flawless in every situation, it does provide valuable insights into the market's current state at a quick glance.

<!-- block:p:p049:id=227 -->
依托 VWAP 一倍标准差带的策略共有两种。一种专为震荡轮动市场设计，另一种则专门针对趋势市场。

> *EN:* There are two strategies that rely on the 1st VWAP deviations. One is designed for trading in a market that is in rotation, while the other is tailored for trading in a trending market.

<!-- block:p:p049:id=228 -->
参数设置在深入探讨这两种策略之前，我先简单说明一下我在使用VWAP 一倍标准差带进行交易时的参数设置。

> *EN:* The setting Before we delve into the two strategies, let me provide a quick note about the settings I use when trading with the 1st VWAP deviations.

<!-- block:p:p049:id=229 -->
我只将一倍标准差带与锚定特定日期的 VWAP 搭配使用。也就是说，锚定于日初、周初或年初的 VWAP。虽然将它们用于锚定在波段高低点或趋势起点等其他参考点的 VWAP 上也并非不行，但根据我的实战经验，我认为这种做法最为实用可靠。

> *EN:* I exclusively use the 1st deviations in conjunction with VWAP anchored to specific dates. This means VWAP anchored to the start of a day, week, or year. While it's not incorrect to use them with VWAP anchored to other reference points like swing points or trend beginnings, I find this approach to be the most practical and based on my real-world experience.

<!-- block:p:p049:id=230 -->
此外，为了便于区分，我还采用了一套专属的配色方案。带有标准差带的（按日期锚定的）VWAP 以黄色和灰色显示，而不带标准差带的锚定 VWAP (AVWAP) 则以蓝色显示。这种视觉上的区分有助于我快速分辨二者。

> *EN:* Additionally, I employ a unique color scheme for clarity. VWAP (anchored to a date) with deviations is depicted in yellow and grey, while Anchored VWAP without deviations is represented in blue. This visual distinction aids me in differentiating between the two.

<!-- block:p:p049:id=231 -->
好了，现在让我们正式进入策略讲解！

> *EN:* Now, let's dive into the strategies!

<!-- block:h3:p049:id=232 -->
### VWAP 震荡轮动策略
<!-- en: VWAP Rotation strategy -->

<!-- block:p:p049:id=233 -->
该策略专为横盘运行的市场打造，即市场处于震荡轮动阶段。在这种情况下，我们需要 VWAP 一倍标准差带呈水平走势。

> *EN:* This strategy is tailored for a market that is moving sideways, which indicates it's in a rotation phase. In this scenario, we need the 1st deviations to move horizontally.

<!-- block:p:p049:id=234 -->
当市场呈现这种走势时，价格通常会维持在上下两条一倍标准差带之间。上方的一倍标准差带充当阻力位 (Resistance)，而下方的一倍标准差带则起到支撑位 (Support) 的作用。

> *EN:* When the market behaves like this, the price typically stays within the upper and lower 1st deviation lines. The upper 1st deviation acts as a Resistance level, while the lower 1st deviation serves as a Support level.

<!-- block:image:p050:id=235:w=1375:h=763 -->
![实盘图表 · 原书第 50 页](assets/p050_img039.png)

<!-- block:p:p050:id=236 -->
这一策略的执行非常简单直接当价格从上方回落触及下方一倍标准差带（充当支撑位）时，做多入场。

> *EN:* Executing this strategy is quite straightforward When the price touches the lower 1st deviation from above (acting as Support), enter a Long trade.

<!-- block:p:p050:id=237 -->
当价格从下方反弹触及上方一倍标准差带（发挥阻力位作用）时，做空入场。

> *EN:* When the price touches the upper 1st deviation from below (functioning as Resistance), enter a Short trade.

<!-- block:p:p050:id=238 -->
至于止盈目标，可以考虑设在黄色的 VWAP 线位置。

> *EN:* For your Take Profit target, consider using the yellow VWAP line.

<!-- block:p:p050:id=239 -->
时间周期日内交易时，我选择锚定于本周开盘的周线级 VWAP（Weekly VWAP），并配合30 分钟（30-minute）时间周期使用。虽然日线级 VWAP（Daily VWAP）搭配 5 分钟（5-minute）时间周期也是一个可行选项，但我个人更偏爱周线级 VWAP，因为它的波动通常更小，并且能提供在我看来更为可靠的交易信号。

> *EN:* Time frame For intraday trading, I opt for the Weekly VWAP, anchored to the start of the week, and use a 30-minute time frame. While Daily VWAP with a 5-minute time frame is also an option, I personally prefer the Weekly VWAP because it tends to be less volatile and provides what I consider more reliable trading signals.

<!-- block:p:p050:id=240 -->
波段交易时，我会改用锚定于年初的年线级 VWAP（Yearly VWAP），并配合日线时间周期。

> *EN:* For swing trading, I turn to the Yearly VWAP, anchored to the beginning of the year, and use a daily time frame.

<!-- block:p:p050:id=241 -->
需要重点强调的是，该策略适用于处于震荡轮动阶段的市场，也就是说价格正在横向波动，且 VWAP 一倍标准差带呈水平延伸。

> *EN:* It's important to emphasize that this strategy for a market that is in a rotation phase, meaning the price is moving sideways, and the 1st deviations are moving horizontally.

<!-- block:p:p051:id=242 -->
示例 #1：VWAP 震荡轮动策略下图展示的是 30 分钟（30-minute）时间周期下的标普 500 指数期货（S&P 500 futures）。起初，一倍标准差带彼此非常接近，形成了一个狭窄的通道。这是很常见的现象，在用它们进行交易之前，务必保持耐心，等待标准差带充分展开。

> *EN:* Example #1: VWAP Rotation strategy The chart below illustrates S&P 500 futures using a 30-minute time frame. Initially, the 1st deviations are very close to each other, forming a tight channel. This is a typical occurrence, and it's essential to be patient as you wait for them to develop before trading with them.

<!-- block:p:p051:id=243 -->
本周伊始，市场走出了单边趋势，因此并不适合使用这一策略。但随着本周行情推进，市场转入了震荡轮动阶段。上下两条标准差带开始横向移动，价格也在两条通道带之间来回运行，从而营造出了适合这一轮动策略的理想条件。

> *EN:* At the beginning of the week, there was a trend in the market, making it unsuitable for this strategy. However, as the week progressed, the market transitioned into a rotation phase. Both deviations started moving sideways, and the price moved between them, creating the ideal conditions for this rotation-based strategy.

<!-- block:p:p051:id=244 -->
一旦价格开始震荡轮动，它便对下方一倍标准差带做出了很好的反应，带来了出现了多次做多入场机会。随后，出现了两次做空信号（第二个信号不太理想，因为价格大幅偏离并超出了标准差带）。

> *EN:* Once the price started to rotate, it responded nicely to the lower 1st deviation, presenting several opportunities for Long trade entries. Subsequently, there were two signals for Short trades (the second signal was less favorable as the price moved significantly beyond the deviation).

<!-- block:p:p051:id=245 -->
最后，还出现了一次做多交易信号。

> *EN:* Finally, there was a signal for a Long trade.

<!-- block:p:p051:id=246 -->
对于所有这些交易，VWAP 都是设置止盈目标的理想位置。

> *EN:* For all of these trades, the VWAP was the ideal place to set your Take Profit target.

<!-- block:image:p051:id=247:w=1449:h=707 -->
![实盘图表 · 原书第 51 页](assets/p051_img040.png)

<!-- block:p:p052:id=248 -->
示例 #2：VWAP 轮动策略下图展示了 GBP/USD 的日线图，以及锚定于年初的年度 VWAP。

> *EN:* Example #2: VWAP Rotation strategy The image below displays a daily chart of GBP/USD along with a Yearly VWAP anchored to the start of the year.

<!-- block:p:p052:id=249 -->
起初市场处于趋势行情中，但随后标准差带开始横向运行，市场随之转入震荡轮动阶段。此后，出现了三次做多机会（尽管其中一笔交易未如预期发展），以及两次做空机会。

> *EN:* Initially, the market was in a trend, but later on, the deviations began to move sideways, and the market shifted into a rotation phase. Since then, there have been three opportunities for Long trades (although one trade did not work out as expected), and there have been two opportunities for Short trades.

<!-- block:image:p052:id=250:w=1448:h=630 -->
![实盘图表 · 原书第 52 页](assets/p052_img041.png)

<!-- block:p:p053:id=251 -->
示例 #3：VWAP 轮动策略下图展示的是 USD/CAD 的日线图，并绘制了年度 VWAP。起初，市场处于上升趋势中，但随后转入震荡轮动阶段，从而提供了实施 VWAP 轮动策略的机会。

> *EN:* Example #3: VWAP Rotation strategy The chart below shows USD/CAD on a daily time frame, with the Yearly VWAP plotted. Initially, the market was in an uptrend, but subsequently, it transitioned into a rotation phase, providing an opportunity to implement the VWAP Rotation strategy.

<!-- block:p:p053:id=252 -->
自轮动行情开始以来，一共出现了两次做多机会和两次做空机会。然而，一旦价格跌破一倍标准差带，就意味着轮动策略的结束以及 VWAP 趋势策略的开启（关于该策略我们将在下文进一步探讨）。

> *EN:* Since the rotation began, there have been two opportunities for Long trades and two opportunities for Short trades. However, once the price moved below the 1st deviation, it signified the end of the Rotation strategy and the beginning of the VWAP Trend strategy (which we will discuss further later).

<!-- block:image:p053:id=253:w=1403:h=768 -->
![实盘图表 · 原书第 53 页](assets/p053_img042.png)

<!-- block:h3:p054:id=254 -->
### VWAP 趋势策略
<!-- en: VWAP Trend strategy -->

<!-- block:p:p054:id=255 -->
该策略专为处于趋势中的市场而设计。在这种情况下，一倍标准差带往往会呈现更陡峭（趋近垂直）的走势。

> *EN:* This strategy is designed for a market that is in a trend. In such cases, the 1st deviations tend to move more vertically.

<!-- block:p:p054:id=256 -->
当市场处于这种状态时，价格通常会维持在上标准差带上方，或处于下标准差带下方。

> *EN:* When the market is set like this, the price often remains either above the upper deviation or below the lower deviation.

<!-- block:p:p054:id=257 -->
做多交易情景：

> *EN:* For a Long Trade Scenario:

<!-- block:p:p054:id=258 -->
寻找上标准差带向上倾斜（陡峭延伸）的形态。

> *EN:* Look for the upper deviation to trend upward (moving vertically).

<!-- block:p:p054:id=259 -->
确认价格位于上标准差带的上方。

> *EN:* Confirm that the price is positioned above the upper Deviation.

<!-- block:p:p054:id=260 -->
当价格从上方回踩触及上标准差带时，做多入场。

> *EN:* Enter a Long trade when the price touches the upper deviation from above.

<!-- block:p:p054:id=261 -->
做空交易情景：

> *EN:* For a Short Trade Scenario:

<!-- block:p:p054:id=262 -->
观察下标准差带向下倾斜（陡峭延伸）的形态。

> *EN:* Observe the lower deviation trending downward (moving vertically).

<!-- block:p:p054:id=263 -->
确认价格位于下标准差带的下方。

> *EN:* Verify that the price is situated below the lower Deviation.

<!-- block:p:p054:id=264 -->
当价格从下方反弹触及下标准差带时，做空入场。

> *EN:* Enter a Short trade when the price touches the lower deviation from below.

<!-- block:p:p054:id=265 -->
由于这是一种顺势交易策略，它具备实现正向盈亏比（RRR）的优势，并且允许使用移动止盈。这里的目标是在趋势回调时入场，并尽可能捕捉更大的利润！

> *EN:* As this is a trend-based strategy, it offers the advantage of trading with a positive Risk Reward Ratio (RRR) and allows for trailing your Take Profit. The objective here is to enter a trend during a pullback and capture as much profit as possible!

<!-- block:p:p055:id=266 -->
示例 #1：VWAP 趋势策略这是一张标普 500 指数期货的 30 分钟图，叠加了周度 VWAP。起初，标准差带花费了一定时间才逐渐成型，但最终市场明显呈现出上升趋势。

> *EN:* Example #1: VWAP Trend strategy Here's a 30-minute chart of S&P 500 index futures with a Weekly VWAP. Initially, it took some time for the Deviations to take shape, but it eventually became evident that the market was on an upward trend.

<!-- block:p:p055:id=267 -->
在这波上升趋势中，每一次回调至上标准差带，都提供了可行的做多入场机会。

> *EN:* During this uptrend, every pullback to the upper deviation provided a viable opportunity for a Long trade entry.

<!-- block:image:p055:id=268:w=1402:h=766 -->
![实盘图表 · 原书第 55 页](assets/p055_img043.png)

<!-- block:p:p056:id=269 -->
示例 #2：VWAP 趋势策略这是一张 GBP/USD 的日线图，叠加了年度 VWAP。在年初时，由于标准差带尚未充分展开、彼此距离过近而无法交易。然而，随后发生了一项重大宏观经济事件，引发了显著的价格趋势。正是在这一时期，标准差带开始发出趋势信号，VWAP 趋势策略也随之具备了可操作性。

> *EN:* Example #2: VWAP Trend strategy This is a daily chart of GBP/USD with a Yearly VWAP. At the start of the year, the Deviations were too close to each other to trade, as they hadn't fully developed yet. However, a significant macroeconomic event occurred, leading to a significant price trend. It was during this period that the Deviations began signaling a trend, and the VWAP Trend strategy became feasible.

<!-- block:p:p056:id=270 -->
在强势抛售之后，出现了三次做空交易机会。

> *EN:* Following the strong sell-off, there have been three opportunities for Short trades.

<!-- block:image:p056:id=271:w=1404:h=770 -->
![实盘图表 · 原书第 56 页](assets/p056_img044.png)

<!-- block:p:p057:id=272 -->
示例 #3：VWAP 趋势策略这是一张甲骨文公司（Oracle Corporation）的日线图，叠加了年度 VWAP。起初正如预期的那样，在年初时各条标准差带靠得很近。但随着它们开始逐步展开，该股票明显已处于上升趋势之中。

> *EN:* Example #3: VWAP Trend strategy Here's a daily chart of Oracle Corporation with a Yearly VWAP. Initially, as expected, the deviations were close together at the beginning of the year. However, as they started to develop, it became evident that the stock was in an uptrend.

<!-- block:p:p057:id=273 -->
全年共有五次做多入场机会，其中四次最终成功获利。

> *EN:* Throughout the year, there were five chances to enter Long trades. Four of them turned out to be winners.

<!-- block:image:p057:id=274:w=1402:h=764 -->
![实盘图表 · 原书第 57 页](assets/p057_img045.png)
