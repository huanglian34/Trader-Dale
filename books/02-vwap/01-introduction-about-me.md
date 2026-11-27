---
book_id: "02-vwap"
chapter_id: "ch-01-introduction-about-me"
chapter_index: 1
title_cn: "引言与关于作者"
title_en: "Introduction & About Me"
start_page: 5
end_page: 7
image_count: 0
summary_cn: "本章由作者 Dale 介绍自己的金融学术背景、全职交易历程，以及从盲目寻找传统指标“圣杯”转向价格行为、成交量分布、订单流和成交量加权平均价（VWAP）的实战蜕变。作者阐明了借助基于成交量的工具跟随大型机构动向的核心交易哲学，并概述了本书将重点讲解的 VWAP 策略、订单流确认技巧与风险管理体系。"
takeaways_cn:
  - "本书主打简洁直接的实战干货，电子书及配套视频资料可在 www.vwap.com 免费获取。"
  - "作者的交易突破始于摒弃常规滞后指标，转而将价格行为与成交量分布（Volume Profile）相结合。"
  - "订单流（Order Flow）和成交量加权平均价（VWAP）均基于成交量，能帮助交易员识别并跟随推动市场的大型机构资金，避免逆势操作。"
  - "全书核心覆盖 VWAP 原理与机构视角、经实战检验的 VWAP 与锚定 VWAP（AVWAP）策略、入场与订单流确认方法，以及止盈止损和仓位风险管理。"
---

# 01. 引言与关于作者
###### Introduction & About Me · 原书第 5–7 页

> [!SUMMARY] 本章导读
> 本章由作者 Dale 介绍自己的金融学术背景、全职交易历程，以及从盲目寻找传统指标“圣杯”转向价格行为、成交量分布、订单流和成交量加权平均价（VWAP）的实战蜕变。作者阐明了借助基于成交量的工具跟随大型机构动向的核心交易哲学，并概述了本书将重点讲解的 VWAP 策略、订单流确认技巧与风险管理体系。
>
> - 本书主打简洁直接的实战干货，电子书及配套视频资料可在 www.vwap.com 免费获取。
> - 作者的交易突破始于摒弃常规滞后指标，转而将价格行为与成交量分布（Volume Profile）相结合。
> - 订单流（Order Flow）和成交量加权平均价（VWAP）均基于成交量，能帮助交易员识别并跟随推动市场的大型机构资金，避免逆势操作。
> - 全书核心覆盖 VWAP 原理与机构视角、经实战检验的 VWAP 与锚定 VWAP（AVWAP）策略、入场与订单流确认方法，以及止盈止损和仓位风险管理。

<!-- block:h2:p005:id=0 -->
## 附赠内容
<!-- en: Bonus content -->

<!-- block:p:p005:id=1 -->
在开始之前先简单说明一下：如果你购买的是本书的纸质版，你可能也会想要获取一份电子版。电子书非常方便，因为它包含彩色图表，你可以放大查看其中的更多细节。此外，你还可以将其下载到你的手机或电脑上，随时随地查阅。你可以前往以下网址（免费）下载本书以及一些额外的视频资料：www.vwap.com

> *EN:* A quick note before we begin: If you purchased a printed version of this book, you might also want to obtain an electronic version. The e-book can be convenient because it includes colored pictures that you can zoom in on for more details. Additionally, you can download it to your phone or computer and access it whenever you need it. You can download this book (for free) along with some extra video materials here: www.vwap.com

<!-- block:h2:p005:id=2 -->
## 关于作者
<!-- en: About me -->

<!-- block:p:p005:id=3 -->
你好，我是 Dale，自 2008 年起成为一名全职交易员。我一直对经济学、金融和交易充满热情。我在大学攻读金融专业，并获得了投资组合经理和投资经理认证。同时，我还取得了金融衍生品方面的专业认证。我可以自豪地说，我受过正规的教育并持有专业资质，这与绝大多数所谓的交易“大师”截然不同。大学毕业后，我在一家大型经纪商担任市场分析师，但并没有待太久，因为我想专注于实现自己成为全职交易员的梦想。从那时起，我每天花 12-15 个小时测试不同的交易策略、尝试各种交易方法，并分析各种价格形态。我交易过各种各样的品种，比如股票、投资凭证以及自动化交易系统。目前，我的主要交易重心是手动外汇交易。

> *EN:* Hi, I'm Dale, and I've been a full-time trader since 2008. I've always been very passionate about economics, finance, and trading. I went to university for finance, and I got certified as a portfolio manager and investment manager. I also obtained certification in financial derivatives. I'm proud to say that I have received proper education and certification, unlike the majority of other trading 'gurus.' After college, I worked as a market analyst for a big brokerage, but I didn't stay long because I wanted to focus on my dream of being a full-time trader. From then on, I spent 12-15 hours every day testing different trading strategies, trying various approaches, and analyzing patterns. I traded all sorts of things like stocks, investment certificates, and automated trading systems. Right now, my main focus is manual forex trading.

<!-- block:p:p005:id=4 -->
刚接触外汇交易时，我以为自己需要找到某种秘密的“圣杯”策略，能让我快速赚到大钱。我曾在各种技术指标中苦苦寻觅。我试过绝大多数常见指标及其各种参数设置，但没有一个能在长期交易中真正奏效。

> *EN:* When I first started trading forex, I thought I needed to find a secret Holy Grail strategy that would make me a lot of money fast. I searched for this among different trading indicators. I tried most of the common indicators with various settings, but none of them really worked in the long run.

<!-- block:p:p005:id=5 -->
我第一次真正意义上的成功，是在我抛弃所有技术指标，从简单的价格行为（Price Action）重新开始之后。那是我第一次觉得自己真正取得了进步。而真正的突破时刻，则是我将价格行为与成交量分布（Volume Profile）结合起来的时候。从那时起，我开始收获稳定一致的交易成果。

> *EN:* My first real success came when I ditched all the indicators and started fresh with simple Price Action. It was the first time I felt like I was making progress. The breakthrough moment was when I combined Price Action with Volume Profile. That's when I started to see consistent results.

<!-- block:p:p006:id=6 -->
后来，我开始寻找进一步提升交易水平的方法，特别是在把握交易入场时机、确认信号以及寻找强力交易形态的共振组合（Combo）方面。就在那时，我将订单流（Order Flow）和成交量加权平均价（VWAP）纳入了我的交易工具箱。我之所以选择它们，是因为二者都是基于成交量的指标，能让我紧跟那些推动市场行情的大型交易机构的步伐，而非与他们逆势对抗。

> *EN:* Later on, I looked for ways to improve my trading even more, especially in terms of timing my trades, confirming them, and finding strong combos of trade setups. That's when I added Order Flow and VWAP to my trading toolbox. I chose these because they both are volumebased indicators, which let me follow the big trading institutions that move the markets, rather than going against them.

<!-- block:p:p006:id=7 -->
2016 年，我创办了一个名为 www.trader-dale.com 的网站，通过深度课程向大家传授像我这样进行交易的方法。

> *EN:* In 2016, I started a website called www.trader-dale.com, where I teach people how to trade like I do through in-depth courses.

<!-- block:p:p006:id=8 -->
我的课程涵盖成交量分布交易、订单流交易、VWAP 交易以及长线投资。我还会向课程会员提供自主定制的指标工具，包括成交量分布、订单流、VWAP、交易管理器（Trade Manager）、股票基本面指标、投资组合追踪器（Portfolio Tracker）等。

> *EN:* My courses cover Volume Profile trading, Order Flow trading, VWAP trading, and long-term investing. I provide custom-made indicators to my course members, including Volume Profile, Order Flow, VWAP, Trade Manager, Stock fundamentals indicator, Portfolio Tracker, and more.

<!-- block:p:p006:id=9 -->
除了运营网站，我还撰写了几本著作，它们在亚马逊上迅速成为畅销书。

> *EN:* Besides my website, I've written a couple of books that quickly became bestsellers on Amazon.

<!-- block:p:p006:id=10 -->
这几本书分别是：

> *EN:* The books are:

<!-- block:li:p006:id=11 -->
- 《成交量分布：交易内幕指南》（VOLUME PROFILE: The Insider’s Guide to Trading）
  > *EN:* VOLUME PROFILE: The Insider’s Guide to Trading

<!-- block:li:p006:id=12 -->
- 《订单流：交易形态与实战策略》（ORDER FLOW: Trading Setups）
  > *EN:* ORDER FLOW: Trading Setups

<!-- block:li:p006:id=13 -->
- 《利用成交量分布进行股票投资》（Stock Investing with Volume Profile）
  > *EN:* Stock Investing with Volume Profile

<!-- block:p:p006:id=14 -->
除了我的主站 www.trader-dale.com 之外，你也可以在其他网站上找到我，例如 www.volumeprofile.com、www.orderflow.com 以及www.vwap.com。

> *EN:* You can also find me on other websites like www.volumeprofile.com, www.orderflow.com, and www.vwap.com, in addition to my main page, www.trader-dale.com.

<!-- block:h2:p007:id=15 -->
## 你将学到什么
<!-- en: What you will learn -->

<!-- block:p:p007:id=16 -->
我喜欢简单直接、直击要点的内容，而本书带给你的正是如此。本书的目标是为你提供关于 VWAP 交易、拿来即用的实战干货，没有任何多余的废话注水。

> *EN:* I like things simple and right to the point, and this book will give you just that. The goal of this book is to provide you with immediately actionable information about VWAP trading without any redundant fillers.

<!-- block:p:p007:id=17 -->
在本书中，你将能够：

> *EN:* In this book you can expect to:

<!-- block:li:p007:id=18 -->
- 初步了解什么是成交量加权平均价（VWAP）及其计算方式。
  > *EN:* Gain an introduction to VWAP and how it's calculated.

<!-- block:li:p007:id=19 -->
- 理解为什么 VWAP 对机构交易员而言是一项极具价值的工具。
  > *EN:* Understand why VWAP is a valuable tool for institutional traders.

<!-- block:li:p007:id=20 -->
- 了解从哪里获取 VWAP 指标。
  > *EN:* Learn where to get VWAP indicator.

<!-- block:li:p007:id=21 -->
- 探索我最核心、经过实战检验的 VWAP 与锚定 VWAP（AVWAP）交易策略。
  > *EN:* Explore my best battle-tested VWAP and Anchored VWAP trading strategies.

<!-- block:li:p007:id=22 -->
- 掌握交易入场确认技巧。
  > *EN:* Discover trade entry confirmation techniques.

<!-- block:li:p007:id=23 -->
- 深入学习订单流（Order Flow）确认方法。
  > *EN:* Explore order flow confirmation methods.

<!-- block:li:p007:id=24 -->
- 学习止盈（Take Profit）和止损（Stop Loss）的设置位置。
  > *EN:* Learn about Take Profit and stop loss placement.

<!-- block:li:p007:id=25 -->
- 理解如何有效地进行风险管理与仓位控制。
  > *EN:* Understand how to manage risk and position sizing effectively.

<!-- block:li:p007:id=26 -->
- 研习贯穿全书的真实市场案例与实战剖析。
  > *EN:* See real-world examples and case studies throughout the book.

<!-- block:li:p007:id=27 -->
- 读完本书后，你将全面掌握成交量加权平均价（VWAP）交易体系，并能够立即将其应用于你的实战交易中。让我们正式开始吧！
  > *EN:* By the end of this book, you will have a comprehensive understanding of VWAP trading and you will be able to immediately start implementing that into your trading. Let's dive in!
