---
book_id: "01-volume-profile"
chapter_id: "ch-11-backtesting-getting-started"
chapter_index: 11
title_cn: "回测与实盘起步"
title_en: "Backtesting & getting started"
start_page: 138
end_page: 142
image_count: 1
summary_cn: "本章主要讲解在完成策略、资金管理、仓位管理与交易心理学习之后，如何科学高效地回测新交易思路并逐步落地实盘。作者提出了兼顾严谨性与效率的“五阶段”实操框架，在本节重点阐述了前三阶段：从1–2小时内快速验伪的“粗略回测”，到纳入共振信号、例外规则及多市场验证的“精细回测”，再到摒弃模拟盘、直接以10%–20%微仓真金白银上手的“微仓实盘交易”。"
takeaways_cn:
  - "用极简规则做快速粗测：测试新思路时先忽略宏观消息、确认信号与共振（多重信号叠加），直接用固定盈亏比（RRR）= 1 花 1–2 小时检验核心逻辑是否成立。"
  - "精细回测并非实盘盈利的绝对保证：即便在精细回测中胜率超过 70% 的系统也可能在实盘失效，因此需要结合多市场、多参数与真实交易规则反复打磨。"
  - "保留所有历史回测档案：即使暂时未通过精细回测的策略也应存档，未来结合新的盘面认知可能找到升级与优化的突破口。"
  - "用微仓实盘替代模拟盘：不要把时间浪费在毫无心理压力的模拟账户上，应选择点差与佣金合理的经纪商，用常规仓位的 10%–20%（如常规 1 手改用 0.1–0.2 手）进行真实资金验证。"
---

# 11. 回测与实盘起步
###### Backtesting & getting started · 原书第 138–142 页

> [!SUMMARY] 本章导读
> 本章主要讲解在完成策略、资金管理、仓位管理与交易心理学习之后，如何科学高效地回测新交易思路并逐步落地实盘。作者提出了兼顾严谨性与效率的“五阶段”实操框架，在本节重点阐述了前三阶段：从1–2小时内快速验伪的“粗略回测”，到纳入共振信号、例外规则及多市场验证的“精细回测”，再到摒弃模拟盘、直接以10%–20%微仓真金白银上手的“微仓实盘交易”。
>
> - 用极简规则做快速粗测：测试新思路时先忽略宏观消息、确认信号与共振（多重信号叠加），直接用固定盈亏比（RRR）= 1 花 1–2 小时检验核心逻辑是否成立。
> - 精细回测并非实盘盈利的绝对保证：即便在精细回测中胜率超过 70% 的系统也可能在实盘失效，因此需要结合多市场、多参数与真实交易规则反复打磨。
> - 保留所有历史回测档案：即使暂时未通过精细回测的策略也应存档，未来结合新的盘面认知可能找到升级与优化的突破口。
> - 用微仓实盘替代模拟盘：不要把时间浪费在毫无心理压力的模拟账户上，应选择点差与佣金合理的经纪商，用常规仓位的 10%–20%（如常规 1 手改用 0.1–0.2 手）进行真实资金验证。

<!-- block:p:p138:id=0 -->
既然我已经讲完了交易策略、资金管理、仓位管理以及交易心理，现在是时候向你展示如何回测你中意的策略，以及如何正式起步了。

> *EN:* Since I have already talked about the strategies, money management, position management and psychology, I think it is now time I showed you how to backtest the strategy that you like and how to get started.

<!-- block:p:p138:id=1 -->
下面是我回测新交易思路并将其投入实战的方法。首先，我想说明的是，做这件事的方法有很多。有些人在做回测时极其详尽严谨，分析方法也非常透彻。他们往往要花很长时间才会将新思路应用到实际交易中，但一旦上手，他们手里就已经握有非常精准的统计数据和大量的回测交易样本。而有些人则恰恰相反，他们只看几个图例就直接开始用新方法做交易了。重申一次——这件事没有唯一正确的做法，每种方式都各有优劣。

> *EN:* Here is my way of backtesting new trading ideas and implementing them in my trading. At first, I would like to say that there are many ways how to approach this. Some people do their backtesting very thoroughly and they are very analytical in their approach. It takes them very long before they implement new ideas in their trading but when they do they have very accurate statistics and a heap of backtested trades. Some people are the exact opposite. They just look at few examples and start trading their new method straight away. Again – there is no one right way how to do this and every way has its pros and cons.

<!-- block:p:p138:id=2 -->
我天性上更倾向于做相当详尽的回测。但遗憾的是，过于追求详尽也有一些弊端。最主要的弊端在于，回测并落地新思路会耗费大量时间。你做得越细致，耗费的时间就越多；而耗时越久，你能回测的交易思路就越少。正因如此，我摸索出了一套既足够严谨，又高效实用的方法。它共分为 5 个阶段

> *EN:* I am naturally more inclined to be quite thorough in my backtesting. Unfortunately, there are some disadvantages when you are too thorough. The most significant disadvantage is that backtesting and implementing new ideas takes a lot of time. The more thorough you are the more time it takes and the more time it takes the less trading ideas you can backtest. Because of this, I found a method that is quite thorough, but also fast and practical. It consists of 5 phases

<!-- block:h2:p138:id=3 -->
## 第 1 阶段：粗略回测
<!-- en: Phase 1: Rough backtest -->

<!-- block:p:p138:id=4 -->
当你有了一个新的交易思路时，你应该尽快弄清楚它究竟有没有价值。你肯定不希望花上好几天做回测，结果却发现这个点子完全行不通。因此，第一轮粗略回测要尽可能简单快捷——例如，直接采用盈亏比（RRR）= 1、忽略宏观消息面、不等待任何确认信号、不强求额外的共振（多重信号叠加），并暂时忽略平时会影响你交易决策的各类因素。你的目标是在大约 1–2 小时内摸清这个思路是否值得深入研究，还是说它根本没有出路，继续钻研下去纯属浪费时间。如果这一阶段的表现颇有前景，你就可以进入第 2 阶段；如果不行，那就对它做些调整（回测过程中脑海里闪现的改进想法），再重新做一次粗略回测。要是你发现这个点子实在毫无价值，直接放弃即可。

> *EN:* When you have a new trading idea you should know as soon as possible if it is worth something or not. You don't want to spend days of backtesting just to find out that this particular idea leads nowhere. For that reason you want to make the first rough backtest as simple and quick as possible - for example, use RRR = 1, ignore the macro news, don't look for any confirmation, don't require any more confluences and neglect all sorts of things that would otherwise influence your trading. You want to know roughly in 1-2 hours if this idea is worthy of any further research or if it leads nowhere and it would be a waste of time to look into it any longer. If this phase looks promising you can move into phase 2. If not, then make some changes (changes that come to your mind when backtesting) to it and try the rough backtest again. If you see that this idea is no good at all, just let it go.

<!-- block:h2:p139:id=5 -->
## 第 2 阶段：精细回测
<!-- en: Phase 2: Thorough backtest -->

<!-- block:p:p139:id=6 -->
现在你已经完成了一轮非常粗略的回测，证明对这个思路投入精力做深入分析与回测不会是白费功夫。在这一阶段，你需要更加严谨精确，把交易中涉及的各类规则、共振信号以及例外情形都纳入考量。你还需要在更多的交易样本和更多不同的市场中对这个思路进行回测，甚至可以测试更多不同的参数设置。

> *EN:* Now you have some very rough backtest that says that it won't be a complete waste of time to do a thorough analysis and backtesting. In this phase, you want to be much more precise and take into account all sorts of rules, confluences, and exceptions that occur in your trading. You also want to backtest this idea on more trades and at more different markets, possibly with more different settings.

<!-- block:p:p139:id=7 -->
这一阶段完全取决于你的个人偏好，以及你愿意把它做到多么精细（和耗时）。但你必须清醒地认识到，这终究只是回测。无论你多么努力、花多少时间，它都永远无法等同于真实交易。哪怕是再详尽的回测，也无法向你百分之百地证明你的新方法在实战中究竟能否盈利。

> *EN:* This phase it about your preferences and how much elaborate (and time-consuming) you want to make it. You need to realize though that it is only a backtest. It will never be like a real trading no matter how much you try and how much time it takes. Even a thorough backtest won’t show you for sure whether your new method will be profitable or not.

<!-- block:p:p139:id=8 -->
你必须接受这个事实。我曾经有好几套交易系统，在精细回测中胜率超过 70%，但一拿到我的真实账户上实盘交易就失败了。你可能会觉得这毫无道理，但这就是事实。我相信你自己也一定有过类似的经历。

> *EN:* You need to accept this. I had several systems that had over 70 % winning in a thorough backtest and then failed when I traded them on my real account. You may say that it makes no sense but it is the truth. I am sure you have your own, similar experience.

<!-- block:p:p139:id=9 -->
如果你的新策略在精细回测后看起来具备盈利能力，就可以进入第 3 阶段；如果不行，我建议你好好思考一下这套策略并做些修改。千万别直接扔掉！它既然通过了粗略回测，只要稍加调整，它就依然有跑通的希望。在完成这些调整后，带着修改后的规则重新做一遍精细回测。如果还是失败，那就再多试几次。只有在那之后仍无效，我才建议你放弃这套策略。此外，我也建议你保留所有过往的回测记录，哪怕是表现不佳的那些。未来某天你可能会灵光一现，想到该如何去升级或调整它们。

> *EN:* If your new strategy seems profitable after a thorough backtest you can move into Phase 3. If not I suggest you think about your strategy and make some changes. Don't discard it! It passed through a rough backtest, there is still hope it could work if you make some adjustments. After you made these adjustments, repeat the thorough backtest again with these adjustments. If it fails again, give it a few more tries. Only after that, I suggest you leave this strategy be. I also suggest you keep your old backtests, even the ones that didn't go well. You may have a great idea on how to upgrade/adjust them in the future.

<!-- block:h2:p139:id=10 -->
## 第 3 阶段：微仓实盘交易
<!-- en: Phase 3: Micro trading -->

<!-- block:p:p139:id=11 -->
我敢打赌，对很多人来说，第 3 阶段会是模拟盘交易。但模拟账户和真实账户交易完全是两码事。不要把时间浪费在模拟盘交易上！我建议你找一家允许交易极小仓位（迷你手、微型手）且点差和手续费都比较合理的经纪商。

> *EN:* I bet phase 3 would be for a lot of people, demo trading. Trading a demo and a real account are two quite different things. Don't waste your time on trading a demo! I suggest you find a broker that allows you to trade very small positions (mini, micro lots) with good spreads/commissions.

<!-- block:p:p139:id=12 -->
然后用极小的成交手数去实盘交易你的新策略一段时间。

> *EN:* Then I suggest you trade your new strategy with really small volumes for some time.

<!-- block:p:p140:id=13 -->
我给你的建议是：仓位也不要小到过头。原因在于，如果手数太小，你很可能根本不会把自己的持仓放在心上。你必须感受到些许情绪波动，交易心理机制才能真正发挥作用。例如，你可以使用平时“常规”仓位的 10%–20%。也就是说，如果你平时习惯交易1 手，那么现在就用 0.1–0.2 手。

> *EN:* My tip for you is: don’t do this with too small of size. The reason is that if you do, you probably wouldn’t care at all about your positions. You need to feel little excitement for the psychology to work. You can use for example 10-20 % of your “normal” position size. So, if you normally trade with 1 lot, then use 0.1 – 0.2 lot.

<!-- block:p:p140:id=14 -->
这一阶段至关重要，因为这是你第一次用真金白银去交易你的新策略。

> *EN:* This phase is quite crucial because for the first time you trade your new strategy with real money.

<!-- block:p:p140:id=15 -->
问题在于：什么时候才能进一步迈入第 4 阶段呢？我的建议是不必着急，慢慢来，因为你你要在各种市场环境和行情状况下测试自己的策略。你需要经历顺境盈利期，也要经历连续亏损期。不要因为前 5到 10 笔交易亏损就放弃该策略，也不要因为刚起步就立刻打出一波连续 10 笔盈利而急着进入第 4 阶段。沉住气，观察策略的真实表现。如果你发现它（从长期来看）行不通，那么我建议你做一些调整，退回到第 2 阶段。

> *EN:* The question is: when to move further to phase 4? My advice is to take your time because you want to test your strategy in all sorts of market conditions and situations. You want to experience good trading periods and also series of losses. Don't dump the strategy if the first 510 trades were losses and don't move to phase 4 right after you started and immediately had a winning series of 10 consecutive trades. Take your time and see how the strategy performs. If you see that it fails (in a long run), then I suggest you make some adjustments and return to phase 2.

<!-- block:p:p140:id=16 -->
如果它在长期内被证明能够稳定盈利，那么就可以进入第 4 阶段。

> *EN:* If it proves profitable in a long run, then go to phase 4.

<!-- block:h2:p140:id=17 -->
## 第 4 阶段：半仓交易
<!-- en: Phase 4: Half positions -->

<!-- block:p:p140:id=18 -->
在这个阶段，你已经确认自己拥有一套能够盈利的成熟策略。不要再做任何改动，只需专注于高质量地执行每一笔交易。使用你“正常”仓位规模的大约 50% 来进行交易。原因在于这套策略对你而言依然很新，而且这是你第一次动用相当规模的仓位去实盘操作。此时心理因素的影响会强烈得多，你同时还需要刻意练习出色的交易执行力。在这个过程中仍然可能出现一些小失误（源于心理波动或不良的交易执行）。在进入第 5 阶段之前，你必须彻底消除这些问题。

> *EN:* In this phase, you already know that you have a good profitable strategy. Don't make any changes and only concentrate on good execution of your trades. Trade with roughly 50 % of your "normal" volume size. The reason is that the strategy is still new and now is the first time you trade it with adequate volumes. Psychological factors are much stronger and you also need to practice good trade execution. There still can be some little mistakes made (due to psychological factors or bad execution of the trades). Before moving to Phase 5 you need to eliminate them.

<!-- block:p:p140:id=19 -->
在这个阶段，你应当详细记录并追踪交易结果。你希望这些实盘表现能够与第 3 阶段的结果相媲美。

> *EN:* In this phase, you should keep a detailed track of results. You want them to be comparable to the results of Phase 3.

<!-- block:p:p140:id=20 -->
只有在满足以下 3 个条件之后，才能进入第 5 阶段：

> *EN:* Move to phase 5 only after these 3 conditions are met:

<!-- block:p:p140:id=21 -->
1. 你使用该策略实盘交易的时间足够长，且取得了与第 3 阶段相近的交易结果。

> *EN:* 1. You traded using this strategy long enough and with similar results as in phase 3.

<!-- block:p:p140:id=22 -->
2. 你的执行毫无瑕疵（已经消除了干扰交易的心理因素，在交易执行层面连最微小的错误都不会再犯）。

> *EN:* 2. You trade it flawlessly (you eliminated psychological factors that messed up the trades and you don't make even the smallest mistakes in trade execution).

<!-- block:p:p140:id=23 -->
3. 你通过这套策略已经积累了足够的盈利，从而在心理上能够承受全仓交易下的连续亏损。

> *EN:* 3. You made enough money with it that you can psychologically withstand a series of losses with full trading volumes.

<!-- block:h2:p141:id=24 -->
## 第 5 阶段：全仓交易
<!-- en: Phase 5: full positions -->

<!-- block:p:p141:id=25 -->
现在训练结束了，是时候上场实战了！第 5 阶段不再是“测试”阶段。在这里，你将使用常规的正常交易仓位规模。通常情况下，当你刚进入这一阶段时，往往一上来就会遭遇几笔亏损（当头浇下一盆冷水）。但你对此应当有所准备，一旦出现这种情况，你依然应当坚持用全仓规模继续交易。我称之为“烈火试炼”。根据我的经验，只有当你熬过这一关——也就是你第一次（在全仓规模下）遭遇真正的连续亏损——你才算真正准备就绪。扛过连续亏损是整个进阶过程中最艰难的环节之一。

> *EN:* Now the training is over and it is time to fight! Phase 5 is no longer a "testing" phase. Here you use my normal trading position size. It happens quite often that when you start this phase you get few losses right in the beginning (cold shower). You should be prepared for it though and if it happens you should continue trading with full position sizes. I call it a trial by fire. My experience is that only if you make it through this – your first real series of losses (with full position sizes) you are really ready. Withstanding a series of losses is one of the hardest parts of this whole process.

<!-- block:p:p141:id=26 -->
你需要不断提醒自己——你的策略已经通过了第 1 至第 4 阶段的考验，你的策略是经得起验证的，如果出现几笔亏损，很可能只是策略暂时进入了不利周期。每套策略都会时不时遇到这种低谷期。只有当你的策略在长期内持续亏损时，才应该退回到第 4 阶段，如果还是不见效，再退回到第 2 或第 3 阶段。不要直接抛弃它，只需做些微调，让它重新恢复盈利能力即可。

> *EN:* You need to remind yourself – your strategy made it through phases 1-4, your strategy is good and if you took few losses the strategy is probably having only a bad time. Every strategy has it from time to time. Only if your strategy is losing in the long-term you should go back to phase 4 and if it doesn't help, move to phase 2 or 3. Don't dump it, just make some adjustments and make it profitable again.

<!-- block:p:p141:id=27 -->
总结这五个阶段：

> *EN:* To sum these five phases up:

<!-- block:li:p141:id=28 -->
- 一开始不要浪费太多时间，先做一次非常粗略且快速的回测即可。
  > *EN:* Don’t waste too much time and do only a very rough and fast backtest in the beginning.

<!-- block:li:p141:id=29 -->
- 只有当你看到新想法确实颇具潜力时，才去进行全面彻底的回测。
  > *EN:* Do a thorough backtest only after you see that your new idea looks promising.

<!-- block:li:p141:id=30 -->
- 完成回测之后，直接用真实账户去交易你的策略构想。
  > *EN:* After you have done your backtest, go straight to trading your idea on a real account.

<!-- block:li:p141:id=31 -->
- 分三步逐步放大你的交易仓位。
  > *EN:* Increase your position size in three steps.

<!-- block:h2:p141:id=32 -->
## 交易日志
<!-- en: Trading journal -->

<!-- block:p:p141:id=33 -->
你需要一份交易日志来完整追踪每一笔交易，积累扎实的统计数据，并在艰难时期支撑你渡过难关，或者帮助你不断打磨改进策略。

> *EN:* You need a trading journal in order to keep a good track of your trades, to have a solid statistics and to help you through tough times or with improving the strategy.

<!-- block:p:p141:id=34 -->
准备一份适合自己的交易日志。如果你属于分析型交易者，收集并分析海量各类数据有助于你提升交易水平——那就尽管把日志做得很详尽复杂！如果你不喜欢处理大量数据，更倾向于保持简洁——完全没问题。只要确保把复盘过往交易、从中汲取经验并实现进步所需的全部核心要素都记录下来就可以了。

> *EN:* Have a journal that suits you. If you are an analytical type and collecting and analyzing vast amounts of all kinds of data helps you improve your trading – go ahead and make it complex! If you don't like working with a lot of data and prefer keeping it simple – no problem. Just make sure that you write down all the essentials that you need to review your past trades well enough for you to learn and improve.

<!-- block:p:p141:id=35 -->
你的交易日志至少应包含：日期、交易品种（代码）、关键价位数值、盈亏结果以及关于该笔交易的备注信息。我认为在备注栏中记录自己犯下的任何错误（如违背交易规则等）以及做得好的地方非常重要。此外，对交易图表进行截图并在事后复盘也非常有用。

> *EN:* Your journal should contain at least: date, instrument (symbol), level value, profit/loss and notes about the trade. I think it is important to write down any mistakes you did (breaking rules,…) and also what you did well in the notes section. Extremely useful is also taking screenshots of your trades and reviewing them later.

<!-- block:p:p142:id=36 -->
记住——你收集的数据越详尽，后续进行回测、策略优化、测试新构想或排查需要修复的问题时就会越轻松。

> *EN:* Remember – the more detailed data you collect, the easier it will be for you to backtest, optimize, test new ideas or find any problems that need fixing.

<!-- block:p:p142:id=37 -->
例如，你的交易日志可以采用下面这样的格式：

> *EN:* Your trading journal can look for example like this:

<!-- block:image:p142:id=38:w=830:h=209 -->
![实盘图表 · 原书第 142 页](assets/p142_img106.png)
