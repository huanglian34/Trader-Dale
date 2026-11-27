---
book_id: "02-vwap"
chapter_id: "ch-10-money-management"
chapter_index: 10
title_cn: "资金管理"
title_en: "Money management"
start_page: 112
end_page: 115
image_count: 1
summary_cn: "本章系统阐述了交易计划中资金管理的核心原则与实操方法，重点讲解如何基于历史回测的最大连亏回撤，科学计算出单笔交易的风险比例。同时，作者强调了在所有交易中保持一致仓位风险规模的重要性，并介绍了可自动计算下单手数、快捷管理止盈止损与限价挂单的免费辅助软件 Trade Manager。"
takeaways_cn:
  - "通过策略历史回测找出最大连亏次数，并叠加约 20% 的实盘恶化余量，以此推算极端情况下的连续亏损次数。"
  - "将个人心理可承受的最大账户回撤比例除以极端连亏次数，即可得出科学合理的单笔交易风险百分比。"
  - "严格保持每笔交易的风险比例一致，切忌凭主观信心强弱随意调整仓位大小。"
  - "善用 Trade Manager 等交易管理软件自动计算手数、实现一键保本与分批平仓，并在重大宏观新闻发布前自动撤回限价单以规避剧烈波动风险。"
---

# 10. 资金管理
###### Money management · 原书第 112–115 页

> [!SUMMARY] 本章导读
> 本章系统阐述了交易计划中资金管理的核心原则与实操方法，重点讲解如何基于历史回测的最大连亏回撤，科学计算出单笔交易的风险比例。同时，作者强调了在所有交易中保持一致仓位风险规模的重要性，并介绍了可自动计算下单手数、快捷管理止盈止损与限价挂单的免费辅助软件 Trade Manager。
>
> - 通过策略历史回测找出最大连亏次数，并叠加约 20% 的实盘恶化余量，以此推算极端情况下的连续亏损次数。
> - 将个人心理可承受的最大账户回撤比例除以极端连亏次数，即可得出科学合理的单笔交易风险百分比。
> - 严格保持每笔交易的风险比例一致，切忌凭主观信心强弱随意调整仓位大小。
> - 善用 Trade Manager 等交易管理软件自动计算手数、实现一键保本与分批平仓，并在重大宏观新闻发布前自动撤回限价单以规避剧烈波动风险。

<!-- block:p:p112:id=0 -->
资金管理是任何交易计划中至关重要的一环。即便你的交易策略非常出色，如果不能明智地管理资金，你依然可能陷入亏损。

> *EN:* Managing your money is a crucial part of any trading plan. Even if your trading strategy is great, you might lose money if you don't handle your money wisely.

<!-- block:h2:p112:id=1 -->
## 单笔交易风险
<!-- en: Risk per trade -->

<!-- block:p:p112:id=2 -->
在交易的资金管理中，最重要的一点就是确定你愿意在每笔交易中承担多大的风险。下面介绍一种简单的计算方法：

> *EN:* One of the most important things in managing your money while trading is how much you're willing to risk on each trade. Here's a simple way to figure it out:

<!-- block:p:p112:id=3 -->
1. 首先对你的交易策略进行历史回测。这能向你展示该策略在过去一段时间里的表现。从中你能了解到的最关键信息，就是你的策略在过去所经历的最大亏损幅度，即所谓的“回撤”（Drawdown）。请记住，实盘交易环境往往会比你在回测中看到的结果更恶劣一些，可能会再差上大约 20%。

> *EN:* 1. Start by backtesting your trading strategy. This will show you how your strategy performed over time. The most crucial thing you'll learn from this is the biggest loss your strategy had in the past, known as the "drawdown." Keep in mind that real trading conditions can be a bit worse than what you see in the backtest, maybe around 20% worse.

<!-- block:p:p112:id=4 -->
2. 假设你的策略最糟糕的回撤是连续 6 笔亏损。把 20% 的恶化系数算进去，你可以将其估算为 6 x 1.2 = 7.2 笔亏损。也就是说，在最坏的情况下，你可能会遭遇连续 7 笔亏损交易。

> *EN:* 2. Let's say your strategy's worst drawdown was 6 consecutive losses. With the 20% factor included, you'd estimate it as 6 x 1.2 = 7.2 losses. So, in the worst-case scenario, you can expect 7 losing trades in a row.

<!-- block:p:p112:id=5 -->
3. 接下来，思考一下在不会让你过度焦虑的前提下，你能承受交易账户余额亏损多少比例。每个人的心理承受度各不相同。例如，你可能能接受 25% 的亏损，但对其他人而言可能并非如此。一位雄心勃勃的年轻交易员或许能坦然面对 50% 的回撤，而一位资金量更大的资深交易员哪怕亏损 10% 也可能会感到十分沮丧。

> *EN:* 3. Now, think about how much of your trading account balance you're comfortable losing without getting too worried. This comfort level varies for each person. For example, you might be okay with a 25% loss, but it could be different for someone else. An ambitious young trader might be fine with a 50% drawdown, while a more experienced trader with a larger account could be upset about a 10% loss.

<!-- block:p:p112:id=6 -->
4. 假设你在心理上做好了承受 25% 回撤的准备。在这种情况下，这连续 7 笔亏损交易的总和就对应着那 25% 的亏损。要计算每笔交易应承担多少风险，只需将 25% 除以交易次数（即 7 次）。这样就能得出你每笔交易应承担风险的资金比例，即 25% / 7 = 3.6%。

> *EN:* 4. Let's say you're mentally prepared for a 25% drawdown. In this case, those 7 losing trades should represent the 25% loss. To calculate how much to risk on each trade, divide the 25% by the number of trades, which is 7. This gives you the percentage of your trading capital to risk per trade, which is 25% / 7 = 3.6%.

<!-- block:p:p112:id=7 -->
因此，根据这个简单的计算，你在每笔交易中应当承担交易本金 3.6% 的风险。

> *EN:* So, based on this simple calculation, you should risk 3.6% of your trading capital on each trade.

<!-- block:h2:p113:id=8 -->
## 仓位规模管理
<!-- en: Position sizing -->

<!-- block:p:p113:id=9 -->
在所有交易中投入同等比例的风险资金至关重要。例如，如果你决定每笔交易承担账户余额 2% 的风险，请务必始终严格遵守这一规则。

> *EN:* It's really important to use the same amount of money for all your trades. For instance, if you decide to risk 2% of your account balance on each trade, make sure you always follow this rule.

<!-- block:p:p113:id=10 -->
每笔交易的止损或止盈具体点数（pips）可以有所不同，但你所承担的风险百分比必须保持一致。

> *EN:* The specific number of pips for your Stop Loss or Take Profit can vary from trade to trade, but the percentage you risk should stay consistent.

<!-- block:p:p113:id=11 -->
有些交易员喜欢根据自己对某笔交易的信心程度来调整承担的风险额度。如果他们对某笔交易非常有把握，就可能加大风险敞口；如果不太确定，他们就可能会降低风险。不过，我并不认同这种做法，原因有二。首先，主观感觉很难量化衡量，因此这并不是一种可靠的方法。其次，根据我的经验，哪怕是看起来不那么完美的交易，其成功率也完全可能与那些看似无懈可击的交易一样高。事实上，我见过太多表面完美的交易最终以失败告终。因此，我更倾向于坚持执行稳健的交易计划，在所有交易中保持一致的仓位风险规模。

> *EN:* Some traders like to change the amount they risk based on how confident they feel about a trade. If they're really sure about a trade, they might risk more, and if they're unsure, they might risk less. However, I'm not a fan of this approach for two reasons. First, feelings are hard to measure, so it's not a reliable method. Second, in my experience, even trades that don't look perfect can be just as successful as the ones that seem flawless. Actually, I've seen many seemingly perfect trades go wrong. So, I prefer to stick to a solid plan and use the same position size for all my trades.

<!-- block:h2:p114:id=12 -->
## 交易管理软件（Trade Manager）
<!-- en: Trade manager (software) -->

<!-- block:p:p114:id=13 -->
你可能会同意，每次交易前都要手动计算下单仓位相当麻烦。正因如此，我开发了一款名为 Trade Manager 的工具，它能自动帮我完成这些计算。但这远不止它的全部功能。下面让我快速向你介绍一下它还有哪些实用特性。

> *EN:* You might agree that calculating how much to trade for each trade can be a hassle. That's why I made a tool called the Trade Manager. It does this math for me automatically. But that's not all it does. Let me quickly tell you about its useful features.

<!-- block:image:p114:id=14:w=1043:h=697 -->
![实盘图表 · 原书第 114 页](assets/p114_img094.png)

<!-- block:p:p114:id=15 -->
1. 自动计算仓位规模：你可以设定每笔交易愿意承担的风险百分比，我的这款工具会自动为你算出对应的下单手数。这不仅让下单过程变得快捷，还能让你的风险敞口始终保持一致。

> *EN:* 1. Calculating Position Size: You can set how much you're willing to risk on each trade as a percentage, and my tool figures out the lot size for you. This makes placing orders quick and keeps your risk consistent.

<!-- block:p:p114:id=16 -->
2. 调整止盈与止损：只需轻轻一点，即可轻松修改你的止盈和止损点位。你还可以实时查看这些调整对盈亏比（RRR）产生的影响。

> *EN:* 2. Adjust Take Profit & Stop Loss: Easily change your Take Profit and Stop Loss levels with a single click. You can see in real-time how it affects your Risk & Reward.

<!-- block:p:p114:id=17 -->
3. 简化限价单（Limit Orders）操作：只需点击两次即可轻松挂出限价单。你甚至可以设置价格接近时的提醒通知。

> *EN:* 3. Simplified Limit Orders: Placing Limit Orders is made simple with just two clicks. You can even set alerts for when the price gets close.

<!-- block:p:p114:id=18 -->
4. 保护持仓交易：只需一键操作，就能将止损移动至盈亏平衡点（保本位），或移至价格最初出现反应的价位，从而锁定并保护你的仓位。

> *EN:* 4. Protecting Your Trade: You can move your Stop Loss to the break-even point or where the price first reacted with just one click to secure your position.

<!-- block:p:p114:id=19 -->
5. 分批平仓：一键平掉部分仓位。当你需要快速落袋为安或减仓应对时，这一功能非常实用。

> *EN:* 5. Partial Position Closure: Close a part of your trade with a single click. This is useful when you need to act quickly.

<!-- block:p:p115:id=20 -->
6. 限价单安全保护：这项独特的功能会实时监测宏观经济新闻，并在重大新闻发布前的几分钟暂时撤销你的限价挂单，从而保护你的头寸免受突发剧烈插针行情的冲击。新闻公布后，它会自动将你的限价单重新挂回原位！

> *EN:* 6. Secure Limit Orders: This unique feature monitors macroeconomic news and temporarily removes your Limit Orders a few minutes before major news releases to protect your positions from sudden price spikes. After the news, it automatically puts your Limit Orders back in place!

<!-- block:p:p115:id=21 -->
而最棒的一点是什么？它完全免费！没有任何功能限制，你可以获得无任何附加条件的终身授权。直接下载即可使用！我相信你一定会爱上它，如果觉得好用，请分享给你的朋友们，他们同样可以免费使用！

> *EN:* And the best part? It's all FREE! There are no limitations, and you get a lifetime license with no strings attached. Just download it and use it! I am confident you'll love it, and if you do, please share it with your friends. They can use it for free too!

<!-- block:p:p115:id=22 -->
获取链接如下：https://mt4trademanager.com

> *EN:* Here's the link to get it: https://mt4trademanager.com
