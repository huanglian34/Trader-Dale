---
book_id: "02-vwap"
chapter_id: "ch-05-trade-entry-confirmation"
chapter_index: 5
title_cn: "交易入场确认"
title_en: "Trade entry confirmation"
start_page: 77
end_page: 86
image_count: 9
summary_cn: "本章系统介绍了价格触及成交量加权平均价（VWAP）时的多种入场确认方法及其优缺点。首先对比了无确认直接首次触及入场的高风险与多重信号叠加（Combo）首次触及入场的可靠性；随后重点讲解了等待价格在支撑位/阻力位形成有效反应（如 K 线收线确认）后再入场的标准流程、以“反应点（Reaction Point）”设置止损的方法，以及入场滞后可能踏空部分波段的权衡与时间周期选择原则。"
takeaways_cn:
  - "单纯在价格首次触及 VWAP 时毫无确认地盲目入场风险极高，虽能获得最多交易次数，但交易结果缺乏一致性，不利于控制风险和逐步加大仓位。"
  - "若价格首次触及的位置同时存在多个独立交易形态形成共振（多重信号叠加），则该支撑位或阻力位（S/R）的信号极其强劲，胜率也更稳定，此时可考虑首次触及即入场。"
  - "更稳健的做法是等待价格在关键位出现有效反应后再入场：做多需等待一根阳线收于支撑位上方，做空需等待一根阴线收于阻力位下方，并在新 K 线开盘时执行交易。"
  - "采用反应确认法入场时，可将止损清晰地放置在市场反应摆动高低点——即“反应点（Reaction Point）”的后方，但需接受确认 K 线实体过大时可能错失部分初始行情的权衡，并坚持单一时间周期进行确认。"
---

# 05. 交易入场确认
###### Trade entry confirmation · 原书第 77–86 页

> [!SUMMARY] 本章导读
> 本章系统介绍了价格触及成交量加权平均价（VWAP）时的多种入场确认方法及其优缺点。首先对比了无确认直接首次触及入场的高风险与多重信号叠加（Combo）首次触及入场的可靠性；随后重点讲解了等待价格在支撑位/阻力位形成有效反应（如 K 线收线确认）后再入场的标准流程、以“反应点（Reaction Point）”设置止损的方法，以及入场滞后可能踏空部分波段的权衡与时间周期选择原则。
>
> - 单纯在价格首次触及 VWAP 时毫无确认地盲目入场风险极高，虽能获得最多交易次数，但交易结果缺乏一致性，不利于控制风险和逐步加大仓位。
> - 若价格首次触及的位置同时存在多个独立交易形态形成共振（多重信号叠加），则该支撑位或阻力位（S/R）的信号极其强劲，胜率也更稳定，此时可考虑首次触及即入场。
> - 更稳健的做法是等待价格在关键位出现有效反应后再入场：做多需等待一根阳线收于支撑位上方，做空需等待一根阴线收于阻力位下方，并在新 K 线开盘时执行交易。
> - 采用反应确认法入场时，可将止损清晰地放置在市场反应摆动高低点——即“反应点（Reaction Point）”的后方，但需接受确认 K 线实体过大时可能错失部分初始行情的权衡，并坚持单一时间周期进行确认。

<!-- block:p:p077:id=0 -->
当价格触及成交量加权平均价（VWAP）时，有几种方法可以判断是否应当入场交易。下面我们来逐一探讨这些方法，并分析它们的优缺点：

> *EN:* There are several methods to determine whether to enter a trade when it touches VWAP or not. Let's go through them one by one and discuss their advantages and disadvantages:

<!-- block:h2:p077:id=1 -->
## 首次触及即入场
<!-- en: Entering a trade at first touch -->

<!-- block:p:p077:id=2 -->
这种方法风险最高，尤其是在你完全依赖 VWAP 交易形态而没有任何其他辅助策略配合的情况下。

> *EN:* This approach is the riskiest, especially if you solely rely on VWAP setups without any other supporting strategies.

<!-- block:p:p077:id=3 -->
简单来说，就是价格一触及 VWAP 线就立刻入场，不做任何确认。

> *EN:* In simple terms, you enter a trade as soon as it touches the VWAP line, without any confirmation.

<!-- block:p:p077:id=4 -->
这意味着你在盲目交易每一个信号。

> *EN:* This means you trade every signal blindly.

<!-- block:p:p077:id=5 -->
采用这种方法，你的交易次数会最多，但交易结果却无法保持稳定一致。诚然，有时候几乎每一笔交易都能盈利，带来一波连胜；然而，也会有接连亏损、让你怀疑这套策略并陷入困境的时期。你的交易表现将缺乏可靠性。

> *EN:* Using this method, you'll have the most trades, but your results won't be consistent. Yes, there will be times when almost every trade is a winner, leading to winning streaks. However, there will also be times when you'll face losses, question the strategy, and have a tough time. Your results won't be reliable.

<!-- block:p:p077:id=6 -->
在交易中，一致性至关重要，因为它能让你对自己的策略更有信心，从而逐步放大你的交易手数与仓位规模。

> *EN:* Consistency is crucial in trading because it allows you to have more confidence in your strategy and gradually increase your trade sizes.

<!-- block:p:p077:id=7 -->
我不建议采用这种交易方式。虽然操作最为简单，但风险也最高。作为交易员，我们必须严格控制风险，而这种方法无法做到这一点。

> *EN:* I do not recommend trading this way. While it's the easiest, it's also the riskiest. As traders, we must control our risks, and this approach doesn't provide that.

<!-- block:h2:p078:id=8 -->
## 首次触及即入场——结合多重信号叠加（Combo）的
<!-- en: Entering a trade at first touch – with combos of multiple -->

<!-- block:p:p078:id=9 -->
交易形态 价格一触及 VWAP 就立刻入场确实存在风险，但情况并非一概而论——当你手头有多个彼此独立的交易形态在同一位置形成共振（多重信号叠加）时，情形就完全不同了。这种信号要可靠得多！

> *EN:* setups Entering a trade as soon as the price touches VWAP can be risky. However, it's a different story when you have a combination of multiple independent trading setups aligning together. This is much more reliable!

<!-- block:p:p078:id=10 -->
就我个人而言，如果价格到达了一个由多个交易形态共同指向的强支撑位或阻力位（S/R），我完全接受在首次触及该价位时直接入场。这类信号极其强劲，且胜率的稳定性要高得多。

> *EN:* Personally, I don't have any issues with entering a trade at first touch if the price reaches a level that's a strong Support or Resistance indicated by multiple trading setups. These signals are extremely strong, and the success rate is much more consistent.

<!-- block:p:p078:id=11 -->
因此，如果你想采用首次触及即入场的方式，完全可以去做，但务必确保你运用的是这种强有力的多重信号叠加组合。

> *EN:* So, if you want to trade at first touch, go for it, but make sure you're using these kinds of powerful combinations.

<!-- block:h2:p078:id=12 -->
## 等待价格有效反应后再入场
<!-- en: Entering a trade after a successful reaction -->

<!-- block:p:p078:id=13 -->
通过观察市场对某一关键价位的反应来确认入场，是一种规范且符合逻辑的做法。这是一种确保你做出正确决策的直接有效方法。具体操作步骤如下：

> *EN:* Confirming your trade entry by observing how the market reacts to a level is a proper and logical approach. It's a straightforward way to ensure you're making the right move. Here's how you can do it:

<!-- block:p:p078:id=14 -->
1. 当价格到达你预设的支撑位或阻力位时，先花点时间观察它的实际反应。

> *EN:* 1. When the price reaches your Support or Resistance level, take the time to watch how it responds.

<!-- block:p:p078:id=15 -->
2. 如果价格确实在该价位出现反应，即如预期般受阻或受支撑反弹，这就是你的入场信号。

> *EN:* 2. If the price does react to the level, meaning it bounces off it as expected, that's your signal to enter the trade.

<!-- block:p:p078:id=16 -->
3. 我建议等待一根有效反应的顺向 K 线，以确认价格确实对该价位产生了反应。当这根 K 线收盘、下一根新 K 线开盘时，便是你执行入场的时机。

> *EN:* 3. I recommend waiting for one positive candle to show that the price is indeed reacting to the level. When that candle closes, and a new one opens, it's time to execute your trade.

<!-- block:p:p078:id=17 -->
4. 若是基于 VWAP 支撑位做多，应等待一根阳线收盘在该支撑位上方。

> *EN:* 4. For a long trade entry from a VWAP-based support, look for one bullish candle to close ABOVE the Support level.

<!-- block:image:p079:id=18:w=1409:h=790 -->
![实盘图表 · 原书第 79 页](assets/p079_img061.png)

<!-- block:p:p079:id=19 -->
5. 若是做空，则等待一根阴线收盘在阻力位下方。

> *EN:* 5. For a short trade, watch for a bearish candle to close below the Resistance level.

<!-- block:image:p079:id=20:w=1422:h=802 -->
![实盘图表 · 原书第 79 页](assets/p079_img062.png)

<!-- block:p:p079:id=21 -->
观察这些 K 线形态并据此做出反应，能为你的入场提供可靠的信号确认。

> *EN:* Observing these candlestick patterns and reacting accordingly provides a reliable confirmation for your trade entries.

<!-- block:p:p080:id=22 -->
止损设置：

> *EN:* Stop loss placement:

<!-- block:p:p080:id=23 -->
这种方法的一个优势在于，它能为你提供清晰且有效的止损放置位置。你应当将止损放在市场反应形成的摆动高低点后方，我称之为“反应点（Reaction Point）”。这种方法能确保你始终拥有一个明确清晰的止损位。

> *EN:* One advantage of this approach is that it provides a clear and effective location for placing your Stop Loss. You should position your Stop Loss behind the swing point of the market's reaction, which I refer to as the "Reaction Point." This method ensures that you always have a well-defined Stop Loss placement.

<!-- block:image:p080:id=24:w=1404:h=731 -->
![实盘图表 · 原书第 80 页](assets/p080_img063.png)

<!-- block:image:p080:id=25:w=1406:h=850 -->
![实盘图表 · 原书第 80 页](assets/p080_img064.png)

<!-- block:p:p081:id=26 -->
缺点：容易踏空部分行情这种方法的一个潜在缺点是，由于你入场较晚，可能会错过一部分初始的反应行情。不过，它的好处在于你能更有把握地确认市场确实正在对该价位做出反应。这本质上是在“稍晚入场但确认度更高”之间的一种权衡。

> *EN:* Disadvantage: missing out One potential drawback of this approach is that you might miss out on some of the initial reaction because you enter the trade later. However, the benefit is that you can be more confident that the market is indeed reacting to the level. It's a trade-off between entering a bit late but with better confirmation.

<!-- block:p:p081:id=27 -->
你可能会遇到的最令人沮丧的情况是，那根起确认作用的 K 线实体非常大，导致你错过了相当大一部分预期波段。遗憾的是，对此并没有太好的解决办法，你只能接受这种情况偶尔会发生。

> *EN:* The most frustrating situation you might encounter is when the confirming candle is very large, causing you to miss a significant part of the expected move. Unfortunately, there isn't much you can do about this, and you'll need to accept that it can happen occasionally.

<!-- block:image:p081:id=28:w=1404:h=849 -->
![实盘图表 · 原书第 81 页](assets/p081_img065.png)

<!-- block:p:p081:id=29 -->
时间周期在使用这种确认方法时，我建议始终坚持单一时间周期。例如，例如，如果你看的是 30 分钟图表，做多确认时就应该寻找一根 30 分钟看涨K 线收盘站上支撑位，而不是切换去参考其他时间周期（例如5 分钟 K 线）。在与你最初分析一致的同一时间周期内保持连贯性，是更稳妥的做法。

> *EN:* Time frame I recommend sticking to a single time frame when using this confirmation method. For instance, if you are working with 30-minute charts, you should look for a bullish 30-minute candle closing above the Support for a long trade confirmation, not a different time frame like a 5-minute candle. Consistency within the same time frame you initially analyzed is a safer approach.

<!-- block:p:p082:id=30 -->
如果你想采取更激进的做法，可以切换到稍微快一点的时间周期来进行确认，但我不建议跨度太大。例如，如果你最初的分析是在30 分钟时间周期上进行的，可以考虑在 15 分钟时间周期上寻找确认（非常激进的做法则是在 5 分钟时间周期上确认）。

> *EN:* If you want to be more aggressive, you can switch to a slightly faster time frame for confirmation, but I advise against drastic changes. For example, if your initial analysis is on a 30-minute time frame, consider confirmation on a 15-minute time frame (a very aggressive approach would be on a 5-minute time frame).

<!-- block:image:p082:id=31:w=1404:h=651 -->
![实盘图表 · 原书第 82 页](assets/p082_img066.png)

<!-- block:h2:p082:id=32 -->
## 订单流确认
<!-- en: Order Flow confirmation -->

<!-- block:p:p082:id=33 -->
我个人最偏爱的交易入场确认方法，是使用订单流 (Order Flow) 分析。这是最进阶的方法，需要借助订单流软件，并掌握相应的使用方法。

> *EN:* My preferred method for confirming trade entries is using Order Flow analysis. It's the most advanced approach and requires Order Flow software and knowledge of how to use it.

<!-- block:p:p082:id=34 -->
不过，一旦你熟练掌握之后，这种方法很可能会成为你最常用的交易确认方式。

> *EN:* However, once you master it, this method can become your favorite way to confirm trades.

<!-- block:p:p082:id=35 -->
订单流分析会显示市场上所有已成交的订单，让你能够追踪那些影响并主导市场走势的大型交易机构的动向（甚至包括其操盘行为）。你可以清楚地看到这些重量级市场参与者将大单挂在什么位置。

> *EN:* Order Flow analysis displays all executed orders in the market, allowing you to track the actions of major trading institutions that influence and manipulate markets. You can see where these significant players are placing their large orders.

<!-- block:p:p082:id=36 -->
例如，如果价格触及基于成交量加权平均价 (VWAP) 的支撑位，而你观察到该价位附近大型机构玩家的交易活动突然激增（伴随大量成交量涌入），这就构成了一个强有力的确认信号，说明这些机构认可该支撑位并有意在此介入交易。订单流能够让你紧跟机构交易员的动向，与他们站在同一阵线交易，而不是与之为敌。

> *EN:* For example, if the price reaches a VWAP-based support, and you observe a sudden surge in activity by major players around that level (with significant volumes being traded), it serves as a strong confirmation that these institutions recognize the Support and are interested in trading it. Order Flow enables you to follow institutional traders' actions and trade alongside them, rather than against them.

<!-- block:p:p083:id=37 -->
你可以运用的订单流策略和确认信号还有很多，但本书仅作简要介绍。如果你想进一步深入学习订单流分析并接受系统培训，可以访问 www.orderflow.com。

> *EN:* There are numerous Order Flow strategies and confirmations you can use, but this book provides only a brief introduction. If you wish to explore Order Flow analysis further and receive proper training, you can visit www.orderflow.com.

<!-- block:p:p083:id=38 -->
下面列举几个如何利用订单流确认交易入场的实例：

> *EN:* Here are a couple of examples of how to use Order Flow to confirm trade entries:

<!-- block:p:p083:id=39 -->
示例 #1：订单流入场确认在订单流分析中，我最喜欢的确认信号之一叫做“筹码吸收 (Absorption)”。在下面的示例中，你可以看到价格正在上涨，此时在订单流足迹图 (Footprint) 的买盘报价 / 主动卖出成交 (Bid) 一侧（左侧）和卖盘报价 / 主动买入成交 (Ask) 一侧（右侧）突然同时出现巨额成交量。

> *EN:* Example #1: Order Flow trade entry confirmation One of my favorite confirmations using Order Flow analysis is called "Absorption." In the example below, you can see the price rising when suddenly there are significant volumes on both the Bid (left) and Ask (right) sides of the Order Flow footprint.

<!-- block:p:p083:id=40 -->
这种情况表明，买方正在主动激进地试图推高价格（体现在足迹图的Ask 一侧，即右侧），但与此同时，卖方也在积极抛售，这从 Bid 一侧（足迹图左侧）出现的大量卖单成交中就能明显看出。

> *EN:* This situation indicates that buyers are aggressively trying to push the price up (visible on the Ask side, or the right side of the footprint), but at the same time, sellers are also selling aggressively, as evidenced by the large orders on the Bid side (left side of the footprint).

<!-- block:p:p083:id=41 -->
本质上，卖方正在吸收这股买盘压力。

> *EN:* Essentially, the sellers are absorbing the buying pressure.

<!-- block:p:p083:id=42 -->
当你观察到这种被称为筹码吸收 (Absorption) 的确认信号出现在支撑位或阻力位区域（例如由 VWAP 形成的支撑/阻力区）附近时，往往预示着价格很可能会发生反转。

> *EN:* When you observe this type of confirmation, known as absorption, occurring around a Support or Resistance zone (such as one created by VWAP), it suggests that the price is likely to reverse.

<!-- block:image:p083:id=43:w=1451:h=885 -->
![实盘图表 · 原书第 83 页](assets/p083_img067.png)

<!-- block:p:p084:id=44 -->
示例 #2：订单流入场确认下面的示例展示了另一种订单流确认信号，称为“限价单(Limit Order)”确认。

> *EN:* Example #2: Order Flow trade entry confirmation The example below illustrates another type of Order Flow confirmation, known as "Limit Order" confirmation.

<!-- block:p:p084:id=45 -->
在这种情形下，你要寻找的是出现在支撑位或阻力位区域附近的巨额订单，它通常代表大型市场参与者（很可能是大型机构交易员）所挂出的限价单 (Limit Order)。

> *EN:* In this scenario, you're looking for a significant order to appear near your Support or Resistance zone, typically representing a Limit order placed by a major market participant, possibly a large institutional trader.

<!-- block:p:p084:id=46 -->
在图中你可以看到，价格突然向上急涨，随后在足迹图的 Ask 一侧出现了一笔高达 353 手合约的巨额订单。如果这一现象发生在强劲的阻力位区域附近，那么这笔大单极有可能是一笔限价卖单 (Sell Limit Order)。

> *EN:* In the image, you can see the price suddenly surging upwards, followed by the appearance of a huge order of 353 contracts on the Ask side of the footprint. If this occurs around a robust Resistance zone, there's a good chance that this significant order was a Sell Limit order.

<!-- block:p:p084:id=47 -->
简单来说，有大资金主力正埋伏在这个阻力位等待，当价格触及该位置时，其挂单成交并建立了一笔空头头寸。

> *EN:* In simple terms, a significant player was waiting at this Resistance level, and when the price reached it, they initiated a pending Short trade.

<!-- block:p:p084:id=48 -->
在评估是否应当进场交易时，这类确认信号非常有价值。它发出了一个明确的信号：该价位已经得到大型机构交易员的认可，价格预计会在此处产生反应。

> *EN:* This type of confirmation is valuable when considering whether to take the trade or not. It provides a clear signal that the level is being recognized by a major institutional trader, and the price is expected to react to it.

<!-- block:p:p084:id=49 -->
注意：限价卖单 (Limit Sell Order) 会显示在订单流足迹图的 Ask 一侧，而市价卖单 (Market Sell Order) 则会显示在Bid 一侧。

> *EN:* Note: A Limit Sell order appears on the Ask side, while a Market Sell order appears on the Bid side of the order flow footprint.

<!-- block:image:p084:id=50:w=1451:h=856 -->
![实盘图表 · 原书第 84 页](assets/p084_img068.png)

<!-- block:p:p085:id=51 -->
示例 #3：订单流入场确认下方图表展示的是一张 1 分钟图（由黑线表示），在其下方，绿线代表累积 Delta (CD) 图表。虽然严格来说它并非订单流足迹图，但累积 Delta (CD) 提供的是源自订单流的衍生信息（同时它也是我定制开发的订单流软件中的一部分）。

> *EN:* Example #3: Order Flow trade entry confirmation The chart below displays a 1-Minute chart (represented by the black line), and below it, the green line represents a Cumulative Delta chart. While not exactly an Order Flow chart, Cumulative Delta provides information derived from the Order Flow (and it's also a part of my custom-made order flow software).

<!-- block:p:p085:id=52 -->
累积 Delta (CD) 本质上反映的是买盘报价 (Bid) 与卖盘报价 (Ask) 之间的差值，归根结底就是主动（激进）买家与卖家之间的力量对比。当累积 Delta 上升时，这表明主动（激进）买家占据主导地位；而当其下降时，则说明主动（激进）卖家正在掌握主导权。

> *EN:* Cumulative Delta essentially illustrates the difference between bid and ask, which boils down to the distinction between aggressive buyers and sellers. When Cumulative Delta rises, it indicates that aggressive buyers are in control, whereas a decline suggests that aggressive sellers are taking the lead.

<!-- block:p:p085:id=53 -->
我用这张图表来对比价格走势与累积 Delta。大多数情况下，这两者的走势是同步的，朝着同一个方向运行。然而，有时也会出现背离，即价格走势与累积 Delta 的方向不一致。

> *EN:* I use this chart to compare price movements with Cumulative Delta. Most of the time, these two charts move in sync, following the same direction. However, there are instances of divergence when the price moves differently from Cumulative Delta.

<!-- block:p:p085:id=54 -->
这类背离总会引起我的注意。为什么呢？因为通常情况下，价格往往会与累积 Delta 保持一致；而一旦出现背离，往往意味着价格很快就会改变方向，转而跟随净主动成交差 (Delta) 的走势。

> *EN:* These divergences catch my attention. Why? Because, typically, the price tends to align with Cumulative Delta, and when a divergence occurs, it often signals that the price will soon change course to follow the Delta.

<!-- block:p:p085:id=55 -->
当我发现这种背离，尤其是在重要的支撑位或阻力位 (S/R) 附近（例如基于成交量加权平均价 (VWAP) 的关键价位）时，我会将其视为一个强有力的确认信号，促使我果断入场交易。

> *EN:* When I spot such a divergence, especially around a significant Support or Resistance level (like one based on VWAP), I consider it a strong confirmation that encourages me to enter the trade.

<!-- block:p:p085:id=56 -->
在下图中，你可以看到这样一个时刻：价格正在下跌，而累积Delta 却在上升。此后不久，价格便扭转方向，与 Delta 走势趋于一致。

> *EN:* In the picture below, you can see a moment when the price is decreasing while Cumulative Delta is on the rise. Not long after this, the price changes its direction to align with the Delta.

<!-- block:image:p086:id=57:w=1410:h=706 -->
![实盘图表 · 原书第 86 页](assets/p086_img069.png)

<!-- block:p:p086:id=58 -->
请记住，背离是趋势反转的强烈信号，但只有当价格接近强支撑或阻力区域（例如基于 VWAP 的支撑或阻力区）时，它才最为有效。这也是该信号发挥最佳作用的时候。

> *EN:* Keep in mind that a divergence is a strong signal for a trend change, but it's most effective when the price is close to a strong Support or Resistance area, such as a VWAP-based Support or Resistance zone. This is when it works best.
