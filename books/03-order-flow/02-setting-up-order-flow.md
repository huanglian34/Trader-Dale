---
book_id: "03-order-flow"
chapter_id: "ch-02-setting-up-order-flow"
chapter_index: 2
title_cn: "配置订单流"
title_en: "Setting up Order Flow"
start_page: 13
end_page: 19
image_count: 4
summary_cn: "本章介绍了开展订单流（Order Flow）交易所需的软件平台与数据配置方案。作者重点推荐免费且功能完整的 NinjaTrader 8 作为分析图表平台，并对比了 MT4、TradingView 与 Sierra 等其他平台的局限性；同时详细说明了订单流为何只需基于中心化期货市场的 Level 1（Bid/Ask）数据及 CQG 免费试用数据源的获取方式，并剖析了不同价位订单流软件的取舍。"
takeaways_cn:
  - "推荐使用免费版功能无限制的 NinjaTrader 8 进行成交量分布（Volume Profile）、成交量加权平均价（VWAP）与订单流分析，下单执行则可自由搭配成本更优的经纪商平台。"
  - "不建议在老旧的 MT4 上勉强运行订单流，TradingView 亦不支持订单流，而专业平台 Sierra Chart 则需按月付费。"
  - "订单流只需精确的 Level 1（买盘报价 Bid 与卖盘报价 Ask）逐笔成交数据，无需包含市场深度的 Level 2 数据；搭配中心化期货市场数据（如 CQG）效果最佳。"
  - "可通过 NinjaTrader 官方入口申请 CQG 免费试用期货数据源，若有特定品种需求可直接邮件咨询官方客服获取报价。"
  - "挑选订单流软件时应避开廉价低质（约 100 美元）且缺乏售后支持的产品，也无需盲目追求动辄数千美元的高价软件。"
---

# 02. 配置订单流
###### Setting up Order Flow · 原书第 13–19 页

> [!SUMMARY] 本章导读
> 本章介绍了开展订单流（Order Flow）交易所需的软件平台与数据配置方案。作者重点推荐免费且功能完整的 NinjaTrader 8 作为分析图表平台，并对比了 MT4、TradingView 与 Sierra 等其他平台的局限性；同时详细说明了订单流为何只需基于中心化期货市场的 Level 1（Bid/Ask）数据及 CQG 免费试用数据源的获取方式，并剖析了不同价位订单流软件的取舍。
>
> - 推荐使用免费版功能无限制的 NinjaTrader 8 进行成交量分布（Volume Profile）、成交量加权平均价（VWAP）与订单流分析，下单执行则可自由搭配成本更优的经纪商平台。
> - 不建议在老旧的 MT4 上勉强运行订单流，TradingView 亦不支持订单流，而专业平台 Sierra Chart 则需按月付费。
> - 订单流只需精确的 Level 1（买盘报价 Bid 与卖盘报价 Ask）逐笔成交数据，无需包含市场深度的 Level 2 数据；搭配中心化期货市场数据（如 CQG）效果最佳。
> - 可通过 NinjaTrader 官方入口申请 CQG 免费试用期货数据源，若有特定品种需求可直接邮件咨询官方客服获取报价。
> - 挑选订单流软件时应避开廉价低质（约 100 美元）且缺乏售后支持的产品，也无需盲目追求动辄数千美元的高价软件。

<!-- block:h2:p013:id=0 -->
## NinjaTrader 8 交易平台
<!-- en: NinjaTrader 8 Trading Platform -->

<!-- block:p:p013:id=1 -->
我用来运行订单流（Order Flow）的交易平台是 NinjaTrader 8。我已经使用NinjaTrader 8 多年了，非常推荐大家使用。

> *EN:* The trading platform I use for running Order Flow is NinjaTrader 8. I have been using NinjaTrader 8 for many years, and I highly recommend it.

<!-- block:p:p013:id=2 -->
NinjaTrader 8 的一个显著优势在于它是一款免费平台。没错，真的免费。它提供免费模式，没有任何使用限制，且全部功能均已开启。我从来没有过需要切换到付费版本的理由，可见免费版有多强大。

> *EN:* A significant advantage of NinjaTrader 8 is that it is a free platform. Yes, really. It has a free mode, which is without any restrictions and has all its functions enabled. I have never had a reason to switch to their paid version, which shows how cool the free version is.

<!-- block:p:p013:id=3 -->
此外，我为 NinjaTrader 8 平台开发的所有指标（成交量分布、成交量加权平均价 VWAP以及订单流）均可在免费版上运行。

> *EN:* Also, all the indicators I have developed for NinjaTrader 8 platform (Volume Profile, VWAP, and Order Flow) work with the free version.

<!-- block:p:p013:id=4 -->
我个人的操作方式是：在 NinjaTrader 8 平台上进行行情分析，但到了实际下单执行时，我会在自己经纪商提供的另一个平台上完成。

> *EN:* The way I do it is that I do my analysis on the NinjaTrader 8 platform, but when it comes to trade execution, I do it on another platform with my broker.

<!-- block:p:p013:id=5 -->
虽然有一小部分经纪商可以直接连接 NinjaTrader 8 并从该平台直接下单交易，但在我看来，市面上还有比 NinjaTrader 8 所支持的这些经纪商更优质、交易成本更低的选择。因此，我只把 NT8（NinjaTrader 8）用作图表分析工具，而在其他平台上执行交易。这看起来似乎是个不便之处，但我认为，能够自由选择自己的经纪商完全值得这样做。

> *EN:* There is a shortlist of brokers that you can connect to NinjaTrader 8 and trade straight from this platform, but, in my opinion, there are better and cheaper brokers around than those who are supported by NinjaTrader 8. For this reason, I use the NT8 only for charting, and I execute the trades elsewhere. This may seem like a disadvantage, but I believe that being able to choose your own broker is worth it.

<!-- block:p:p013:id=6 -->
以下是一些对你非常有用的链接：

> *EN:* Here are some useful links for you:

<!-- block:p:p013:id=7 -->
NinjaTrader 8 平台下载：https://ninjatrader.com ；我个人首选的经纪商：https://www.trader-dale.com/forex-brokers

> *EN:* NinjaTrader 8 platform download: https://ninjatrader.com My preferred broker: https://www.trader-dale.com/forex-brokers

<!-- block:h2:p013:id=8 -->
## 其他交易平台
<!-- en: Other Trading Platforms -->

<!-- block:p:p013:id=9 -->
我经常被问到的一个问题是：订单流（Order Flow）能否在 MetaTrader 4（MT4）平台上运行？虽然理论上或许可行，但实际存在太多局限和问题。MT4 是一款已有 15 年以上历史的老旧软件，试图在上面运行订单流，就好比把法拉利的引擎塞进一辆破旧不堪的廉价老车里，却指望靠它赢下比赛一样不切实际。

> *EN:* A persistent question I get is whether Order Flow can run on the Metatrader 4 platform. While it may be possible, there are too many limitations and problems. MT4 is a 15+-year-old software, and trying to run Order Flow there would be like placing an engine from a Ferrari into an old, half-broken budget car thinking you would start winning races with it.

<!-- block:p:p014:id=10 -->
也有很多人喜欢用 TradingView 看盘画图。它确实是个不错的平台，但遗憾的是，你无法在上面运行订单流。

> *EN:* A lot of people also like using TradingView for their charting. It is a fine platform, but, unfortunately, you can’t run Order Flow there.

<!-- block:p:p014:id=11 -->
市面上还有一些其他的图表分析平台；除了 NinjaTrader 之外，最知名的之一就是 Sierra（Sierra Chart）。不过这个平台并非免费，你需要按月支付订阅费才能使用它。

> *EN:* There are also some other charting platforms; one of the most famous (apart from NinjaTrader) is Sierra. This platform is not free, though; you need to pay monthly fees to use it.

<!-- block:h2:p014:id=12 -->
## 订单流所需的数据源
<!-- en: Data Feed for Order Flow -->

<!-- block:p:p014:id=13 -->
订单流展示的是交易所内所有已成交的买单和卖单。要查看这些成交订单，你需要一个能够提供买盘报价（Bid）与卖盘报价（Ask）数据的优质数据源。这类数据通常被称为“Level 1（一级）”数据。

> *EN:* Order Flow shows all executed Buy and Sell orders traded in the exchange. To see those orders, you need an excellent data feed that gives you Bid and Ask data. Such data is often referred to as “Level 1” data.

<!-- block:p:p014:id=14 -->
此外还有“Level 2（二级）”数据，但你并不需要它。Level 2 数据包含市场深度（盘口挂单簿），而订单流并不会用到这些信息（它通常只在例如读盘口/Tape Reading 时才有用）。

> *EN:* There is also “Level 2” data, but you won’t need that. Level 2 data includes market depth, which the Order Flow does not use (that is only useful, for example, when tape reading).

<!-- block:p:p014:id=15 -->
由于订单流最适合用于中心化交易所市场，我建议你搭配期货（Futures）数据来使用。

> *EN:* Since Order Flow is best used with centralized markets, I suggest you use it with Futures data.

<!-- block:p:p014:id=16 -->
我推荐的数据提供商是 CQG。

> *EN:* My recommended data provider is CQG.

<!-- block:h3:p014:id=17 -->
### CQG —— 期货数据源
<!-- en: CQG – Futures Data Feed -->

<!-- block:p:p014:id=18 -->
你可以在这里申请免费试用数据源连接：https://ninjatrader.com/FreeLiveData。这个免费试用的 CQG 连接在一段时间后会到期，届时你将有两个选择。第一个选择是使用另一个电子邮箱重新注册一次免费试用；第二个选择则是开始按月付费订阅该数据源。

> *EN:* You can get a free trial data feed connection here: https://ninjatrader.com/FreeLiveData This trial CQG connection will expire after some time, and then you will have two options. The first option will be to create a new trial using a different email address. The second option will be to start paying monthly fees for the data feed.

<!-- block:p:p014:id=19 -->
我认为市面上再也找不到比这更好、且没有任何限制的免费期货数据获取方式了。

> *EN:* I don’t think there is a better way to get free Futures data anywhere without limitations.

<!-- block:p:p014:id=20 -->
如果你需要连接某个特定的交易品种，最好的办法是直接发邮件给NinjaTrader 官方客服团队，说明你的需求。他们会解答你的任何疑问，并为你提供该特定数据源连接的报价。

> *EN:* If you need a connection for any specific trading instrument, then the best way is to email NinjaTrader support directly and tell them what you need. They will help with any questions and give you a quote for that particular data feed connection.

<!-- block:p:p014:id=21 -->
他们通常回复很快，而且整体服务非常热心周到。你可以通过以下邮箱联系他们：platformsupport@ninjatrader.com

> *EN:* They usually respond quickly, and they are very helpful overall. You can contact them via email here: platformsupport@ninjatrader.com

<!-- block:h2:p015:id=22 -->
## 从哪里获取订单流软件
<!-- en: Where to Get Order Flow -->

<!-- block:p:p015:id=23 -->
如果你在网上搜索，会发现市面上的订单流软件选择非常多，其价格区间大致从 100 美元到 5,000 美元不等，甚至有些还要更贵！

> *EN:* If you search the internet, you will discover many Order Flow software options available. The price ranges from around $100 to $5,000, with some costing even more!

<!-- block:p:p015:id=24 -->
我们先来聊聊低价软件。就像世上许多事情一样，这里同样适用那句老话：“一分钱一分货。”如果你在网上某个地方花 100 美元买到了一款订单流软件，就别指望它的功能有多好用了，也别指望软件提供方会给你提供任何技术支持或售后服务。

> *EN:* Let’s first talk about the cheap ones. As with many things in this world, here also applies: “You buy cheap, you get cheap.” If you manage to purchase Order Flow for $100 somewhere on the internet, don’t expect the functionality to be any good. You also can’t expect any help or service from the software provider either.

<!-- block:p:p015:id=25 -->
另一个极端则是售价高达数千美元的订单流软件。根据我的经验，这类软件往往堆砌了大量实战交易员根本不需要的微调选项和功能。它们存在的唯一目的，只是为了给高昂的售价找理由。而且据我的经验，这类软件往往是由并非真正交易员的程序员开发的。他们根本不懂订单流交易员真正需要什么。那些人通常会把能想到的所有功能（无论实用与否）都写进代码并塞进软件里。

> *EN:* The other extreme is Order Flow software for thousands of dollars. In my experience, those are full of many tweaks and features a real trader does not really need. They are there only to justify the high price. Also, in my experience, such software is often developed by coders who are not real traders. They don’t know what an Order Flow trader really needs. Those guys usually code any feature they can think of (useful or not), and they add it to their software.

<!-- block:p:p015:id=26 -->
这样一来，他们的订单流软件看起来就功能炫酷、琳琅满目，从而显得物有所值。

> *EN:* This way, their Order Flow looks full of cool features to justify the higher price.

<!-- block:p:p015:id=27 -->
最理想的方案，是选用由实战交易员与软件开发者紧密合作、共同研发的订单流软件。

> *EN:* The ideal solution is to get your Order Flow software from a real trader who developed it by working hand in hand with the software developer.

<!-- block:p:p015:id=28 -->
在我开发自己的订单流软件时，我重点确保了两件事：第一，订单流的核心功能百分之百可靠、经过充分优化，并且适用于各种不同的交易品种；第二，我的订单流软件所具备的特色功能，全部都在真实交易中切实有用、能提供实质帮助。我的软件没有任何冗余功能，也没有添加那种没人知道具体作用或计算逻辑的黑箱指标。对于我们在软件中内置的这些独特功能，我深感自豪，迫不及待想在本书后面的章节里向你一一展示！

> *EN:* When I was working on my Order Flow software, I made sure of two things: First, the core of the Order Flow was 100% working, was well optimized, and worked with various trading instruments. Second, the unique features my Order Flow had were all useful and helpful in real trading. My software has no redundant features or added black-box indicators, of which nobody really knows what they do or how they are calculated. I am really proud of the special features we built into the software, and I cannot wait to show you later in this book!

<!-- block:p:p015:id=29 -->
如果你决定获取我定制开发的订单流软件（以及更深入的订单流培训课程），可以通过以下链接获取：https://www.trader-dale.com/order-flow-indicator-and-video-course/

> *EN:* If you decide to get my custom-made Order Flow software (along with further Order Flow training), you can get it here: https://www.trader-dale.com/order-flow-indicator-and-video-course/

<!-- block:h2:p016:id=30 -->
## 哪些交易品种可以使用订单流进行交易？
<!-- en: What Instruments Can You Trade with Order Flow? -->

<!-- block:p:p016:id=31 -->
订单流最适合用于日内交易。其中最热门的市场包括：

> *EN:* Order Flow is best used for day trading. The most popular markets are:

<!-- block:li:p016:id=32 -->
- 外汇期货 / 外汇现货
  > *EN:* Currency Futures / Forex

<!-- block:li:p016:id=33 -->
- 股指期货（标普 500、纳斯达克、道琼斯、德国 DAX……）
  > *EN:* Indices Futures (S&P 500, Nasdaq, Dow Jones, DAX…)

<!-- block:li:p016:id=34 -->
- 原油、贵金属（黄金……）
  > *EN:* Oil, Metals (Gold…)

<!-- block:li:p016:id=35 -->
- 股票
  > *EN:* Stocks

<!-- block:p:p016:id=36 -->
我主要将订单流用于外汇期货。正如我前面提到的，我在 NinjaTrader 8 上使用外汇期货图表进行分析，然后通过我的外汇经纪商在外汇现货市场执行具体交易。

> *EN:* I use Order Flow mostly for currency Futures. As I mentioned before, I do my analysis on NinjaTrader 8 using currency Futures. I then execute the trades with my Forex broker in the spot Forex market.

<!-- block:h2:p016:id=37 -->
## 你应该从哪个交易品种入手？
<!-- en: Which Trading Instrument Should You Start With? -->

<!-- block:p:p016:id=38 -->
我建议刚开始时只专注于一个交易品种，例如 6E（欧元期货），并把全部精力集中在这一个品种上。原因在于每个交易品种的脾性各不相同。每个品种或市场都有不同的平均成交量、不同的最活跃时段、不同的价格反应特征等等。哪怕仅仅要吃透一个品种，都需要花费大量时间！

> *EN:* I recommend starting with just one trading instrument, for example 6E (EUR Futures), and focusing solely on that. The reason is that every trading instrument behaves differently. Every instrument or market has a different average volume traded, different times when it is most active, different reactions, etc. It takes a lot of time just to master one instrument!

<!-- block:p:p016:id=39 -->
职业日内交易员往往也只专注于自己已经吃透的那一个交易品种，并只交易该品种。在入门阶段，同时选择太多市场并没有任何好处，反而只会让学习过程变得更加复杂。

> *EN:* Professional day traders often focus only on one trading instrument they have mastered and which they trade. When starting, I don’t see an advantage to choosing many markets as it will just complicate the learning process.

<!-- block:p:p016:id=40 -->
我个人主要专注于 6E（欧元期货）。这是我最得心应手的品种，也是我迄今为止交易战绩最出色的市场。

> *EN:* I focus primarily on the 6E (EUR Futures). This is where I feel most comfortable and where I have by far my best trading results.

<!-- block:h2:p016:id=41 -->
## 订单流：外汇现货 vs. 期货
<!-- en: Order Flow: Forex vs. Futures -->

<!-- block:p:p016:id=42 -->
“为什么我们需要用期货而不是直接用外汇现货？”这是我经常被问到的一个好问题。

> *EN:* “Why do we need to use Futures instead of Forex?” That’s a good question I get quite often.

<!-- block:p:p016:id=43 -->
这两者之间的区别如下：

> *EN:* The distinction between these two is this:

<!-- block:p:p017:id=44 -->
期货：采用集中撮合交易机制，这意味着全球所有人看到的价格和成交量都是完全一致的。最重要的是，期货数据能让我们清晰看到买盘报价 / 主动卖出成交 (Bid) 与卖盘报价 / 主动买入成交 (Ask) 各自的实际成交量。

> *EN:* Futures: Is centralized, which means that everybody on the planet sees the same price and volumes traded. Most importantly, Futures allow us to see how much volume was traded on the Bid as well as the Ask.

<!-- block:image:p017:id=45:w=871:h=446 -->
![实盘图表 · 原书第 17 页](assets/p017_img003.png)

<!-- block:p:p017:id=46 -->
外汇现货：采用去中心化交易机制，这意味着只有使用同一家数据源提供商的交易者，才会看到相同的价格和成交量。不同数据源提供商之间的数据会有细微差异——虽然差别不算太大，但确实存在。与期货相比，外汇现货的主要劣势在于外汇数据商无法区分买盘报价 / 主动卖出成交 (Bid) 与卖盘报价 / 主动买入成交 (Ask)（即便勉强提供，准确度也极差）。因此，你最多只能看到总成交量（即 Bid 与 Ask 成交量之和）。

> *EN:* Forex: Is decentralized, which means that only people who use the same data feed provider see the same price and volumes. Data from each data provider can differ a bit. Not too much, but the difference is there. The main disadvantage to Futures is that Forex providers are unable to distinguish Bid and Ask (or if they do, they do it very badly). So, the best you can get is Total volume (= sum of Bid + Ask).

<!-- block:image:p017:id=47:w=891:h=361 -->
![实盘图表 · 原书第 17 页](assets/p017_img004.png)

<!-- block:h2:p018:id=48 -->
## 将交易关键价位从外汇期货转换至外汇现货
<!-- en: Transferring Trading Levels from Currency Futures to Forex -->

<!-- block:p:p018:id=49 -->
由于我在外汇期货上完成分析，随后再在外汇现货市场执行交易，因此我需要把自己的支撑位 / 阻力位 (S/R) 从期货图表转换到外汇现货图表上。

> *EN:* Because I do my analysis on currency Futures but then execute my trades in the Forex market, I need to transfer my Support/Resistance levels from Futures to Forex.

<!-- block:p:p018:id=50 -->
将欧元期货（EUR）和澳元期货（AUD）的价位转换到 EUR/USD 和 AUD/USD（外汇现货）相当简单。你只需把两张图表并排放在一起，通过肉眼对比，然后把价位从左边对应标记到右边即可。找准对应价位非常容易，因为它们之间的相关性几乎达到100%（两张图表的走势形态基本完全一致）。

> *EN:* Transferring levels from EUR and AUD Futures to EUR/USD and AUD/USD (Forex) is pretty simple. You place the two charts next to each other, visually compare, and then transfer the level from left to right. It is pretty simple to find the level because the correlation is virtually 100 % (the charts look the same).

<!-- block:image:p018:id=51:w=1429:h=739 -->
![实盘图表 · 原书第 18 页](assets/p018_img005.png)

<!-- block:p:p018:id=52 -->
而对于加元（CAD）、日元（JPY）和瑞郎（CHF）期货，转换价位就要更具挑战性一些，因为它们的相关性为 -100%，这意味着图表走势是完全反向的。此外，期货上的 1 个点（pip）并不相当于外汇市场上的 1 个点（pip）。对于加元（CAD）、日元（JPY）和瑞郎（CHF）期货，我依然会“凭视觉”转移价位，但你需要在脑海中把外汇图表想象成上下翻转的。每天这样操作几次确实需要花些时间和精力，不过只要多加练习，你就能迅速上手。这非常像学骑自行车——一旦你的大脑掌握了窍门，就彻底学会了！

> *EN:* Transferring levels gets more challenging with the CAD, JPY, and CHF Futures because the correlation is-100 %, which means the charts are inverse. Also, one pip on Futures doesn't equal one pip on Forex. With CAD, JPY, and CHF futures, I still transfer the levels "visually," but you need to imagine the Forex chart is reversed. It takes some time and effort to do this a few times a day, but with some practice, you will be able to do it quickly. It’s very similar to learning to ride a bike; once your brain gets it, it gets it!

<!-- block:image:p019:id=53:w=1429:h=739 -->
![实盘图表 · 原书第 19 页](assets/p019_img006.png)
