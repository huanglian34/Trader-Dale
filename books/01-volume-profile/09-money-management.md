---
book_id: "01-volume-profile"
chapter_id: "ch-09-money-management"
chapter_index: 9
title_cn: "资金管理"
title_en: "Money management"
start_page: 124
end_page: 129
image_count: 5
summary_cn: "本章深入阐述了交易中资金管理的核心原则，指出即使拥有优秀的交易策略，若缺乏严谨的资金管理依然可能亏损。内容涵盖通过历史回测确定单笔交易风险比例的量化方法、盈亏比（RRR）与胜率及持仓时间因素之间的权衡，以及在实战中保持一致仓位风险的重要性。"
takeaways_cn:
  - "根据策略回测的历史最大连亏次数叠加约 20% 的冗余系数，再结合自身心理可承受的最大账户回撤比例，即可量化计算出合理的单笔交易风险百分比。"
  - "盈亏比（RRR）越偏向正值，胜率必然成比例下降；负盈亏比虽然胜率高但单次止损代价巨大，实战中建议选择接近 1:1 的均衡盈亏比。"
  - "持仓时间越长，遭遇市场动能丧失或突发经济新闻等意外风险的概率越高，因此不宜为了追求过高的正盈亏比（RRR）而把止盈（PT）设得过远。"
  - "每笔交易都应严格保持固定的单笔风险比例（如账户余额的 2%），根据止损点数动态调整手数，切忌凭主观“感觉”随意加减仓位。"
---

# 09. 资金管理
###### Money management · 原书第 124–129 页

> [!SUMMARY] 本章导读
> 本章深入阐述了交易中资金管理的核心原则，指出即使拥有优秀的交易策略，若缺乏严谨的资金管理依然可能亏损。内容涵盖通过历史回测确定单笔交易风险比例的量化方法、盈亏比（RRR）与胜率及持仓时间因素之间的权衡，以及在实战中保持一致仓位风险的重要性。
>
> - 根据策略回测的历史最大连亏次数叠加约 20% 的冗余系数，再结合自身心理可承受的最大账户回撤比例，即可量化计算出合理的单笔交易风险百分比。
> - 盈亏比（RRR）越偏向正值，胜率必然成比例下降；负盈亏比虽然胜率高但单次止损代价巨大，实战中建议选择接近 1:1 的均衡盈亏比。
> - 持仓时间越长，遭遇市场动能丧失或突发经济新闻等意外风险的概率越高，因此不宜为了追求过高的正盈亏比（RRR）而把止盈（PT）设得过远。
> - 每笔交易都应严格保持固定的单笔风险比例（如账户余额的 2%），根据止损点数动态调整手数，切忌凭主观“感觉”随意加减仓位。

<!-- block:p:p124:id=0 -->
资金管理是每一份交易计划中不可或缺的核心部分。即便你的交易策略非常出色，但如果没有扎实的资金管理，最终依然可能以亏损收场。

> *EN:* Money management is an essential part of every trading plan. Even if your trading strategy is really good, you can end up losing if you don't have solid money management.

<!-- block:h2:p124:id=1 -->
## 每笔交易应承担多少风险
<!-- en: How much to risk per trade -->

<!-- block:p:p124:id=2 -->
稳健资金管理（MM）中最关键的环节之一就是单笔交易风险。下面介绍如何确定每笔交易的风险额度：

> *EN:* One of the most important aspects of solid MM is your risk per trade. Here is how to determine how much to risk:

<!-- block:p:p124:id=3 -->
首先，你需要对自己的策略进行回测。完成回测后，你就能看清该策略在长期运行中的表现。回测能为你揭示的最重要信息，是该策略在历史上出现过的最大回撤。这样一来，你就能大致了解最坏的情况会是什么样子。但务必牢记，这仅仅是历史回测，因此在真实交易环境下，实际最坏情况往往会更糟一些（例如恶化 20%）。

> *EN:* First, you need to do a backtest of your strategy. With the backtest done, you will be able to see how the strategy performed over time. The most important thing the backtest will show you is the biggest drawdown the strategy historically made. This way you will have a rough idea what the worst scenario could be. It is important to keep in mind that this is only a backtest so the actual worst case scenario will be a bit worse in real trading conditions (for example 20 % worse).

<!-- block:p:p124:id=4 -->
假设在最严重的一次历史回撤中，该策略出现了连续 6 笔亏损。加上 20% 的冗余系数后，就是 6 × 1.2 = 7.2 笔亏损。也就是说，你可以预期在最坏情况下自己将连续遭遇 7 笔亏损交易。

> *EN:* Let’s say that in the worst drawdown, the strategy made 6 consecutive losses. Add to it the 20 % coefficient and you have 6 x 1.2 = 7.2 losses. So, you can expect that in the worst case you will take 7 losing trades in a row.

<!-- block:p:p124:id=5 -->
接下来，你需要思考自己最多能接受损失多少账户余额，并且依然能保持相对平和的心态。所谓“相对平和”，是指面对这样的资金回落时你不会崩溃，仍然能够保持清醒的头脑并严格执行交易计划。假设你觉得自己能够接受亏损25% 的账户余额。显然，这个数字因人而异，差别会很大。我可以想象，一个雄心勃勃、试图让小资金账户快速翻倍的年轻人，即便面对50% 的回撤也依然能坦然处之；而一位年龄更大、经验更丰富的资深交易员，手握大得多的账户资金时，哪怕仅仅亏损 10% 都会感到非常难受。

> *EN:* Now, you need to think how much of your account balance are you prepared to lose and still be relatively okay with it. Relatively okay means that you will be okay with such a drop and you will still be able to think clearly and stick to your plan. Let's say that you feel comfortable losing 25 % of your account balance. Obviously, this number will be quite different for everyone. I can imagine an ambitious young person trying to turbo boost his small trading account who could still feel relatively okay with 50% drawdown, whereas an older, more experienced trader with a much larger account would feel really bad if he lost 10 % of his account.

<!-- block:p:p124:id=6 -->
在这个例子中，假设你在心理上能够承受 25% 的回撤。那么在这种情况下，这连续 7 笔亏损交易就应当对应这 25% 的总亏损。如果你将 25% 除以亏损笔数，就能得出每笔交易应该承担的交易本金风险比例。在本例中，就是 25% / 7 = 3.58%。基于这个简单的计算，你的单笔交易风险应当设定为 3.58%。

> *EN:* In this example, let's say that you are mentally able to handle a drawdown of 25 %. In this case, the 7 losing trades should represent the 25 % loss. If you divide the 25 % percent by the number of trades, you get the percentage of your trading capital you should risk per one trade. In this case it is 25 % / 7 = 3.58 %. Based on this simple calculation, your risk per trade should be 3.58 %.

<!-- block:h2:p125:id=7 -->
## 盈亏比 (RRR)
<!-- en: Risk Reward Ratio (RRR) -->

<!-- block:p:p125:id=8 -->
风险回报比（RRR，通常也称盈亏比）体现的是你所承担的风险与潜在收益之间的比例关系。例如，如果你入场一笔交易，设定承担 20 个点（pips）的风险（即价格向不利方向波动时），而你的潜在盈利目标为 40 个点，那么你的风险回报比（RRR）就是 1:2（注：此处按英文 Risk:Reward 顺序记为“风险:回报”，即中文常说的 2:1 正盈亏比）。请看下面这个简单的示例：

> *EN:* Risk Reward Ratio shows how much you risk compared to how much you can win. For example, if you enter a trade where you risk 20 pips (in the case the price goes against you) and where your potential gain is 40 pips, then your RRR = 1:2. Have a look at the simple example below:

<!-- block:image:p125:id=9:w=993:h=577 -->
![实盘图表 · 原书第 125 页](assets/p125_img099.png)

<!-- block:p:p125:id=10 -->
业内似乎普遍达成了一种共识，即你应该始终保持正盈亏比（潜在收益大于潜在风险）。不过，我并不太明白为什么大家都会如此偏爱这种方式。看起来人们似乎并没有真正看清正盈亏比的弊端——那就是胜率会随之降低。这是简单的概率统计问题。举例来说，如果你的策略在盈亏比（RRR）为 1:1 时拥有 60% 的胜率，那么当你拉大止盈目标（Profit Target），将盈亏比（RRR）调整至 1:2 时，胜率就会相应成比例下降，你的胜率大概会降到 40% 左右的区间。

> *EN:* It is sort of a consensus that you should always maintain a positive RRR (potential gain is bigger than your potential risk). I am not really sure why everybody prefers it this way though. It seems like they don't really see the downside of positive RRR, which is lower strike rate. This is simple statistics. So for example, if your strategy has 60 % strike rate with RRR 1:1, then if your stretch your Profit Target so the RRR is 1:2, then the strike rate will go proportionally down and your strike rate will probably be somewhere in the 40 % area.

<!-- block:p:p125:id=11 -->
请记住这一点：盈亏比（RRR）越偏向正值，胜率就越低。这是再简单不过的数学规律，任何人都无法回避。

> *EN:* Just remember this: the more positive RRR, the lower strike rate. It is simple math and there is no avoiding it.

<!-- block:p:p125:id=12 -->
还有一个因素似乎被所有人都忽略了，那就是时间因素。你在市场中持仓的时间越长，发生意外状况的概率就越高（比如某些事情朝不利方向发展）。例如，市场可能会突然丧失动能，或者突发重磅经济数据彻底逆转市场的方向与情绪等等……各种意想不到的情况都可能发生。如果你为了追求正盈亏比（RRR）而把止盈（PT）设得过远，那么遭遇突发意外的风险就会比采用例如 1:1 的盈亏比（RRR）时更大。

> *EN:* There is one more factor, that everybody seems to miss. It is the time factor. The longer you are in an open position, the higher the chance that something unexpected will happen (something will go wrong). For example, the market could lose its momentum, or there can be some unexpected economic news that completely changes the direction and mood of the markets, etc... A lot of unexpected things can happen. If you stretch your PT too far to have positive RRR, then the risk of something unexpected happening is bigger than if you used RRR for example 1:1.

<!-- block:p:p126:id=13 -->
有些交易者更喜欢频繁获胜的感觉，因此他们会选择负盈亏比（即盈利小于所冒的风险）。这种负盈亏比的缺点在于，一旦出现一笔亏损交易，打击就会非常沉重（单次亏损远大于你平时的单笔盈利）。

> *EN:* Some people prefer to win often so they chose negative RRR (you win less then you risk). The downside to negative RRR is that when you take a losing trade, it hurts bad (loss is much bigger than your standard profit)

<!-- block:p:p126:id=14 -->
另一些人则喜欢正盈亏比（RRR）——比如那些采用移动止损追踪持仓、时不时博取一波大行情盈利的交易者。这种方式的缺点在于胜率较低，而且由于亏损交易的次数较多，他们在交易中必须保持极高的纪律性。当你连续遭遇第 7 笔亏损时，想要在心理上依然保持平稳绝非易事……

> *EN:* Some people like to have positive RRR – for example those who trail their positions and from time to time take a big winner. The downside to this is that the strike rate is low and they need to be very disciplined in their trading because the number of losing trades is high. It is not easy to stay mentally okay when you have taken a 7th loss in a row...

<!-- block:p:p126:id=15 -->
我认为走任何极端都不可取。正因如此，我个人更倾向于采用接近 1:1 的盈亏比（RRR）。

> *EN:* I think that neither extreme is good. For this reason, my personal preference is RRR close to 1:1.

<!-- block:image:p126:id=16:w=650:h=745 -->
![实盘图表 · 原书第 126 页](assets/p126_img100.png)

<!-- block:h2:p127:id=17 -->
## 仓位规模计算
<!-- en: Position sizing -->

<!-- block:p:p127:id=18 -->
在所有交易中始终保持一致的仓位风险规模至关重要。举例来说，如果你决定每笔交易承担账户余额 2% 的风险，就必须严格遵守这条铁律。每笔交易的止损（SL）或止盈（PT）点数可能会根据具体行情有所不同，但你的单笔风险比例必须始终保持不变。

> *EN:* It is very important that you use the same position size for all your trades. If, for example, you decide to risk 2 % of your account balance per trade, you need to stick to this rule. Your SL or PT pip value can change from trade to trade, but your risk per trade needs to remain the same.

<!-- block:p:p127:id=19 -->
有些交易者还喜欢根据自己对即将入场那笔交易的“感觉”来调整仓位大小。如果他们非常看好当前的行情结构，对这笔交易信心十足，就会加大风险头寸；如果心里没那么有底，就会减少仓位。我并不赞成这种做法，原因有两点。第一点原因在于，“感觉”根本无法被客观量化。第二点原因在于，根据我的经验，那些看起来不那么完美的交易，其成功概率与看起来最好的交易几乎旗鼓相当。事实上，我见过太多卖相极佳的交易最终走向失败，以至于每当看到一笔看起来完美无缺的交易时，我反而会有点担心。

> *EN:* Some traders like to adjust their position size also according to their "feeling" about the trade they are going to take. If they really like the scenario and feel very positive about their trade, they risk more. If they are not so sure, they risk less. I am not really a fan of this approach because of two reasons. The first reason is that a "feeling is not something you can measure. The second reason is that in my experience, the trades that don‘t look so perfect have about the same chance of success as the best looking ones. In fact, I have seen so many really good looking trades go wrong that I am actually a bit concerned when I see a perfectly looking trade.

<!-- block:p:p127:id=20 -->
正因如此，我坚持执行既定计划，对所有交易都采用相同的仓位大小。

> *EN:* Because of this, I stick to a firm plan and trade all my trades with the same position size.

<!-- block:p:p127:id=21 -->
我需要指出的是，不同类型的交易在仓位大小上“可以”有所区别。例如，你可以在标准日内交易中承担 2% 的风险，在反手交易中承担 1% 的风险，以及在波段交易中承担 3% 的风险。但是，你必须严格遵守这些既定比例，绝不能仅仅因为更看好某笔交易，就在一笔日内交易上冒 1% 的风险，而在另一笔日内交易上冒 3% 的风险。

> *EN:* I need to point out that different types of trades CAN vary as far as the position size is concerned. You can risk for example 2 % on standard intraday trades, 1 % on reversal trades and 3 % on swing trades. But, you need to stick to those numbers and don’t risk for example 1 % on one intraday trade and 3 % on another intraday trade just because you believe in the trade more.

<!-- block:p:p127:id=22 -->
网上有很多仓位计算器（有时交易平台内部也会自带）。例如，你可以使用下面这个工具：https://www.babypips.com/tools/position-size-calculator。你不需要每次交易账户余额一有变动就重新计算仓位大小。我的建议如下：

> *EN:* There are many position size calculators on the internet (sometimes also part of a trading platform). You can use for example this one: https://www.babypips.com/tools/position-sizecalculator You don’t need to calculate your position size with every change of your trading balance. What I suggest is this:

<!-- block:p:p128:id=23 -->
假设你愿意每笔交易承担账户总余额 2% 的风险。因此，如果你有一个 $10,000 的账户，那么每笔交易你就承担 $200 的风险。关键在于，在账户处于回撤期间不要下调风险金额。否则，从亏损中爬出来的过程会变得漫长得多。因此，你按照月初账户余额的 2% 来设定风险，并且只有当月末账户余额创下新的“高水位线”（high water mark）时才向上调整这个数值。举例来说，如果账户余额跌至 $9,000，你仍应保持原先的风险金额不变。然而，如果你在月底结束时账户余额达到 $11,000，说明你盈利了 $1,000。这时你就可以根据新的高水位线重新设定 2%的风险金额。

> *EN:* Let’s say that you are willing to risk 2% of your entire account balance per trade. Therefore, if you have a $10,000 account, you risk $200 per trade. The key is not to lower the risk during a drawdown. This would result in a much longer process of digging out from under the losses. So, you risk the 2% of your account at the beginning of the month and only adjusting the number up when you set a new ‘high water mark’ for the ending account balance. As an example, if the account goes down to $9,000 then you would keep the risk the same. If however, you end the month with $11,000 in the account then you made a $1,000 profit. You would then set your 2% risk based on the new high water mark.

<!-- block:image:p128:id=24:w=573:h=698 -->
![实盘图表 · 原书第 128 页](assets/p128_img101.png)

<!-- block:h2:p128:id=25 -->
## 相关性
<!-- en: Correlation -->

<!-- block:p:p128:id=26 -->
有时会出现这样一种情况：在两个（或多个）高度相关的外汇货币对或其他交易品种上，存在非常相似的关键价位。如果你看到价格正在同时逼近这两个相似的价位，并且极有可能同时触及它们，那么最好缩减你准备进场的仓位体量，以降低整体风险敞口。

> *EN:* Sometimes it happens that there is a very similar level at two (or more) heavily correlated forex pairs or other trading instruments. If you see that price is approaching both of the similar levels and that it will most likely hit both of them at the same time, it is better to lower volume in the positions you are going to enter in order to lower your risk exposure.

<!-- block:p:p128:id=27 -->
如果你不降低仓位体量，就相当于把过重的筹码押在了高度相关的交易上。这些交易很可能会同向发展（要么全部盈利，要么全部亏损）。这样做会放大你的风险敞口，这是相当危险的。

> *EN:* If you don’t lower the volume of your positions, you are be betting too much on highly correlated trades. These trades will probably end up the same way (all in profit or all in a loss). This way you enhance your risk exposure, which is pretty dangerous.

<!-- block:p:p129:id=28 -->
下面你可以看到一个在图表形态上非常相似的两个交易价位的例子。一个出现在 AUD/USD 上，另一个出现在 EUR/USD 上。当时市场存在相当强劲的抛压，而且显然是由 USD 驱动的（USD 正在走强，这正是两个货币对双双下跌的原因）。两个做多价位几乎在同一时间被触发。随着 USD 持续走强，这两个做多价位都完全没有获得支撑，最终双双以亏损收场。

> *EN:* Below, you can see an example of two visually very similar trading levels. One is on AUD/USD, the other on EUR/USD. There is pretty strong selling activity and it is evident, that it is USD driven (USD is strengthening and that's why both pairs go downwards). Both long levels get hit almost at the same time. The USD is getting more and more strength, both long levels don't get respected at all and they both end up as a losing trades.

<!-- block:p:p129:id=29 -->
如果你在这两笔交易中都使用了标准仓位，就会遭受两笔全额止损。而如果只使用一半的仓位，你的亏损也只会减半。

> *EN:* If you used your standard trading volume in both cases, then you would have two full losses. With half positions, your losses would only be halved.

<!-- block:image:p129:id=30:w=293:h=285 -->
![实盘图表 · 原书第 129 页](assets/p129_img102.png)

<!-- block:image:p129:id=31:w=300:h=271 -->
![实盘图表 · 原书第 129 页](assets/p129_img103.png)
