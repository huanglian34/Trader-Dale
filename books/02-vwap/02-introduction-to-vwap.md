---
book_id: "02-vwap"
chapter_id: "ch-02-introduction-to-vwap"
chapter_index: 2
title_cn: "成交量加权平均价（VWAP）简介"
title_en: "Introduction to VWAP"
start_page: 8
end_page: 10
image_count: 1
summary_cn: "本章介绍了成交量加权平均价（VWAP）的基本概念与计算逻辑，通过对比简单移动平均线（SMA）和指数移动平均线（EMA），阐明引入成交量维度为何能更真实地反映市场参与者的平均持仓成本。同时，本章从机构程序化与算法交易的视角揭示了 VWAP 在金融市场中发挥效力的核心原因，并简要说明了获取 VWAP 与锚定 VWAP（AVWAP）指标的途径。"
takeaways_cn:
  - "VWAP 将成交量纳入均价计算，能真实反映市场参与者的加权平均成交成本，相比仅依赖时间和价格的 SMA、EMA 更具实战参考价值。"
  - "当现价高于 VWAP 时，意味着当前买入成本高于市场平均交易者的持仓水平，VWAP 可作为衡量相对价格高低的重要基准参考点。"
  - "大型交易机构普遍依靠算法和自动化系统执行交易，其中大量策略直接采用 VWAP（将大单拆分为 100 或 200 股的小单分批执行），这是 VWAP 有效的根本原因。"
  - "VWAP 与锚定 VWAP（AVWAP）并非所有交易平台默认内置的标准指标，交易者可在网上寻找免费版本（需注意质量差异）或从专业供应商处购买。"
---

# 02. 成交量加权平均价（VWAP）简介
###### Introduction to VWAP · 原书第 8–10 页

> [!SUMMARY] 本章导读
> 本章介绍了成交量加权平均价（VWAP）的基本概念与计算逻辑，通过对比简单移动平均线（SMA）和指数移动平均线（EMA），阐明引入成交量维度为何能更真实地反映市场参与者的平均持仓成本。同时，本章从机构程序化与算法交易的视角揭示了 VWAP 在金融市场中发挥效力的核心原因，并简要说明了获取 VWAP 与锚定 VWAP（AVWAP）指标的途径。
>
> - VWAP 将成交量纳入均价计算，能真实反映市场参与者的加权平均成交成本，相比仅依赖时间和价格的 SMA、EMA 更具实战参考价值。
> - 当现价高于 VWAP 时，意味着当前买入成本高于市场平均交易者的持仓水平，VWAP 可作为衡量相对价格高低的重要基准参考点。
> - 大型交易机构普遍依靠算法和自动化系统执行交易，其中大量策略直接采用 VWAP（将大单拆分为 100 或 200 股的小单分批执行），这是 VWAP 有效的根本原因。
> - VWAP 与锚定 VWAP（AVWAP）并非所有交易平台默认内置的标准指标，交易者可在网上寻找免费版本（需注意质量差异）或从专业供应商处购买。

<!-- block:p:p008:id=0 -->
VWAP（成交量加权平均价，Value Weighted Average Price）本质上是一种把

> *EN:* VWAP, which stands for Value Weighted Average Price, is essentially an average price that takes

<!-- block:p:p008:id=1 -->
成交量纳入考量的平均价格，能够直观揭示市场中普通交易者的平均下单成本所在。

> *EN:* into account the trading volume. It provides insight into where the average trader placed their orders.

<!-- block:p:p008:id=2 -->
如果你发现当前价格位于 VWAP 上方，而你刚完成一笔买入，这意味着你的买入价格高于大多数交易者的平均成交水平。因此，VWAP 是交易者极具价值的基准参考线。

> *EN:* If you find that the current price is above the VWAP and you've recently made a purchase, it means you bought at a price higher than what the average trader did. VWAP serves as a valuable reference point for traders.

<!-- block:p:p008:id=3 -->
VWAP 与简单移动平均线（SMA）或指数移动平均线（EMA）等常规指标最大的区别在于计算方式。SMA、EMA 及同类指标仅依赖时间和价格数据进行计算，而 VWAP 则将成交量信息融入了计算之中。正是这一额外的成交量维度，使 VWAP 在技术分析中脱颖而出，成为一项尤为突出的工具。

> *EN:* What sets VWAP apart from other standard indicators like SMA (Simple Moving Average) or EMA (Exponential Moving Average) is the way it calculates. While SMA, EMA, and similar indicators rely solely on time and price data, VWAP incorporates trading volume into its calculation. This additional dimension of volume information makes VWAP a standout tool in technical analysis.

<!-- block:p:p008:id=4 -->
其计算公式如下：

> *EN:* Here is the formula:

<!-- block:image:p008:id=5:w=687:h=159 -->
![实盘图表 · 原书第 8 页](assets/p008_img001.png)

<!-- block:p:p008:id=6 -->
觉得这听起来太偏理论了吗？下面我通过一个具体例子来直观展示两者的差异。

> *EN:* Is this too theoretical? Let me give you an example to make the difference clear.

<!-- block:p:p008:id=7 -->
示例 #1：

> *EN:* Example #1:

<!-- block:p:p008:id=8 -->
假设在 $10 价位成交了 1.000 股，在 $20 价位成交了 5.000 股。

> *EN:* Imagine there were 1.000 shares traded at $10, and 5.000 shares traded at $20.

<!-- block:p:p008:id=9 -->
SMA = ($10 + $20) / 2 = $15

> *EN:* SMA = ($10 + $20)/2 = $15

<!-- block:p:p008:id=10 -->
VWAP = (($10 x 1.000) + ($20 x 5.000)) / 6.000 = $18.33

> *EN:* VWAP = (($10 x 1.000) + ($20 x 5.000)) / 6.000 = $18.33

<!-- block:p:p008:id=11 -->
我还可以把例子再极端化一些，好让你看清 SMA 和 VWAP 的差距究竟有多大，以及 SMA 在某些情况下会产生多大的误导。

> *EN:* I can make the example even more extreme to show you how much SMA and VWAP can differ, and how misleading SMA could be.

<!-- block:p:p009:id=12 -->
示例 #2：

> *EN:* Example #2:

<!-- block:p:p009:id=13 -->
假设在 $5 价位仅成交了 100 股，而在 $20 价位成交了 5.000 股。

> *EN:* Imagine there were only 100 shares traded at $5, and 5.000 shares traded at $20.

<!-- block:p:p009:id=14 -->
SMA = ($5 + $20) / 2 = $12.5

> *EN:* SMA = ($5+$20)/2 = $12.5

<!-- block:p:p009:id=15 -->
VWAP = (($5 x 100) + ($20 x 5.000)) / 5.100 = $19.7

> *EN:* VWAP = (($5 x 100) + ($20 x 5.000)) / 5.100 = $19.7

<!-- block:p:p009:id=16 -->
现在我们来思考一下，SMA 和 VWAP 究竟哪一个更能反映市场真实情况？答案显而易见：是 VWAP！为什么？因为 VWAP 代表了所有市场参与者的真实平均成交水平，这使得它与 SMA、EMA 等其他同类指标有着本质区别，也更具实战价值。

> *EN:* Now, let's consider which indicator better reflects the market reality – SMA or VWAP. The answer is clear: VWAP! Why? Because VWAP represents the REAL average of all market participants, making it significantly distinct and more valuable than SMA, EMA, and other similar indicators.

<!-- block:h2:p009:id=17 -->
## VWAP 为何有效？
<!-- en: Why does VWAP work? -->

<!-- block:p:p009:id=18 -->
以下几个关键事实值得我们重视：

> *EN:* Here are some significant facts to consider:

<!-- block:p:p009:id=19 -->
事实 #1：金融市场中的绝大多数交易订单都来自大型交易机构。

> *EN:* Fact #1: The majority of trading orders in the financial markets come from large trading institutions.

<!-- block:p:p009:id=20 -->
事实 #2：这些交易机构主要依靠自动化系统或算法来执行交易。

> *EN:* Fact #2: These trading institutions primarily use automated systems or algorithms to execute their trades.

<!-- block:p:p009:id=21 -->
事实 #3（核心要点）：值得注意的是，其中许多自动化系统都将

> *EN:* Fact #3 (the key point): What's noteworthy is that many of these automated systems rely on

<!-- block:p:p009:id=22 -->
VWAP 纳入其交易策略之中。尽管每家机构在使用 VWAP 时各有其独特的

> *EN:* VWAP as part of their trading strategies. Each institution may have its own unique approach,

<!-- block:p:p009:id=23 -->
方法、技巧与交易目标，但基于 VWAP 的系统在全球交易中的广泛普及，是我们必须正视的关键因素。

> *EN:* techniques, and goals when using VWAP, but the widespread use of VWAP-based systems in global trading is a critical factor to acknowledge.

<!-- block:p:p009:id=24 -->
顺带一提，为了印证上述事实，我们可以参考全球最大交易机构之一 Citadel 的首席执行官Kenneth Griffin 在美国众议院金融服务委员会（Committee on Financial Services）作证时的发言。这些证词充分证明了 VWAP 在金融界的重要地位。

> *EN:* By the way, to support these facts, you can refer to statements made by Kenneth Griffin, CEO of Citadel, one of the largest trading institutions, during his testimony before the Committee on Financial Services in the United States. This proves the significance of VWAP in the world of finance.

<!-- block:li:p010:id=25 -->
- “如今，机构投资者执行的几乎所有交易都采用了程序化交易的形式，例如成交量加权平均价（VWAP）以及其他算法交易。”
  > *EN:* “Today, virtually all trades executed by institutional investors are in the form of program trades such as volume-weighted average price (VWAP) and other algorithmic trades.”

<!-- block:li:p010:id=26 -->
- “这些 VWAP 交易并非一次性抛出的巨额大单——并不是说一次直接买入1,000 万股（10 million shares），而是把大单拆分成 100 股或 200 股的微小子单，在一天、一周甚至一个月的时间跨度内逐步完成执行。”
  > *EN:* “These VWAP trades are not large trades that you can—it’s not like there’s 10 million shares to be bought. It is a trade that is sliced into small slices, 100 or 200 shares, and executed over the course of a day, a week, or a month.”

<!-- block:li:p010:id=27 -->
- “我们代表旗下对冲基金使用 VWAP 订单执行交易，并为养老金计划和捐赠基金创造了卓越的收益。”
  > *EN:* “We use VWAP orders to execute on behalf of our hedge fund and have generated exceptional returns for pension plans and for endowments.”

<!-- block:p:p010:id=28 -->
以下是官方出处链接：https://www.govinfo.gov/content/pkg/CHRG-117hhrg43966/pdf/CHRG-117hhrg43966.pdf

> *EN:* Here is the official source: https://www.govinfo.gov/content/pkg/CHRG117hhrg43966/pdf/CHRG-117hhrg43966.pdf

<!-- block:h2:p010:id=29 -->
## 从哪里获取 VWAP 指标
<!-- en: Where to get VWAP -->

<!-- block:p:p010:id=30 -->
遗憾的是，无论是 VWAP 还是锚定 VWAP（AVWAP），通常都不属于各大交易平台默认内置的标准指标。你可以选择在网上搜索这些指标的免费版本（不过它们的质量往往参差不齐），也可以从各类第三方供应商处购买付费版本。

> *EN:* Unfortunately, neither VWAP nor Anchored VWAP is a standard indicator typically included in every trading platform. You can either search the internet for free versions of these indicators, although they often vary in quality, or you can purchase them from various vendors.

<!-- block:p:p010:id=31 -->
最具性价比的选择是使用 TradingView 图表平台。不过，免费版本并未包含这些指标，因此你需要购买订阅套餐。其中最实惠的入门方案名为“Essentials”，通常就已足够。你可以通过以下链接订阅：www.tradingview.com另一种选择是购买我的 VWAP 套装（VWAP Pack），其中包含 9 小时的 VWAP 视频课程，以及专为 NinjaTrader 8、TradingView 和 Metatrader 4 & 5 打造的定制指标。该套装的优势在于，我的指标完全兼容免费版的NinjaTrader 和 TradingView，因此在初次购买之外不会产生任何额外费用。此次购买包含终身授权，且支持在多台电脑上使用。

> *EN:* The most cost-effective option is to use the TradingView charting platform. However, the free version does not include these indicators, so you will need to purchase a subscription. The most affordable option, called "Essentials," should suffice. You can subscribe here: www.tradingview.com Another option is to purchase my VWAP Pack, which includes a 9-hour VWAP video course as well as my custom-made indicators for NinjaTrader 8, TradingView, and Metatrader 4 & 5. The advantage of this package is that my indicators are compatible with the free versions of NinjaTrader and TradingView, so there are no additional costs beyond the initial purchase. This purchase includes a lifetime license and can be used on multiple computers.

<!-- block:p:p010:id=32 -->
你可以通过以下链接获取该 VWAP 套装：https://www.trader-dale.com/volume-profile-forex-trading-course/

> *EN:* You can get the VWAP Pack here: https://www.trader-dale.com/volume-profile-forex-trading-course/
