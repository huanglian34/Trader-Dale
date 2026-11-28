---
book_id: "03-order-flow"
chapter_id: "ch-01-introduction"
chapter_index: 1
title_cn: "引言"
title_en: "Introduction"
start_page: 8
end_page: 12
image_count: 2
summary_cn: "本章为全书引言，作者 Dale 讲述了自己从金融专业毕业、离开经纪商并转型为全职独立交易员的历程，阐明他如何放弃传统技术指标，转而结合价格行为与成交量分布（Volume Profile）实现稳定交易。随后，他进一步解释了自己从市场深度（DOM）转向订单流（Order Flow）的原因：订单流能够过滤无效挂单的噪音，聚焦于真实成交的订单，并在日内交易中与价格行为、成交量分布形成互补。"
takeaways_cn:
  - "放弃寻找“指标圣杯”，以价格行为（Price Action）结合成交量分布（Volume Profile）建立结构化交易框架，是实现稳定一致性的起点。"
  - "市场深度（DOM）中的大量挂单往往只是诱导价格波动的虚假流动性，临近触及时常被撤单，盘面噪音极高。"
  - "订单流（Order Flow）只打印真实成交的订单，相比传统挂单盘口更直观、更易于阅读与历史回测。"
  - "在日内交易实战中，建议以价格行为和成交量分布把握宏观大局，再结合订单流捕捉微观执行信号。"
---

# 01. 引言
###### Introduction · 原书第 8–12 页

> [!SUMMARY] 本章导读
> 本章为全书引言，作者 Dale 讲述了自己从金融专业毕业、离开经纪商并转型为全职独立交易员的历程，阐明他如何放弃传统技术指标，转而结合价格行为与成交量分布（Volume Profile）实现稳定交易。随后，他进一步解释了自己从市场深度（DOM）转向订单流（Order Flow）的原因：订单流能够过滤无效挂单的噪音，聚焦于真实成交的订单，并在日内交易中与价格行为、成交量分布形成互补。
>
> - 放弃寻找“指标圣杯”，以价格行为（Price Action）结合成交量分布（Volume Profile）建立结构化交易框架，是实现稳定一致性的起点。
> - 市场深度（DOM）中的大量挂单往往只是诱导价格波动的虚假流动性，临近触及时常被撤单，盘面噪音极高。
> - 订单流（Order Flow）只打印真实成交的订单，相比传统挂单盘口更直观、更易于阅读与历史回测。
> - 在日内交易实战中，建议以价格行为和成交量分布把握宏观大局，再结合订单流捕捉微观执行信号。

<!-- block:h2:p008:id=0 -->
## 我的故事
<!-- en: My Story -->

<!-- block:p:p008:id=1 -->
你好，我叫 Dale，自 2008 年以来一直是一名全职交易员。我一直对经济学、金融以及交易充满热情。在成为一名持牌投资组合经理和投资经理之前，我取得了大学金融学学位，同时也获得了金融衍生品专业认证。与大多数所谓的交易“大师”不同，我可以自豪地说，我拥有正规的学术教育背景和交易专业资质。当然，这要归功于我的父母，他们在我的求学时期以及职业生涯起步阶段给予了我极大的支持。

> *EN:* Hello, my name is Dale, and I’ve been a full-time trader since 2008. I have always been very passionate about economics, finance, and trading. I got my university degree in finance before becoming a certified portfolio manager and an investment manager, as well as getting my financial derivatives certification. Unlike most of the other trading "gurus," I am proud to say that I have a proper education and trading certifications. Of course, this is thanks to my parents, who supported me enormously in my studies and at the start of my career.

<!-- block:p:p008:id=2 -->
大学刚一毕业，我便进入一家大型经纪商担任市场分析师。大多数人刚毕业就能拿到这样的职位或许会心怀感激，但我却并不这么觉得。我对这份工作有两点不满。第一，我不喜欢头顶上有个老板对我指手画脚。我一直以来刻苦学习，是为了实现独立自主，而不是给人打工。第二个原因是，我非常反感公司对待客户的方式。我认为这也是大多数外汇经纪商普遍存在的问题。他们根本不在乎客户是赚钱还是亏钱。他们自私自利，满脑子只想着手续费收入，毫无责任感，也完全不顾及客户的最大利益。我不想在这样的公司里沦为工具，于是我选择了离开。

> *EN:* Fresh out of college, I started to work as a market analyst for a major brokerage. Most would be grateful to have this position right out of college, but I didn’t really feel that way. I had two problems with this job. The first one was that I didn’t like having a boss who told me what to do. I always studied hard to be independent, not an employee. The second reason was that I didn’t particularly appreciate how the company treated its customers. I think this is an issue with most Forex brokers. They don’t really care if their clients make money or not. They are selfish and focus primarily on their fees. They feel no responsibility, and they don’t care about their clients’ best interests. I didn’t like being a tool in such a company, so I left.

<!-- block:p:p008:id=3 -->
辞职之后，我将全部精力都投入到交易中。起初，我每天花 12 到 15 个小时测试大量交易策略、尝试不同的交易方法、回测各种价格形态，以及你能想到的几乎所有研究方式。

> *EN:* After I quit my job, I focused all my efforts on trading. I started by testing numerous trading strategies, trying different trading approaches, backtesting various patterns, and anything else you can think of for 12–15 hours every day.

<!-- block:p:p008:id=4 -->
当时我交易过多种金融工具，也尝试过许多不同的交易风格。我做过股票、投资凭证以及自动化交易系统。而目前，我的主要精力集中在手动外汇货币交易上。

> *EN:* I was trading various instruments and using many different trading styles. I was trading stocks, investment certificates, and automated trading systems. Currently, my primary focus is on manual currency trading.

<!-- block:p:p008:id=5 -->
刚开始做外汇交易时，我曾误以为自己必须找到一个“圣杯”，能让我迅速赚到大笔财富。我一直在各种交易指标中寻找这个所谓的圣杯。我几乎试遍了所有常见技术指标以及各种不同的参数设置，但无一奏效——至少从长期来看行不通。

> *EN:* When I started trading currencies, I was under the impression that I needed to find a Holy Grail, which would make me a big pile of money quickly. I was searching for this Holy Grail among various trading indicators. I tried most of the standard indicators with many different settings, but nothing worked, at least not in the long run.

<!-- block:p:p009:id=6 -->
我第一次取得实实在在的成功，是在我终于丢掉所有技术指标、从零开始运用纯粹的价格行为（Price Action）之后。我有生以来第一次感觉自己摸到了门道！而真正的“顿悟时刻”，则是在我将价格行为与成交量分布（Volume Profile）结合起来的时候。

> *EN:* My first tangible success was when I finally got rid of all the indicators and started anew with simple Price Action. For the first time, I felt I was getting somewhere! The big "eureka moment" came when I combined Price Action with Volume Profile.

<!-- block:p:p009:id=7 -->
最初，我只做波段交易。当时主要看日线级别周期，可想而知，我的交易机会并不算多。不过，这也是我第一次对自己的交易感到信心十足。我也无比欣喜自己终于找到了方向，交易成绩也开始变得稳定一致。

> *EN:* At first, I was trading only swing trades. I was working mostly on a daily time frame and, as you can imagine, I did not have many trades. Still, this was the first time I felt confident about my trading. I was also thrilled that I had finally found my way and that my trading had become consistent.

<!-- block:p:p009:id=8 -->
对很多人来说，做到这一步或许已经足够了，但我渴望学到更多、走得更远。我开始更加深入地钻研，并着手寻找一种适合在更短时间周期上进行日内交易的方法或工具。

> *EN:* For many people this would be enough, but I wanted to learn more and go further. I started to go much deeper, and I began to look for a method or a tool suitable for day trading on much faster time frames.

<!-- block:h2:p010:id=9 -->
## 为什么我开始使用订单流
<!-- en: Why I Started Using Order Flow -->

<!-- block:p:p010:id=10 -->
一开始，我使用的是价格行为和成交量分布，但我还想更进一步，于是开始研究借助市场深度（DOM，Depth of Market）来读盘。DOM 是一项能够显示市场中所有订单的功能——其中也包括那些“挂单”。

> *EN:* At first, I was using Price Action and Volume Profile, but I wanted more, so I went into tape reading using DOM (Depth of Market). DOM is a feature that shows all the orders that appear in the market—including the “pending orders.”

<!-- block:p:p010:id=11 -->
市场深度（DOM）：

> *EN:* DOM (Depth of Market):

<!-- block:image:p010:id=12:w=637:h=485 -->
![实盘图表 · 原书第 10 页](assets/p010_img001.png)

<!-- block:image:p010:id=13:w=647:h=240 -->
![实盘图表 · 原书第 10 页](assets/p010_img002.png)

<!-- block:p:p010:id=14 -->
这起初看起来似乎是正确的方向，直到我意识到绝大多数挂单根本不会被成交。

> *EN:* This seemed like the right way to go until I realized that most pending orders never get filled.

<!-- block:p:p010:id=15 -->
这些挂单挂在盘口上，仅仅是为了把价格诱导至主力期望的方向。当价格逼近这些挂单时，它们在大多数情况下都会被撤掉。这就像挂在驴子面前的胡萝卜，驴子一直拼命往前追，却永远也吃不到。

> *EN:* These orders are only placed in the market to move the price in the desired direction. When the price comes close to them, they are, in most cases, withdrawn. Sort of like a carrot in front of a donkey, he remains in constant pursuit but never actually gets it.

<!-- block:p:p010:id=16 -->
对我而言，DOM 里充斥着太多噪音，实在太难解读。我知道里面确实蕴含着大量有价值的信息，但我需要一种能帮我看懂这个疯狂报价矩阵的工具。就在这时，订单流派上了用场。

> *EN:* For me, DOM was just full of noise and too hard to read. I knew there was a lot of useful info there, but I needed something to help me read that crazy matrix. This is where the Order Flow came into play.

<!-- block:p:p010:id=17 -->
使用订单流的最大优势在于，它只记录真正关键的订单——也就是那些真正实际成交的订单（而不是那些往往永远不会成交的挂单）。此外，订单流呈现这些成交订单的方式不仅更容易阅读，也更便于进行回测。这正是我梦寐以求的工具！

> *EN:* The big advantage of using the Order Flow is that it prints orders that matter—orders that actually got filled (not the pending orders, which are often never filled). Order Flow also prints those orders in a way that is much easier to read as well as backtest. Exactly the thing I needed!

<!-- block:p:p011:id=18 -->
起初，我用的是第三方订单流软件。用了一段时间后，我陆续想到了一些点子，可以通过增加一些特定且实用的功能来改进订单流工具。长话短说——我找人定制开发了一套属于自己的订单流软件，把这些额外功能全都内置了进去！

> *EN:* At first, I started to use a third-party Order Flow software. After some time, I came up with a few ideas for how the Order Flow could be improved by adding some specific and helpful features. Long story short—I had a custom-made Order Flow developed with the additional features built in!

<!-- block:p:p011:id=19 -->
现在，我每天的日内交易都在使用我的订单流工具。我更倾向于将它与价格行为以及成交量分布结合使用，因为它们能为我展示更大的市场宏观格局。不过，也有一些交易员更喜欢将订单流作为独立指标来构建自己的整个交易体系。

> *EN:* Now I use my Order Flow every day for my intraday trading. I prefer to use it with Price Action and Volume Profile as those show me the bigger picture. Still, there are others who prefer to use Order Flow as a standalone indicator you build your trading around.

<!-- block:h2:p011:id=20 -->
## 你将学到什么？
<!-- en: What Will You Learn? -->

<!-- block:p:p011:id=21 -->
本书旨在为你提供精准且可立即落地的实战干货，绝不把时间浪费在毫无意义的冗长铺垫与空话上。这正是我当年刚开始学习订单流交易时梦寐以求的书。以下是你将在本书中学到的核心内容：

> *EN:* This book aims to give you precise, immediately actionable info without wasting your time on unnecessary filler and fluff. It’s the type of book I would love to have had when I started to learn how to trade with the Order Flow. Here is what you can look forward to learning:

<!-- block:li:p011:id=22 -->
- 如何选择适合订单流交易的交易平台
  > *EN:* Choosing the right trading platform for Order Flow trading

<!-- block:li:p011:id=23 -->
- NinjaTrader 8 平台——基础介绍
  > *EN:* NinjaTrader 8 platform – introduction

<!-- block:li:p011:id=24 -->
- 如何选择合适的订单流软件
  > *EN:* Choosing the right Order Flow software

<!-- block:li:p011:id=25 -->
- 从哪里获取订单流数据源
  > *EN:* Where to get data for Order Flow

<!-- block:li:p011:id=26 -->
- 最适合运用订单流交易的品种
  > *EN:* The best instruments to trade with Order Flow

<!-- block:li:p011:id=27 -->
- 订单流——它向我们揭示了什么
  > *EN:* Order Flow – what it tells us

<!-- block:li:p011:id=28 -->
- 订单流——核心特色功能
  > *EN:* Order Flow – special features

<!-- block:li:p011:id=29 -->
- 如何搭建订单流交易工作区
  > *EN:* How to set up Order Flow workspace

<!-- block:li:p011:id=30 -->
- 订单流——实战交易形态
  > *EN:* Order Flow – trading setups

<!-- block:li:p011:id=31 -->
- 订单流——入场确认形态
  > *EN:* Order Flow – confirmation setups

<!-- block:li:p011:id=32 -->
- 如何利用订单流设定止盈与止损
  > *EN:* How to use Order Flow to determine your Take Profit and Stop Loss

<!-- block:li:p011:id=33 -->
- 如何运用订单流进行持仓与交易管理
  > *EN:* How to use Order Flow for trade management

<!-- block:li:p011:id=34 -->
- 如何运用成交量分布寻找强有力的机构支撑位与阻力位
  > *EN:* How to find strong institutional Supports and Resistances using Volume Profile

<!-- block:li:p011:id=35 -->
- 如何将订单流与成交量分布结合使用
  > *EN:* How to combine Order Flow with Volume Profile

<!-- block:p:p011:id=36 -->
所有这些内容都将以直白易懂的方式呈现，并配有大量图表与实战案例。

> *EN:* All that in a straightforward way with many pictures and examples.

<!-- block:h2:p012:id=37 -->
## 电子书下载
<!-- en: E-book Download -->

<!-- block:p:p012:id=38 -->
在正式开始之前先做个简短提示：如果你购买的是本书的黑白印刷版，那么你可能会发现图表中的部分细节不太容易看清，有些文字或数字也会显得过小、难以辨认。

> *EN:* A quick note before we begin: If you purchased a printed black-and-white version of this book, then I expect you will find some details in pictures a bit challenging to see and some text or numbers too small and difficult to read.

<!-- block:p:p012:id=39 -->
为此，我在一个专门的网页上上传了本书的电子版（以及部分订单流教学视频）。这样一来，你就能查看彩色高清图片，如有需要，还可以放大图片以看清更多细节。

> *EN:* For this reason, I uploaded an electronic version of the book (along with some Order Flow videos) on a special webpage. This way, you will be able to check the pictures in color and high resolution. If needed, you can also zoom in to see the images better.

<!-- block:p:p012:id=40 -->
链接：https://www.trader-dale.com/of-book/

> *EN:* Link: https://www.trader-dale.com/of-book/

<!-- block:p:p012:id=41 -->
密码：happy trading

> *EN:* Password: happy trading

<!-- block:h2:p012:id=42 -->
## 重要提示
<!-- en: Important Notice -->

<!-- block:p:p012:id=43 -->
在正式进入正题之前，我必须提醒你：这并不是一本神奇的“一夜暴富”指南。

> *EN:* Before we jump straight into it, I need to tell you that this is not a magic “get rich quick” guide.

<!-- block:p:p012:id=44 -->
订单流是一款极其强大的工具，我将向你展示的策略也是我所知的经过充分验证的最佳实战策略。但是，单靠这些还不足以让你成为一名优秀的交易员。正如买了一辆全新法拉利并不能直接让你成为更出色的车手。你需要不断练习，也需要亲身实盘积累。你必须投入时间和精力，亲自学习并掌握如何运用订单流进行交易！

> *EN:* The Order Flow is a fantastic tool, and the strategies I am going to show you are the bestproven strategies I know. BUT this alone won’t make you a great trader. Just like getting a new Ferrari does not make you a better driver. You need to practice and you need hands-on experience. You must spend time and energy learning to trade with the Order Flow yourself!

<!-- block:p:p012:id=45 -->
实战经验是无法光靠看书学来的！

> *EN:* Hands-on experience cannot be learned from a book!

<!-- block:p:p012:id=46 -->
所以，如果你不介意我无法给你一颗“万能灵药”（因为这根本不存在），那就让我们一起翻开第一章吧！

> *EN:* So, if you don’t mind that I won’t be giving you a “magic pill” (as it doesn’t exist), let‘s move on to the first chapter!
