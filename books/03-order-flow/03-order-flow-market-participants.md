---
book_id: "03-order-flow"
chapter_id: "ch-03-order-flow-market-participants"
chapter_index: 3
title_cn: "订单流——市场参与者"
title_en: "Order Flow – Market Participants"
start_page: 19
end_page: 24
image_count: 5
summary_cn: "本章系统阐释了读懂订单流（Order Flow）与足迹图（Footprint）的最底层逻辑：区分被动市场参与者（通过限价单挂单入场）与主动/激进市场参与者（通过市价单即时成交入场）。文中详细说明了两类交易者在足迹图左右两侧（Bid 与 Ask）的具体映射关系——左侧 Bid 反映激进卖方与被动买方，右侧 Ask 反映激进买方与被动卖方，为后续识别买卖失衡、筹码吸收等实战形态奠定基础。"
takeaways_cn:
  - "被动参与者使用限价单（Limit Order）等待价格触及目标位成交，不追逐行情；主动（激进）参与者使用市价单（Market Order）要求立刻成交，愿为此承担滑点成本。"
  - "足迹图（Footprint）左侧的 Bid 列记录了以市价主动卖出的激进卖方，以及以限价单挂单接盘的被动买方。"
  - "足迹图（Footprint）右侧的 Ask 列记录了以市价主动买入的激进买方，以及以限价单挂单抛售的被动卖方。"
  - "彻底掌握被动与主动订单在 Bid/Ask 两侧的对应关系，是准确解读订单流、区分究竟哪一方在主导当前价格行为的前提。"
---

# 03. 订单流——市场参与者
###### Order Flow – Market Participants · 原书第 19–24 页

> [!SUMMARY] 本章导读
> 本章系统阐释了读懂订单流（Order Flow）与足迹图（Footprint）的最底层逻辑：区分被动市场参与者（通过限价单挂单入场）与主动/激进市场参与者（通过市价单即时成交入场）。文中详细说明了两类交易者在足迹图左右两侧（Bid 与 Ask）的具体映射关系——左侧 Bid 反映激进卖方与被动买方，右侧 Ask 反映激进买方与被动卖方，为后续识别买卖失衡、筹码吸收等实战形态奠定基础。
>
> - 被动参与者使用限价单（Limit Order）等待价格触及目标位成交，不追逐行情；主动（激进）参与者使用市价单（Market Order）要求立刻成交，愿为此承担滑点成本。
> - 足迹图（Footprint）左侧的 Bid 列记录了以市价主动卖出的激进卖方，以及以限价单挂单接盘的被动买方。
> - 足迹图（Footprint）右侧的 Ask 列记录了以市价主动买入的激进买方，以及以限价单挂单抛售的被动卖方。
> - 彻底掌握被动与主动订单在 Bid/Ask 两侧的对应关系，是准确解读订单流、区分究竟哪一方在主导当前价格行为的前提。

<!-- block:p:p019:id=0 -->
大多数人第一次打开订单流（Order Flow）图表时都会感到一头雾水。这并不可耻。订单流展示的信息量极为庞大，如果你不知道该看什么，很容易就会感到不知所措！不过别担心；等你读完这本书时，你就能轻松读懂订单流而不再头疼了 :)

> *EN:* Most people get confused when they open an Order Flow chart for the very first time. There is no shame in that. Order Flow shows so much information that it is easy to get overwhelmed if you don’t know what to look for! Don’t worry though; by the time you have finished this book, you will be able to read Order Flow without getting a headache:)

<!-- block:p:p019:id=1 -->
让我们先从基础内容讲起，比如订单流究竟展示了什么，以及该如何解读它。

> *EN:* Let’s start by going through the basic stuff, like what Order Flow shows and how to read it.

<!-- block:h2:p019:id=2 -->
## 被动参与者 vs. 主动（激进）市场参与者
<!-- en: Passive vs. Active (Aggressive) Market Participants -->

<!-- block:p:p019:id=3 -->
想要弄明白订单流图表上正在发生什么，你首先必须理解一个最核心的概念：被动市场参与者与主动市场参与者之间的区别。这听起来可能有些偏理论，但这项知识至关重要。如果你不确定自己第一遍是否彻底搞懂，请再重新读一遍。如果现在没弄明白这一点，你后面就会彻底迷失。

> *EN:* To learn what is going on in the Order Flow chart, you first need to understand one fundamental thing: the distinction between passive and active market participants. This may sound like too much theory, but this piece of information is vital. If you are not sure you got it the first time, go through it again. If you don’t get this point now, you will be lost later.

<!-- block:p:p019:id=4 -->
准备好了吗？我们开始吧！

> *EN:* Ready? Here we go!

<!-- block:h2:p020:id=5 -->
## 被动市场参与者
<!-- en: Passive Market Participants -->

<!-- block:p:p020:id=6 -->
被动市场参与者是指使用限价（挂单）订单（Limit Order）进场的交易者。

> *EN:* Passive market participants are traders who enter their trade with a limit (pending) order.

<!-- block:p:p020:id=7 -->
他们从不追涨杀跌，而是等待价格主动来到自己的目标位，然后再以自己想要的（或更优的）价格成交入场。

> *EN:* They do not chase the market. They wait for the price to come to them and then they enter their trades only for the price they want (or better).

<!-- block:p:p020:id=8 -->
市场中的任何主体都可以成为被动参与者。无论是银行、养老基金、对冲基金，还是像你我一样的个人交易者，都无所谓。只要是通过限价单入场交易的人都是。如果你在交易平台上挂了一笔限价单，你就是一名被动市场参与者。

> *EN:* Every subject in the market can be a passive participant. It does not matter if it is a bank, a pension fund, a hedge fund, or a private trader like you or me. It is merely everybody who enters a trade with a limit order. If you place a limit order in your trading platform, you are a passive market participant.

<!-- block:p:p020:id=9 -->
当价格触及你在市场中挂出的限价单时，订单就会成交，你便正式进场（即建立了一个交易仓位）。这笔交易仓位随后就会显示在订单流的足迹图（Footprint）上。

> *EN:* When the price hits the limit order you placed in the market, the order gets filled, and you get into the trade (you have just opened a trading position). This trading position will show on the Order Flow footprint.

<!-- block:p:p020:id=10 -->
如果你使用限价单建立多头仓位（做多），它就会出现在足迹图的买盘报价/主动卖出成交（Bid）一侧（位于左侧）。

> *EN:* If you open a LONG position with a limit order, then it will appear on the BID side of the footprint (on the left).

<!-- block:p:p020:id=11 -->
如果你使用限价单建立空头仓位（做空），它就会出现在足迹图的卖盘报价/主动买入成交（Ask）一侧（位于右侧）。

> *EN:* If you opened a SHORT position with a limit order, then it will appear on the ASK side of the footprint (on the right).

<!-- block:image:p020:id=12:w=889:h=707 -->
![实盘图表 · 原书第 20 页](assets/p020_img007.png)

<!-- block:p:p020:id=13 -->
到目前为止还算清楚吧？接下来情况会变得稍微复杂一点：

> *EN:* So far, so good? This will make things a bit more complicated:

<!-- block:h2:p021:id=14 -->
## 主动（激进）市场参与者
<!-- en: Active Market Participants -->

<!-- block:p:p021:id=15 -->
主动市场参与者是指使用市价单（Market Order）进场的交易者。如果你点击市价买入或市价卖出，那么你就是一名主动市场参与者。你的仓位将会立即成交。

> *EN:* Active market participants are traders who enter their trades with market orders. If you press a market Buy or Sell, then you are an active market participant. Your position will get filled immediately.

<!-- block:p:p021:id=16 -->
无论当前价格在哪里，也无论交易最终精确成交在哪个价位，激进参与者只想立刻进场。就是现在！哪怕这意味着要承担滑点风险（即实际成交价未必精确等于他们按下买入/卖出按钮时的价格）。

> *EN:* No matter where the price currently is, no matter where exactly the trade is going to be filled, aggressive participants just want in. Now! Even if this means risking a slippage (the trade won’t open precisely at the price where they pressed the Buy/Sell).

<!-- block:p:p021:id=17 -->
在没有时间等待整笔仓位精确按你理想价位成交的情况下，市价单非常实用。例如，当市场出现一波快速行情，而你不想错过这波走势时。

> *EN:* A market order is useful in situations where there is no time to wait to get your whole position filled exactly at the price you wanted. For example, this could be when there is a quick price movement that you don’t want to miss.

<!-- block:p:p021:id=18 -->
如果你使用市价单建立多头仓位（做多），它会出现在足迹图（Footprint）的 Ask 一侧（位于右侧）。

> *EN:* If you open a LONG position with a market order, it will appear on the ASK side of the footprint (on the right).

<!-- block:p:p021:id=19 -->
如果你使用市价单建立空头仓位（做空），它会出现在足迹图（Footprint）的 Bid 一侧（位于左侧）。

> *EN:* If you open a SHORT position with a market order, it will appear on the BID side of the footprint (on the left).

<!-- block:image:p021:id=20:w=391:h=313 -->
![实盘图表 · 原书第 21 页](assets/p021_img008.png)

<!-- block:h2:p022:id=21 -->
## 主动与被动参与者同框呈现
<!-- en: Active and Passive in One Chart -->

<!-- block:p:p022:id=22 -->
被动参与者与激进参与者之间的区别，正是让无数人感到困惑的根源。这也是他们无法正确运用订单流、难以靠它稳定盈利的主要原因——正因如此，我才一再强调这一点的重要性！

> *EN:* The distinction between passive and aggressive market participants is what makes so many people confused. It is the main reason they cannot use Order Flow properly and struggle to make money with it, which is why I stress the importance of this point!

<!-- block:p:p022:id=23 -->
下面我再通过两张图为你总结一下。如果你还不能百分之百确定被动交易者和激进交易者在足迹图上的对应位置，我建议你把这几张图打印出来，放在交易时抬头就能看到的地方。

> *EN:* Let me give you two more pictures that sum this up. If you are not 100% confident with where the passive and aggressive traders show on the footprint, then I suggest you print those pictures where you can see them while trading.

<!-- block:p:p022:id=24 -->
下图展示了两张完全相同的足迹图，以及解读它们的两种视角。

> *EN:* The picture below shows two identical footprints and the two ways you can interpret them.

<!-- block:image:p022:id=25:w=862:h=328 -->
![实盘图表 · 原书第 22 页](assets/p022_img009.png)

<!-- block:p:p022:id=26 -->
现在让我把上述所有内容浓缩进一张足迹图里，做个全面总结：

> *EN:* Let me put all that into one footprint that sums this all up:

<!-- block:image:p022:id=27:w=949:h=781 -->
![实盘图表 · 原书第 22 页](assets/p022_img010.png)

<!-- block:p:p023:id=28 -->
上图所表达的核心含义如下：

> *EN:* What the picture above says is this:

<!-- block:li:p023:id=29 -->
- Bid（买盘报价 / 主动卖出成交）：显示的是激进卖方和被动买方。
  > *EN:* BID: Shows aggressive Sellers and passive Buyers.

<!-- block:li:p023:id=30 -->
- Ask（Offer，卖盘报价 / 主动买入成交）：显示的是激进买方和被动卖方。
  > *EN:* ASK (Offer): Shows aggressive Buyers and passive Sellers.

<!-- block:p:p023:id=31 -->
如果你已经理解了这一点，那么你的第一个疑问很可能是：“我怎么才能知道刚刚出现在 Ask 一侧的数字，究竟是来自被动卖方，还是来自激进买方呢？”

> *EN:* If you understood this, then your first question will probably be, “How am I supposed to know if the number that just appeared on the ASK is from a passive Seller or an aggressive Buyer?”

<!-- block:p:p023:id=32 -->
恐怕你不会喜欢这个答案，因为我们根本无法百分之百确定！

> *EN:* I am afraid you will not like the answer as there is no way to know with absolute certainty!

<!-- block:p:p023:id=33 -->
好消息是，在本书中，我将教你如何做出合理的研判，这能让你在大多数情况下做出正确的推断。注意，不是所有情况——我可不教魔法，这一点我已经提前提醒过你了。

> *EN:* The good news is, in this book, I am going to teach you how to make a reasonable estimate, which will allow you to make the correct assumption in most cases. Not in all cases—I do not teach magic as I warned you already.

<!-- block:h2:p023:id=34 -->
## 更宏观的视角（拓展福利）
<!-- en: Bigger Perspective (BONUS) -->

<!-- block:p:p023:id=35 -->
为了从更宏观的视角来审视这个问题，我再给你展示一件事。或许你曾经见过一些双色的成交量分布（Volume Profile）指标，而且开发者会告诉你，其中一种颜色代表卖方，另一种颜色代表买方。比如像下面这个：

> *EN:* To put things into a bigger perspective, let me show you one more thing. Maybe you have seen some Volume Profile indicators with two colors and the developers told you that one color shows Sellers and the other color shows Buyers. Like this one, for example:

<!-- block:image:p023:id=36:w=595:h=347 -->
![实盘图表 · 原书第 23 页](assets/p023_img011.png)

<!-- block:p:p023:id=37 -->
如果有人这样跟你说，那他们显然根本不知道自己在说什么。

> *EN:* If somebody tells you such a thing, then they clearly don’t know what they are talking about.

<!-- block:p:p024:id=38 -->
根据我刚才教你的内容，你现在应该明白，当成交量出现在 Bid（买盘报价）一侧时，它们既可能是主动（激进）卖方，也可能是被动买方。而当成交量出现在 Ask（卖盘报价）一侧时，它们既可能是主动（激进）买方，也可能是被动卖方！如果有人告诉你“绿色”代表买方而“红色”代表卖方，那他们只告诉了你一半的真相。

> *EN:* Based on what I just taught you, you now know that when volumes appear on BID, they can be both aggressive Sellers or passive Buyers. And when volumes appear on the ASK, they can be both aggressive Buyers or passive Sellers! If somebody tells you that “green” means Buyers and “red” means Sellers, they are telling you a half-truth.
