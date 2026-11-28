---
book_id: "01-volume-profile"
chapter_id: "ch-03-volume-profile"
chapter_index: 3
title_cn: "成交量分布"
title_en: "Volume Profile"
start_page: 50
end_page: 79
image_count: 31
summary_cn: "本章全面讲解成交量分布（Volume Profile）的核心原理与实战体系。先对比常规成交量指标、市场轮廓（Market Profile）以及 NinjaTrader Tick 级数据与 MetaTrader 数据源的精度差异；继而深入剖析控制点（POC）与四种经典分布形态（D 型、P 型、b 型、瘦长型分布）及灵活成交量分布（Flexible Volume Profile）的用法；最后系统传授三大核心交易形态（成交量累积形态、趋势形态、强势价格拒绝形态）及反手交易（Reversal Trade）法则。"
takeaways_cn:
  - "约 80% 的市场成交量来自头部大型机构；成交量分布按“价位”而非“时间”统计成交量，配合 Tick 级数据（如 FXCM 或期货 CQG）可精准定位机构筹码成本区。"
  - "控制点（POC）是区间内成交量最密集的关键价格水平；四种典型形态——D 型（平衡震荡）、P 型（涨势/顶部）、b 型（跌势/底部）与瘦长型（单边强趋势）——对应不同的市场状态与交易思路。"
  - "三大核心成交量交易形态：形态 #1 成交量累积（横盘吸筹后强势突破，回踩 POC 介入）、形态 #2 趋势形态（单边趋势中顺势加仓形成的成交量簇回踩）、形态 #3 强势价格拒绝形态（拒绝波段内最密集筹码处回踩）。"
  - "反手交易（Reversal Trade）：当原本有效的成交量支撑/阻力位被强势直接击穿时，说明对手盘机构更强，后续价格回踩该同一筹码位时旧支撑转阻力（或反之），可顺新方向反手介入。"
---

# 03. 成交量分布
###### Volume Profile · 原书第 50–79 页

> [!SUMMARY] 本章导读
> 本章全面讲解成交量分布（Volume Profile）的核心原理与实战体系。先对比常规成交量指标、市场轮廓（Market Profile）以及 NinjaTrader Tick 级数据与 MetaTrader 数据源的精度差异；继而深入剖析控制点（POC）与四种经典分布形态（D 型、P 型、b 型、瘦长型分布）及灵活成交量分布（Flexible Volume Profile）的用法；最后系统传授三大核心交易形态（成交量累积形态、趋势形态、强势价格拒绝形态）及反手交易（Reversal Trade）法则。
>
> - 约 80% 的市场成交量来自头部大型机构；成交量分布按“价位”而非“时间”统计成交量，配合 Tick 级数据（如 FXCM 或期货 CQG）可精准定位机构筹码成本区。
> - 控制点（POC）是区间内成交量最密集的关键价格水平；四种典型形态——D 型（平衡震荡）、P 型（涨势/顶部）、b 型（跌势/底部）与瘦长型（单边强趋势）——对应不同的市场状态与交易思路。
> - 三大核心成交量交易形态：形态 #1 成交量累积（横盘吸筹后强势突破，回踩 POC 介入）、形态 #2 趋势形态（单边趋势中顺势加仓形成的成交量簇回踩）、形态 #3 强势价格拒绝形态（拒绝波段内最密集筹码处回踩）。
> - 反手交易（Reversal Trade）：当原本有效的成交量支撑/阻力位被强势直接击穿时，说明对手盘机构更强，后续价格回踩该同一筹码位时旧支撑转阻力（或反之），可顺新方向反手介入。

<!-- block:h2:p050:id=0 -->
## 成交量为什么如此重要？
<!-- en: Why are volumes so important? -->

<!-- block:p:p050:id=1 -->
在我看来，成交量是市场能提供给我们的最重要信息。为什么它如此重要？因为所有交易与成交量中约 80% 仅仅是由最大的 10 家金融机构（即“大玩家”）完成的。他们推动并操纵市场，拥有最顶尖的交易专家、技术、算法以及极其庞大的资金。不过，拥有如此巨额的资金本身也是个难题。对他们来说，调动如此庞大的资金、完成建仓并隐藏自己的交易意图绝非易事。大型机构无法一键买入 100,000 手EUR/USD。他们必须在不引起市场察觉的情况下缓慢建仓。即便如此，他们仍永远无法真正隐藏行迹。他们的成交量始终清晰可见，我们也总能追踪到他们的动向。如何追踪？答案就是成交量分布（Volume Profile）。

> *EN:* In my opinion, volumes are the most important information the market can give us. Why is it so important? It is because around 80 % of all trades and volumes are made just by 10 biggest financial institutions (the big guys). They move and manipulate the markets. They have the best trading experts, technology, algorithms and also extreme amounts of money. Having so much money is also a problem though. It is hard for them to move such amounts, to invest them and also to hide their trading intentions. Big institutions can't just buy 100.000 lots of EUR/USD with one-click. They need to enter their positions slowly, unnoticed. Still, they will never be able to hide. Their volumes will always be visible, and we will always be able to track them. How? With Volume Profile.

<!-- block:p:p050:id=2 -->
与仅按时间显示成交量的常规成交量指标不同，成交量分布能够提供重要得多的信息，即特定价位上的成交量。

> *EN:* Unlike standard volume indicators that only show volumes at time, the Volume Profile can provide much more important information, which is volume at a specific price.

<!-- block:image:p050:id=3:w=702:h=650 -->
![实盘图表 · 原书第 50 页](assets/p050_img041.png)

<!-- block:p:p051:id=4 -->
价位成交量之所以极具价值，是因为它告诉我们哪些价位对主导市场的大玩家而言最为关键。在某个特定价位累积的成交量越多，该价位就越重要。

> *EN:* Volume at price is so valuable because it tells us which price levels were most important for the big guys who dominate the markets. The more volumes accumulate at a specific price level, the more significant the price level is.

<!-- block:p:p051:id=5 -->
你可以通过成交量分布的宽窄厚薄来判断成交量大小。在分布宽厚的地方，意味着累积了巨额成交量；而在分布纤细的地方，则只有少量成交。

> *EN:* You can tell the amount of volumes by the thickness of the Volume Profile. In a place where the profile is wide, heavy volumes got accumulated. Where the Volume Profile is thin, only low volumes were traded.

<!-- block:h2:p051:id=6 -->
## 从哪里获取成交量分布指标
<!-- en: Where to get Volume Profile -->

<!-- block:p:p051:id=7 -->
你可以在我的个人网站（https://www.trader-dale.com/flexible-volume-profile-forex-indicator/）的 Volume Profile 板块获取我定制的灵活成交量分布（Flexible Volume Profile）。

> *EN:* You can get my custom made Flexible Volume Profile at my webpage (https://www.traderdale.com/flexible-volume-profile-forex-indicator/) in the Volume Profile section.

<!-- block:p:p051:id=8 -->
我的成交量分布指标是专为 NinjaTrader 平台开发的。选择在该平台运行的主要原因，是 NinjaTrader 能够提供精确的 Tick 级成交量数据。Tick 级数据是你能获取到的最精准的数据。遗憾的是，标准的 MetaTrader 无法与 NinjaTrader 匹敌，因为 MT 的底层设计仅使用 1 分钟数据，这相当粗糙。其中的差异起初或许并不明显，但请相信我，这正是区分交易者成功与否的关键所在！这一点至关重要！

> *EN:* My Volume Profile was developed for NinjaTrader platform. The main reason it runs on this platform is that NinjaTrader can give us precise tick volume data. Tick volume data is the most precise data you can get. Unfortunately, the standard MetaTrader can't match NinjaTrader because MT is designed to use only 1-minute data, which is pretty bad. The difference may not seem that apparent, but believe me when I say that this really does make the difference between successful and not-successful traders! It is a big deal!

<!-- block:p:p051:id=9 -->
你尽可以随意使用专为 MetaTrader 设计的成交量分布指标来摸索学习，但别指望它能带来像使用专业工具那样理想的盈利效果。这一点在日内交易中尤为明显。要进行精准分析，你必须依靠 Tick 数据。我在下图中做了一组成交量分布对比。左图是来自 MetaTrader（1 分钟数据）的成交量分布，右图则是同一区域在 NinjaTrader（Tick 级成交量数据）上呈现的灵活成交量分布（Flexible Volume Profile）。如果仔细观察，你会看到右图展现出的丰富细节与极高精准度。左图（MetaTrader）丢失了所有这些细节，而正是这些细节往往决定了一笔交易的成败。

> *EN:* You can play and learn with Volume Profile indicator designed for Metatrader as you like but don't expect to be as profitable as you could be with the proper tools. This is especially true for intra-day trading. For precise analysis, you need tick data. I made a Volume Profile comparison in the picture below. The left picture is a Volume Profile from Metatrader (1minute data), the right picture is my Flexible Volume Profile of the same area from NinjaTrader (tick volume data). If you look closely, you will see the details and precision on the right picture. The left picture (Metatrader) is missing all the details. Such details often make the difference between winning or losing.

<!-- block:image:p052:id=10:w=1374:h=957 -->
![实盘图表 · 原书第 52 页](assets/p052_img042.png)

<!-- block:image:p052:id=11:w=1374:h=957 -->
![实盘图表 · 原书第 52 页](assets/p052_img043.png)

<!-- block:p:p052:id=12 -->
我实在想不出有什么理由不用 NinjaTrader 平台来做行情分析（除非是纯粹懒得换）。NinjaTrader 是免费的，而且比 MetaTrader 先进得多。我个人就是先在 NinjaTrader 软件中完成分析，然后再到自己经纪商的交易平台上执行下单。

> *EN:* I don’t really see a reason why not to use NinjaTrader platform for your analysis (apart from pure laziness). NinjaTrader is free and it is much more advanced than Metatrader. I personally do my analysis with NinjaTrader software and then execute my trades in my broker‘s trading platform.

<!-- block:h2:p052:id=13 -->
## 从哪里获取数据源
<!-- en: Where to get data -->

<!-- block:p:p052:id=14 -->
你还需要为成交量分布指标接入一套可靠的数据源（Data Feed）。拥有高质量的成交量数据至关重要。

> *EN:* You will also need to get a solid data feed for your Volume Profile data. Having a good volume data is essential.

<!-- block:p:p052:id=15 -->
如果你想获得尽可能精确的成交量数据，就必须从中心化交易所获取。这对股票或股指交易者来说不是问题，但对我们外汇交易者而言就稍微复杂一些。你可能已经知道，外汇市场是去中心化的。

> *EN:* If you want to have as precise volume data as possible, then you need to get it from a centralized exchange. This is not a problem for stock or index traders, but it is a bit more complicated for us, forex traders. As you may already know, the forex market is decentralized.

<!-- block:p:p052:id=16 -->
这意味着每家经纪商的数据都略有差异，报价可能不尽相同，所能获取的成交量信息也十分有限。事实上——外汇经纪商永远无法为你提供完整且绝对精确的成交量数据。好消息是，像 FXCM 这样的大型经纪商——我专门用它作为数据源（且仅用于数据源）——拥有相当不错的成交量数据；尽管单一经纪商只覆盖了外汇市场的一部分，但它提供的成交量信息已经足够优质且精准。虽然不是 100% 精确，但已足以作为你日内交易的依据；至于规划波段交易更是绰绰有余——因为波段交易并不需要像日内交易那样极致的精度。

> *EN:* Which means that every broker has a bit different data, they can quote a bit different prices and their access to information about volumes is limited. The truth is – forex brokers will never provide you with a complete and precise information about volumes. Good news is that big brokers, like for example FXCM that I use for data feed (and for data feed only) have pretty good information about the volumes, and even though this broker covers only a part of the forex market, it provides a pretty good and precise information about volumes. It is not 100 % precise, but it is precise enough to base your intraday trades on. It is more than enough to plan your swing trades – since those don't need to be as precise as intraday trades.

<!-- block:p:p053:id=17 -->
如果你希望成交量数据达到 100% 精确，就必须使用中心化市场，也就是期货市场（例如可以使用 CQG 数据源）。遗憾的是，并非所有外汇货币对都有对应的期货合约，但所有主流货币都设有期货品种。例如，EUR/USD 对应的期货代码是 6E，AUD/USD 是 6A，USD/CAD 是 6C，USD/JPY 是 6J，以此类推……

> *EN:* If you want to have your volume data 100 % precise, then you need to use centralized market, which is futures (you can use for example CQG data feed). Unfortunately, there aren't futures for all forex pairs, but there are futures for all the major currencies. Futures for EUR/USD is called 6E, AUD/USD is 6A, USD/CAD is 6C, USD/JPY is 6J,...

<!-- block:p:p053:id=18 -->
如果你使用期货数据，就能确信全世界所有人看到的成交量与价格数据都与你完全一致。这得益于期货市场的集中交易机制。

> *EN:* If you use futures data, you can be sure, that everybody on the planet sees the same volume and price data as you do. This is because of the futures centralization.

<!-- block:p:p053:id=19 -->
我仅在日内交易 EUR/USD (6E)、AUD/USD (6A)、USD/CAD (6C) 和USD/JPY (6J) 时使用期货数据。完成关键价位分析后，我会将交易价位从期货报价换算为外汇现货报价，再通过我的外汇经纪商在外汇市场上执行交易。在我看来，这种做法的交易成本要比直接交易外汇期货稍微低一些。

> *EN:* I use futures only for my intraday trades on EUR/USD (6E), AUD/USD (6A), USD/CAD (6C) and USD/JPY (6J). After I finish my level analysis, I recalculate my trading levels from futures into forex values, and then I execute my trades on forex (with my forex broker). This is, in my opinion, a bit cheaper than to trade currency futures directly.

<!-- block:p:p053:id=20 -->
不过，像我这样使用期货数据并非绝对必要。你仍然可以相当放心地依赖 FXCM 提供的外汇行情和成交量数据——其成交量数据与集中式期货市场的成交量相当接近。

> *EN:* Using futures like I do is not entirely necessary though. You can still pretty safely rely on forex data and volumes provided by FXCM which provides volumes pretty close to centralized futures volumes.

<!-- block:p:p053:id=21 -->
至于波段交易，我认为外汇行情和外汇成交量数据已经完全够用了。波段交易并不需要像日内交易那样高精度的数据。

> *EN:* As far as swing trading is concerned, forex data and forex volumes are in my opinion quite sufficient. You don’t need as precise data as for intraday trading with your swing trades.

<!-- block:p:p053:id=22 -->
归根结底：如果你希望在日内交易中做到极致精准，那就使用期货数据来开展分析。当然，高质量的外汇数据（例如 FXCM 数据源）也足以构建出盈利的交易价位。如果你做的是波段交易，就不必费心折腾期货数据了，直接用优质的外汇数据（FXCM）进行分析即可。

> *EN:* The bottom line is: If you want to be extremely precise in your intraday trading, then do your analysis using futures data. Still, good quality forex data (for example from FXCM data feed) is enough to create profitable trading levels. If you trade swing trades, then don't bother with futures and do your analysis with good quality forex data (FXCM).

<!-- block:li:p053:id=23 -->
- 如果你想使用优质的外汇数据，我建议你在 FXCM 开立一个免费模拟账户，即可获得其终身免费数据源。链接如下：Unlimited FXCM data (demo)。
  > *EN:* If you want to use good forex data, then I suggest you open a free demo account with FXCM and get their free lifetime data feed. Here is a link: Unlimited FXCM data (demo).

<!-- block:li:p053:id=24 -->
- 如果你更倾向于用期货数据进行分析，可以申请 CQG 数据的免费试用版。该试用版与电子邮箱绑定，使用一段时间后会到期。获取地址：CQG futures – free demo关于如何在 NinjaTrader 中获取无限期免费外汇数据的视频指南，可在以下页面查看：
  > *EN:* If you prefer doing your analysis using futures data, then you can use a free trial version of CQG data. The trial version is email bound, and it will expire after some time. Get it here: CQG futures – free demo A video guide on how to get free and unlimited Forex data for NinjaTrader can be found on this page:

<!-- block:p:p054:id=25 -->
网址：https://www.trader-dale.com/vp-book

> *EN:* Adress: https://www.trader-dale.com/vp-book

<!-- block:p:p054:id=26 -->
密码：happy trading

> *EN:* Password: happy trading

<!-- block:h2:p054:id=27 -->
## 成交量分布 vs. 市场轮廓 (Market Profile)
<!-- en: Volume Profile vs. Market Profile -->

<!-- block:p:p054:id=28 -->
人们有时会混淆成交量分布（Volume Profile）和市场轮廓（Market Profile）。这两者虽然相似，但并不相同。用文字不太容易解释清楚，所以我专门录制了一段视频，在里面向你展示两者之间的主要区别。

> *EN:* Pople sometimes confuse Volume Profile and Market Profile. Those two are similar but they are not the same. It is a bit difficult to explain in writing so I shot a video and I show you the main differences between the two there.

<!-- block:p:p054:id=29 -->
你可以在我为你准备的福利页面观看该视频：

> *EN:* You can watch the video on the Bonus page I created for you:

<!-- block:p:p054:id=30 -->
网址：https://www.trader-dale.com/vp-book

> *EN:* Adress: https://www.trader-dale.com/vp-book

<!-- block:p:p054:id=31 -->
密码：happy trading

> *EN:* Password: happy trading

<!-- block:h2:p054:id=32 -->
## 成交量分布：控制点 (POC)
<!-- en: Volume Profile: Point of control -->

<!-- block:p:p054:id=33 -->
在每一张成交量分布柱状图中，最重要的位置就是控制点 (POC)。

> *EN:* The most significant place in every Volume Profile histogram is the Point of control (POC).

<!-- block:p:p054:id=34 -->
POC 是机构成交量最为集中的地方，也往往是他们吸筹建立大额交易头寸的区域。机构通常会在一个较宽的价格区间内完成建仓吸筹，但 POC 才是他们累积成交量最多的核心价位。对于所有市场参与者而言，它都是一个极具分量的参考锚点，因为它直接揭示了机构资金的核心利益所在。

> *EN:* POC is a place where the institutions traded most of their volumes, possibly a place where they were accumulating their big trading positions. They accumulated their positions in a wider range, but POC is a place where they accumulated the most of their volumes. It serves as a very strong reference point for all market participants because it shows where the interest of the institutions lies.

<!-- block:p:p054:id=35 -->
请看下面两个不同形态的成交量分布示例，其中的控制点 (POC) 均已标注出来：

> *EN:* Have a look at two examples of different shapes of Volume Profile. POC is highlighted in each one of them:

<!-- block:image:p055:id=36:w=1015:h=654 -->
![实盘图表 · 原书第 55 页](assets/p055_img044.png)

<!-- block:image:p055:id=37:w=1013:h=650 -->
![实盘图表 · 原书第 55 页](assets/p055_img045.png)

<!-- block:p:p055:id=38 -->
价格通常会在 POC 价位做出相当强烈的反应。不过，在我的实战交易中，我从不盲目交易 POC。我会将从价格行为（Price Action）中获取的信息与成交量分布提供的信息结合起来。这种组合能为我的分析带来所需的理想市场全景视角。

> *EN:* Price usually makes quite strong reactions to POC levels. However, in my trading, I don't trade POCs blindly. I combine information I get from Price Action with information the Volume Profile provides. This combination gives me the perfect market overview I need for my analysis.

<!-- block:p:p056:id=39 -->
除了 POC 之外，我还会寻找其他高成交量区域。它们的运作逻辑与 POC 大同小异。背后的核心逻辑是一样的：巨大的成交量 = 大资金玩家。

> *EN:* Apart from POC’s, I also look for other heavy volume areas. They work more or less the same way as POC‘s do. The logic is the same: big volumes = big players.

<!-- block:h2:p056:id=40 -->
## 成交量分布：不同的分布形态及其应用
<!-- en: Volume Profile: Different profiles and their application -->

<!-- block:p:p056:id=41 -->
接下来，我想向你展示成交量分布柱状图最常见的一些形态。我还会介绍每种形态的基本特征，以及在每种分布形态中最值得关注的关键位置。成交量分布共有四种基本形态。

> *EN:* In this place, I would like to show you some of the most common shapes the Volume Profile histogram can form. I will also give you some basic information about each shape and the most significant places to look for in each profile shape. There are four basic shapes the Volume Profile can form.

<!-- block:h3:p056:id=42 -->
### “D 型分布”
<!-- en: “D-profile“ -->

<!-- block:p:p056:id=43 -->
最常见且最广为人知的是 D 型分布。它的外形酷似英文字母“D”，通常在市场处于“平衡”状态时形成。这意味着买卖双方达成了暂时的均衡，双方都没有表现出比对方更强的激进意愿。此时价格处于横盘震荡或横向价格通道。D 型分布通常是机构进行成交量累积（即建立大额仓位）的信号。

> *EN:* The most common and well known is the D-profile. Its shape is similar to a letter "D." It is formed when the market is "balanced.“ This means that buyers and sellers found temporary balance and neither of them is more aggressive than the other. The price is in a rotation or in a sideways price channel. The D-shaped profile is usually a sign of institutions accumulating their volumes ( = getting into large positions).

<!-- block:p:p056:id=44 -->
有 3 个关键位置需要重点关注：

> *EN:* There are 3 significant places to be aware of.

<!-- block:p:p056:id=45 -->
1. D 型分布的高点2. D 型分布的低点3. 控制点 (POC)（即成交量最密集的位置），通常位于 D 型分布的中部附近。

> *EN:* 1. High of the D – profile 2. Low of the D – profile 3. POC (= a place with the heaviest volumes). Usually close to the middle of the D-shaped profile.

<!-- block:p:p056:id=46 -->
该分布高点/低点附近带有成交量簇的位置，是强力的支撑位/阻力位区域。通常，你会在该分布的高点和低点附近看到激进买卖行为（高位出现激进卖方，低位出现激进买方）。

> *EN:* Places with volume clusters around high/low of this profile are strong support/resistance zones. Usually, you will see aggression around high and low of this profile (aggressive sellers at high, aggressive buyers at low).

<!-- block:p:p056:id=47 -->
我喜欢在接近 D 型分布高点的成交量簇处入场做空，并在接近 D 型分布低点的成交量簇处入场做多。

> *EN:* I like to enter short trades at volume clusters near high of the D-profile, and long trades at volume clusters near low of the D-profile.

<!-- block:p:p056:id=48 -->
当出现 D 型分布时，控制点 (POC) 是设置止盈目标的理想位置。

> *EN:* The POC is a good place for a Profit Target (when there is D-shaped profile)

<!-- block:p:p057:id=49 -->
下面是一个典型的 D 型分布：

> *EN:* Here is a typical D-shaped profile:

<!-- block:image:p057:id=50:w=1016:h=650 -->
![实盘图表 · 原书第 57 页](assets/p057_img046.png)

<!-- block:h3:p057:id=51 -->
### “P 型分布”
<!-- en: “P-profile“ -->

<!-- block:p:p057:id=52 -->
它的形状类似于字母“P”，是在出现激进买方和弱势卖方时形成的。如果你观察价格图表，很可能会看到看涨K线（激进买方），随后在当日高点附近出现横盘震荡（弱势卖方）。

> *EN:* Its shape is similar to a letter "P." It is formed when there are aggressive buyers and weak sellers. If you look at price chart you will most likely see bull candles (aggressive buyers) and then a rotation at the day's high (weak sellers).

<!-- block:p:p057:id=53 -->
P 型分布通常出现在以下情况：

> *EN:* P-profiles can usually be seen:

<!-- block:p:p057:id=54 -->
1. 市场处于上升趋势中时2. 下降趋势可能即将结束时（但这并非绝对铁律）。

> *EN:* 1. When the market is in an uptrend 2. At the possible end to a downtrend (this is not a hard rule though).

<!-- block:p:p057:id=55 -->
P 型分布中最关键的区域包括：

> *EN:* Most significant areas within P-profile are:

<!-- block:li:p057:id=56 -->
- 控制点 (POC)：如果价格在接下来几天继续上涨，随后又回落至该区域（回调），这里是极佳的支撑区域。价格不一定非要在第二天就立刻回到这里，
  > *EN:* POC: good support area if the price goes up the next day(s) and then returns to this area again (pullback). The price doesn’t have to return to this area immediately the next day.

<!-- block:p:p057:id=57 -->
可能需要好几天后才会回踩至该控制点 (POC)。

> *EN:* It can take several days before the price comes back to this POC.

<!-- block:li:p057:id=58 -->
- 分布瘦长区域的成交量簇：在这个位置，买方的激进程度最为显著——他们向市场注入了大量成交量，从而将价格推高。
  > *EN:* Volume cluster in the thin area of the profile: in this place, the aggression of buyers was most significant – they put heavy volumes in the market to move the price higher.

<!-- block:p:p057:id=59 -->
如果价格回到此处，这些激进买方极有可能再次出手、捍卫自己的仓位，并再次将价格推高。

> *EN:* If the price returns there, it is highly probable that these aggressive buyers will become aggressive again, they will defend their positions, and they will push the price higher again.

<!-- block:p:p058:id=60 -->
典型的 P 型分布如下所示：

> *EN:* Typical P-shaped profile looks like this:

<!-- block:image:p058:id=61:w=1014:h=650 -->
![实盘图表 · 原书第 58 页](assets/p058_img047.png)

<!-- block:h3:p058:id=62 -->
### “b 型分布”
<!-- en: “b-profile“ -->

<!-- block:p:p058:id=63 -->
它的形状类似于小写字母“b”（与 P 型分布完全相反），是在出现激进卖方和弱势买方时形成的。如果你观察价格行为图表，很可能会看到看跌K线（激进卖方），随后在当日低点附近出现横盘震荡（弱势买方）。b 型分布通常出现在以下情况：

> *EN:* Its shape is similar to a small letter "b". (The exact opposite of P-profile.) It is formed when there are aggressive sellers and weak buyers. If you look at price action chart you will most likely see bear candles (aggressive sellers) and then a rotation at the day's low (weak buyers). b-profiles can usually be seen:

<!-- block:p:p058:id=64 -->
1. 市场处于下降趋势中时2. 上升趋势可能即将结束时（但这并非绝对铁律）。

> *EN:* 1. When the market is in a downtrend 2. At the possible end of an uptrend (this is not a hard rule though).

<!-- block:p:p058:id=65 -->
b 型分布中最关键的区域包括：

> *EN:* Most significant areas within b-profile are:

<!-- block:p:p058:id=66 -->
• 控制点 (POC)：如果市场在接下来几天继续下跌，随后又反弹回该区域（回调），这里是极佳的阻力区域。价格不一定非要在第二天就立刻回到这里，可能需要好几天后才会反弹至该控制点 (POC)。

> *EN:* • POC: good resistance area if the market goes down the next day(s) and then returns to this area again (pullback). The price doesn’t have to return to this area immediately the next day. It can take several days before the price comes back to this POC.

<!-- block:p:p058:id=67 -->
• 分布瘦长区域的成交量簇：在这个位置，卖方的激进程度最为显著——他们向市场注入了大量成交量，从而将价格打压下去。

> *EN:* • Volume cluster in the thin area of the profile: in this place, the aggression of sellers was most significant – they put heavy volumes in the market to move the price lower.

<!-- block:p:p058:id=68 -->
如果价格回到此处，这些激进卖方极有可能再次出手、捍卫自己的仓位，并再次将价格打压下去。

> *EN:* If the price returns there it is highly probable that these aggressive sellers will become aggressive again, they will defend their positions, and they will push the price lower again.

<!-- block:p:p059:id=69 -->
典型的 b 型分布如下所示：

> *EN:* Typical b-shaped profile looks like this:

<!-- block:image:p059:id=70:w=1015:h=656 -->
![实盘图表 · 原书第 59 页](assets/p059_img048.png)

<!-- block:h3:p059:id=71 -->
### “瘦长型分布”
<!-- en: “Thin profile“ -->

<!-- block:p:p059:id=72 -->
当市场出现强劲的上升趋势或强劲的下降趋势时，就会形成瘦长型分布。瘦长型分布之所以呈瘦长状，是因为市场中的某一方非常激进，推动价格向单一方向极快地运行。由于市场走势过快，没有太多时间进行成交量累积（筹码吸筹）。因此，分布上通常只会出现少数规模较小的成交量簇，而没有任何大规模的成交量累积区域。

> *EN:* Thin profiles appear when there is a strong uptrend or a strong downtrend. Thin profiles are thin because one side of the market is very aggressive and moves the price very quickly in one direction. There is not much time for volume accumulation because the market is moving too fast. For this reason, there are usually few places with smaller volume clusters but without any major volume accumulation area.

<!-- block:p:p059:id=73 -->
瘦长型分布中最关键的位置，是价格曾短暂停顿、成交量分布图上形成“成交量簇”的区域。在这些成交量簇中，激进的市场参与者不断加仓，以更深地参与到这波趋势行情之中。如果价格回到这些支撑位/阻力位 (S/R) 区域（即成交量簇），这些激进参与者很可能会再次变得激进，向市场中进一步投入更多成交量来捍卫自己的头寸。这有助于推动价格再次沿着趋势方向运行。

> *EN:* Most significant places in a Thin profile are places where the price stopped moving for a while, and the Volume Profile made “volume clusters.“ In these volume clusters, aggressive market participants were adding to their trading positions to participate even more in the trending market. If the price returns to these S/R zones (to the volume clusters), these aggressive participants will probably become aggressive again and add some more volumes to the market to defend their positions. This helps to move the price in the direction of the trend again.

<!-- block:p:p059:id=74 -->
我的交易策略之一就是基于交易这些成交量簇（密集筹码簇）。我将在本书后面进一步详细讨论这一策略。

> *EN:* One of my trading strategies is based on trading the volume clusters. I will talk more about it later in this book.

<!-- block:p:p059:id=75 -->
请记住：

> *EN:* Remember:

<!-- block:li:p060:id=76 -->
- 上升趋势（瘦长型分布）中的显著成交量簇是很好的支撑区域。
  > *EN:* Significant volume clusters in the uptrend (in a thin profile) are good support zones.

<!-- block:li:p060:id=77 -->
- 下降趋势（瘦长型分布）中的显著成交量簇是很好的阻力区域。
  > *EN:* Significant volume clusters in the downtrend (in thin profile) are good resistance zones.

<!-- block:image:p060:id=78:w=1015:h=651 -->
![实盘图表 · 原书第 60 页](assets/p060_img049.png)

<!-- block:p:p060:id=79 -->
你在实战中遇到的成交量分布柱状图形态，并非全都能严丝合缝地归入我刚才展示的这四种基本形态的描述之中。大多数时候，你面对的都不会是“形态完美”的分布图。不过，只要稍微发挥一点想象力，在绝大多数情况下你都应该能把每一种分布形态归入这 4 种基本形态之一。

> *EN:* Not all the Volume Profile histogram shapes that you encounter will fit exactly in the description of these four basic ones I showed you. Most of the time you won't be working with the "perfectly shaped” profiles. However, if you use your imagination a bit, then in most cases you should be able to fit every profile shape into one of these 4 basic shapes.

<!-- block:p:p060:id=80 -->
学习运用成交量分布进行交易的第一步，就是开始去寻找这 4 种类型的分布形态，并试着把你看到的每一个分布都归入这 4 个类别之一。在此基础上，你应该试着找出基于成交量的支撑位/阻力位所在之处。

> *EN:* The first step to learning to trade with the Volume Profile is to start looking for those 4 types of profiles and trying to fit every profile you see into one of the 4 categories. Based on this, you should try to figure out where volume-based support/resistances are.

<!-- block:p:p060:id=81 -->
最快捷、最简单的方法，是从默认的日线成交量分布开始交易（1 天 = 1 个分布）。不过，无论处于何种时间周期，你都可以在每个分布图上寻找这 4 种基本形态。这可以是周线分布、4 小时分布，或是灵活成交量分布（Flexible Volume Profile），后者正是我更偏爱使用的工具。

> *EN:* The fastest and easiest way is to start trading volume profile with the default Daily profiles (1 day = 1 profile). However, you can look for those 4 basic shapes on every profile regardless of the timeframe. This could be weekly profiles, 4-hour profiles, or the Flexible Volume Profile that I prefer using.

<!-- block:h2:p061:id=82 -->
## 灵活成交量分布（Flexible Volume Profile）
<!-- en: Flexible Volume Profile -->

<!-- block:p:p061:id=83 -->
我曾连续几年使用标准（默认）的日线成交量分布进行交易。它们用起来还不错，但有一个问题一直困扰着我。那就是日线分布只向你展示整整一天的成交量分布。有时候，我需要更仔细地观察某个特定区域，却无法做到，也无法确定该特定区域内的成交量究竟是如何分布的。下面这张图展示了一个标准的日线分布（1 天= 1 个分布）。我在图中标出了两个区域：区域 A 和区域 B。使用标准的日线分布时，我们无法分别判断区域 A 和区域 B 各自有多少成交量分布。我们只能看到总和（区域 A + 区域 B）。

> *EN:* I was trading using the standard (default) Daily volume profiles for several years. They were fine, but there was one thing that was bothering me. The thing was that the daily profiles only show you a profile of a whole day. Sometimes, there were situations when I needed to have a closer look at some area but I wasn't able to, and I wasn't sure how the volumes in that particular area were distributed. Below is a picture which shows standard Daily profile (1 day = 1 profile). I marked two areas there: area A and area B. With the standard Daily profile, we aren't able to tell how much volumes were distributed in area A nor in area B separately. We only see the overall amount (area A + area B).

<!-- block:image:p061:id=84:w=1017:h=615 -->
![实盘图表 · 原书第 61 页](assets/p061_img050.png)

<!-- block:p:p061:id=85 -->
举个例子，如果我只对区域 B 内的成交量感兴趣，那么使用标准的日线分布时，我就无法单独看到这部分成交量。这正是我当时遇到的问题。出于这个原因，我开发了灵活成交量分布（Flexible Volume Profile），解决了这一难题。借助灵活成交量分布，我可以在图表上框选任何自己感兴趣的区域，并精确地查看成交量在这个特定区域内是如何分布的。

> *EN:* If I were interested for example only in volumes within area B, then I wouldn’t be able to see them with the standard Daily profile. This is exactly the problem I had. For this reason, I developed a Flexible Volume Profile, which takes care of this issue. With the Flexible Volume Profile, I can select any area in the chart that I am interested in and see precisely how the volumes were distributed within this particular area.

<!-- block:p:p061:id=86 -->
在下面的例子中，我使用了同一张图表，但这次我运用了两个灵活成交量分布，从而分别查看区域 A 和区域 B 内的成交量分布情况：

> *EN:* In the example below, I used the same chart, but this time I used two Flexible Volume Profiles to see how the volumes were distributed separately in area A and in area B:

<!-- block:image:p062:id=87:w=1012:h=624 -->
![实盘图表 · 原书第 62 页](assets/p062_img051.png)

<!-- block:p:p062:id=88 -->
目前，我只使用灵活成交量分布，因为它能让我剖析图表上的任何区域。

> *EN:* Currently, I am using only the Flexible Volume Profile because it enables me to examine any area in the chart.

<!-- block:p:p062:id=89 -->
灵活成交量分布是一个非常通用的工具，因为你可以将它应用于任何你想用的时间周期，从 Tick 图或 1 分钟图，一直到月线图均可适用。

> *EN:* Flexible Volume Profile is quite a versatile tool because you can use it for any timeframe you want. From tick or 1-minute to monthly charts.

<!-- block:p:p062:id=90 -->
你还可以将它用于任何你想交易的品种。例如，外汇、股票、股指、黄金、原油、加密货币、期货都可以。成交量分布的一大优势在于，它是一个极具通用性的工具，无论你交易什么品种或什么时间周期，其底层逻辑与交易形态（Setups）都是一致的。

> *EN:* You can also use it with any trading instrument you want. You can use it for example for forex, stocks, indexes, gold, oil, cryptocurrencies, futures. A great thing about the profile is that it is an extremely versatile tool and no matter what instrument or timeframe you trade, the logic and the setups are still the same.

<!-- block:h2:p062:id=91 -->
## 成交量分布交易形态（Setups）
<!-- en: Volume Profile trading setups -->

<!-- block:p:p062:id=92 -->
接下来，我将向你展示我在日常交易中使用的交易形态。这些是我所使用的主要、核心的交易形态。如果图表上没有出现其中任何一种形态，我绝不会开仓入场。

> *EN:* Now, I am going to show you trading setups that I use in my everyday trading. Those are the main, core setups that I use. I never enter a trade if there isn’t one of those setups present.

<!-- block:p:p062:id=93 -->
所有这些交易形态都适用于任何时间周期。日内交易我偏爱 30 分钟图，波段交易我偏爱 240 分钟图或日线图，而规划长线投资时我则使用日线图至月线图。

> *EN:* All the setups can be used with any timeframe. I prefer 30-minute charts for intraday trading, 240-minute or Daily charts for swing trading and Daily to Monthly charts for planning longterm investments.

<!-- block:h3:p063:id=94 -->
### 成交量交易形态 #1：成交量累积（筹码吸筹）形态（Volume Accumulation Setup）
<!-- en: Volume Setup #1: Volume accumulation setup -->

<!-- block:p:p063:id=95 -->
正如我在本书前面提到的，那些驱动并操控市场的大型机构，是在横向震荡的价格通道（横盘震荡区间）中建立其庞大的交易头寸的。

> *EN:* As I said previously in this book, the big institutions who move and manipulate the market build up their massive trading positions in sideways price action channels (rotation areas).

<!-- block:p:p063:id=96 -->
当他们累积了足够的成交量——也就是说，在他们完全建仓完毕之后，便会发起强劲且激进的买入或卖出攻势来推动价格。他们竭力让价格朝着他们新近吸筹建仓的方向运行。基于这一点，我们就能知道，如果先出现一段横向盘整的价格通道，随后迎来显著的上涨趋势，就说明强势买方正在该价格通道内累积多头仓位。反之，如果横向通道之后紧跟着一波强势抛售，那么我们就知道，强势卖方当时正在该通道内建立他们的空头仓位。

> *EN:* After they accumulate enough volumes – meaning after they fully enter their positions, then they initiate strong and aggressive buying or selling activity to move the price. They strive to move the price in the direction of their newly accumulated positions. Based on this, we know, that if there was a sideways price channel followed by significant uptrend, strong buyers were accumulating their buying positions in the price channel. If, on the other hand, there was a sideways channel followed by a strong sell-off, then we know, that strong sellers were entering their selling positions in the channel.

<!-- block:p:p063:id=97 -->
以下是强势买方在盘整区建仓的示例：

> *EN:* Here is an example of strong buyers entering their positions in rotation area:

<!-- block:image:p063:id=98:w=1015:h=595 -->
![实盘图表 · 原书第 63 页](assets/p063_img052.png)

<!-- block:p:p063:id=99 -->
以下是强势卖方在盘整区建仓的示例：

> *EN:* Here is an example of strong sellers entering their positions in rotation area:

<!-- block:image:p064:id=100:w=1008:h=593 -->
![实盘图表 · 原书第 64 页](assets/p064_img053.png)

<!-- block:p:p064:id=101 -->
现在你已经知道强势买方或卖方是在哪个区域建仓的了。接下来，是时候使用灵活成交量分布（Flexible Volume Profile）工具深入观察该区域内部，准确找出哪个价位上的成交量最为密集。那里就是绝大多数仓位完成累积的位置。这对强势买方或卖方（即大型机构）而言，是最为关键的价位。

> *EN:* Now you know in which area strong buyers or sellers entered their positions. It is time to use the Flexible Volume Profile to look inside this area to see exactly at which price level the volumes were the heaviest. This will be the place where most positions were accumulated. It is the most significant place for the strong buyers or sellers ( = for the big institutions)

<!-- block:p:p064:id=102 -->
下面这张图还是我前面用过的那张，只是这次叠加了灵活成交量分布。在这个例子中，盘整区内成交量最密集的位置在 1.2336 这一价位。

> *EN:* The picture below is the same picture I have already used, only this time with the Flexible Volume. In this case, the heaviest volumes within the rotation area were at 1.2336 price level.

<!-- block:image:p065:id=103:w=1011:h=598 -->
![实盘图表 · 原书第 65 页](assets/p065_img054.png)

<!-- block:p:p065:id=104 -->
现在你已经看清强势买方在哪个价位的成交量最为密集。你只需要标记出这个精确价位（本例中为 1.2336），然后等待价格回踩至该水平。当价格触及该价位时，直接在此位置开立多单进场，无需等待任何形式的确认信号。

> *EN:* Now you see where the volumes of the strong buyers were the heaviest. You only need to mark the exact level (in this case 1.2336) and wait for the price to return back to it. When it hits the level, you enter a long position from this level. No need to wait for any sort of confirmation.

<!-- block:image:p065:id=105:w=1016:h=595 -->
![实盘图表 · 原书第 65 页](assets/p065_img055.png)

<!-- block:p:p065:id=106 -->
该交易形态的做空情景如下图所示：

> *EN:* A short trade scenario of this setup looks like this:

<!-- block:image:p066:id=107:w=1014:h=600 -->
![实盘图表 · 原书第 66 页](assets/p066_img056.png)

<!-- block:p:p066:id=108 -->
现在让我来解释这个交易形态背后的逻辑。价格之所以会对这些成交量区域产生如此良好的反应，有两个原因（因素）。这套逻辑不仅适用于形态 #1，同样也适用于我将在后文向你展示的所有其他成交量交易形态。

> *EN:* Let me now explain the logic behind this setup. There are two reasons (factors) why the price reacts to the volume zones so well. This reasoning doesn’t apply only to the setup #1, but also to all the other volume setups I am going to show you later.

<!-- block:p:p066:id=109 -->
原因 #1：此前一直在累积仓位的强势买方/卖方，很可能会捍卫自己的持仓与既得利益。因此，当价格回到成交量累积（筹码吸筹）区域时，强势买方/卖方就会开始激进地护盘。这意味着强势买方会发起主动买盘，再次推动价格上行；而强势卖方则会通过主动抛售来捍卫自己的空头仓位，从而再次压低价格。下面这张图展示了这一过程（做多交易情景）：

> *EN:* Reason #1: Strong buyers/sellers who were accumulating their positions are likely to defend their positions and their interests. So, when the price returns to the volume accumulation area, strong buyers/sellers start to defend their positions aggressively. This means that strong buyers start aggressive buying activity to drive the price upwards again. Strong sellers defend their short positions by aggressive sell-off which moves the price lower again. Here is a picture to demonstrate this (long trade scenario):

<!-- block:image:p067:id=110:w=1014:h=595 -->
![实盘图表 · 原书第 67 页](assets/p067_img057.png)

<!-- block:p:p067:id=111 -->
做空交易情景的原理完全相同，只是方向相反。

> *EN:* Short trade scenario would look the same, only reversed.

<!-- block:p:p067:id=112 -->
原因 #2：没有人愿意冒险与强势且激进的买方/卖方正面交锋。

> *EN:* Reason #2: Nobody wants to risk a fight with strong and aggressive buyers/sellers.

<!-- block:p:p067:id=113 -->
我用一个例子来说明这一点：首先，强势买方在一段横向盘整中累积了大量筹码，随后他们强势推高价格（这就是形态 #1 的做多情景）。之后，买方暂时停止推升价格，转而由卖方接管盘面。卖方不断将价格压低，但当价格逼近那个强势且激进的买方曾累积巨额多单的强盘整区时，卖方停止了抛售，并开始平掉自己的空头仓位。为什么？因为他们不想冒险与强势且激进的买方硬碰硬。

> *EN:* Let me demonstrate this on an example: First, strong buyers accumulated their positions in a sideways rotation. Then they pushed the price aggressively upwards (this is the long scenario of Setup #1). After that, the buyers stopped pushing the price upwards for a while and sellers took over. They were pushing the price lower and lower, but when they approached the strong rotation where the strong and aggressive buyers accumulated their massive positions, the sellers stopped their selling activity and got rid of their selling positions. Why? Because they didn't want to risk a fight with strong and aggressive buyers.

<!-- block:p:p068:id=114 -->
当空头持仓者想要平仓离场时，他必须买入平空。因此，当这些卖方开始买入以了结空头头寸时，反而会进一步推高价格。这就是推动价格远离强成交量支撑位/阻力位区域的另一大原因和另一股力量。

> *EN:* When somebody who is in a short position wants to quit their position, he buys. So when those sellers start to buy to get rid of their selling positions, they drive the price upwards. This is another reason and another force that drives the price away from strong volume support/resistance area.

<!-- block:p:p068:id=115 -->
让我用一张图把这一点解释得更清楚：

> *EN:* Let me make this more clear with a picture:

<!-- block:image:p068:id=116:w=1016:h=602 -->
![实盘图表 · 原书第 68 页](assets/p068_img058.png)

<!-- block:p:p068:id=117 -->
正是我向你展示的这两个因素共同作用，推动价格远离这些支撑位/阻力位区域。

> *EN:* It is the combination of the two factors I showed you, that drives the price away from the support/resistance zones.

<!-- block:h3:p069:id=118 -->
### 成交量交易形态 #2：趋势形态（Trend setup）
<!-- en: Volume Setup #2: Trend setup -->

<!-- block:p:p069:id=119 -->
当市场处于强势趋势中时，我会交易“趋势形态”。强势趋势表明，市场中的某一方——买方或卖方——比另一方激进得多。在上涨趋势中，强势且激进的买方推动价格不断走高；在下跌趋势中，强势且激进的卖方则推动价格持续下行。

> *EN:* I trade the Trend setup when there is a strong trend. The strong trend indicates that one side of the market – buyers or sellers is much more aggressive than the other. In an uptrend, strong and aggressive buyers are pushing the price upwards. In a downtrend, strong and aggressive sellers are pushing the price downwards.

<!-- block:p:p069:id=120 -->
如果你观察趋势区间内累积的成交量，就会发现这部分的成交量分布相当单薄。这是因为在趋势行情中通常不会累积太多成交量，原因在于价格波动得太快，机构来不及在其中建立大量仓位。

> *EN:* If you look at the volumes accumulated within the trend area, you will notice that the Volume Profile is pretty thin. That's because there usually aren‘t that many volumes accumulated in trends. The reason for that is that the price is moving too fast for the institutions to build up their positions there.

<!-- block:p:p069:id=121 -->
不过，在趋势运行过程中，通常会出现一些价格暂时停止快速波动、节奏放缓的停顿点，让市场参与者得以趁机加仓。这种行为会在趋势中形成一个“成交量簇”（Volume Cluster）。关键在于，这个成交量簇必须形成于趋势之中，并且趋势在之后得以延续。这样一来我们可以推断，在这些成交量簇内部产生的成交量，正是主动（激进）市场参与者正在加码当前仓位的结果。

> *EN:* However, there are usually places within the trend, where the price stopped moving rapidly for a while, slowed down, and the market participants were able to add some into their positions. Such action creates a “volume cluster“ within the trend. It is important that the volume cluster is created within the trend and that the trend continues after that. This way we can assume, that the volumes created within the volume clusters were volumes that the aggressive market participants were adding to their current positions.

<!-- block:p:p069:id=122 -->
核心要点：

> *EN:* Key Points:

<!-- block:p:p069:id=123 -->
形成于强势上涨趋势中的成交量簇，表明买方正在该成交量簇内加码其多头头寸；形成于强势下跌趋势中的成交量簇，表明卖方正在该成交量簇内加码其空头头寸。

> *EN:* Volume cluster created within a strong Volume cluster created within a strong uptrend indicates that buyers were adding downtrend indicates that sellers were to their long positions in this volume adding to their short positions in this cluster. volume cluster

<!-- block:image:p069:id=124:w=339:h=590 -->
![实盘图表 · 原书第 69 页](assets/p069_img060.png)

<!-- block:image:p069:id=125:w=367:h=577 -->
![实盘图表 · 原书第 69 页](assets/p069_img059.png)

<!-- block:p:p070:id=126 -->
趋势中形成的成交量簇标示出了成交量最密集的位置。对于主导并启动这波趋势行情的强势买方/卖方而言，这也是最关键的位置。

> *EN:* The volume cluster created within the trend shows the place where the volumes were the heaviest. This is also the most significant place for the strong buyers/sellers who were initiating the trend move.

<!-- block:p:p070:id=127 -->
运用趋势形态时，你只需标出成交量簇中成交量最密集的精确价位，然后耐心等待价格再次回到该位置。当价格触及该价位时，你只需顺着趋势方向直接入场即可。如果此前是上涨趋势，你就做多入场；如果此前是下跌趋势，你就做空入场。无需等待任何额外确认信号，在价格首次触及该价位时直接入场交易。

> *EN:* With the Trend setup, you only need to mark the exact level where the volumes were the heaviest within the volume cluster and wait until the price reaches the level again. When it does, then you simply enter your trade in the direction of the trend. If there was an uptrend, you enter a long position. If there was a downtrend, then you enter a short position. There is no need for any sort of confirmation. You enter the trade at the first touch.

<!-- block:p:p070:id=128 -->
多头交易情景：

> *EN:* Long trade scenario:

<!-- block:image:p070:id=129:w=1041:h=596 -->
![实盘图表 · 原书第 70 页](assets/p070_img061.png)

<!-- block:p:p071:id=130 -->
空头交易情景：

> *EN:* Short trade scenario:

<!-- block:image:p071:id=131:w=1016:h=598 -->
![实盘图表 · 原书第 71 页](assets/p071_img062.png)

<!-- block:p:p071:id=132 -->
为什么这一交易形态有效？原因与我在上一节（形态 #1）中阐述的两个因素完全相同。

> *EN:* Why this setup works? Because of the same two reasons (factors) I wrote about in the previous section (Setup #1).

<!-- block:p:p071:id=133 -->
进阶技巧：这一形态有一种特殊情况，即它与“支撑转阻力（或阻力转支撑）”形态形成共振（Confluence）。这两种形态的叠加会构建出威力最强的支撑/阻力区域（S/R）。下面我将结合自己目前正在持有的一笔实盘交易来演示这一点。

> *EN:* BONUS: A special case of this setup is when it is in confluence with the “Support becoming resistance (and vice versa)“ setup. A confluence of those two setups creates the most powerful support/resistance zones. Let me demonstrate this on a trade I am in right now.

<!-- block:p:p072:id=134 -->
下图展示的是 EUR/USD 的月线图。图中某一价位出现了三次强势价格拒绝（蓝色标记处）。这种情况表明该价位曾是一个极强的支撑位。当价格跌破这一支撑位后，它便转化为阻力位。这就是我在本书前文介绍过的“支撑转阻力”形态。与此同时，这里还叠加了“成交量形态 #2：趋势形态”。图中显示，在强势趋势区间内形成了一个显著的成交量簇（黑色矩形框内）。在这笔案例中，正是这两种形态的多重信号叠加引起了我的注意。我便在该成交量簇的最高峰值处建立了空头仓位。

> *EN:* Below you can see a monthly chart of EUR/USD. There were three strong rejections of a level (marked in blue). Such a situation indicates that the level was a really strong support. When the price went past this support, it became a resistance. This is the “Support becoming resistance" setup that I wrote earlier in the book. Along with that, there was also the Volume Setup #2: Trend setup. In the picture, there is a significant volume cluster created within the strong trend area (black rectangle). In this case, it was the combination of those two setups that caught my eye. I have entered my short position at the highest peak of the volume cluster.

<!-- block:image:p072:id=135:w=1100:h=628 -->
![实盘图表 · 原书第 72 页](assets/p072_img063.png)

<!-- block:p:p072:id=136 -->
下图展示的是同一张图表在价格触及该强阻力区域后的反应。这张截图拍摄于我在上一张图中做出初始分析的 4 个月之后。

> *EN:* Below, you can see the same chart with the reaction to the strong resistance zone. This picture was taken 4 months after the initial analysis I made in the previous picture.

<!-- block:image:p073:id=137:w=1038:h=624 -->
![实盘图表 · 原书第 73 页](assets/p073_img064.png)

<!-- block:p:p073:id=138 -->
我当前的空头仓位目前已经实现 +851 点（pips）的浮盈。

> *EN:* My current short position is now +851 pips in profit.

<!-- block:image:p073:id=139:w=802:h=45 -->
![实盘图表 · 原书第 73 页](assets/p073_img065.png)

<!-- block:p:p073:id=140 -->
你并不需要只在月线图上寻找这种交易形态，这只是我个人操作过的一个交易案例。成交量分布（Volume Profile）以及我所使用的所有交易形态都具有极强的通用性。例如，你可以使用 30分钟（30-minute）时间周期将其作为日内交易形态来操作，也可以使用 240 分钟（240-minute）图表将其作为波段交易形态来操作。在这个具体案例中，我使用的是月线（Monthly）周期，并将这笔交易当作一项长线投资来持有。

> *EN:* You don’t need to look for this setup only on monthly charts. This was just an example of a trade I made. Volume Profile and all the setups that I use are very versatile. You can use for example 30 minute timeframe and trade this setup as an intraday setup, or you can use 240-minute charts and trade it as a swing trade setup. In this particular case, I used Monthly timeframe, and I approached this trade as a long-term investment.

<!-- block:h3:p074:id=141 -->
### 成交量形态 #3：强势价格拒绝形态
<!-- en: Volume Setup #3: Rejection Setup -->

<!-- block:p:p074:id=142 -->
这一交易形态的核心在于，寻找价格对高位或低位的强烈拒绝，并对其应用灵活成交量分布（Flexible Volume Profile）。

> *EN:* This setup is based on finding a very strong rejection of either higher or lower prices and applying Flexible Volume Profile to it.

<!-- block:p:p074:id=143 -->
成功交易这一形态的关键，在于在图表上准确识别出强势价格拒绝。

> *EN:* The key to trading this setup successfully is in identifying the strong rejection in the chart.

<!-- block:p:p074:id=144 -->
有时，强势价格拒绝会表现为波段高低点处出现的一根强劲 Pin Bar（长影线反转K线），但有时它并不那么一目了然，而是以其他K线形态呈现。我并不在意具体是哪种K线形态，因为K线形态通常会随着时间周期的不同而变化（而我不喜欢受限于单一时间周期）。最重要的是，价格拒绝必须足够强势，并且其中的主动（激进）力量显而易见。

> *EN:* Sometimes, the strong rejection looks like a strong pinbar created at a swing point, but sometimes, it is not so clear, and there are another candle patterns. I don't care what candle pattern there is because usually, the pattern changes with the timeframe (and I don't like being bound by a timeframe). What matters the most is that the rejection is strong and that the aggressiveness within it is evident.

<!-- block:p:p074:id=145 -->
在多头交易情景中，我会寻找卖盘活动之后紧接着价格突然反转，并伴随随之而来的强势买盘活动。例如下图所示：

> *EN:* In a long trade scenario, I look for selling activity followed by sudden price reversal and a consequent strong buying activity. For example like this:

<!-- block:image:p074:id=146:w=1025:h=580 -->
![实盘图表 · 原书第 74 页](assets/p074_img066.png)

<!-- block:p:p074:id=147 -->
在空头交易情景中，我会寻找买盘活动之后紧接着价格突然反转，并伴随随之而来的强势卖盘活动。例如下图所示：

> *EN:* In a short trade scenario, I look for a buying activity followed by sudden price reversal and a consequent strong selling activity. For example like this:

<!-- block:image:p075:id=148:w=1024:h=583 -->
![实盘图表 · 原书第 75 页](assets/p075_img067.png)

<!-- block:p:p075:id=149 -->
当出现强势价格反转时，我们就获得了一个明确的信号：市场中的某一方已经变得非常激进，并强势拒绝了某一价格水平。在这种情况下，我关注的是在这段强势价格拒绝（Rejection）区间内成交量是如何分布的。换句话说——我关注的是在这段拒绝行情中，最大成交量被投入市场的位置。之所以关注这里，是因为成交量最密集的地方，恰恰标志着对手方（即拒绝更低/更高价格的买方/卖方）最为激进的位置。

> *EN:* When there is a strong price reversal, we get the information that one side of the market became very aggressive and strongly rejected some price level. In such case, I am interested how the volumes were distributed within the rejection. In other words – I am interested in the place where the heaviest volumes within the rejection were added to the market. The reason for that is that the place with the heaviest volumes mark the place where the counterparty (the buyers/sellers rejecting the lower/higher prices) was the most aggressive.

<!-- block:p:p075:id=150 -->
我会在强势价格拒绝区域上拉取灵活成交量分布（Flexible Volume Profile），观察成交量最密集的位置在哪里。随后我从该位置画一条水平线，等待价格再次回测这一价位。当价格触及该价位时，我便进场交易。

> *EN:* I use the Flexible Volume Profile on the strong rejection area to see where the volumes were the heaviest. Then I draw a horizontal line from this place and wait until the price comes back again to this level. When the price hits the level, I enter a trade.

<!-- block:p:p075:id=151 -->
如果出现的是对更低价格的拒绝，那么我就建立多头仓位。见下方示例：

> *EN:* If there is a rejection of lower prices, then I enter a long position. See example below:

<!-- block:image:p076:id=152:w=1025:h=574 -->
![实盘图表 · 原书第 76 页](assets/p076_img068.png)

<!-- block:p:p076:id=153 -->
如果出现的是对更高价格的拒绝，那么我就建立空头仓位。见下方示例：

> *EN:* If there is a rejection of higher prices, then I enter a short position. See example below:

<!-- block:image:p076:id=154:w=1023:h=583 -->
![实盘图表 · 原书第 76 页](assets/p076_img069.png)

<!-- block:p:p076:id=155 -->
我认为第 3 号成交量形态（Volume Setup #3）是最难交易的形态，因为有时很难判断某次价格拒绝究竟是真正强势且激进，还是并非如此。此外，有时价格拒绝本身相当强劲，但该拒绝区间内的成交量分布却不易判读——尤其是在拒绝区间内出现多个高成交量区域的时候。正因如此，想要熟练掌握这一形态，需要花费一定的时间和实战练习。

> *EN:* I think that the Volume Setup #3 is the most difficult setup to trade because sometimes it is hard to tell when the rejection was really strong and aggressive and when not. Also, sometimes the rejection is pretty strong, but the distribution of volumes within the rejection is not easy to read mostly when there are more strong volume areas within the rejection. Because of this, it takes some time and practice to master this setup.

<!-- block:h3:p077:id=156 -->
### 成交量分布交易形态——视频讲解
<!-- en: Volume Profile setups – videos -->

<!-- block:p:p077:id=157 -->
如果你更倾向于通过视频来学习我的交易形态讲解，可以访问我为你创建的福利页面（Bonus page）。页面中提供每种形态的快速概览，以及一场成交量分布网络研讨会的录像。

> *EN:* If you prefer a video explanation of my trading setups, then go to the Bonus page I created for you. There is a quick overview of each setup and also a recording of a Volume Profile webinar.

<!-- block:p:p077:id=158 -->
地址：https://www.trader-dale.com/vp-book

> *EN:* Adress: https://www.trader-dale.com/vp-book

<!-- block:p:p077:id=159 -->
密码：happy trading

> *EN:* Password: happy trading

<!-- block:h3:p077:id=160 -->
### 反手交易（Reversal Trade）
<!-- en: Reversal trade -->

<!-- block:p:p077:id=161 -->
有时，价格对基于成交量划定的支撑位 / 阻力位（S/R）区域完全没有反应，而是直接一穿而过并打掉止损。这种情况时有发生。亏损本就是交易的一部分。不过，面对这种情况你依然可以采取应对策略。

> *EN:* Sometimes, the price doesn’t react to a volume-based support/resistance zone at all and just shoots past it into a Stop-loss. This happens from time to time. Having a losing trade is also part of trading. However, there is still one thing you can do.

<!-- block:p:p077:id=162 -->
还记得我在本书前面讲过的“支撑位转化为阻力位（反之亦然）”吗？你同样可以把这个方法应用到所有的成交量交易形态上！

> *EN:* Remember when I was talking about “support becomes resistance (and vice versa)“ earlier in this book? You can apply this method also to all the volume setups!

<!-- block:p:p077:id=163 -->
因此，每当价格对我前面向你展示的任意一种基于成交量的形态毫无反应、直接打掉止损时，你只需耐心等待价格重新回到你原本的支撑位 / 阻力位。

> *EN:* So, whenever the price doesn’t react to any of the volume-based setups, I showed you and it runs into a Stop-loss, then you just wait until the price returns to your original support/resistance level.

<!-- block:p:p077:id=164 -->
当价格触及该价位时，你就建立一个反手仓位——也就是说，如果你最初做多，那么你这笔新的反手交易就是做空。见下方示例：

> *EN:* When it hits the level, you enter a reversal position – this means that if you originally went long, your new reversal trade will be a short. See an example below:

<!-- block:image:p078:id=165:w=1027:h=584 -->
![实盘图表 · 原书第 78 页](assets/p078_img070.png)

<!-- block:p:p078:id=166 -->
如果你最初做空，那么你这笔新的反手交易就是做多。见下方示例：

> *EN:* If you originally went short, your new reversal trade will be a long. See an example below:

<!-- block:image:p078:id=167:w=1023:h=581 -->
![实盘图表 · 原书第 78 页](assets/p078_img071.png)

<!-- block:p:p078:id=168 -->
重要提示：关于反手交易，有一点非常关键，那就是价格必须完全没有尊重你原本的支撑位 / 阻力位，而是直接强势穿透它。举例来说，如果价格在距离你的关键位仅差 1-2 个点（pips）的位置就提前做出了反应，那么我不建议执行反手交易。在这种情况下，该关键位实际上已经生效了，只是触发得略早了一点而已。

> *EN:* Important notice: An important thing about reversal trades is that the price must not respect your original support/resistance level at all and it must shoot past it. If for example, the price reacts to your level, only 1-2 pips before it, then I don't recommend taking the reversal. In such a case the level worked, only a bit sooner.

<!-- block:p:p079:id=169 -->
转变交易偏见（Bias）：我必须提醒你，执行反手交易绝非易事，起码在心理层面上并不轻松。原因在于，当你进场做一笔交易时，你内心相信它会奏效——你已经带上了方向性偏见。当价格走势违背最初的预判时，人们往往会抱有侥幸心理、暗自祈祷，并且依然相信自己的单子。他们无法承认自己看错了。哪怕已经触及止损离场，他们还是会觉得价格最终会掉头回来，证明自己是对的。正因为如此，反手交易最难的地方就在于能否迅速扭转自己的方向偏见。举个例子，当你建立空头仓位时，你认为价格会下跌，此时你带有看空偏见。而当你止损出局后，你应当立刻转变思路，切换为看多偏见。这说起来容易，做起来难！我的建议是，起初在执行所有反手交易时都先用小仓位试单，借此练习扭转偏见的能力。当你亲眼看到反手交易的效果有多出色时，你就会建立起信心，转变方向偏见对你来说也会变得越来越轻松。

> *EN:* Changing your bias: I should warn you that talking a reversal trade is not an easy thing to do, at least not for your mind. The reason is that when you enter a trade, you trust it will work - you are biased. When the price goes against the original bias, people tend to hope, pray and they still trust their trade. They are unable to admit that they were wrong. Even when they take a Stoploss, they believe that the price will eventually turn and that they were right. Because of this, the hardest thing about reversal trades is changing your bias quickly. So, for example, when you enter a short position, you believe the price will go down, you are short biased. When you take a Stoploss, then you should immediately change your mind to be long biased. This is easier said than done! My advice is to practice changing your bias by entering all reversal trades with a small position at first. When you see how nicely reversal trades work, then you will gain confidence and changing your bias will become easier for you.

<!-- block:p:p079:id=170 -->
如果你想观看一些关于反手交易的视频讲解，可以在福利页面上找到：

> *EN:* If you would like to watch some videos on Reversal Trades, then you can find them on the Bonus page:

<!-- block:p:p079:id=171 -->
地址：https://www.trader-dale.com/vp-book

> *EN:* Adress: https://www.trader-dale.com/vp-book

<!-- block:p:p079:id=172 -->
密码：happy trading

> *EN:* Password: happy trading
