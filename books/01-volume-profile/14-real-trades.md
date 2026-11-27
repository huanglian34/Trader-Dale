---
book_id: "01-volume-profile"
chapter_id: "ch-14-real-trades"
chapter_index: 14
title_cn: "实盘交易案例"
title_en: "Real trades"
start_page: 161
end_page: 186
image_count: 41
summary_cn: "本章通过大量日内与波段实盘交易案例，展示了如何将成交量累积、趋势以及强势价格拒绝三大核心形态应用于真实多变的市场环境中。作者结合具体货币对走势，重点演示了多周期成交量分布图的控制点（POC）双重确认、开盘点差风控，以及价位被提前测试后的作废原则。"
takeaways_cn:
  - "利用局部自定义成交量分布图与日内分布图（1天=1个分布图）重合的控制点（POC），形成关键支撑/阻力位的双重确认。"
  - "不同交易时段流动性差异显著（如纽约尾盘的 AUD/USD），但若关键价位结构清晰，依然能产生精准的价格反应并触及 +10 点止盈目标。"
  - "开盘跳空缺口落在关键位上虽是极佳的确认信号，但开盘时段点差通常较宽，务必将交易成本与点差风控置于首位，必要时果断放弃入场。"
  - "当价格在触及预设关键位之前就提前出现反弹或回落反应时，说明该价位已被提前测试并消耗，应立即将其作废，切勿在后续触及时强行入场。"
---

# 14. 实盘交易案例
###### Real trades · 原书第 161–186 页

> [!SUMMARY] 本章导读
> 本章通过大量日内与波段实盘交易案例，展示了如何将成交量累积、趋势以及强势价格拒绝三大核心形态应用于真实多变的市场环境中。作者结合具体货币对走势，重点演示了多周期成交量分布图的控制点（POC）双重确认、开盘点差风控，以及价位被提前测试后的作废原则。
>
> - 利用局部自定义成交量分布图与日内分布图（1天=1个分布图）重合的控制点（POC），形成关键支撑/阻力位的双重确认。
> - 不同交易时段流动性差异显著（如纽约尾盘的 AUD/USD），但若关键价位结构清晰，依然能产生精准的价格反应并触及 +10 点止盈目标。
> - 开盘跳空缺口落在关键位上虽是极佳的确认信号，但开盘时段点差通常较宽，务必将交易成本与点差风控置于首位，必要时果断放弃入场。
> - 当价格在触及预设关键位之前就提前出现反弹或回落反应时，说明该价位已被提前测试并消耗，应立即将其作废，切勿在后续触及时强行入场。

<!-- block:p:p161:id=0 -->
现在，你应该已经掌握了我所使用交易策略背后的逻辑与理论。不过，我认为再多看几个实盘交易案例，会让你对这一切理解得更加透彻。原因在于每一个市场行情都是独一无二的。每次的价格走势都略有不同，成交量的分布方式也总会有些许差异，市场波动率和主动买卖的激进程度也总是各不相同……正因如此，你应当仔细研读这些交易案例，才能真正领悟这套策略的盘感。以下是我亲自操作过的一些实盘交易。逐一梳理这些案例，将帮助你了解我在真实交易中是如何运用各种交易形态（Setup）的，也会让你在自行划定关键价位时更有信心。首先，我会讲解日内交易案例，然后再介绍波段交易案例。

> *EN:* Now you should know the logic and theory behind the trading strategies I use. Still, I think that going through some more real trade examples will make it all a little bit clearer. The reason for that is that every market situation is unique. Price moves a bit differently each time, volumes are distributed in a slightly different way, volatility and market aggressiveness is always a bit different... For these reasons, you should go through the examples of trades to really get the feeling for the strategy. Below, there are some real trades that I took. Going through them will help you see how I use the setups in real trading and it will make you more confident with making your own levels. First, I will go through intraday trades and then swing trades.

<!-- block:h2:p161:id=1 -->
## 日内交易
<!-- en: Intraday trades -->

<!-- block:h3:p161:id=2 -->
### 基于形态 #1 的交易：成交量累积形态（Volume Accumulation Setup）
<!-- en: Trades based on Setup #1: Volume accumulation setup -->

<!-- block:p:p161:id=3 -->
成交量累积交易案例 #1

> *EN:* Volume accumulation trade #1

<!-- block:image:p161:id=4:w=819:h=559 -->
![实盘图表 · 原书第 161 页](assets/p161_img117.png)

<!-- block:p:p162:id=5 -->
成交量累积交易案例 #2

> *EN:* Volume accumulation trade #2

<!-- block:image:p162:id=6:w=1224:h=628 -->
![实盘图表 · 原书第 162 页](assets/p162_img118.png)

<!-- block:p:p162:id=7 -->
成交量累积交易案例 #3

> *EN:* Volume accumulation trade #3

<!-- block:image:p162:id=8:w=949:h=618 -->
![实盘图表 · 原书第 162 页](assets/p162_img119.png)

<!-- block:p:p163:id=9 -->
成交量累积交易案例 #4

> *EN:* Volume accumulation trade #4

<!-- block:image:p163:id=10:w=978:h=611 -->
![实盘图表 · 原书第 163 页](assets/p163_img120.png)

<!-- block:p:p163:id=11 -->
成交量累积交易案例 #5

> *EN:* Volume accumulation trade #5

<!-- block:image:p163:id=12:w=1013:h=604 -->
![实盘图表 · 原书第 163 页](assets/p163_img121.png)

<!-- block:p:p164:id=13 -->
成交量累积交易案例 #6注意，在这个案例中，我使用了两个成交量分布图（Profile）。第一个（较窄的那个）仅覆盖了买盘启动前的吸筹区间；第二个则是日内分布图（1 天 = 1 个分布图）。在这两个分布图中，最大成交量所在位置（控制点 POC）处于同一价格水平。这种对关键价位的双重确认总是非常理想。

> *EN:* Volume accumulation trade #6 Notice that in this case, I used two profiles. First one (the narrow one) only for the accumulation area before the buying activity started. The second one is a daily profile (1day = 1 profile). In both profiles, the heaviest volumes (POC) were at the same price level. Such a double confirmation of a level is always good.

<!-- block:image:p164:id=14:w=1010:h=604 -->
![实盘图表 · 原书第 164 页](assets/p164_img122.png)

<!-- block:p:p164:id=15 -->
成交量累积交易案例 #7

> *EN:* Volume accumulation trade #7

<!-- block:image:p164:id=16:w=1060:h=608 -->
![实盘图表 · 原书第 164 页](assets/p164_img123.png)

<!-- block:p:p165:id=17 -->
成交量累积交易案例 #8在这个案例中，我同样使用了两个成交量分布图。第一个仅覆盖强势抛售前的盘整区间，第二个则覆盖了更宽泛的盘整区域（大致为周一至周三的区间）。两个分布图都显示最大成交量出现在同一价格水平 = 对该关键价位的双重确认。

> *EN:* Volume accumulation trade #8 In this case, I used two profiles. The first one only for the rotation before the strong sell-off, the second one for a wider rotation area (basically Monday to Wednesday area). Both profiles show the heaviest volumes at the same price level = double confirmation of a level.

<!-- block:image:p165:id=18:w=1057:h=603 -->
![实盘图表 · 原书第 165 页](assets/p165_img124.png)

<!-- block:p:p165:id=19 -->
成交量累积交易案例 #9

> *EN:* Volume accumulation trade #9

<!-- block:image:p165:id=20:w=1028:h=604 -->
![实盘图表 · 原书第 165 页](assets/p165_img125.png)

<!-- block:h3:p166:id=21 -->
### 基于形态 #2 的交易：趋势形态（Trend Setup）
<!-- en: Trades based on Setup #2: Trend setup -->

<!-- block:p:p166:id=22 -->
趋势形态交易案例 #1：

> *EN:* Trend setup trade #1:

<!-- block:image:p166:id=23:w=1014:h=635 -->
![实盘图表 · 原书第 166 页](assets/p166_img126.png)

<!-- block:p:p166:id=24 -->
趋势形态交易案例 #2：

> *EN:* Trend setup trade #2:

<!-- block:image:p166:id=25:w=1013:h=690 -->
![实盘图表 · 原书第 166 页](assets/p166_img127.png)

<!-- block:p:p167:id=26 -->
趋势形态交易案例 #3：

> *EN:* Trend setup trade #3:

<!-- block:p:p167:id=27 -->
价格在纽约时段尾盘触及了该关键位。当时我对是否入场有些顾虑，因为 AUD/USD在一天中的这个时段通常并不活跃。尽管时间较晚，价格在该价位的反应依然相当精准，并在美盘结束前顺利触及了 +10 点（pip）的止盈目标。

> *EN:* The level got hit in late NY session. I was a bit concerned about taking this trade because AUD/USD isn’t very active at this time of day. Despite the late hours, the reaction was pretty spot on and the trade made it to the +10 pip Profit Target before the US session was over.

<!-- block:image:p167:id=28:w=1014:h=697 -->
![实盘图表 · 原书第 167 页](assets/p167_img128.png)

<!-- block:p:p168:id=29 -->
趋势形态交易案例 #4：

> *EN:* Trend setup trade #4:

<!-- block:p:p168:id=30 -->
我在 USD/CAD 上划定了三个做多关键位，结果在同一天内全部被触发。这三个价位均基于趋势形态（Trend Setup）。第一个做多位在开盘瞬间即被触及，市场跳空开盘，缺口正好落在我的关键位上，这是对该价位极佳的确认。通常情况下，市场倾向于回补此类缺口——在此例中意味着价格将向上运行并带来盈利。然而，在那个时间点，我的点差仍然相当宽（所有经纪商在开盘前后通常都是如此），因此我并没有入场。正如你在下图中看到的，价格随后的反应非常漂亮。而第二个和第三个关键位最终都实现了盈利。

> *EN:* I had three long levels on the USD/CAD that got all hit in one day. All were based on the Trend setup. My first long level got hit right at the market open. The market opened with a gap exactly at my level which was really good confirmation of the level. Usually, markets tend to close such gaps which in this case would mean an upward movement resulting in a profit. However, at that time my spreads were still pretty wide (as it is usual with all brokers around the market open) and for that reason, I didn’t enter the trade. As you can see from the picture below, the reaction was really nice. The second and third levels were both winners.

<!-- block:image:p168:id=31:w=1142:h=698 -->
![实盘图表 · 原书第 168 页](assets/p168_img129.png)

<!-- block:p:p169:id=32 -->
趋势形态交易案例 #5：

> *EN:* Trend setup trade #5:

<!-- block:p:p169:id=33 -->
我在 USD/CAD 上原本有两个准备交易的做空关键位。第一个基于趋势形态（Trend Setup），第二个则基于强势价格拒绝形态（Rejection Setup）与成交量累积形态（Volume Accumulation Setup）的共振组合。遗憾的是，价格对这两个价位的反应都提前了一点，在价格实际触及它们之前，两个关键位就已经提前接受了测试。因此，我不得不放弃这两个价位——也就是说，我不再认为它们依然有效，当价格后来真正触及它们时，我也没有入场。

> *EN:* There were two short levels I wanted to trade on the USD/CAD. The first one was based on Trend setup and the second one on Rejection setup combined with Volume accumulation setup. Unfortunately, the reactions to both levels came a bit sooner and both levels got tested before the price actually touched them. For this reason, I had to discard them both = I didn’t consider them valid anymore and I didn’t take them when the price actually touched them.

<!-- block:image:p169:id=34:w=1020:h=701 -->
![实盘图表 · 原书第 169 页](assets/p169_img130.png)

<!-- block:p:p170:id=35 -->
趋势形态交易案例 #6：

> *EN:* Trend setup trade #6:

<!-- block:image:p170:id=36:w=949:h=522 -->
![实盘图表 · 原书第 170 页](assets/p170_img131.png)

<!-- block:p:p170:id=37 -->
趋势形态交易案例 #7：

> *EN:* Trend setup trade #7:

<!-- block:image:p170:id=38:w=671:h=512 -->
![实盘图表 · 原书第 170 页](assets/p170_img132.png)

<!-- block:p:p171:id=39 -->
趋势形态交易案例 #8：

> *EN:* Trend setup trade #8:

<!-- block:image:p171:id=40:w=1017:h=593 -->
![实盘图表 · 原书第 171 页](assets/p171_img133.png)

<!-- block:p:p171:id=41 -->
趋势形态交易案例 #9：

> *EN:* Trend setup trade #9:

<!-- block:image:p171:id=42:w=1022:h=608 -->
![实盘图表 · 原书第 171 页](assets/p171_img134.png)

<!-- block:p:p172:id=43 -->
趋势形态交易案例 #10：

> *EN:* Trend setup trade #10:

<!-- block:image:p172:id=44:w=1015:h=611 -->
![实盘图表 · 原书第 172 页](assets/p172_img135.png)

<!-- block:p:p172:id=45 -->
趋势形态交易案例 #11：

> *EN:* Trend setup trade #11:

<!-- block:image:p172:id=46:w=1009:h=606 -->
![实盘图表 · 原书第 172 页](assets/p172_img136.png)

<!-- block:h3:p173:id=47 -->
### 基于形态 #3 的交易：强势价格拒绝形态（Rejection Setup）
<!-- en: Trades based on Setup #3: Rejection setup -->

<!-- block:p:p173:id=48 -->
强势价格拒绝形态交易案例 #1：

> *EN:* Rejection Setup trade #1:

<!-- block:image:p173:id=49:w=1010:h=638 -->
![实盘图表 · 原书第 173 页](assets/p173_img137.png)

<!-- block:p:p173:id=50 -->
强势价格拒绝形态交易 #2：

> *EN:* Rejection Setup trade #2:

<!-- block:image:p173:id=51:w=1012:h=606 -->
![实盘图表 · 原书第 173 页](assets/p173_img138.png)

<!-- block:p:p174:id=52 -->
强势价格拒绝形态交易 #3：

> *EN:* Rejection Setup trade #3:

<!-- block:image:p174:id=53:w=1011:h=606 -->
![实盘图表 · 原书第 174 页](assets/p174_img139.png)

<!-- block:p:p174:id=54 -->
强势价格拒绝形态交易 #4：

> *EN:* Rejection Setup trade #4:

<!-- block:image:p174:id=55:w=1018:h=611 -->
![实盘图表 · 原书第 174 页](assets/p174_img140.png)

<!-- block:p:p175:id=56 -->
强势价格拒绝形态交易 #5：

> *EN:* Rejection Setup trade #5:

<!-- block:image:p175:id=57:w=1012:h=605 -->
![实盘图表 · 原书第 175 页](assets/p175_img141.png)

<!-- block:p:p175:id=58 -->
强势价格拒绝形态交易 #6：

> *EN:* Rejection Setup trade #6:

<!-- block:image:p175:id=59:w=1000:h=603 -->
![实盘图表 · 原书第 175 页](assets/p175_img142.png)

<!-- block:p:p176:id=60 -->
强势价格拒绝形态交易 #7：

> *EN:* Rejection Setup trade #7:

<!-- block:image:p176:id=61:w=1001:h=605 -->
![实盘图表 · 原书第 176 页](assets/p176_img143.png)

<!-- block:h2:p177:id=62 -->
## 反转交易
<!-- en: Reversal trades -->

<!-- block:p:p177:id=63 -->
反转交易 #1：

> *EN:* Reversal trade #1:

<!-- block:p:p177:id=64 -->
最初这笔交易基于澳元/美元（AUD/USD）的趋势形态。此前曾出现过 8–9 个点（pips）的反应，位置就在该点位下方 3 个点处。尽管该点位已被部分测试，我仍决定更激进地入场交易。最终，这笔交易以亏损告终。基于这个原因，我决定做一笔多头反转交易（即在之前做空的同一精确价位入场做多）。

> *EN:* The original trade was based on the Trend setup on the AUD/USD. There was an 8-9 pip reaction 3 pips below the level. I decided to be more aggressive and still take the trade even though the level got partially tested. In the end, this trade ended up as a losing trade. For this reason, I decided to take a long Reversal trade (long trade from the exact price level I went short before).

<!-- block:p:p177:id=65 -->
当价格重返 0.7693 价位时，我入场做多反转，并迅速斩获 +10 个点的盈利。

> *EN:* I entered the reversal when the price returned back to the 0.7693 level and got a quick +10 pips profit.

<!-- block:image:p177:id=66:w=1016:h=641 -->
![实盘图表 · 原书第 177 页](assets/p177_img144.png)

<!-- block:p:p177:id=67 -->
反转交易 #2：

> *EN:* Reversal trade #2:

<!-- block:p:p177:id=68 -->
此前出现了一波激进的买盘活动，并在此过程中形成了一个显著的成交量簇。当价格回落至该区域时，我入场做多（基于趋势形态）。遗憾的是，该点位支撑不够强劲，我很快便触发了 -12 个点的止损（SL）。之后，我想入场做一笔反转交易。这是一笔在之前做多的同一价位（106.24）入场的空头交易。

> *EN:* There was an aggressive buying activity in which a significant volume cluster got created. When the price returned back to this area I took a long trade (based on the Trend setup). Unfortunately, the level wasn‘t strong enough and I took a-12 pip SL pretty quickly. After that, I wanted to enter a Reversal trade. This was a short from the same level I previously went long from (106.24).

<!-- block:p:p178:id=69 -->
然而，价格提前 2 个点就做出了反应，导致我的反转挂单未能成交。因此，我放弃了这个点位。

> *EN:* However, the price reacted 2 pips sooner so my Reversal order didn’t get filled. Because of this, I discarded the level.

<!-- block:p:p178:id=70 -->
从图中可以看到——如果我当时没有放弃这笔反转交易，而是在价格真正触及该点位时入场，原本是可以盈利的。

> *EN:* As you can see from the picture – if I hadn’t discarded the Reversal and took the trade when the price actually hit the level, it would have been a profit.

<!-- block:image:p178:id=71:w=1013:h=638 -->
![实盘图表 · 原书第 178 页](assets/p178_img145.png)

<!-- block:p:p178:id=72 -->
反转交易 #3：

> *EN:* Reversal trade #3:

<!-- block:p:p178:id=73 -->
最初，我基于成交量累积形态入场做空。整周以来，在 106.40–106.60 区域附近累积了相当庞大的成交量。这个高成交量区域的控制点（POC）位于 106.53。我决定从该位置做空，因为它是一个相当强劲的阻力区。出乎意料的是，价格对该点位没有任何明显反应，甚至极度逼近我的止损位。当价格回到盈亏平衡点（106.53）时，我平仓退出该交易，并按照策略规则入场做了一笔多头反转交易。

> *EN:* At first, I entered a short trade based on the Volume Accumulation Setup. Pretty heavy volumes got accumulated throughout the week around the 106.40-106.60 area. The Point of control (POC) of this heavy volume area was at 106.53. I decided to go short from there because it was a pretty strong resistance zone. Surprisingly, there wasn’t any significant reaction to the level and the price got extremely close to my Stop-loss. When the price returned to the Break-even point (106.53) I quit the trade and entered a long Reversal trade according to the rules of the strategy.

<!-- block:p:p178:id=74 -->
当买方力量强大到足以毫无阻滞地推动价格穿透周线控制点（POC）时，转变思路顺势而为比与市场对抗要明智得多。

> *EN:* When buyers are strong enough to push the price through the weekly POC without any reaction, it is better to change your bias than fight the market.

<!-- block:p:p179:id=75 -->
这一次，我没有把止盈（PT）设为 10 个点，而是设为了 13 个点。原因是 106.65 处存在一个失败拍卖。

> *EN:* This time I didn’t set up my PT to 10 pips but to 13. The reason was a failed auction at 106.65.

<!-- block:p:p179:id=76 -->
当价格接近这类区域时，往往倾向于测试其上方。因此，我将止盈（PT）设在了失败拍卖上方 1 个点处（106.66）。从图中可以看到，这笔反转交易走势十分理想，我很快便收获了 +13 个点的盈利。

> *EN:* When the price comes close to such area it tends to test above it. For this reason, I placed my PT 1 pip above the failed auction (106.66). As you can see from the picture the Reversal worked nicely and I was able to get my +13 pips profit quickly.

<!-- block:image:p179:id=77:w=1015:h=633 -->
![实盘图表 · 原书第 179 页](assets/p179_img146.png)

<!-- block:p:p179:id=78 -->
反转交易 #4：

> *EN:* Reversal trade #4:

<!-- block:p:p179:id=79 -->
我在美元/日元（USD/JPY）上基于趋势形态预设了一个多头点位。遗憾的是，当时先是公布了宏观经济数据，紧接着又出现了唐纳德·特朗普（D. Trump）的意外消息/讲话。这引发了市场波动率上升，价格直接穿透我的多头点位而未产生任何反应。我迅速止损离场。紧接着，我下了一张反转交易的限价单。凭借这笔反转交易，我得以切入下跌趋势，并迅速拿到了 +10 个点的盈利。

> *EN:* I had a long level based on a Trend setup on the USD/JPY. Unfortunately, there was macroeconomic news followed by unexpected news/speech by D. Trump. This caused a rise in volatility and the price just went through my long level without any reaction to it. I took a quick Stop-loss. Immediately after that, I placed a limit order with a Reversal trade. With this Reversal trade, I was able to jump into the downtrend and get my +10 pip profit quickly.

<!-- block:image:p180:id=80:w=1015:h=695 -->
![实盘图表 · 原书第 180 页](assets/p180_img147.png)

<!-- block:p:p180:id=81 -->
反转交易 #5：

> *EN:* Reversal trade #5:

<!-- block:image:p180:id=82:w=1156:h=600 -->
![实盘图表 · 原书第 180 页](assets/p180_img148.png)

<!-- block:p:p181:id=83 -->
反转交易 #6：

> *EN:* Reversal trade #6:

<!-- block:image:p181:id=84:w=1010:h=601 -->
![实盘图表 · 原书第 181 页](assets/p181_img149.png)

<!-- block:p:p181:id=85 -->
反转交易 #7：

> *EN:* Reversal trade #7:

<!-- block:image:p181:id=86:w=1006:h=605 -->
![实盘图表 · 原书第 181 页](assets/p181_img150.png)

<!-- block:p:p182:id=87 -->
反转交易 #8：

> *EN:* Reversal trade #8:

<!-- block:image:p182:id=88:w=1001:h=606 -->
![实盘图表 · 原书第 182 页](assets/p182_img151.png)

<!-- block:h2:p183:id=89 -->
## 波段交易
<!-- en: Swing trades -->

<!-- block:p:p183:id=90 -->
我在日内交易和波段交易中使用的是完全相同的三种成交量形态。唯一的区别在于止盈（PT）与止损（SL）的设置以及仓位管理。以下是我实盘操作的一些波段交易案例：

> *EN:* I use the same three volume setups for intraday and also for swing trades. The only difference is PT and SL placement and position management. Below are examples of swing trades that I took:

<!-- block:h3:p183:id=91 -->
### 基于形态 #1 的波段交易：成交量累积形态
<!-- en: Swing trades based on Setup #1: Volume accumulation setup -->

<!-- block:image:p183:id=92:w=985:h=606 -->
![实盘图表 · 原书第 183 页](assets/p183_img152.png)

<!-- block:image:p184:id=93:w=985:h=603 -->
![实盘图表 · 原书第 184 页](assets/p184_img153.png)

<!-- block:h3:p184:id=94 -->
### 基于形态 #2 的波段交易：趋势形态
<!-- en: Swing trades based on Setup #2: Trend setup -->

<!-- block:image:p184:id=95:w=1012:h=602 -->
![实盘图表 · 原书第 184 页](assets/p184_img154.png)

<!-- block:image:p185:id=96:w=979:h=601 -->
![实盘图表 · 原书第 185 页](assets/p185_img155.png)

<!-- block:h3:p185:id=97 -->
### 基于形态 #3 的波段交易：强势价格拒绝形态
<!-- en: Swing trades based on Setup #3: Rejection setup -->

<!-- block:image:p185:id=98:w=979:h=603 -->
![实盘图表 · 原书第 185 页](assets/p185_img156.png)

<!-- block:image:p186:id=99:w=984:h=603 -->
![实盘图表 · 原书第 186 页](assets/p186_img157.png)
