---
book_id: "02-vwap"
chapter_id: "ch-04-confluences-with-other-strategies"
chapter_index: 4
title_cn: "与其他策略的共振叠加"
title_en: "Confluences with other strategies"
start_page: 58
end_page: 76
image_count: 15
summary_cn: "本章探讨如何将纯粹的成交量加权平均价（VWAP）策略与价格行为及成交量分布（Volume Profile）等独立交易形态相结合，从而构建高胜率的共振（Confluence）交易区。在本分块中，作者首先重点拆解了经典的价格行为形态——支撑位与阻力位互换（S/R Flip），并通过 NZD/JPY 的 30 分钟实盘案例展示了如何等待强阻力位被突破并回踩后顺势做多。"
takeaways_cn:
  - "单纯依赖 VWAP 的策略虽然在长期内有效，但容易出现短期信号失效；将 VWAP 与相互独立的价格行为及成交量分布形态结合形成共振（Confluence），能显著提高交易的一致性与胜率。"
  - "当两个或更多相互独立的交易形态同时指向同一支撑位或阻力位（S/R）时，该区域便构成极高价值的强力交易介入区。"
  - "支撑位与阻力位互换（S/R Flip）的识别步骤：首先寻找曾引发价格强烈反应（一次或多次）的强支撑/阻力区域，随后等待价格以强劲动能和可观成交量突破该区域，最后在价格回踩该位置时入场交易。"
  - "由于突破强支撑位或阻力位需要主力买方或卖方投入巨大力量，该区域在被突破后依然极具防守价值；作者个人偏好在日线图和 30 分钟图上寻找此类形态。"
---

# 04. 与其他策略的共振叠加
###### Confluences with other strategies · 原书第 58–76 页

> [!SUMMARY] 本章导读
> 本章探讨如何将纯粹的成交量加权平均价（VWAP）策略与价格行为及成交量分布（Volume Profile）等独立交易形态相结合，从而构建高胜率的共振（Confluence）交易区。在本分块中，作者首先重点拆解了经典的价格行为形态——支撑位与阻力位互换（S/R Flip），并通过 NZD/JPY 的 30 分钟实盘案例展示了如何等待强阻力位被突破并回踩后顺势做多。
>
> - 单纯依赖 VWAP 的策略虽然在长期内有效，但容易出现短期信号失效；将 VWAP 与相互独立的价格行为及成交量分布形态结合形成共振（Confluence），能显著提高交易的一致性与胜率。
> - 当两个或更多相互独立的交易形态同时指向同一支撑位或阻力位（S/R）时，该区域便构成极高价值的强力交易介入区。
> - 支撑位与阻力位互换（S/R Flip）的识别步骤：首先寻找曾引发价格强烈反应（一次或多次）的强支撑/阻力区域，随后等待价格以强劲动能和可观成交量突破该区域，最后在价格回踩该位置时入场交易。
> - 由于突破强支撑位或阻力位需要主力买方或卖方投入巨大力量，该区域在被突破后依然极具防守价值；作者个人偏好在日线图和 30 分钟图上寻找此类形态。

<!-- block:p:p058:id=0 -->
到目前为止，我们已经介绍了一些纯粹基于成交量加权平均价（VWAP）本身的简单交易策略。你可以按照我演示的方式直接应用这些策略，而且它们往往能带来不错的收益，因为这些策略都经过了充分的实战检验。然而，由于这些策略相对简单，它们未必总能产出稳定一致的结果。有时候你会收到多个交易信号，而且每一个最终都能盈利；但也会有价格对 VWAP 或其标准差带（Deviations）毫无反应的情况，让你不禁怀疑这个策略是不是失效了，或者哪里出了问题。

> *EN:* So far, we've covered some simple VWAP trading strategies that are solely based on VWAP itself. You can apply these strategies as I've demonstrated, and they tend to yield good results as they've been thoroughly battle-tested. However, because these strategies are relatively simple, they may not always produce consistent outcomes. There will be times when you receive multiple trading signals, and each of them turns out to be a winner, but there will also be cases where the price doesn't react to the VWAP or its Deviations, leaving you questioning whether the strategy has stopped working or if something is amiss.

<!-- block:p:p058:id=1 -->
从长远来看，这些策略确实能带来可观的回报，但如果你追求更高的稳定性和更高的胜率，我建议将 VWAP 交易形态与其他相互独立的交易形态结合起来。这正是我本人一直在采用的方法，它也为我带来了最佳的实战成效。

> *EN:* In the long run, these strategies can provide favorable results, but if you're seeking greater consistency and a higher win rate, I recommend combining VWAP setups with other unrelated trading setups. This is the approach I personally follow, and it has delivered the best results for me.

<!-- block:p:p058:id=2 -->
我倾向于将 VWAP 与成交量分布（Volume Profile）以及价格行为（Price Action）形态结合使用。当两个或更多相互独立的交易形态同时指向同一个支撑位或阻力位（S/R）时，我将其称为“共振（Confluence）”。这些共振区域能提供非常强劲的交易介入区。

> *EN:* I prefer to combine VWAP with Volume Profile and Price Action setups. When two or more independent trading setups align to point to the same Support or Resistance level, I refer to it as a "confluence". These confluences provide strong zones to trade from.

<!-- block:p:p058:id=3 -->
接下来，我将向你介绍我最偏爱的价格行为和成交量分布交易形态，然后我们将把它们与 VWAP 形态结合起来。这听起来可能有点复杂，但别担心，它远没有看上去那么难。一旦你掌握了这套方法，定会对它所能创造的战绩感到惊叹！

> *EN:* Now, I'll introduce you to my most favored Price Action and Volume Profile setups, and then we'll combine them with VWAP setups. It might seem a bit complicated, but don't worry, it's not as complex as it appears. Once you grasp this approach, you'll be amazed by the results it can achieve!

<!-- block:h2:p059:id=4 -->
## 价格行为交易形态：支撑位转化为阻力位（反之亦然）
<!-- en: Price Action setup: Support becomes Resistance (and vice versa) -->

<!-- block:p:p059:id=5 -->
这是我最喜欢的价格行为策略之一，我几乎每天都能在图表上发现这种形态，它能提供大量的交易机会。

> *EN:* This is one of my favorite Price Action strategies, and I usually spot this setup in the charts nearly every day, offering numerous trading opportunities.

<!-- block:p:p059:id=6 -->
这种形态在多空两个方向上都适用，既可以是支撑位转化为阻力位，也可以反过来由阻力位转化为支撑位。

> *EN:* This setup can work in both directions, where Support turns into Resistance and vice versa.

<!-- block:p:p059:id=7 -->
以下是识别和交易该形态的具体步骤：

> *EN:* Here's how to identify and trade it:

<!-- block:p:p059:id=8 -->
首先，观察价格在图表上的某个特定价位出现强烈反应或急剧脱离该价位。这种强烈反应表明该区域存在强劲的支撑位或阻力位，且市场正在对此做出回应。

> *EN:* Start by observing the price strongly reacting or sharply moving away from a particular level on the chart. This strong reaction signifies the presence of strong Support or Resistance in that area, and the market is responding to it.

<!-- block:p:p059:id=9 -->
虽然出现一次显著反应就已经足够，但如果同一区域附近出现两次或更多次强烈反应，效果会更好。

> *EN:* While one significant reaction is enough, it's even better if there are two or more strong reactions around the same area.

<!-- block:p:p059:id=10 -->
确定了这样一个强支撑/阻力区域后，耐心等待价格穿越它。你希望看到价格突破这个强劲的支撑位或阻力位。

> *EN:* After identifying such a strong zone, wait for the price to go through it. You want to see the price break through this strong Support or Resistance level.

<!-- block:p:p059:id=11 -->
尽管该价位已被突破，但它依然具有重要意义且十分强劲。原因在于，击穿这样一个支撑位或阻力位需要巨大的推动力，往往伴随着来自强势买方或卖方的强劲动能与巨大成交量。当价格再次回踩该区域时，由于它曾是过往的关键位置，往往会受到主力资金的防守。这正是支撑位转化为阻力位（反之亦然）的内在逻辑。

> *EN:* Despite breaching the level, this level remains significant and strong. The reason is that breaking such a Support or Resistance demands a substantial push, involving a considerable amount of strength and trading volume from either strong buyers or sellers. When the price revisits this zone, it tends to be defended because it was a crucial level in the past. This is how Support can become Resistance and vice versa.

<!-- block:p:p059:id=12 -->
一旦你识别出支撑位转化为阻力位（或阻力位转化为支撑位）的价位，就等待价格回到该水平，此时便是你的入场时机。

> *EN:* Once you've identified a Support becoming Resistance (or Resistance becoming support) level, wait for the price to return to this level, and that's when you enter your trade.

<!-- block:p:p059:id=13 -->
该交易形态在各个时间周期上都行之有效。就我个人而言，我更喜欢在日线图和30 分钟图上寻找它。

> *EN:* This setup is effective across various timeframes. Personally, I prefer to look for it on daily and 30-minute charts.

<!-- block:p:p059:id=14 -->
虽然解释起来似乎有六个略显复杂甚至容易让人混淆的步骤，但我会为你举几个实战例子，相信看完之后一切都会变得清晰明了！

> *EN:* Although it may seem like there are six somewhat complex and possibly confusing steps to explain, I'll provide you with a few examples, and I'm confident everything will become crystal clear!

<!-- block:p:p060:id=15 -->
案例 #1：支撑位转化为阻力位（反之亦然）

> *EN:* Example #1: Support becomes Resistance (and vice versa)

<!-- block:p:p060:id=16 -->
就在我写下这段文字的时候，我刚刚基于同样的理念执行了一笔交易——真是太巧了！请允许我带你复盘一下我刚才的操作。

> *EN:* While I'm writing this, I just executed a trade based on the same concept – what a nice coincidence! Allow me to walk you through what I did.

<!-- block:p:p060:id=17 -->
这是一张 NZD/JPY 的 30 分钟图。图表上有一个区域，价格过去曾两次在该处出现过强劲的反向弹离（受阻回落）。这表明它在过去曾充当过强劲的阻力位。然而，这一阻力位随后被成功突破，从而转化为一个新的支撑位。

> *EN:* Here's a 30-minute chart of NZD/JPY. There was a zone on the chart where the price had strongly bounced off twice in the past. This suggests that in the past, it served as a strong Resistance level. However, this Resistance level was breached, transforming it into a new Support level.

<!-- block:p:p060:id=18 -->
我所要做的就是耐心等待价格重新回测该区域，随后我便在此时果断做多入场。

> *EN:* All I had to do was wait until the price revisited this zone, and that's when I entered a Long trade.

<!-- block:image:p060:id=19:w=1406:h=766 -->
![实盘图表 · 原书第 60 页](assets/p060_img046.png)

<!-- block:p:p060:id=20 -->
这展示了该形态的做多情景，即此前被突破的阻力位转化为新的支撑位。此外，当时还有另一个交易形态进一步强化了这一支撑位，那就是成交量分布（Volume Profile）形态，不过我会在稍后详细展开讲解。

> *EN:* This illustrates the Long trade scenario of this setup, where a previously breached Resistance level becomes a new Support. Additionally, there was another setup that further reinforced this Support, which was a Volume Profile setup, but I'll delve into that later on.

<!-- block:p:p061:id=21 -->
案例 #2：支撑位转化为阻力位（反之亦然）

> *EN:* Example #2: Support becomes Resistance (and vice versa)

<!-- block:p:p061:id=22 -->
这是一张标普500指数期货（S&P 500 futures）的 30 分钟图。价格在我在图中高亮标注的红色价位区域附近产生了强烈反应。准确地说，价格未必每次都精准触及那一条线，而是落在该价位周围的区域内。这是因为支撑位和阻力位并非精确到点的数值，而是代表一个个价格区域。

> *EN:* Here's a 30-minute chart of S&P 500 futures. The price made strong reactions in the area of the red level I've highlighted in the image. To be precise, it wasn't necessarily hitting the exact level, but rather the area around it. That's because Supports and Resistances are not precise points; they represent zones.

<!-- block:p:p061:id=23 -->
因此，价格对该区域做出的强烈反应表明，市场将其视为阻力位。然而，一旦该区域被突破，它便转化为新的支撑位，从而提供了绝佳的做多交易机会。

> *EN:* Therefore, the price's strong reactions to this zone indicated that the market considered it as a Resistance. However, once this zone was breached, it turned into a new Support level, presenting a nice opportunity for a Long trade.

<!-- block:image:p061:id=24:w=1404:h=768 -->
![实盘图表 · 原书第 61 页](assets/p061_img047.png)

<!-- block:p:p062:id=25 -->
示例 #3：支撑位转化为阻力位（反之亦然）

> *EN:* Example #3: Support becomes Resistance (and vice versa)

<!-- block:p:p062:id=26 -->
这是另一个来自比特币（Bitcoin）日线图的示例。价格对我在图中高亮标注的红色区域多次做出反应。这种反复出现的走势表明，该区域充当了强阻力位。然而，一旦价格果断突破这一阻力位并稳固站上其上方，该区域便转化为新的支撑位。

> *EN:* Here's another example from the daily chart of Bitcoin. The price made multiple reactions to the red zone I've highlighted in the image. This recurrent behavior indicated that the zone served as a strong Resistance level. However, once the price decisively broke through this Resistance and remained above it, the zone turned into a new Support.

<!-- block:p:p062:id=27 -->
随后，这一新形成的支撑位受到回踩测试，为入场做多提供了良好的交易机会。

> *EN:* Later on, this newly formed Support level was tested, presenting a good opportunity to enter a Long trade.

<!-- block:image:p062:id=28:w=1406:h=768 -->
![实盘图表 · 原书第 62 页](assets/p062_img048.png)

<!-- block:p:p063:id=29 -->
示例 #4：支撑位转化为阻力位（反之亦然）

> *EN:* Example #4: Support becomes Resistance (and vice versa)

<!-- block:p:p063:id=30 -->
最后一个示例是 EUR/USD 的 30 分钟图，它展示了一个与我前面所展示情况相反的情景。

> *EN:* The final example is a 30-minute chart of EUR/USD, and it presents a reverse scenario compared to what I've previously shown.

<!-- block:p:p063:id=31 -->
在这个例子中，价格从绿线处反弹，形成了一个重要的日内低点。这一走势表明市场将该价位视为强支撑位。然而，在第二天宏观经济新闻发布期间，该支撑位被跌破，使其转化为新的阻力位。

> *EN:* In this case, the price rebounded from the green line, forming a significant daily low. This action indicated that the market considered this level as strong support. However, the following day, during a macroeconomic news release, this Support was breached, turning it into a new Resistance.

<!-- block:p:p063:id=32 -->
这演示了该交易策略模型的做空情景，即此前被跌破的支撑位转化为了新的阻力位。

> *EN:* This illustrates the Short trade scenario of the setup, where a previously breached Support level becomes a new Resistance.

<!-- block:image:p063:id=33:w=1404:h=769 -->
![实盘图表 · 原书第 63 页](assets/p063_img049.png)

<!-- block:h2:p064:id=34 -->
## 成交量分布趋势交易法（Volume Profile Trend Setup）
<!-- en: Volume Profile Trend setup -->

<!-- block:p:p064:id=35 -->
我有几种自己很喜欢交易的成交量分布策略模型，并在我的成交量分布交易著作中对它们做了全面详尽的阐述。不过，其中有一个特别的策略模型——成交量分布趋势交易法，与 VWAP 搭配使用时效果尤为出色。我之所以说它效果最佳，是因为 VWAP 交易模型往往在趋势行情中表现卓越（除了VWAP 震荡轮动交易法之外）。我的成交量分布趋势交易法正是专门为趋势行情而设计的。正因如此，我会寻找这两种策略相互印证、指向同一支撑位或阻力位的情况，并将其作为交易信号。

> *EN:* I have several Volume Profile setups that I enjoy trading, and I've detailed them comprehensively in my Volume Profile trading book. However, there's one particular setup, the Volume Profile Trend Setup, that pairs exceptionally well with VWAP. I say it works best because VWAP setups tend to excel in markets that are trending (except for the VWAP rotation setup). My Volume Profile Trend Setup is specifically designed for use in trending markets. This is why I seek instances where these two setups align, indicating the same Support or Resistance level, and use them as trade signals.

<!-- block:p:p064:id=36 -->
现在，让我来详细说明成交量分布趋势交易法是如何运作的。

> *EN:* Now, let me clarify how the Volume Profile Trend Setup works.

<!-- block:h3:p064:id=37 -->
### 成交量分布趋势交易法详解
<!-- en: Volume Profile trend setup explained -->

<!-- block:p:p064:id=38 -->
当市场处于强劲趋势中时，我会使用这一趋势交易法。强劲趋势意味着要么买方、要么卖方相比另一方表现得更加主动激进。在上升趋势中，是激进买方推高价格；而在下降趋势中，则是激进卖方打压价格下行。

> *EN:* I use the Trend Setup when the market is in a strong trend. A strong trend means that either buyers or sellers are more aggressive compared to the other side. In an uptrend, it's aggressive buyers pushing the price up, while in a downtrend, it's aggressive sellers driving it down.

<!-- block:p:p064:id=39 -->
当你观察趋势中的成交量时，通常会发现成交量分布相对单薄（瘦长）。这是因为趋势行进迅速，主力资金没有足够的时间去累积仓位。

> *EN:* When you look at the volumes traded in a trend, you'll usually see that Volume Profile is rather thin. That's because trends move quickly, and there isn't enough time for big players to accumulate their positions.

<!-- block:p:p064:id=40 -->
但在一段趋势内部，总会有价格稍作喘息、节奏放缓的时刻。

> *EN:* But within a trend, there are moments when the price takes a breather and slows down a bit.

<!-- block:p:p064:id=41 -->
在这些停顿期间，交易者和投资者就有机会加仓。这些停顿在趋势内部形成了我们所说的“成交量簇”（Volume Cluster）。关键在于，这个成交量簇必须形成于持续行进的趋势之中，这表明主动（激进）市场参与者正在加码他们现有的仓位。

> *EN:* During these pauses, traders and investors have a chance to add to their positions. These moments create what we call a "volume vluster" within the trend. It's important that this volume cluster forms within the ongoing trend, indicating that aggressive market participants are adding to their existing positions.

<!-- block:p:p065:id=42 -->
做多交易情景：

> *EN:* Long trade scenario:

<!-- block:p:p065:id=43 -->
如果在强劲的上升趋势中形成了一个成交量簇，这说明买方随着价格上涨不断追加他们的多头仓位。如果价格回撤至该成交量簇，很可能会在此处获得支撑并继续上行。在上升趋势中，我们将该成交量簇视为支撑位，而我更倾向于在该成交量簇的起始位置入场交易。

> *EN:* If a volume cluster forms within a strong uptrend, it suggests that buyers were adding more to their Long positions as the price moved higher. If the price retraces to the volume cluster, it's likely to find support there and continue moving higher. In an uptrend, we consider the volume cluster as a Support level, and I prefer to enter my trades at the beginning of this volume cluster.

<!-- block:image:p065:id=44:w=1304:h=1020 -->
![实盘图表 · 原书第 65 页](assets/p065_img050.png)

<!-- block:p:p066:id=45 -->
做空交易情景：

> *EN:* Short trade scenario:

<!-- block:p:p066:id=46 -->
如果在强劲的下降趋势中形成了一个成交量簇，这说明卖方随着价格下跌不断追加他们的空头仓位。如果价格反弹回撤至该成交量簇，很可能会在该价位遭遇阻力并继续下行。在下降趋势中，我们将该成交量簇视为阻力点位，而我更倾向于在它的起始位置入场该成交量簇。

> *EN:* If a volume cluster forms within a strong downtrend, it suggests that sellers were adding more to their Short positions there as the price was falling. If the price retraces to the volume cluster, it's likely to encounter resistance at that level and continue moving downward. In a downtrend, we view the volume cluster as a Resistance point, and I prefer to enter my trades at the start of this volume cluster.

<!-- block:image:p066:id=47:w=1240:h=1024 -->
![实盘图表 · 原书第 66 页](assets/p066_img051.png)

<!-- block:p:p066:id=48 -->
既然理论部分已经讲完，下面让我们深入剖析几个实战案例！

> *EN:* Now that we've covered the theory, let's delve into a few practical examples!

<!-- block:p:p067:id=49 -->
案例 #1：成交量分布趋势形态这是一张 ES（标普 500 指数期货）的 30 分钟图表。行情正处于强劲的下跌趋势中，这意味着我们要在这波趋势中寻找重要的成交量簇，以寻找做空交易机会。

> *EN:* Example #1: Volume Profile Trend setup Here's a 30-minute chart of ES (S&P 500 futures). It's in a strong downtrend, which means we're hunting for important volume clusters within this trend to take Short trades.

<!-- block:p:p067:id=50 -->
在这张图表中，下跌趋势期间形成了两个显著的成交量簇。

> *EN:* On this chart, there are two notable volume clusters that have formed during the downtrend.

<!-- block:p:p067:id=51 -->
第一个成交量簇已经被回测过，且价格对其反应良好。

> *EN:* The first one has already been tested, and the price responded well to it.

<!-- block:p:p067:id=52 -->
然而，第二个成交量簇尚未被测试。它目前作为一个有效的阻力位发挥作用，如果价格触及该位置，我们预期会出现行情反应。

> *EN:* The second volume cluster, however, hasn't been tested yet. It acts as an active Resistance level, and if the price reaches it, we expect a reaction.

<!-- block:image:p067:id=53:w=1405:h=745 -->
![实盘图表 · 原书第 67 页](assets/p067_img052.png)

<!-- block:p:p068:id=54 -->
案例 #2：成交量分布趋势形态下图展示的是 GBP/USD 的 30 分钟图表。在一段上涨趋势中，出现了三个重要的成交量簇。当价格回撤并依次测试这些位置时，它们全都如期发挥了作用，价格从这些位置漂亮地反弹回升。

> *EN:* Example #2: Volume Profile Trend setup The image below displays a 30-minute chart of GBP/USD. During an uptrend, three important volume clusters appeared. When the price retraced and tested each of them, they all acted as expected, and the price bounced off them nicely.

<!-- block:image:p068:id=55:w=1404:h=705 -->
![实盘图表 · 原书第 68 页](assets/p068_img053.png)

<!-- block:p:p069:id=56 -->
案例 #3：成交量分布趋势形态在下一个案例中，您将看到 NZD/USD 的日线图。这张图表展示了一段强劲的下跌趋势，其间形成了两个显著的成交量簇。随着时间推移，价格回撤至这些成交量簇所在位置，并在触及它们时给出了积极的行情反应。

> *EN:* Example #3: Volume Profile Trend Setup In the next example, you'll see a daily chart of NZD/USD. This chart displays a strong downtrend where two significant volume clusters were created. As time went on, the price retraced to these volume clusters, and it responded positively when it reached them.

<!-- block:image:p069:id=57:w=1405:h=831 -->
![实盘图表 · 原书第 69 页](assets/p069_img054.png)

<!-- block:h2:p070:id=58 -->
## 多重交易策略的共振组合
<!-- en: Combos of multiple trading setups -->

<!-- block:p:p070:id=59 -->
到目前为止，我们已经学习了以下几种独立的交易形态：

> *EN:* So far, we've learned about these individual trading setups:

<!-- block:li:p070:id=60 -->
- 锚定 VWAP (AVWAP)（锚定于重要日期、波段高低点、趋势起点、宏观消息面 K 线、高成交量区域、跳空缺口、财报公布日）
  > *EN:* Anchored VWAP (anchored to important dates, swing points, start of trends, macro news candles, heavy volume zones, gaps, earnings)

<!-- block:li:p070:id=61 -->
- 利用 VWAP 一倍标准差带进行交易
  > *EN:* Trading with 1st VWAP Deviations

<!-- block:li:p070:id=62 -->
- 价格行为形态
  > *EN:* Price Action setup

<!-- block:li:p070:id=63 -->
- 成交量分布形态接下来，我将向您展示如何将这些形态结合起来，以识别极强的支撑位和阻力区域。将这些方法结合起来，往往能带来更稳定且更有效的交易结果，胜过单独使用其中任何一种方法。
  > *EN:* Volume Profile setup Now, I'll show you how to combine these setups to identify very strong Support and Resistance zones. Combining these methods often results in more consistent and effective outcomes compared to using each one individually.

<!-- block:p:p070:id=64 -->
整个过程非常直观。您只需要审视图表，寻找两个或更多交易策略同时指向支撑位或阻力位的区域。例如，如果锚定

> *EN:* The process is straightforward. You examine a chart and search for areas where two or more trading strategies indicate a Support or Resistance level. For instance, if both the Anchored

<!-- block:p:p070:id=65 -->
VWAP 和成交量分布形态都标出了同一个价格水平（或非常接近的位置），那么该

> *EN:* VWAP and Volume Profile setups highlight the same level (or very close), the likelihood of that

<!-- block:p:p070:id=66 -->
价位具有重要意义的几率就会高于仅由单一策略识别出来的情况。

> *EN:* level being significant increases compared to when only one strategy identifies it.

<!-- block:p:p070:id=67 -->
请记住，这些交易形态并不需要分毫不差地重合在完全相同的价位上，只要它们汇聚在同一大致区域内，就可以被视为一次共振。下面让我通过几个案例来为您详细说明。

> *EN:* Keep in mind that these setups don't have to align precisely at the exact level, but if they converge within the same general area, it can be considered a confluence. Let me clarify with a couple of examples.

<!-- block:p:p071:id=68 -->
案例 #1：多重交易形态共振组合这是一张亿滋国际（Mondelez International）的日线图，我们在其中结合了两种交易策略：

> *EN:* Example #1: Multiple setups combo Here's a daily chart for Mondelez International, where we're combining two trading strategies:

<!-- block:p:p071:id=69 -->
成交量加权平均价 (VWAP) 和成交量分布。这里的 VWAP 锚定在财报公布当天，

> *EN:* VWAP and Volume Profile. The VWAP is anchored to the day when earnings were reported,

<!-- block:p:p071:id=70 -->
使其成为一个重要的参考基准。当价格偏离 VWAP 时，它往往会回落并再次回测该位置。

> *EN:* making it an important point of reference. When the price moves away from the VWAP, it tends to come back for a retest.

<!-- block:p:p071:id=71 -->
这里尤其耐人寻味的是，在价格向 VWAP 回撤的过程中，恰好还有一个成交量分布趋势形态与该价位重合。简单来说，两个指标同时指向了同一个支撑位。两个独立交易策略的这种共振对齐，使该价位显得更加关键，也提高了价格产生有效反应的概率。

> *EN:* What's especially interesting here is that during this pullback to the VWAP, there's also a Volume Profile Trend Setup lining up with this level. In simple terms, both indicators are pointing to the same Support level. This alignment of two independent trading strategies makes this level even more significant and increases the likelihood of a successful price reaction.

<!-- block:image:p071:id=72:w=1404:h=767 -->
![实盘图表 · 原书第 71 页](assets/p071_img055.png)

<!-- block:p:p072:id=73 -->
案例 #2：多重交易形态共振组合我们来看看比特币的日线图，这里我们运用了两种出色的交易策略——VWAP与成交量分布。我们基于一段强成交量区域锚定了 VWAP，该区域恰好出现在一轮显著上涨趋势启动之前。

> *EN:* Example #2: Multiple setups combo Let's check out Bitcoin's daily chart, where we're using two good trading strategies – VWAP and Volume Profile. We've set the VWAP based on a strong volume zone that appeared just before a significant uptrend.

<!-- block:p:p072:id=74 -->
起初，价格运行在 VWAP 上方，表明买方兴趣浓厚。但随后价格出现回落，逐渐向 VWAP 靠拢，形成一次回调。

> *EN:* At first, the price was above the VWAP, indicating strong buyer interest. But later on, it dropped and came closer to the VWAP, making a pullback.

<!-- block:p:p072:id=75 -->
有意思的地方在于，在这次回调过程中，又出现了另一个支撑位——这要归功于专注于密集筹码簇的成交量分布趋势形态。当这两种交易形态共同标出同一个支撑位时，这里就形成了一个稳固的支撑区域。

> *EN:* What's intriguing here is that during this pullback, another Support level popped up thanks to the Volume Profile Trend Setup, which focuses on trading volume clusters. When both of these setups highlight the same Support level, it becomes a robust Support zone.

<!-- block:p:p072:id=76 -->
通俗地说，当两种策略在某个价位上达成一致时，该位置就会成为一个强关键位，并更有可能产生成功的价格反应。

> *EN:* In simpler terms, when two strategies agree on a level, it becomes a strong level with a better chance of a successful reaction.

<!-- block:image:p072:id=77:w=1405:h=771 -->
![实盘图表 · 原书第 72 页](assets/p072_img056.png)

<!-- block:p:p073:id=78 -->
案例 #3：多重交易信号共振叠加让我们来看一下标普期货（ES）的这张 5 分钟图表。在这里我们结合使用了两种交易策略——成交量加权平均价（VWAP）与价格行为（Price Action）。

> *EN:* Example #3: Multiple setups combo Let's take a look at this 5-minute chart for S&P futures (ES). We're using two trading strategies here – VWAP and Price Action.

<!-- block:p:p073:id=79 -->
交易日伊始，价格围绕 VWAP 上下波动，没有明确方向。但随后，价格大幅跌破 VWAP，表明卖方正在接管市场主导权。

> *EN:* At the start of the day, the price was moving around the VWAP without a clear direction. But later on, it took a significant drop below the VWAP, signaling that the sellers were taking control.

<!-- block:p:p073:id=80 -->
接着，当价格回抽至 VWAP 时，有趣的情况出现了。价格行为（Price Action）信号同样指出此处存在一个已被跌破的支撑位，而它此时已转化为新的阻力位。

> *EN:* Now, when the price made a pullback to the VWAP, something interesting occurred. The Price Action setup also indicated a broken Support level, which had now become a new Resistance level.

<!-- block:p:p073:id=81 -->
简而言之，两种不同的策略同时指向了同一件事——在该位置存在一个强阻力区域。这使其成为一个极佳的做空交易信号。

> *EN:* To put it simply, two different strategies were both pointing out the same thing – there was a strong Resistance zone at that level. This made it a good signal for a short trade.

<!-- block:image:p073:id=82:w=1403:h=768 -->
![实盘图表 · 原书第 73 页](assets/p073_img057.png)

<!-- block:p:p074:id=83 -->
案例 #4：多重交易信号共振叠加让我们来看一下英镑/美元（GBP/USD）的这张日线图，在图中我们使用了两种交易策略——

> *EN:* Example #4: Multiple setups combo Let's take a look at this daily chart of GBP/USD, where we're using two trading strategies –

<!-- block:p:p074:id=84 -->
VWAP 与价格行为（Price Action）。

> *EN:* VWAP and Price Action.

<!-- block:p:p074:id=85 -->
这里的 VWAP 最初设定在年初，代表年度 VWAP。在起初，价格在窄幅区间内震荡。但随后出现了一波急跌，标志着新趋势的开启。

> *EN:* The VWAP was initially set at the start of the year, representing the Yearly VWAP. In the beginning, the price was moving in a narrow range. But then, there was a sudden drop, signaling the start of a new trend.

<!-- block:p:p074:id=86 -->
在这波下跌之后，当价格从下方回抽至VWAP 一倍标准差带时，我们迎来了一个不错的做空机会。尽管这笔交易仅依赖 VWAP 策略、并未涉及多重信号叠加，但依然具备相当的潜力。

> *EN:* After this drop, we had a good opportunity for a Short trade when the price retraced to the 1st deviation from below. While this trade relied solely on the VWAP strategy and didn't involve multiple setups, it still had potential.

<!-- block:p:p074:id=87 -->
然而，第二次测试则更具看点。此时，价格行为（Price Action）策略开始发挥作用。它清晰标记出了一个已跌破并转化为阻力位的原支撑位。

> *EN:* However, the second test was even more interesting. This is where the Price Action strategy came into play. It highlighted a broken Support level that had turned into a Resistance level.

<!-- block:p:p074:id=88 -->
当这两种信号共同指向同一阻力区域时，这里就成了一个绝佳的做空入场点。

> *EN:* When both of these setups pointed to the same Resistance zone, it became an excellent point to enter a Short trade.

<!-- block:image:p074:id=89:w=1405:h=768 -->
![实盘图表 · 原书第 74 页](assets/p074_img058.png)

<!-- block:p:p075:id=90 -->
案例 #5：多重交易信号共振叠加让我们来看看特斯拉（Tesla）的日线股价图，这里我们使用了两种交易策略——VWAP 与价格行为（Price Action）。

> *EN:* Example #5: Multiple setups combo Let's check out Tesla's daily stock chart, where we're using two trading strategies – VWAP and Price Action.

<!-- block:p:p075:id=91 -->
可以把 VWAP 理解为年度平均价格。在年初时，股价位于

> *EN:* Think of VWAP like an average yearly price. In the beginning of the year, the price was above

<!-- block:p:p075:id=92 -->
VWAP 上方，表明买方占据主导地位。起初，当价格回调时曾出现过两次

> *EN:* VWAP, suggesting that buyers were in charge. Initially, there were two opportunities to

<!-- block:p:p075:id=93 -->
考虑做多的机会。

> *EN:* consider a Long trade when the price pulled back.

<!-- block:p:p075:id=94 -->
不过，第三次回调则更有意思。这一次，它与另一种策略——价格行为（Price Action）完美契合。该方法识别出了一个此前的阻力位，而如今它已经转化为支撑位。

> *EN:* However, the third pullback was more interesting. This time, it aligned perfectly with another strategy – Price Action. This approach identified a previous Resistance level that had now turned into a Support level.

<!-- block:p:p075:id=95 -->
这个支撑位的特别之处在于，它正好与年度 VWAP 相吻合。当两种不同的策略指向同一价位时，便会形成强有力的信号。正如你在图表上所看到的，价格对此作出了积极的反应。

> *EN:* What made this Support level special was that it matched with the Yearly VWAP. When two different strategies point to the same level, it creates a strong signal. And as you can see on the chart, the price reacted positively to it.

<!-- block:image:p075:id=96:w=1403:h=766 -->
![实盘图表 · 原书第 75 页](assets/p075_img059.png)

<!-- block:p:p076:id=97 -->
案例 #6：多重交易信号共振叠加来看一下辉瑞（Pfizer）的日线股价图，在这里我们使用了两种基于锚定 VWAP（AVWAP）的交易策略。第一条 VWAP 称为年度 VWAP，从年初开始计算。在它与第二条 VWAP 汇合之前，它对价格并未产生太大影响。第二条 VWAP 则锚定在图表上的一个重要高点。

> *EN:* Example #6: Multiple setups combo Take a look at Pfizer's daily stock chart, where we're using two trading strategies based on Anchored VWAP. The first VWAP, called the Yearly VWAP, starts from the beginning of the year. It didn't have much impact on the price until it aligned with the second VWAP. The second VWAP is anchored at a significant high point in the chart.

<!-- block:p:p076:id=98 -->
随着这两条 VWAP 逐渐靠拢，它们共同构成了一个强大的阻力区域。当价格反弹或回抽至该区域时，引发了积极的响应。

> *EN:* As these two VWAPs moved closer together, they created a powerful Resistance zone. When the price retraced or pulled back to this zone, it triggered a positive response.

<!-- block:image:p076:id=99:w=1401:h=769 -->
![实盘图表 · 原书第 76 页](assets/p076_img060.png)
