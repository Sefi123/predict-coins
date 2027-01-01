# Build a coin ranker, not an oracle

The evidence supports a "calculated" crypto prediction product, but a narrower one than "which coin will really go up". The factors that hold up out of sample are much better at predicting which coins will **outperform other coins over one to four weeks** than at predicting whether any single coin rises tomorrow. The best-supported inputs are trend and momentum composites built from price-to-moving-average ratios, RSI, stochastic and CCI, which behave as momentum signals rather than "overbought" warnings ([PR: Fieberg et al., JFQA 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)). Next come network-adoption valuation ratios ([PR review: Borri, Liu, Tsyvinski & Wu 2026](https://arxiv.org/html/2510.14435v4)), liquidity tier, and scheduled supply shocks such as token unlocks and exchange-listing announcements. Derivatives data mostly measures crash risk and expected volatility, not direction. One rigorous 2023–2026 out-of-sample test found that funding, open interest and long/short ratios added nothing to 24-hour BTC direction, with best accuracy **at or below 51.4%** ([WP: arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)). Honest daily directional accuracy is about **52–55%**, rising to the high 50s only on the most confident tenth of calls ([PR: Jaquart, Köpke & Weinhardt 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)). Many popular "reasons" are folklore or failed outright in 2026: RSI above 70, golden crosses, max pain, CME gaps, the halving cycle, the global-M2 lag and whale alerts. That year, global M2 hit records while BTC fell by more than half ([IND: BIT Knowledge Hub](https://www.bit.com/knowledge-hub/global-m2-decoupling)). News matters, but much of the move often comes before the headline. The live news module should therefore re-score features and risk flags within about a minute rather than forecast from headlines. Licensing, not price, is the binding data constraint, because most cheap data tiers are personal-use only. The recommended v1 has five parts: a weekly cross-sectional ranker, a BTC/ETH daily model that may say "no call", a risk-and-event overlay, strict point-in-time walk-forward validation, and reasons generated from model attributions with an evidence label on every line. This is requirements research, not investment advice.

*Research date: 30 December 2026. This report draws on seven research notes covering chart factors, derivatives and flows, on-chain and tokenomics, news and sentiment, macro and regulation, modelling and validation, and the live news pipeline.*

**How to read the labels.** Each citation carries an evidence label inside its link. The verdict column in the factor scorecard grades whether a factor predicts **price direction**, which is the user's question. A factor can be well documented and still fail that test.

| Evidence label | Meaning |
|---|---|
| **PR** | Peer-reviewed journal or refereed conference (includes review articles) |
| **CB** | Central bank, IMF or BIS staff research |
| **WP** | Working paper, preprint, dissertation or thesis (not peer reviewed) |
| **IND** | Industry or vendor research (possible commercial bias) |
| **PRAC** | Practitioner commentary, blog or news report |
| **DOC** | Official documentation, pricing page, filing, statute or regulator text |

| Verdict | Meaning |
|---|---|
| **Supported** | Peer-reviewed evidence of return predictability with out-of-sample or multi-sample confirmation |
| **Partial** | One study, working-paper level, or abstract-only; promising but must be replicated in-house |
| **Risk/vol** | Predicts volatility, crashes or liquidity, not direction |
| **Weak** | Mixed, null or very small effects |
| **Unsupported** | Practitioner belief with no rigorous test found, or contradicted by tests |

## Only trend, adoption and supply-shock factors survive rigorous testing

The research notes cover more than fifty candidate factors. Most fail at least one of three tests: they have no out-of-sample evidence, they predict volatility rather than direction, or their evidence comes only from samples that end before the 2024 spot-ETF era. The subsections below go through each family. The section ends with a scorecard for the user to review line by line.

### Chart signals work as momentum, not as "overbought" warnings

For product design, the most important finding is that the classic oscillators point the opposite way from retail folklore. The largest peer-reviewed test covered 3,244 coins from April 2015 to May 2022, rebalanced weekly. Coins with high RSI readings outperformed low-RSI coins by **3.52% a week** (t = 5.41). Stochastic %K (+3.96%, t = 5.73) and CCI (+3.80%, t = 5.03) showed similar spreads ([PR: Fieberg et al., JFQA 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)). The same paper finds that coins trading well above their 20-day moving average outperformed (the 20-day SMA-to-price spread was −3.13% a week, t = −3.80). The 5- and 50-day versions were also significant. The 3-, 100- and 200-day versions were not, and the 200-day had a t-statistic of just 0.05 ([PR: Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)). A product rule such as "RSI above 70, predict down" or "golden cross, predict up" therefore contradicts the best evidence.

Ratio features also hold up for Bitcoin on its own. Price-to-moving-average ratios forecast daily BTC returns both in and out of sample ([PR: Detzel et al., Financial Management 2021](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html)). One study tested 7,846 technical rules and 59 fundamental factors on 12 coins, applying the Hansen SPA and Lucky Factors corrections for data-snooping. Only the **short-term log moving-average ratio** and a hashrate index showed genuine profitability both in and out of sample ([PR: Wei, Kyriakou, Sermpinis & Stasinakis, IJFE 2024](https://eprints.gla.ac.uk/302711/1/302711.pdf)).

Combining signals beats picking one. Fieberg et al. merged 28 technical signals into a single trend factor (CTREND) using an elastic-net forecast combination. It earned **3.87% a week** long-short, and 2.35–2.90% a week after 30–40 bp costs. Restricted to the 100 largest coins, it still earned 1.90–2.45% a week, with abnormal returns lasting up to four weeks. It also makes the standard momentum factor insignificant ([PR: Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)).

Plain momentum tells the same story at the right horizon. Over 2014–2018, one- to four-week past returns earned 2.5–4.1% a week long-short, while momentum measured over eight weeks or longer was insignificant. The effect sat in larger coins: 4.2% a week above median size against an insignificant 0.6% below ([PR: Liu, Tsyvinski & Wu, J. Finance 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)). Momentum reverses after about a month, driven by past losers ([PR: Dobrynskaya, J. Alternative Investments 2023](https://publications.hse.ru/en/articles/811744977)). At one day, illiquid coins mean-revert while the largest coins show daily momentum ([PR: Bianchi & Babiak, IRFA 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)). **The sign of a feature must therefore depend on horizon and liquidity tier**; it cannot be hard-coded.

The caveats are real:

- Grobys and Sapkota found no strong time-series momentum in 143 coins over 2014–2018 ([PR: Economics Letters 2019](https://ideas.repec.org/a/eee/ecolet/v180y2019icp6-10.html)).
- A 2025 follow-up found momentum returns after July 2020 negative and insignificant ([PR: Springer 2025, search snippet only](https://link.springer.com/article/10.1007/s11408-025-00474-9)).
- One working paper finds cross-sectional momentum weak under realistic implementation, even though time-series momentum is strong ([WP: Han, Kang & Ryu](https://acfr.aut.ac.nz/__data/assets/pdf_file/0009/918729/Time_Series_and_Cross_Sectional_Momentum_in_the_Cryptocurrency_Market_with_IA.pdf)).

Against that, a 2026 Annual Review survey reports the two-week momentum factor still earning **+2.1% a week (t = 3.70) after 2020** ([PR review: Borri et al. 2026](https://arxiv.org/html/2510.14435v4)). A test of nearly 15,000 rules on BTC, LTC, XRP and ETH found predictability that survived corrections for multiple testing ([PR: Hudson & Urquhart, Annals of OR 2021](https://ideas.repec.org/a/spr/annopr/v297y2021i1d10.1007_s10479-019-03357-1.html)). A secondary summary claims that study found no out-of-sample predictability for Bitcoin itself; this could not be checked. Most samples end between 2018 and 2022, and no peer-reviewed study in the notes covers momentum after the 2024 ETF launch. **Every effect must be re-estimated on 2023–2026 data before it is trusted.**

The rest of the chart toolkit is weak or untested:

- **Volume indicators** were mostly insignificant across coins. Chaikin money flow, for example, earned +1.12% a week (t = 1.68) ([PR: Fieberg et al. 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)).
- **OBV divergences, multi-timeframe "confirmation" and named chart patterns** have no modern crypto evidence. The only pattern study uses Mt.Gox trades from 2011–2013 ([PR: Rink, Financial Innovation 2025](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)).
- **Simple crossover rules** (EMA crossover, MACD plus ADX) trailed buy-and-hold on BTC out of sample in 2024 ([WP: arXiv 2511.00665](https://arxiv.org/html/2511.00665v1)).
- **Order-flow imbalance, spread and taker flow** predict returns, but only over seconds ([WP: Bieganowski & Ślepaczuk 2026](https://arxiv.org/html/2602.00776v1)). Fifteen-minute reversal appears in 90% of 183 Binance pairs, yet the gross edge peaks near **1.3 bp per trade against a 5 bp round-trip cost** ([WP: Kitron & Wengrowicz 2026](https://arxiv.org/pdf/2608.21888)).
- **Bitcoin dominance and altcoin-season indices** describe the current regime and have no out-of-sample test. Providers even disagree on dominance by almost three points on the same day (57.21%, 59.36% and 60.00%) ([PRAC: CoinGecko and comparison sources](https://www.coingecko.com/en/charts/bitcoin-dominance)).

Volume figures themselves are suspect outside regulated venues. Wash trading averaged **over 70% of reported volume** on unregulated exchanges ([PR: Cong, Li, Tang & Yang, Management Science 2023](https://nber.org/papers/w30783)). Small-cap volume spikes therefore belong in a manipulation-risk flag, not a bullish signal.

### Derivatives data measures fragility better than direction

The most rigorous recent test is blunt. A working paper forecast the sign of 24-hour BTC returns with 25 features and 20 learners, on a 2023–2026 out-of-sample period frozen before testing. Adding funding rates, open-interest changes, long/short ratios and taker ratios gave **no significant improvement in any of 10 model-period tests**. Best out-of-sample accuracy was at or below 51.4%. The modest AUC of 0.54–0.56 at one- and four-hour horizons came from short-term reversal, not from positioning ([WP: arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)).

**Funding.** Funding is the periodic payment between longs and shorts that keeps a perpetual near spot ([WP: He, Manela, Ross & von Wachter](https://arxiv.org/abs/2212.06888)). The only directional effect found is one-sided. On Binance BTCUSDT from 2019 to 2026, funding in the bottom decile of its prior 180 days was followed by an average **+0.506% 24-hour return**. Top-decile funding showed no comparable effect ([WP-grade: Memon et al., AIJMR 2026, a multidisciplinary journal of uncertain quality](https://www.aijmr.com/research-paper.php?id=1493)). Across 30 Binance perpetuals, the most negatively funded contracts did not underperform ([WP: Liu, SSRN 7736138](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7736138)).

**Carry and basis.** The stronger evidence concerns crash risk. Futures carry averages more than 10% a year and reaches about 60%. **High carry predicts future crashes and liquidations.** It is driven by trend-chasing small investors and scarce arbitrage capital ([CB: Schmeling, Schrimpf & Todorov, BIS WP 1087](https://www.bis.org/publ/work1087.htm)). Log-basis also works across coins: among 170 perpetual-futures predictors, a two-factor model of log-basis plus a price-volume factor explains all 63 significant strategies ([WP: Cao et al., SSRN 6365329](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6365329)).

**Open interest and liquidations.** Open interest measures leverage, not direction. Going into 10 October 2025, open interest was near a record and longs were crowded. A 100% US tariff threat on China then triggered **more than $19 billion of liquidations** in 24 hours, and total perpetual open interest fell from $217 billion to $123 billion ([IND: CoinDesk Research citing CoinGlass](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto)). The tools built on these data have known weaknesses:

- Vendor totals for that event differ widely.
- Binance's liquidation stream pushes only the largest liquidation per symbol per second, so raw feeds undercount ([DOC: Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/websocket-market-streams/All-Market-Liquidation-Order-Streams)).
- A study of seven BTC-perp cascades found no early-warning signal that worked across all of them ([WP: arXiv 2607.27070](https://arxiv.org/html/2607.27070v1)).
- Liquidation heatmaps are model estimates with no independent validation ([WP: Zenodo, not peer reviewed](https://zenodo.org/records/19132841/files/main.pdf)).
- CryptoQuant's own analysts call its Estimated Leverage Ratio "a bit misleading" ([IND: CryptoQuant](https://cryptoquant.com/insights/quicktake/61f550138fadee069e9f4f25-Why-the-Estimated-Leverage-Ratio-is-a-bit-misleading)).
- The popular rule "rising open interest plus rising price means a strong trend" has no supporting study in the notes.

**Options.** Options data forecasts volatility better than direction. On tick-level Deribit data, implied-volatility slopes "lack the predictive capability for returns" but do forecast weekly realized volatility ([PR: Operations Research Letters 2024](https://www.sciencedirect.com/science/article/abs/pii/S0167637724000713)). One dissertation finds that the 25-delta risk reversal predicts daily BTC returns at the 1% level over 2021–2025, but only its abstract was read ([WP: SMU dissertation](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll)). Max pain failed visibly on 25 December 2026. Max pain for the ~$10.6 billion expiry was $60,000, but it settled near $49,697 ([PRAC: DEV/perptool](https://dev.to/perptool/why-bitcoins-60000-max-pain-for-the-106b-dec-25-expiry-is-a-math-illusion-python-deribit-5fam)). Bitfinex called max pain "a distraction" ([PRAC: Yahoo Finance](https://finance.yahoo.com/markets/options/articles/bitcoin-faces-record-10-6b-163215964.html)). New CME gaps no longer form, because CME crypto futures moved to 24/7 trading on 29 May 2026 ([DOC: CME Group](https://www.cmegroup.com/media-room/press-releases/2026/6/01/cme-group-announceslaunchof247cryptocurrencyfuturesandoptionstra)).

### Fund flows mostly follow price rather than lead it

**ETF flows.** ETF flows have a robust same-day link to BTC returns: about **+53 bp per $100 million** of net inflow, with a 10-day cumulative impact roughly double that ([WP: Lim, SSRN 6592830](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830)). A GitHub version under the same author's name reports +0.41% and no reversal ([WP: GitHub](https://github.com/boonchuan/btc-etf-price-impact)). However, flows follow price more than they lead it. They correlate 0.54 with the prior five-day BTC move and only 0.03 with the next five sessions ([IND: DWF Labs via BigGo](https://finance.biggo.com/news/0a251ec3-8a07-49e6-ac84-7a7a8f25aade)). A cointegration study finds a long-run elasticity of about 1.3 between BTC price and ETF assets, but significant only at 10% and with no causality test ([PR: Guliyev & Ahmadova, Ledger 2025](https://ledgerjournal.org/ojs/ledger/article/download/393/333)).

2026 shows why flows should not be read as a forward signal. US spot BTC ETFs logged their **first annual net outflow, −$7.45 billion through 24 December** ([PRAC: Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/us-spot-bitcoin-etfs-head-162950203.html); [PRAC: CoinReporter](https://www.coinreporter.io/2026/12/us-spot-bitcoin-etfs-first-annual-outflow-7-45-billion/)). ETH ETFs lost $1.74 billion ([PRAC: CoinOtag](https://en.coinotag.com/ethereum-eth-spot-etfs-2026-net-redemptions-1-74b)). Meanwhile, new SOL and XRP funds took net inflows, with XRP funds at $1.76 billion cumulative ([PRAC: KuCoin News](https://www.kucoin.com/news/flash/xrp-and-solana-lead-2026-altcoin-etf-inflows-as-zcash-and-hyperliquid-gain-ground)). That is a coin-specific demand signal, but no study has tested it yet.

**Corporate treasuries.** Corporate buying depends on the issuer's premium over its BTC holdings (mNAV). Strategy limits common-stock issuance below 2.5x mNAV ([DOC: Strategy 8-K, Aug 2025](https://www.sec.gov/Archives/edgar/data/1050446/000095017025109566/mstr-20250818.htm)), and it reported no BTC purchases in the week of 21–27 December 2026 ([DOC: Strategy 8-K, 28 Dec 2026](https://www.sec.gov/Archives/edgar/data/0001050446/000119312526509243/mstr-20261228.htm)). Other treasury firms split: some sold, and Metaplanet dropped its 100,000-BTC target ([PRAC: Cointelegraph](https://cointelegraph.com/news/bitcoin-treasury-firms-split-strategy-market-downturn)).

**Stablecoins.** Stablecoin supply is often cited as "dry powder", but the causality runs the other way. BTC and ETH returns Granger-cause stablecoin growth, and supply shocks explain **under 1.5%** of 10-day return variance ([PR, lesser-known journal: Kauser & Haseen 2026](https://saudijournals.com/articles/13289/)). One working paper does find that **USDT net inflows to exchanges** positively predict BTC and ETH returns at one- to six-hour intervals ([WP: Chi, Chu & Hao, arXiv 2411.06327](https://arxiv.org/abs/2411.06327)). Total supply fell about 6.7% in the year to 1 December 2026 ([PRAC: CoinPerps](https://www.coinperps.com/learn/stablecoin-statistics)) even as transfer volume rose 62% ([PRAC: Crypto Briefing](https://cryptobriefing.com/stablecoin-transfer-volume-rises-supply-falls-2026/)). Supply and usage should therefore be separate features.

### On-chain: adoption ratios beat the vendor cycle indicators

**Network adoption.** The best-evidenced on-chain family is user adoption, not the cycle indicators most dashboards headline. Crypto returns load on network factors such as user adoption rather than on production costs ([PR: Liu & Tsyvinski, RFS 2021](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html)). New-user growth explains about 8% of return variation, and over 10% for the largest coins. Prices react to weekly adoption data with no drift after release ([PR review: Borri et al. 2026](https://arxiv.org/html/2510.14435v4)).

A weekly long-short on the price-to-new-address ratio is reported at −3.5% a week (t = −3.50) over 2014–2025 and −2.3% (t = −2.32) after 2020. In other words, coins that are cheap relative to their new users outperform. The table's sort convention must be checked before implementation ([PR review: Borri et al. 2026](https://arxiv.org/html/2510.14435v4)). A separate peer-reviewed paper confirms strong value and adoption premia, and significant segmentation across token categories ([PR: Cong, Karolyi, Tang & Zhao, Management Science](https://pubsonline.informs.org/doi/10.1287/mnsc.2024.05875)).

Because adoption data is priced quickly, the edge comes from **ranking coins**, not from trading the release. Address counts can be gamed on low-fee chains, so entity-adjusted counts are preferable.

**Valuation metrics (MVRV, NUPL, SOPR).** This family is well defined ([DOC: Glassnode MVRV Z-Score](https://docs.glassnode.com/further-information/metric-guides/mvrv/mvrv-z-score); [DOC: CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)). One peer-reviewed study found the realized-value and unrealized-value features most predictive for next-day BTC direction, though its effect sizes were not retrieved ([PR: Dubey & Enke, Machine Learning with Applications 2025](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa)). The famous thresholds ("MVRV-Z above 7 marks a top", "Puell above 4") are vendor rules of thumb ([DOC/PRAC: Glassnode Puell Multiple](https://docs.glassnode.com/guides-and-tutorials/metric-guides/coin-issuance/puell-multiple)). Hash ribbons' creator describes its backtest returns as hypothetical ([PRAC: Capriole](https://capriole.com/hash-ribbons-bitcoin-bottoms)). These metrics are native to UTXO and proof-of-work chains; versions for ETH and SOL are vendor approximations.

**Exchange flows.** Flow signals differ by asset. Falling BTC exchange reserves went with higher future returns over 2016–2021 ([WP: Hoang & Baur via Quantpedia](https://quantpedia.com/bitcoin-returns-and-volatility-predicted-by-bitcoin-exchange-reserves/)). At intraday horizons, though, BTC net inflows mostly had no predictive power, while ETH inflows predicted lower ETH returns ([WP: Chi, Chu & Hao](https://arxiv.org/abs/2411.06327)).

**Whales and smart money.** Whale-deposit alerts explain almost nothing: R² of 0.0017–0.0537 ([IND: Presto Research](https://www.okx.com/en-us/learn/prestoresearch-datafocus01092025)). No study in the notes supports following labelled "smart money" wallets.

**Fundamentals and developer activity.** TVL, fees and protocol revenue are easy to obtain, but no study in the notes shows they predict returns. Developer attention has modest support: forks and watches are about six times more price-relevant than commits ([PR: Petryk et al., JMIS, via GMU](https://business.gmu.edu/news/2024-01/cryptocurrencys-surprising-transparency-advantage)).

### Tokenomics and listings give the cleanest coin-specific events

**Token unlocks.** Unlocks are the most explainable coin-specific signal. Keyrock studied more than 16,000 unlock events across 40 tokens ([IND: Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)) and found:

- **About 90% of unlocks created negative price pressure.**
- The pressure usually starts about **30 days before** the unlock and accelerates in the final week.
- **Team unlocks are worst** (Keyrock cites −25%), while ecosystem unlocks are mildly positive (+1.18%).
- Prices stabilise about 14 days after the unlock.

There are caveats. Keyrock is a market maker with an interest in selling hedging products, and it publishes neither its data period nor significance tests. The 90% figure has been called unverified ([PRAC: KuCoin](https://www.kucoin.com/news/flash/token-unlock-mechanics-and-the-90-negative-price-pressure-statistic)).

**Listing announcements.** Exchange-listing announcements produce positive short-run abnormal returns, larger on Coinbase than on Binance ([PR: Li, Luo, Wang & Wei, AFT 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html)). The effect fades within about a week ([IND: RockawayX](https://rockawayx.com/insights/bullish-or-bearish-what-really-happens-when-tokens-list-on-a-cex)). Coin Metrics finds only a brief average bump of about 10%, with 10-day moves mostly following the market ([IND: Coin Metrics](https://coinmetrics.io/?p=3693)). The widely quoted "32.8% first-day return on Coinbase vs 22.7% on Binance" could not be found in the paper's extended abstract, so treat it as unverified. A thesis covering 390 cross-listings finds a run-up before the event that turns negative from day one ([WP/thesis: Erasmus](https://thesis.eur.nl/pub/65625/Laucht_603384_Thesis.pdf)).

No study in the notes covers delistings, burns, buybacks, airdrops or low-float/high-FDV tokens.

### News moves prices within minutes, and often before it is public

**Regulatory news.** News about a coin's legal status moves prices most. A BIS event study ranked the effects ([CB: Auer & Claessens, BIS Quarterly Review 2018](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm)):

- News of bans or securities-law treatment had the largest negative effect.
- AML/CFT news came next.
- News of tailored legal frameworks coincided with gains.
- Vague official warnings had no measurable effect.

The two research notes attribute the paper's "16% in five minutes" example to different events: the 2017 SEC ETF rejection and a 2018 Japanese FSA order. Check the exact event in the paper before quoting it. Recent policy news has been muted. A 2026 review found no price moves tied to that year's policy events, including the CLARITY Act's failed cloture vote ([PRAC: Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)).

**Expectations versus tone.** What the market expected matters more than whether news sounds good. The March 2025 Strategic Bitcoin Reserve order sent BTC down about 6%, because traders had expected purchases ([PRAC: Cointelegraph](https://cointelegraph.com/news/bitcoin-plunges-trump-strategic-bitcoin-reserve-eo)). Before the January 2024 spot ETF approval there were significant abnormal returns ([WP: RSU proceedings 2026](https://rsucon.rsu.ac.th/files/proceedings/RSUSOC2026/IN26-111.pdf)). After it, BTC fell 6.8% ([PRAC: Cointelegraph](https://cointelegraph.com/news/bitcoin-price-sells-off-after-etf-approval-have-investors-turned-bearish)) or 12–15% ([PRAC: FXStreet](https://fxstreet.com/cryptocurrencies/news/bitcoin-etf-launch-a-turning-point-or-a-teething-stage-202401151200)), depending on the source.

**Hacks.** Hacks hit the affected token hard and early. In DeFi hacks, about **36% of the 24-hour decline (about 27%) happens before the news is common knowledge**, and governance tokens fall hours before the announcement ([CB: NY Fed Staff Report 1153](https://newyorkfed.org/medialibrary/media/research/staff_reports/sr1153.pdf)). A 2026 block-bootstrap study of 31 events found no significant differences in abnormal returns across event categories, and argues earlier tests overstated significance ([WP: arXiv 2602.07046](https://arxiv.org/html/2602.07046v2)).

**Exchange failures.** Exchange insolvency produces a lasting drift rather than a one-day shock. Almost all tokens entered a bearish trend on the FTX event day ([PR: Yousaf & Goodell, FRL 2023](https://ideas.repec.org/a/eee/finlet/v54y2023ics1544612323000788.html)), and contagion spread across exchanges and coins ([PR: Galati, Webb & Webb, FRL 2024](https://cris.unibo.it/retrieve/f3c23657-1227-46c9-82c1-4df49849a1d4/Galati%20et%20al.%202024b_FRL.pdf)).

**Influencers.** Influencer effects are real but narrow. Across 47 Musk tweets, price effects were significant only for Dogecoin, because positive and negative BTC tweets cancelled out ([PR: Ante, TFSC 2023](https://ideas.repec.org/a/eee/tefoso/v186y2023ipas0040162522006333.html)).

**Asymmetry.** Negative events move prices more than positive ones ([WP: arXiv 2602.07046](https://arxiv.org/html/2602.07046v2)).

### Attention predicts; polarity and Fear & Greed mostly do not

**Attention.** Among sentiment measures, attention has the strongest peer-reviewed support. A one-standard-deviation rise in weekly Google searches predicts a **+1.84% BTC return the next week**, and searches for "bitcoin hack" predict lower returns ([PR: Liu & Tsyvinski, NBER w24877 / RFS 2021](https://www.nber.org/system/files/working_papers/w24877/w24877.pdf)). Tweet counts predict next-day volume and volatility, not returns ([WP: University of Reading](https://centaur.reading.ac.uk/80420/1/Twitter.Bitcoin.pdf)).

**Sentiment polarity.** Whether positive or negative tone predicts returns is contested. One peer-reviewed study finds Twitter sentiment Granger-causes returns for the nine largest coins ([PR: JIFMIM 2020](https://core.ac.uk/download/391332344.pdf)). Others find no causal effect ([WP: Kaminski, arXiv 1406.7577](https://www.arxiv.org/pdf/1406.7577v3); [WP: LASSO-VAR, arXiv 2210.00883](https://arxiv.org/pdf/2210.00883)).

**LLM-scored news.** LLM headline scores significantly predicted out-of-sample daily US stock returns, but the edge declined as LLM adoption spread ([WP: Lopez-Lira & Tang](https://arxiv.org/abs/2304.07619)). In crypto, LLM-detected signals from news outlets' and influencers' tweets Granger-cause the top three coins with a lag of at least six hours, with mixed results elsewhere ([WP: Alizadeh et al., arXiv 2411.05577](https://arxiv.org/abs/2411.05577)).

**Fear & Greed Index.** Half of the Crypto Fear & Greed Index is derived from price: volatility is 25% and momentum/volume another 25%. Its survey component is paused. It read **10 ("Extreme Fear") on 30 December 2026** ([DOC: alternative.me](https://alternative.me/crypto/fear-and-greed-index/)). A backtest of every daily reading since 2018 found a forward relationship between −0.08 and +0.30, which could be zero ([PRAC: QuantInsti](https://blog.quantinsti.com/crypto-sentiment-analysis/)). Its contrarian value depends on the market regime ([IND: CryptoQuant](https://cryptoquant.com/insights/quicktake/6b13d09396dd7559820907db)).

### Macro sets the regime, and 2026 broke the popular rules

**Scheduled releases.** Scheduled macro releases reliably move volatility, not direction. Across 41 FOMC statements, BTC's mean absolute return rose from 0.66% to **1.25% in the first hour** after the statement ([PR: Yang & Wang, FRL 2026](https://www.sciencedirect.com/science/article/abs/pii/S1544612326006021)). The initial FOMC move tends to reverse within four hours ([WP: Johansson & Vilhelmsson, SSRN 4478184](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4478184)), and returns in announcement windows centre on zero ([WP: arXiv 2301.10117](https://arxiv.org/pdf/2301.10117)).

**Monetary policy shocks.** Studies of policy shocks disagree even on the sign:

- The NY Fed finds BTC "orthogonal" to monetary and macro news ([CB: Benigno & Rosa, SR 1052](https://www.newyorkfed.org/research/staff_reports/sr1052)).
- A Bundesbank-origin study finds ECB tightening lowers BTC, while US tightening raises demand, mainly from emerging markets ([PR: Karau, JIMF 2023](https://ideas.repec.org/a/eee/jimfin/v137y2023ics0261560623000815.html)).
- The sign of BTC's response to Fed shocks flipped after 2013 ([PR: Pietrzak, Annals of Finance 2023](https://link.springer.com/article/10.1007/s10436-023-00432-3)).

**The global-M2 lag.** The claim that "global M2 leads BTC by about ten weeks" rests on level correlations of 0.86–0.94 between two series that both trend upward. The same-month correlation of their *changes* is about **0.04**. The best lagged correlation of changes peaks near 0.50 at one to two months, and the lag drifts over time. From January 2024 to September 2025, indexed global M2 rose from 104 to 144.9 while BTC fell from 102 to 85. By August 2026, BTC was more than 50% below its high while composite M2 sat near a record ([IND: BIT Knowledge Hub](https://www.bit.com/knowledge-hub/global-m2-decoupling)).

**Rates and real yields.** The Fed raised rates to **4.00–4.25% on 9 December 2026** ([DOC: Federal Reserve](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)). Fidelity reportedly measured a record correlation above 0.6 between BTC and the 10-year real yield, a relationship that was historically near zero or negative ([IND, secondhand: TFTC](https://www.tftc.io/bitcoin-real-treasury-yield-correlation-record-fidelity)). An explanation like "real yields rose, so bearish" can therefore be wrong in the current regime.

**Cross-asset links.** These are regime indicators, not constants. A single crypto factor explains about 80% of crypto price variation ([CB: IMF WP/23/163](https://imf.org/-/media/Files/Publications/WP/2023/English/wpiea2023163-print-pdf.ashx)). The BTC–S&P 500 correlation went from about 0.01 in 2017–19 to persistently positive after the pandemic ([CB: IMF 2022](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks)). The 30-day correlation hit a 2026 high of 0.74 on 5 November ([PRAC: DC Forecasts](https://www.dcforecasts.com/analysis/bitcoin-vs-stocks-sp500-correlation-2026-high/)). Because altcoins move mostly with BTC, an altcoin "up" call is largely a BTC call multiplied by the coin's beta. **Only a relative ranking isolates coin-specific information.**

**Shocks.** Crypto reacts to shocks as a high-beta risk asset, with leverage as the amplifier:

- The 10 October 2025 tariff post came after US markets had closed. BTC fell about 10% in 30 minutes, and roughly $19 billion of positions were liquidated ([PRAC: The Block](https://www.theblock.co/post/374266); [PRAC: Decrypt](https://decrypt.co/343941/bitcoin-ethereum-dogecoin-down-record-19-billion-crypto-liquidations)).
- After the 28 February 2026 strikes on Iran, BTC fell to $63,176, then rebounded about 12% by 25 March ([PRAC: Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)).
- Banking stress is the exception. BTC rallied during the March 2023 SVB crisis ([PRAC: TechCrunch](https://techcrunch.com/2023/03/13/bitcoin-rallies-18-percent-in-wake-of-svb-crisis/amp)), while USDC briefly depegged to about $0.87–0.88 ([PRAC: The Block](https://www.theblock.co/news/business/2023-03-11-silvergate-grayscale-and-usdc-depeg-three-big-stories-this-past-week-219031)).

**The halving cycle.** The cycle's timing held in cycle four: the peak came about 534 days after the April 2024 halving, at roughly $126,000. But four observations cannot establish cause. The 2024 issuance cut, about 450 BTC a day, is small next to ETF flows ([IND: BIT Knowledge Hub](https://www.bit.com/knowledge-hub/bitcoin-cycle)).

### Factor scorecard

This table is the review checklist. It lists every factor from the five families, graded on whether it predicts **direction**, with the role proposed for v1. The roles are:

- **Core:** a v1 model feature.
- **Context:** a regime, risk or explanation input with low weight.
- **Event:** an event-typed feature from the news and calendar module.
- **Test:** a v2 candidate that must pass validation first.
- **Exclude:** may be computed, but never shown as a standalone reason.

| # | Factor (how it is computed) | Verdict | Key evidence | Horizon | v1 role |
|---|---|---|---|---|---|
| 1 | Price-to-SMA ratios, 5–50 day | Supported | 20-day spread −3.13%/wk, t −3.80 ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)); BTC in and out of sample ([PR: Detzel 2021](https://ideas.repec.org/a/bla/finmgt/v50y2021i1p107-137.html)); survives SPA ([PR: Wei 2024](https://eprints.gla.ac.uk/302711/1/302711.pdf)) | days–4 wk | Core |
| 2 | 1–4 week momentum; relative strength vs BTC | Supported, decaying | 2.5–4.1%/wk ([PR: LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)); +2.1%/wk post-2020 ([PR review: Borri 2026](https://arxiv.org/html/2510.14435v4)); null in ([PR: Grobys & Sapkota](https://ideas.repec.org/a/eee/ecolet/v180y2019icp6-10.html)) | 1–4 wk | Core |
| 3 | RSI, stochastic %K, CCI read as trend strength | Supported (momentum sign) | RSI +3.52%/wk, t 5.41 ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | 1–4 wk | Core |
| 4 | Trend composite (CTREND-style forecast combination) | Supported | 3.87%/wk; 2.35–2.90% after costs ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | 1–4 wk | Core |
| 5 | MACD | Partial | 2.16%/wk, insignificant after momentum ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | 1–4 wk | Inside composite |
| 6 | Daily reversal (illiquid) / daily momentum (large caps) | Supported | ([PR: Bianchi & Babiak 2021](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)); ([PR: Bianchi, Babiak & Dickerson 2022](https://econpapers.repec.org/RePEc:eee:jbfina:v:142:y:2022:i:c:s0378426622001418)) | 1 day | Core, sign by liquidity tier |
| 7 | RSI 30/70 contrarian thresholds | Unsupported (contradicted) | High RSI predicts *higher* returns ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | — | Exclude |
| 8 | 100/200-day MA, golden/death cross | Unsupported | 200-day t = 0.05 ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | — | Exclude |
| 9 | Volume indicators (OBV, Chaikin, volume SMA) | Weak | Chaikin t 1.68 ([PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747)) | — | Test |
| 10 | Named chart patterns; multi-timeframe confirmation | Unsupported | Only 2011–13 data ([PR: Rink 2025](https://ideas.repec.org/a/spr/fininn/v11y2025i1d10.1186_s40854-025-00763-2.html)); none found for multi-timeframe | — | Exclude |
| 11 | Bollinger, ATR, realized volatility | Risk/vol | Volatility not a return predictor ([PR: LTW 2022](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)) | — | Context (move bands) |
| 12 | Order-book imbalance, spread, taker flow, CVD | Risk/vol at hour+ horizons | Seconds-scale ([WP: Bieganowski 2026](https://arxiv.org/html/2602.00776v1)); 1.3 bp edge vs 5 bp cost ([WP: Kitron 2026](https://arxiv.org/pdf/2608.21888)) | sec–min | Context (liquidity, confidence) |
| 13 | BTC dominance, altcoin-season index | Unsupported as predictor | Descriptive; providers disagree ([PRAC: CoinGecko](https://www.coingecko.com/en/charts/bitcoin-dominance)) | — | Context |
| 14 | Volume quality / wash trading | Risk filter | >70% fake on unregulated venues ([PR: Cong et al. 2023](https://nber.org/papers/w30783)) | — | Filter |
| 15 | Funding-rate extremes (180-day percentile) | Partial, negative tail only | +0.506% over 24h after bottom decile ([WP-grade: Memon 2026](https://www.aijmr.com/research-paper.php?id=1493)); no OOS lift ([WP: 2612.18797](https://arxiv.org/html/2612.18797v1)) | 24h | Context + reason text |
| 16 | Open interest, OI/market cap, estimated leverage ratio | Risk/vol | No direction lift ([WP: 2612.18797](https://arxiv.org/html/2612.18797v1)); Oct 2025 cascade ([IND: CoinDesk](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto)) | days | Context (fragility) |
| 17 | OI × price quadrant | Unsupported | No study found | — | Exclude until backtested |
| 18 | Realized liquidations; liquidation heatmaps | Risk/vol; heatmaps unvalidated | No universal early warning ([WP: 2607.27070](https://arxiv.org/html/2607.27070v1)); heatmaps are estimates ([WP: Zenodo](https://zenodo.org/records/19132841/files/main.pdf)) | hours | Context; heatmaps Test |
| 19 | Long/short and taker ratios | Weak | No lift ([WP: 2612.18797](https://arxiv.org/html/2612.18797v1)); top-trader vs crowd, 376 days ([PRAC: DEV](https://dev.to/deanding/how-to-read-the-longshort-ratio-in-crypto-what-it-counts-and-what-42420-days-of-data-show-1f2d)) | 1–4h | Test |
| 20 | Futures basis / carry level | Risk/vol (crash) | High carry predicts crashes ([CB: BIS WP 1087](https://www.bis.org/publ/work1087.htm)) | weeks | Context |
| 21 | Log-basis rank across perps | Partial | Explains 63 strategies ([WP: Cao et al.](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6365329)) | 1–4 wk | Test |
| 22 | CME gaps | Unsupported, obsolete | CME 24/7 since 29 May 2026 ([DOC: CME](https://www.cmegroup.com/media-room/press-releases/2026/6/01/cme-group-announceslaunchof247cryptocurrencyfuturesandoptionstra)) | — | Exclude |
| 23 | DVOL / implied-volatility slopes | Risk/vol | Forecasts realized volatility, not returns ([PR: ORL 2024](https://www.sciencedirect.com/science/article/abs/pii/S0167637724000713)) | days–wk | Context (move bands) |
| 24 | 25-delta risk reversal | Partial | Abstract only ([WP: SMU](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll)) | 1 day | Test |
| 25 | Max pain, put/call ratio, gamma exposure | Unsupported | Dec 2026 max pain $60k vs settle $49,697 ([PRAC: DEV](https://dev.to/perptool/why-bitcoins-60000-max-pain-for-the-106b-dec-25-expiry-is-a-math-illusion-python-deribit-5fam)) | — | Exclude (expiry date usable as Event) |
| 26 | Spot ETF net flows | Weak as a lead | +53 bp per $100M same day ([WP: Lim](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830)); corr 0.54 with past vs 0.03 with future ([IND: DWF](https://finance.biggo.com/news/0a251ec3-8a07-49e6-ac84-7a7a8f25aade)) | same day | Context |
| 27 | Altcoin ETF flows (SOL, XRP, others) | Untested | Flow data only ([PRAC: KuCoin](https://www.kucoin.com/news/flash/xrp-and-solana-lead-2026-altcoin-etf-inflows-as-zcash-and-hyperliquid-gain-ground)) | weeks | Test |
| 28 | Treasury-company buying (mNAV, 8-K purchases) | Untested | Issuance policy ([DOC: Strategy 8-K](https://www.sec.gov/Archives/edgar/data/1050446/000095017025109566/mstr-20250818.htm)) | weeks | Context |
| 29 | Stablecoin supply growth | Weak (returns lead issuance) | <1.5% of return variance ([PR: Kauser & Haseen 2026](https://saudijournals.com/articles/13289/)) | weeks | Context |
| 30 | USDT net inflow to exchanges | Partial | Predicts BTC/ETH over 1–6h ([WP: Chi, Chu & Hao](https://arxiv.org/abs/2411.06327)) | 1–6h | Test (needs paid on-chain data) |
| 31 | Exchange reserves / net flows, per asset | Weak, mixed | ([WP: Hoang & Baur](https://quantpedia.com/bitcoin-returns-and-volatility-predicted-by-bitcoin-exchange-reserves/)); ([WP: Chi et al.](https://arxiv.org/abs/2411.06327)) | days | Test |
| 32 | Whale alerts, "smart money" wallets | Weak | R² ≤ 0.054 ([IND: Presto](https://www.okx.com/en-us/learn/prestoresearch-datafocus01092025)) | — | Explanation only |
| 33 | MVRV, NUPL, SOPR family | Partial | Most predictive next-day features, no effect sizes ([PR: Dubey & Enke 2025](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa)) | 1 day–months | Context (BTC regime) |
| 34 | Puell, hash ribbons, miner flows; hashrate | Unsupported thresholds; hashrate Partial | Hypothetical backtests ([PRAC: Capriole](https://capriole.com/hash-ribbons-bitcoin-bottoms)); hashrate index survives SPA ([PR: Wei 2024](https://eprints.gla.ac.uk/302711/1/302711.pdf)) | weeks | Test (proof-of-work coins only) |
| 35 | New-address growth; price-to-new-address value ratio | Supported | ([PR: Liu & Tsyvinski 2021](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html)); −3.5%/wk spread ([PR review: Borri 2026](https://arxiv.org/html/2510.14435v4)); ([PR: Cong et al.](https://pubsonline.informs.org/doi/10.1287/mnsc.2024.05875)) | 1–4 wk | Core |
| 36 | Metcalfe + LPPLS bubble flag | Partial | ([PR: Wheatley et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599809)); Metcalfe challenged ([WP: Baquero 2026](https://arxiv.org/abs/2606.00071)) | months | Context |
| 37 | TVL, fees, revenue, DEX volume | No evidence found | — | weeks | Explanation; Test |
| 38 | Developer attention (forks, watches) | Partial | About 6× more price-relevant than commits ([PR: Petryk, JMIS](https://business.gmu.edu/news/2024-01/cryptocurrencys-surprising-transparency-advantage)) | months | Test |
| 39 | Token unlocks (days-to, % of float, recipient type, cliff vs linear) | Partial (large-n industry) | About 90% negative, starting about 30 days before ([IND: Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)) | −30 to +14 days | Core (altcoins) |
| 40 | Exchange listing announcements | Supported short-run | ([PR: AFT 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html)); fades within about 7 days ([IND: RockawayX](https://rockawayx.com/insights/bullish-or-bearish-what-really-happens-when-tokens-list-on-a-cex)) | 1–7 days | Event |
| 41 | Delistings, burns, buybacks, airdrops, low float / high FDV | No evidence retrieved | — | — | Test |
| 42 | Event-typed news (legal status, hacks, insolvency, influencer posts) | Supported per type | ([CB: BIS 2018](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm)); ([CB: NY Fed SR 1153](https://newyorkfed.org/medialibrary/media/research/staff_reports/sr1153.pdf)); ([PR: Yousaf & Goodell](https://ideas.repec.org/a/eee/finlet/v54y2023ics1544612323000788.html)); ([PR: Ante 2023](https://ideas.repec.org/a/eee/tefoso/v186y2023ipas0040162522006333.html)) | minutes–weeks | Event (see event table) |
| 43 | Search and social attention volume | Supported | +1.84%/wk per 1 SD ([PR: Liu & Tsyvinski](https://www.nber.org/system/files/working_papers/w24877/w24877.pdf)) | 1 wk | Core if licensed data is bought, else Test |
| 44 | Social sentiment polarity | Weak | ([PR: JIFMIM 2020](https://core.ac.uk/download/391332344.pdf)) vs nulls ([WP: 2210.00883](https://arxiv.org/pdf/2210.00883)) | days | Test |
| 45 | LLM-scored news direction | Partial, decaying | Stocks ([WP: Lopez-Lira & Tang](https://arxiv.org/abs/2304.07619)); crypto mixed ([WP: 2411.05577](https://arxiv.org/abs/2411.05577)) | 6h+ | Feature extractor; Test |
| 46 | Fear & Greed Index | Weak (half price-derived) | ([DOC: alternative.me](https://alternative.me/crypto/fear-and-greed-index/)); forward relationship −0.08 to +0.30 ([PRAC: QuantInsti](https://blog.quantinsti.com/crypto-sentiment-analysis/)) | — | Context |
| 47 | FOMC/CPI/NFP release windows | Risk/vol | First hour 0.66% → 1.25% ([PR: Yang & Wang 2026](https://www.sciencedirect.com/science/article/abs/pii/S1544612326006021)); FOMC reversal within 4h ([WP: J&V](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4478184)) | hours | Context (volatility) |
| 48 | Macro surprise sign (actual − consensus) | Weak, time-varying | Orthogonal ([CB: SR 1052](https://www.newyorkfed.org/research/staff_reports/sr1052)); sign flips ([PR: Pietrzak 2023](https://link.springer.com/article/10.1007/s10436-023-00432-3)) | hours–days | Test |
| 49 | Global M2 / net liquidity with a fixed lag | Unsupported for timing | Change correlation about 0.04; lag drifts; broke 2024–26 ([IND: BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling)) | months | Context only |
| 50 | Real yields, dollar, rate levels | Weak, sign flips | Correlation above 0.6 in Oct 2026 ([IND: TFTC/Fidelity](https://www.tftc.io/bitcoin-real-treasury-yield-correlation-record-fidelity)) | weeks | Context (rolling betas) |
| 51 | Equity/gold correlation regime; VIX | Risk/regime | ([CB: IMF 2022](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks)); ([CB: IMF WP/23/163](https://imf.org/-/media/Files/Publications/WP/2023/English/wpiea2023163-print-pdf.ashx)) | — | Context |
| 52 | Geopolitical shock × leverage state | Risk/vol | Oct 2025 cascade ([PRAC: The Block](https://www.theblock.co/post/374266)); Iran 2026 ([PRAC: Cointelegraph](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)) | minutes–days | Event + risk flag |
| 53 | Halving / four-year cycle | Unsupported causally (n = 4) | ([IND: BIT](https://www.bit.com/knowledge-hub/bitcoin-cycle)) | months | Context; Exclude as reason |

## Honest models land near 52 to 55 percent, so design for "no call"

No model family has shown robust out-of-sample superiority over naive baselines. A May 2026 survey of the peer-reviewed BTC literature concludes that "no peer-reviewed study has shown robust superiority over the naive baseline across multiple market regimes". It finds that daily predictability is real but does not extend to hourly or monthly horizons, and may not survive trading costs ([WP: Baquero, arXiv 2606.00071](https://arxiv.org/abs/2606.00071)). In a five-coin study, naive models consistently beat complex machine-learning and deep-learning models ([PR conf: Puoti, Pittorino & Roveri](https://arxiv.org/abs/2502.09079)). A review of 93 studies found mixed results and rare profitability testing. It also found that many models simply echo the previous day's price ([PR: John, Binnewies & Stantic, Forecasting 2024](https://www.mdpi.com/2571-9394/6/3/34)).

The newest families fare worst in honest tests:

- **Time-series foundation models.** One study evaluated 45 frozen forecast streams from seven model families, including these models, on hourly BTC from 2018 to 2025. It assumed one-minute delayed execution and 10 bp costs. Every family had higher one-hour error than simply carrying the last price forward. Every annually selected procedure lost money (−47.03% to −6.84%), against +918.57% for buy-and-hold ([WP: Wołyniak & Ślepaczuk, arXiv 2612.03609](https://arxiv.org/abs/2612.03609)).
- **LLM agents.** These have not done better. A multi-agent LLM trader was only "comparable" to a MACD rule ([PR: CryptoTrade, EMNLP 2024](https://aclanthology.org/2024.emnlp-main.63/)). In a live contest trading crypto perpetuals, four of six frontier models lost money ([PRAC: Protos](https://protos.com/?p=108637)).

Gradient-boosted trees and recurrent networks are the families most consistently better than random for short-horizon classification ([PR: Jaquart, Dann & Weinhardt 2021](https://publikationen.bibliothek.kit.edu/1000150665)).

Realistic targets are modest:

- **Daily direction.** Across many coins, average accuracy reached **52.9–54.1%**. It rose to **57.5–59.5%** on the 10% most confident predictions per class and day ([PR: Jaquart, Köpke & Weinhardt 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)).
- **BTC, 24 hours.** The 2023–2026 test topped out at 51.4% ([WP: arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)).
- **Minute-level BTC.** Models made up to 39% a month before costs and lost money after them ([PR: Jaquart et al. 2021](https://publikationen.bibliothek.kit.edu/1000150665)).
- **Cross-sectional ranking.** Results are best read as portfolio spreads (the 2–4% a week above) rather than hit rates, and they come from samples ending in 2022 or earlier.

High published accuracies usually reflect leakage. In one general machine-learning case study, complex models stopped beating logistic regression once leakage was fixed ([PR: Kapoor & Narayanan, Patterns](https://arxiv.org/pdf/2207.07048)). Market efficiency also varies over time rather than steadily improving ([PR: Springer 2022](https://link.springer.com/article/10.1007/s40822-022-00214-8); [WP: Noda](https://www.arxiv.org/abs/1904.09403)), so edges appear and disappear by regime. **Treat any daily all-coin accuracy above about 60% as a leakage alarm, not a success.**

**Framing.** Three framings are defensible, and the product should use all three:

1. **A per-coin up/flat/down label.** "Flat" means the forward move is smaller than costs plus a volatility band, so the model is not rewarded for calling noise. Triple-barrier labels and meta-labelling come from López de Prado's toolkit ([PR: López de Prado 2018](https://catalogimages.wiley.com/images/db/pdf/9781119482086.toc.pdf)).
2. **A cross-sectional rank.** This answers "which coin" directly and matches where the evidence is strongest ([PR: LTW 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177)).
3. **Explicit abstention.** Accuracy climbs on confident subsets ([PR: Jaquart et al. 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)), and a rigorous protocol includes a no-trade decision layer ([WP: arXiv 2612.03609](https://arxiv.org/abs/2612.03609)).

**Horizons.** Use one to three days for BTC/ETH direction and one to four weeks for the altcoin ranking. Sub-hour direction does not survive costs, and hourly direction lacks support ([WP: Baquero](https://arxiv.org/abs/2606.00071)). The "hours" horizon in the brief should therefore produce expected-move and risk bands, not up/down calls.

**Validation failures to guard against.** Four failure modes dominate:

1. **Look-ahead leakage.** This covers several traps:
   - random splits, and normalising data before splitting it ([PR: Kapoor & Narayanan](https://arxiv.org/pdf/2207.07048))
   - news timestamped by its claimed publication time rather than when it actually arrived
   - metric histories that vendors revise later. Santiment sells a separate point-in-time API version for exactly this reason ([DOC: Santiment](https://academy.santiment.net/products-and-plans/sanapi-plans)).
   - LLMs that already "know" what happened after a headline ([WP: Glasserman & Lin, arXiv 2309.17322](https://arxiv.org/abs/2309.17322)).
2. **Survivorship bias.** Across 3,904 coins from 2014 to 2021, ignoring dead coins inflated equal-weighted annual returns by **62.19%** (0.93% value-weighted) and inflated the size premium ([WP: Liebi, St. Gallen](https://alexandria.unisg.ch/handle/20.500.14171/108037)).
3. **Multiple testing.** Trying many variants inflates the best Sharpe ratio. The Deflated Sharpe Ratio ([PR: Bailey & López de Prado 2014](https://papers.ssrn.com/abstract=2460551)) and the Probability of Backtest Overfitting ([PR: J. Computational Finance 2017](https://papers.ssrn.com/abstract=2326253)) correct for this. Reportedly, about 45 strategy variations are enough to make an in-sample Sharpe of 1 likely by chance ([PR: Significance 2021, via search summary](https://academic.oup.com/jrssig/article/18/6/22/7038278)).
4. **Regime change.**

The remedies are:

- point-in-time data
- walk-forward evaluation
- purged and embargoed (combinatorial) cross-validation for model selection ([DOC: purgedcv](https://pypi.org/project/purgedcv/0.0.3/))
- naive baselines and Diebold-Mariano tests ([WP: Baquero](https://arxiv.org/abs/2606.00071))
- block resampling when comparing many procedures ([WP: arXiv 2612.03609](https://arxiv.org/abs/2612.03609)).

For LLM-derived features, backtest only on news dated after the model's training cutoff ([WP: Lopez-Lira & Tang](https://arxiv.org/abs/2304.07619)). Chronologically trained models suggest this bias is modest ([WP: arXiv 2502.21206](https://ar5iv.labs.arxiv.org/html/2502.21206)), but the cutoff rule is cheap insurance.

**Calibration.** Raw model scores are not probabilities. They must be calibrated on chronological held-out data kept separate from training data, and checked with reliability diagrams and Brier score. Use Platt scaling for small samples, and isotonic regression only above about 1,000 calibration samples ([DOC: scikit-learn](https://scikit-learn.org/stable/modules/calibration.html)). Adaptive conformal inference keeps long-run interval coverage under arbitrary distribution shift. It was motivated by markets that shift after legislation or world events ([PR: Gibbs & Candès, NeurIPS 2021](https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html)), which makes it a good fit for each prediction's expected-move band.

**Explanations.** TreeSHAP computes exact per-prediction attributions for tree ensembles ([PR: Lundberg et al., Nature MI 2020](https://www.nature.com/articles/s42256-019-0138-9)). Feature importance varies considerably across coins ([PR: Fior, Cagliero & Garza 2022](https://iris.polito.it/retrieve/handle/11583/2971267/602655)), so explanations must be per coin. LLMs should phrase reasons, not invent them. An older benchmark found GPT-4-Turbo with retrieval wrong or refusing on 81% of sampled financial questions ([WP: FinanceBench](https://arxiv.org/abs/2311.11944v1)). A 2026 benchmark of 17 LLMs found accuracy drops of 14–19% on longitudinal and cross-entity financial analysis ([WP: arXiv 2602.07294](https://arxiv.org/html/2602.07294v3)). SHAP explains the model, not the market.

**Production.** Production needs drift detectors on live error: DDM, Page-Hinkley for sudden drift, and ADWIN for gradual drift ([PR: SN Applied Sciences](https://link.springer.com/article/10.1007/s42452-019-1433-0)). It also needs scheduled retraining inside the same walk-forward protocol, and an append-only track record. Reusable tooling exists:

- CCXT for exchange access ([DOC: GitHub](https://github.com/ccxt/ccxt))
- TA-Lib for indicators ([DOC: PyPI](https://pypi.org/project/TA-Lib)). Do not build on the original pandas-ta without checking its status; it faced archival after 1 July 2026 without new support ([DOC: PyPI](https://pypi.org/project/pandas-ta)).
- purgedcv, scikit-learn calibration and SHAP
- FreqAI for backtests that account for retraining ([PR: JOSS](https://joss.theoj.org/papers/10.21105/joss.04864.pdf)).

## Licences, not list prices, decide which data a product may show

Every data layer has a free route good enough to prototype. But many of the cheap tiers that matter most forbid showing their data, or anything derived from it, to paying users:

- **Exchange history.** Binance's bulk archive is CC BY-NC-SA, which means non-commercial use only ([IND: Aperiodic](https://aperiodic.io/compare/pricing)). Its derivatives statistics endpoints return only the last 30 days ([DOC: Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Open-Interest-Statistics)).
- **Derivatives aggregates.** CoinGlass's Hobbyist and Startup plans are personal-use only ([DOC: CoinGlass](https://coinglass.com/pricing)).
- **On-chain.** Glassnode Advanced is a personal licence, and CryptoQuant CSVs fall under "the personal-use licence of your plan" ([DOC: Glassnode](https://studio.glassnode.com/pricing?billingCycle=yearly); [DOC: CryptoQuant](https://cryptoquant.com/pricing)).
- **Unlock data.** All standard Tokenomist plans are non-commercial and non-redistribution ([DOC: Tokenomist](https://docs.tokenomist.ai/api-documents/introduction)).
- **Macro.** FRED's third-party series cannot be used beyond personal use without the owner's permission ([DOC: FRED](https://fred.stlouisfed.org/docs/api/terms_of_use.html)).
- **News.** NewsAPI.org's free tier is not allowed in staging or production ([DOC: NewsAPI](https://newsapi.org/pricing)).
- **Charts.** TradingView forbids building products on its data ([DOC: TradingView](https://www.tradingview.com/support/solutions/43000674726-why-is-my-account-banned-due-to-suspicious-activity/)).
- **Market data.** CoinGecko bans reselling or redistributing API access without an Enterprise plan ([DOC: CoinGecko](https://www.coingecko.com/en/api/pricing)).

Vendor churn is a design requirement too. In 2026 alone, CoinDesk Data retired its free API tier on 21 May ([DOC: CoinDesk Data](https://data.coindesk.com/blogs/changes-to-coindesk-data-indices-api-free-tier-access)), Messari became the Blockworks API in June ([DOC: Blockworks](https://blockworks.com/insights/blockworks-acquires-messari)), Artemis shut its data business on 29 December ([PRAC: The Crypto Times](https://www.cryptotimes.io/2026/12/29/artemis-shuts-down-crypto-data-platform-after-token-terminal-acquisition/)), and X moved its API to pay-per-use ([DOC: X](https://docs.x.com/x-api/getting-started/pricing)). Several derivatives prices below come from Aperiodic, a competing vendor, and must be checked on each vendor's own page before budgeting.

| Data need | Free route and limits | Paid route (2026 price) | Licensing catch | v1 choice |
|---|---|---|---|---|
| Spot OHLCV, taker-buy volume | Binance klines: 1,000 candles per call, 6,000 weight/min/IP ([DOC](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints)); Bybit; Coinbase; Kraken (last 720 candles only) ([DOC](https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/)); CCXT, MIT licence ([DOC](https://github.com/ccxt/ccxt)) | Kaiko about $9.5k–55k/yr, third-party estimate ([IND: Vendr](https://www.vendr.com/buyer-guides/kaiko)); CoinDesk Data sales-only | Binance archive non-commercial; exchange redistribution terms unverified | Free exchange APIs, archived continuously |
| Market cap, dominance, long daily history | CoinGecko Demo: 10k calls, 1 yr daily, attribution ([DOC](https://www.coingecko.com/en/api/pricing)); CMC Basic: 15k credits ([DOC](https://coinmarketcap.com/api/pricing/)) | CoinGecko Analyst $129/mo (daily data from 2013, commercial) | Attribution; no redistribution without Enterprise | CoinGecko Analyst |
| Funding, OI, liquidations, long/short, ETF flows | Exchange APIs (30-day caps); Coinalyze free, 40 calls/min ([IND: Aperiodic](https://aperiodic.io/compare/pricing)) | **CoinGlass Standard $299/mo**, commercial ([DOC](https://coinglass.com/pricing)); Velo $199/mo; Tardis $350–6,000/mo ([IND: Aperiodic](https://aperiodic.io/compare/pricing)) | CoinGlass lower tiers personal-only; Farside has no API and no terms found ([PRAC](https://parse.bot/marketplace/d1af202b-4969-4869-bcf2-d16d71525d36/farside-co-uk-api)) | CoinGlass Standard plus own archive |
| Options (DVOL, skew) | Deribit public API, credit-based limits ([DOC](https://docs.deribit.com/articles/rate-limits)) | Laevitas Enterprise $500/seat/mo ([IND](https://aperiodic.io/compare/vendors/laevitas)) | Deribit usage policy not reviewed | Deribit free |
| CME positioning, treasury filings | CFTC COT (weekly); SEC EDGAR, 10 req/s ([DOC](https://www.sec.gov/about/developer-resources)) | — | Public data | Free |
| UTXO on-chain (MVRV, SOPR) | Own BTC node (no licence restriction); Coin Metrics Community, 10 req/6 s, CC licence variant unconfirmed ([DOC](https://docs.coinmetrics.io/cm-api-spec/rate-limits)) | Glassnode Professional from $584/mo annual plus API credits, commercial ([DOC](https://studio.glassnode.com/pricing?billingCycle=yearly)); CryptoQuant Professional $99–109/mo personal, Premium $799/mo ([DOC](https://cryptoquant.com/pricing)) | Retail tiers are personal-use | v1: own node + Coin Metrics Community after licence check |
| Exchange flows, stablecoin exchange inflows | — | CryptoQuant Enterprise or Glassnode Professional (quote / credits) | Needs vendor's exchange-wallet labels | v2, only if features pass validation |
| Stablecoin supply, TVL, fees | DefiLlama keyless free hosts ([DOC](https://api-docs.defillama.com/)) | DefiLlama Pro about $300/mo ([DOC](https://defillama.com/pro-api)); Token Terminal Pro $350/mo ([IND](https://eco.com/support/en/articles/14800365-artemis-vs-token-terminal-compared)) | DefiLlama terms not reviewed | DefiLlama free, terms to verify |
| Token unlocks | Tokenomist free: 3 historical + 1 future event ([DOC](https://www.tokenomist.ai/pricing)) | Pro $69/mo; API $249.95–449.95/mo; Enterprise custom | All standard plans non-commercial | Tokenomist Enterprise quote, or DefiLlama Pro unlocks (verify) |
| Sentiment and attention | alternative.me F&G, commercial with adjacent attribution ([DOC](https://alternative.me/crypto/fear-and-greed-index/)) | Santiment Sanbase Pro $49, Max $249 ([DOC](https://app.santiment.net/pricing)); SanAPI Business Pro $420, Business Max $999, point-in-time data only on Business Max yearly ([DOC](https://api.santiment.net/)); LunarCrush about $90–900, third-party figures ([IND](https://ai.g2.com/marketplace/tools/lunarcrush)) | Reddit commercial use needs a contract ([PRAC](https://data365.co/blog/reddit-api-pricing)); Google Trends API is an invite-only alpha ([DOC](https://developers.google.com/search/blog/2025/07/trends-api)) | F&G (context) + one paid social-metrics vendor |
| X posts | — | $0.005 per post read, 3M reads/month cap ([DOC](https://docs.x.com/x-api/getting-started/pricing)) | Display rules not fetched | v2: curated accounts only |
| Crypto news | CryptoPanic free: 5 req/s, attribution and link-back ([DOC](https://cryptopanic.com/developers/api/about)); exchange announcement feeds; publisher RSS | CryptoPanic PLUS $49/yr, API Growth $50/week; Tree News $500 or $2,500 per 30 days ([PRAC: QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)) | Publishers keep copyright, so show headline + link only ([DOC: Cointelegraph terms](https://cointelegraph.com/terms-and-privacy)); Tree News redistribution unconfirmed | CryptoPanic paid + exchange feeds + RSS |
| World news | GDELT 2.0, free, 15-minute updates ([DOC](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)) | GNews $49/mo ([DOC](https://gnews.io/pricing)); NewsAPI.ai $90/mo with entity linking, dedup and clustering ([DOC](https://newsapi.ai/plans)); NewsAPI.org $449/mo ([DOC](https://newsapi.org/pricing)) | Free tiers delayed 12–24 hours or non-commercial | GDELT + NewsAPI.ai |
| Macro data and calendar | FRED, about 120 req/min, attribution ([DOC](https://fred.stlouisfed.org/docs/api/terms_of_use.html)); BLS ICS calendar ([DOC](https://www.bls.gov/schedule/)); Fed and SEC RSS ([DOC](https://www.federalreserve.gov/feeds/feeds.htm)) | Consensus: Trading Economics (price not shown) ([DOC](https://tradingeconomics.com/api/pricing.aspx)), FMP commercial ([DOC](https://site.financialmodelingprep.com/pricing-plans?planType=commercial)); CME FedWatch about $25/mo end-of-day ([DOC](https://www.cmegroup.com/market-data/market-data-api/fedwatch-api.html)) | FRED third-party series personal-only; FMP, Alpha Vantage and Massive individual plans are personal | FRED + official calendars + one commercial consensus feed + FedWatch |
| Cross-asset prices (Nasdaq, gold, DXY) | FRED daily VIX and dollar index | Massive business (quote); Alpha Vantage from $49.99/mo ([DOC](https://www.alphavantage.co/premium/)) | Individual-use restrictions ([DOC: Massive](https://massive.com/pricing)) | One commercial feed |
| LLM news tagging | Gemini free tier, but free-tier data trains Google products ([DOC](https://aistudio.google.com/docs/pricing)) | Claude Haiku 5.5: $0.10 per million input tokens, $0.50 per million output ([DOC](https://platform.claude.com/docs/en/about-claude/pricing)) | Do not send licensed text to training free tiers | Paid small model |

**Cost estimate.** These figures are this report's arithmetic from the cited prices.

- **Research prototype: about $230 a month.** CoinGecko Basic ($35), CryptoQuant Professional ($109), Tokenomist Pro ($69), CryptoPanic PLUS (about $4) and roughly $10 of LLM tagging. All are personal-use licences that must never feed a public product. Each vendor's terms must also be checked to confirm they permit internal research toward a commercial product.
- **Commercial v1: roughly $800 a month in self-serve items.** CoinGecko Analyst ($129), CoinGlass Standard ($299), NewsAPI.ai ($90), CryptoPanic's API at about $217 a month ($50 a week), CME FedWatch (about $25) and LLM tagging (around $50).
- **Not included in either figure: quote-only licences the notes could not price.** These are commercial on-chain data (Glassnode Professional starts near $584 a month on annual billing, before API credits), a commercial unlock-data licence, a commercial consensus calendar, a cross-asset price feed, and optionally Tree News ($500 per 30 days).

## The news module should re-score in a minute, not forecast headlines

The news module has three jobs:

1. **Keep a calendar of upcoming scheduled events**, so the model knows before it happens that a CPI print, FOMC statement, options expiry or token unlock is coming.
2. **Turn unscheduled headlines into structured, timestamped event features** with entity, event type and impact.
3. **Trigger re-scoring** of the affected predictions.

It should not try to forecast from headlines alone, for two reasons from section one. Much of the move often happens before publication (36% for DeFi hacks). And expectation, not tone, decides the sign.

**Upcoming news is mostly a calendar problem.** The user's phrase "review the upcoming news" therefore means keeping these calendars current:

- **Unlocks:** Tokenomist documents an Upcoming Unlock Events endpoint ([DOC: Tokenomist API](https://docs.tokenomist.ai/api-documents/introduction)).
- **FOMC meetings:** the official calendar, starting 26–27 January 2027 ([DOC: Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)).
- **US data releases:** the BLS ICS feed; market-moving releases come out at 8:30 a.m. ET ([DOC: BLS](https://www.bls.gov/schedule/)).
- **Regulatory deadlines:** the GENIUS Act takes effect on 18 January 2027, and CLARITY must be reintroduced after failing cloture 49–50 ([PRAC: Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)). The SEC's proposed Regulation Crypto Assets awaits final action ([DOC: SEC](https://www.sec.gov/newsroom/press-releases/2026-76-sec-proposes-new-regulation-crypto-assets)).

Coin-level event calendars (CoinMarketCal), governance-vote APIs (Snapshot, Tally) and GitHub release feeds were not verified in the research.

**Live headline sources.** For listing and delisting news, the fastest legitimate sources are the exchanges' own feeds:

- **Binance** pushes announcements over a signed WebSocket. A connection lasts at most 24 hours and needs a PING about every 30 seconds ([DOC: Binance](https://developers.binance.com/docs/cms/announcement)).
- **Bybit** exposes a REST announcements endpoint ([DOC: Bybit](https://bybit-exchange.github.io/docs/v5/announcement)).
- **Coinbase** has a `status` WebSocket channel. Comparing successive snapshots reveals newly added products ([DOC: Coinbase](https://docs.cdp.coinbase.com/exchange/websocket-feed/channels)).

Other sources:

- **CryptoPanic** caches its responses, so polling faster than every 30 seconds gains nothing ([PRAC: QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)).
- **GDELT** updates every 15 minutes across 65 languages. That is too slow for minute-level reactions but fine for hours-to-weeks horizons and world-risk features ([DOC: GDELT](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)).
- **Fed and SEC RSS feeds** are free and authoritative. The SEC allows at most 10 requests a second ([DOC: SEC](https://www.sec.gov/about/developer-resources)).
- **X:** following 500 accounts that post ten times a day costs about $750 a month at $0.005 per post read, well under X's 3-million-read monthly cap ([DOC: X](https://docs.x.com/x-api/getting-started/pricing)).

**Latency.** Speed products charge $500–2,500 per 30 days because seconds matter for listing trades ([PRAC: QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)). For hours-to-weeks predictions, a 15–60 second pipeline is enough.

**Proposed pipeline.** The architecture below is this report's synthesis of the cited components:

```
[Push: Binance announcements WS, Tree News WS (later), Coinbase status WS]
[Webhooks: CryptoPanic Enterprise, X Activity API (later)]
[Pollers: CryptoPanic 30 s, Bybit announcements, publisher RSS, Fed/SEC RSS, GDELT 15 min,
          NewsAPI.ai, BLS ICS + FOMC calendar + unlock calendar (daily)]
   -> normalise {source, url, title, snippet, source_ts}
   -> stamp ingested_at -> append-only log (Redis Stream "raw_news", persisted to DB)
   -> dedup: canonical URL + content hash (exact) -> MinHash LSH (near-duplicate) -> story_id
   -> enrich: link entities to coin IDs (not tickers) -> event type (taxonomy below) -> LLM tag (JSON schema)
   -> score: relevance x novelty x source credibility x expectation gap -> impact score
   -> impact >= threshold: emit recompute(coin_id), debounced per coin (~60 s)
      else: picked up by the scheduled batch (hourly)
   -> predictor re-scores with point-in-time features -> prediction + reason card + story ids
   -> push to clients over SSE/WebSocket; append prediction to the immutable track record
```

**Log and deduplication.** Redis Streams covers the log at this scale. It is an append-only log whose millisecond entry IDs double as ingest timestamps, with consumer groups, acknowledgements and recovery of messages from failed consumers ([DOC: Redis](https://redis.io/docs/latest/develop/data-types/streams/)). Near-duplicate detection can use MinHash LSH. It is approximate, offers Redis and MongoDB backends, and has no top-k query, so candidate matches should be checked exactly ([DOC: datasketch](https://ekzhu.com/datasketch/lsh.html)). SimHash is the classic alternative ([PR: Manku et al., WWW 2007](https://research.google/pubs/detecting-near-duplicates-for-web-crawling/)). Alternatively, NewsAPI.ai includes entity disambiguation, event clustering and duplicate detection on every plan ([DOC: NewsAPI.ai](https://newsapi.ai/plans)).

**Three timestamps per item.** Store all three:

- `published_at`: what the source claims.
- `ingested_at`: when the system first saw the item.
- `available_at`: when a live system could legitimately have used it.

Backtests must join only on `available_at`. Free tiers delayed by 12–24 hours are the classic trap here ([DOC: GNews](https://gnews.io/pricing)).

**LLM cost and safety.** LLM cost is not the constraint. At Claude Haiku 5.5 prices of $0.10 per million input tokens and $0.50 per million output tokens, tagging 1,000 headlines costs about **$0.05–0.11**, depending on prompt caching ([DOC: Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)). This is this report's arithmetic, assuming a ~600-token instruction, ~150 tokens of headline and ~60 tokens of output. The real risk is indirect prompt injection from article text. OWASP's mitigations are to validate output formats with deterministic code, segregate and label untrusted content, and apply least privilege ([DOC: OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)). The tagging step should therefore have no tools. Article text goes in a clearly delimited untrusted block. The step emits only a fixed JSON schema, and anything that fails the schema is rejected.

**Event-impact priors.** Each event type gets a prior with sign, magnitude and timing. The model learns the weights, and the reason card cites the prior.

| Event type | Expected sign | Magnitude and timing | Evidence |
|---|---|---|---|
| Ban or securities-law classification | Negative | Largest effects; minutes to hours | [CB: BIS 2018](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm) |
| Tailored legal framework | Positive | Gains around announcement | [CB: BIS 2018](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm) |
| Generic regulator warning | About zero | No measurable effect | [CB: BIS 2018](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm) |
| Listing announcement (Coinbase > Binance) | Positive, then fades | Pre-event run-up; fades within about 7 days | [PR: AFT 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html); [IND: RockawayX](https://rockawayx.com/insights/bullish-or-bearish-what-really-happens-when-tokens-list-on-a-cex); [IND: Coin Metrics](https://coinmetrics.io/?p=3693) |
| Protocol hack (own token) | Negative | About 27% 24h decline; about 36% of it before news is public | [CB: NY Fed SR 1153](https://newyorkfed.org/medialibrary/media/research/staff_reports/sr1153.pdf) |
| Exchange insolvency | Negative, persistent drift | Days to weeks; contagion | [PR: Yousaf & Goodell](https://ideas.repec.org/a/eee/finlet/v54y2023ics1544612323000788.html); [PR: Galati et al.](https://cris.unibo.it/retrieve/f3c23657-1227-46c9-82c1-4df49849a1d4/Galati%20et%20al.%202024b_FRL.pdf) |
| Team cliff unlock | Negative | Begins about 30 days before; stabilises about 14 days after | [IND: Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/) |
| Influencer post | Coin-specific | Significant for DOGE; BTC effects cancel | [PR: Ante 2023](https://ideas.repec.org/a/eee/tefoso/v186y2023ipas0040162522006333.html) |
| FOMC / CPI release | Volatility up, direction weak | First-hour move about doubles; FOMC move reverses within about 4h | [PR: Yang & Wang 2026](https://www.sciencedirect.com/science/article/abs/pii/S1544612326006021); [WP: J&V](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4478184) |
| Tariff or war shock | Negative on impact, scaled by leverage | About −10% in 30 min (Oct 2025); fast rebound when the shock reverses | [PRAC: The Block](https://www.theblock.co/post/374266); [PRAC: Cointelegraph](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset) |
| Banking-system stress | BTC up; stablecoin depeg risk | SVB 2023: USDC about $0.87–0.88 | [PRAC: TechCrunch](https://techcrunch.com/2023/03/13/bitcoin-rallies-18-percent-in-wake-of-svb-crisis/amp); [PRAC: The Block](https://www.theblock.co/news/business/2023-03-11-silvergate-grayscale-and-usdc-depeg-three-big-stories-this-past-week-219031) |
| Widely anticipated positive event | Sell-the-news risk | Run-up before; weakness after | [WP: RSU 2026](https://rsucon.rsu.ac.th/files/proceedings/RSUSOC2026/IN26-111.pdf); [PRAC: Cointelegraph](https://cointelegraph.com/news/bitcoin-plunges-trump-strategic-bitcoin-reserve-eo) |

**What a high-impact item changes.** A high-impact item updates the affected coin's event features, its risk flags (for example, the shock combined with current leverage, which scaled the October 2025 move) and its expected-move band. The model then re-scores. A news item never flips a call by itself. When a story arrives after price has already moved, the reason card says so, for example: "move began before this headline was available". It must not claim the headline predicted the move. Every source sits behind an adapter interface, so that given the 2026 vendor churn a feed can be swapped without touching the scorer.

## Proposed strategy: rank coins, flag risk, explain with labelled evidence

The evidence points to a four-part design. Each part answers a different user question with a different honest accuracy ceiling.

| Part | Question it answers | Horizon | Output | Universe |
|---|---|---|---|---|
| **A. Cross-sectional ranker** | "Which coins are likely to beat the others?" | 1 week and 4 weeks, rebalanced weekly | Decile rank + calibrated P(outperform median coin) and P(outperform BTC) | Liquid top ~50, tiered BTC/ETH · top 2–50 · long tail flagged |
| **B. Majors direction model** | "Will BTC/ETH be up, flat or down?" | 1 day and 3 days | Up/flat/down with calibrated probability, or "no call" | BTC, ETH (top 10 in v2) |
| **C. Risk and volatility overlay** | "How big could the move be, and is the market fragile?" | Hours to days | Expected-move band (conformal + DVOL/ATR); crash-risk, liquidity, manipulation and event-window flags | All covered coins |
| **D. Event and news layer** | "What just happened, or is about to?" | Event-specific | Event features with priors; recompute triggers; story IDs for reason cards | All covered coins |

The "hours" horizon in the brief maps to Part C only, because no cited evidence supports consumer-grade hourly direction calls after costs. The factor phases below consolidate the scorecard's v1-role column.

| Phase | Factors | Why |
|---|---|---|
| **v1 core (model features)** | P/SMA ratios 5–50d; 1–4 week momentum and relative strength vs BTC; RSI/stochastic/CCI as trend strength; trend composite; daily reversal/momentum by liquidity tier; new-address growth and price-to-new-address value ratio; token-unlock features; listing-announcement and event-typed news features | Peer-reviewed or large-n evidence; explainable |
| **v1 context and risk flags** | Funding percentile; OI/market cap; basis/carry level; DVOL/IV; ATR/realized vol; realized liquidations; ETF flows; stablecoin supply; MVRV/SOPR regime; F&G; macro release windows; rolling BTC–equity/real-yield betas; dominance/altseason; volume-quality filter | Risk, volatility or regime evidence, not direction |
| **v2 candidates (must pass validation)** | USDT exchange inflows; per-asset exchange reserves; log-basis cross-section; 25-delta risk reversal; long/short and top-trader divergence; attention data (Santiment/LunarCrush/Trends); LLM news direction; developer attention; hashrate (BTC); altcoin ETF flows; macro surprise sign; X curated-account signals | Single-study or working-paper evidence, or data-licence cost |
| **Never a standalone reason** | RSI 30/70 contrarian; golden/death cross; chart patterns; multi-timeframe confirmation; OBV divergence; max pain; GEX; put/call; CME gaps; OI×price quadrant; liquidation-heatmap "magnets"; halving cycle; fixed-lag M2; whale alerts; MVRV/Puell fixed thresholds | Contradicted, untested or obsolete |

| Layer | Free in v1 | Buy in v1 | Defer to v2 |
|---|---|---|---|
| Market and derivatives | Exchange APIs via CCXT (archived from day one); Deribit; CFTC COT; SEC EDGAR | CoinGecko Analyst ($129/mo); CoinGlass Standard ($299/mo) | Tardis/Velo history; Laevitas |
| On-chain and tokenomics | Own BTC node; Coin Metrics Community and DefiLlama (after licence check) | Commercial unlock data (Tokenomist Enterprise quote) | Glassnode Professional or CryptoQuant Enterprise for exchange flows |
| News and social | GDELT; exchange announcement feeds; publisher RSS headlines; Fed/SEC RSS; BLS ICS; alternative.me F&G | CryptoPanic API; NewsAPI.ai ($90/mo); one social-metrics vendor (Santiment or LunarCrush) | Tree News ($500+/30 days); X curated accounts (~$750/mo) |
| Macro | FRED (first-party series); official calendars | One commercial consensus calendar; CME FedWatch (~$25/mo); one commercial cross-asset price feed | — |
| LLM | — | Paid small model for tagging and reason phrasing | — |

Every model and feature must pass the following validation rules before its output reaches users.

| ID | Rule | Basis |
|---|---|---|
| V1 | Store every feature and news item with `published_at`, `ingested_at` and `available_at`; train and backtest only on `available_at` | [WP: Glasserman & Lin](https://arxiv.org/abs/2309.17322); [DOC: Santiment PIT](https://academy.santiment.net/products-and-plans/sanapi-plans) |
| V2 | Build the coin universe point-in-time, including later-delisted and dead coins | [WP: Liebi](https://alexandria.unisg.ch/handle/20.500.14171/108037) |
| V3 | Headline numbers come only from expanding or rolling walk-forward evaluation. Freeze a final hold-out of the most recent 12 months (the 2026 bear market) that is untouched until sign-off | [WP: arXiv 2612.18797](https://arxiv.org/html/2612.18797v1); [WP: Baquero](https://arxiv.org/abs/2606.00071) |
| V4 | Select models and hyperparameters with purged and embargoed (combinatorial) cross-validation, never random k-fold | [DOC: purgedcv](https://pypi.org/project/purgedcv/0.0.3/); [PR: López de Prado](https://catalogimages.wiley.com/images/db/pdf/9781119482086.toc.pdf) |
| V5 | Every backtest charges 10–40 bp per side, plus funding for perp-based strategies; labels use a cost-plus-volatility "flat" band | [PR: Fieberg 2025](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022109024000747); [WP: arXiv 2612.03609](https://arxiv.org/abs/2612.03609) |
| V6 | Every model must beat four baselines on the same protocol: persistence/naive, always-up, buy-and-hold, and a plain 2-week momentum rank | [PR conf: Puoti et al.](https://arxiv.org/abs/2502.09079) |
| V7 | Establish significance with Diebold-Mariano tests and block-bootstrap intervals, not accuracy alone | [WP: Baquero](https://arxiv.org/abs/2606.00071); [WP: arXiv 2612.03609](https://arxiv.org/abs/2612.03609) |
| V8 | Log every experiment (e.g. MLflow) so the true trial count is known; report Deflated Sharpe and PBO | [PR: DSR](https://papers.ssrn.com/abstract=2460551); [PR: PBO](https://papers.ssrn.com/abstract=2326253) |
| V9 | Daily all-coin directional accuracy above about 60% triggers a mandatory leakage audit | [PR: Kapoor & Narayanan](https://arxiv.org/pdf/2207.07048); [PR: Jaquart 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54) |
| V10 | Backtest LLM-derived features only on news dated after the LLM's training cutoff, and also run an entity-anonymised variant | [WP: Lopez-Lira & Tang](https://arxiv.org/abs/2304.07619); [WP: Glasserman & Lin](https://arxiv.org/abs/2309.17322) |
| V11 | Report results by regime (bull/bear/sideways, pre/post ETF), by liquidity tier and by coin. A model must not lose to baselines in any regime it will be shown in | [PR: Springer 2022](https://link.springer.com/article/10.1007/s40822-022-00214-8) |
| V12 | Calibrate on held-out chronological data (Platt, or isotonic only with ≥1,000 samples). Publish reliability curves and Brier score. Abstain when the calibrated probability is within a set band of 0.5 | [DOC: scikit-learn](https://scikit-learn.org/stable/modules/calibration.html) |
| V13 | Expected-move bands use adaptive conformal intervals | [PR: Gibbs & Candès](https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html) |
| V14 | Before first publication, run a live shadow period (suggested ≥ 8 weeks) in which predictions are logged but not shown | This report's recommendation |
| V15 | Run live drift monitors (Page-Hinkley, ADWIN) on hit-rate and Brier score. A breach suspends the signal ("no call") until retrained. Retrain weekly to monthly inside the same protocol | [PR: SN Applied Sciences](https://link.springer.com/article/10.1007/s42452-019-1433-0) |
| V16 | Publish an append-only public track record of every call, abstention and loss, with model version and feature snapshot | This report's recommendation; supports the impersonal-publisher posture ([PR/DOC: Lowe v. SEC](https://www.law.cornell.edu/supremecourt/text/472/181)) |

**How the reason is generated.** The "reason" must come out of the model, not be written afterwards. The steps:

1. The model produces a calibrated probability or rank.
2. TreeSHAP extracts the top three to five feature contributions for that coin and horizon.
3. Each contribution maps to a fixed, human-written phrase template that carries the factor's evidence label from the scorecard.
4. Attached news is limited to story IDs whose `available_at` precedes the prediction time.
5. An LLM may smooth the wording, but only from that payload.
6. A deterministic checker confirms that every number, coin, date and story ID in the text exists in the payload. If any check fails, the card falls back to the plain template.

Reasons are phrased as "what the model used and how often this pattern has worked", never as "why the price will move", because SHAP explains the model, not the market. Here is an illustrative card, using a placeholder coin and invented numbers. It is not a real prediction.

```
COIN-X · 1-week outlook · rank: top decile of 48 liquid coins
P(beats median coin over 7 days) = 0.58   [calibrated; calls in this band were right 55–61% of the time]
Expected 7-day range: -14% to +17%        [80% adaptive conformal interval]
What the model used:
  + 2-week trend composite in top 10% of universe            [PR · momentum/trend factor]
  + Price-to-new-address ratio below universe median          [PR · network-value factor]
  - 2.1% of circulating supply unlocks to team in 12 days     [IND · unlock study; method not public]
Risk flags: perp funding in top decile of 180-day range       [CB · high carry precedes crashes]
            FOMC statement inside the window (volatility, not direction)  [PR]
News considered: 3 stories (ids, available_at timestamps)
Would change this call: trend composite falling below median; unlock size revised
Model v1.3 · data as of 2026-12-30 14:00 UTC · general information, not personal advice
```

**Publishing guardrails.** These guardrails reduce regulatory risk, but they still need legal review:

- **Keep output impersonal and identical for every user.** In the US, the Advisers Act publisher exclusion protected impersonal newsletters of general and regular circulation ([PR/DOC: Lowe v. SEC](https://www.law.cornell.edu/supremecourt/text/472/181)), and a 2024 court applied it to Seeking Alpha ([PRAC: Greenberg Traurig](https://www.gtlaw.com/en/insights/2024/8/no-need-for-seeking-alpha-to-seek-registration)).
- **Expect broader rules in the EU.** MiCA requires crypto advice to be suitable for the client ([DOC: MiCA Art. 81](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-81-providing-advice-crypto-assets)), and ESMA says that perimeter is broader than under MiFID II ([DOC: ESMA Q&A](https://www.esma.europa.eu/node/232187)).
- **Disclose positions.** MiCA prohibits spreading misleading price signals and voicing opinions while holding undisclosed positions ([DOC: MiCA Art. 91](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-91-prohibition-market-manipulation)).
- **Follow UK promotion rules.** UK crypto promotions carry mandatory risk warnings and cooling-off rules ([DOC: FCA PS23/6](https://fca.org.uk/news/press-releases/fca-introduces-tough-new-rules-marketing-cryptoassets)).
- **Product rules:** no "buy" buttons or exchange referrals next to predictions; no "will go up" or "guaranteed" language; publish the methodology and track record.

## Open questions to settle before building

| # | Question | Why it matters | Default if unanswered |
|---|---|---|---|
| 1 | Is the headline product "which coins beat the others" (ranking) or "will coin X go up" (absolute)? | Ranking is where the evidence is; absolute altcoin calls are mostly a BTC call times beta | Ranking for altcoins; absolute up/flat/down only for BTC/ETH |
| 2 | Is "no call" acceptable to users when the model is unsure? | Abstention lifts accuracy from about 53% to the high 50s on confident calls | Yes; show "no strong signal" |
| 3 | Which coins, and how many? | Long-tail coins add wash-trading and pump risk and thin data | Liquid top ~50 plus BTC/ETH; long tail excluded or flagged |
| 4 | Confirm horizons: 1 day, 3 days, 1 week, 4 weeks; "hours" as volatility only? | Hourly direction lacks support after costs | As stated |
| 5 | Which jurisdictions and users (EU, UK, US, elsewhere)? | Decides MiCA advice and promotion rules, risk warnings, and whether personalisation is possible | Impersonal output, global risk warnings, legal review before launch |
| 6 | Free public product or paid subscription? Any exchange referral links? | Changes the data-licence tier and regulatory exposure | Paid or free without referrals; commercial licences either way |
| 7 | What monthly data budget is acceptable: about $230 for research, about $800 plus quotes for commercial v1? | Determines whether on-chain flows and unlock data are in v1 | Prototype first; buy only the licences whose features pass validation |
| 8 | Will you publish a full public track record, including losses? | Main credibility mechanism; supports the publisher-style regulatory posture | Yes, append-only |
| 9 | Do you or the business hold positions in covered coins? | MiCA Art. 91 disclosure; conflict-of-interest policy | Disclose, and adopt a no-trading-ahead rule |
| 10 | Which stack hosts the ingest and API services: the existing Java/Spring Boot + MongoDB services, or Python alongside the models? | The ingest pipeline is language-agnostic; the modelling tooling is Python-native; datasketch LSH supports a MongoDB backend | Python modelling service; ingest wherever the team is fastest |
| 11 | Is 15–60 second news latency acceptable, or is listing-speed (seconds) required? | Seconds cost $500–2,500 per 30 days and only matter for trading | 15–60 seconds |
| 12 | May headlines and snippets be sent to a paid hosted LLM API? | Licence terms for news text; data residency | Yes, paid tier only, headline + snippet only |
| 13 | Who reviews vendor terms (exchange APIs, CryptoPanic, Tree News, DefiLlama, Coin Metrics) for commercial display of derived signals? | Several terms were unreadable or unverified in this research | Legal review before any commercial launch |

## Conclusion

The brief asks for a "solid reason" behind each prediction, and the evidence changes what solid can mean. A causal story about why the price must move is not a solid reason. A solid reason names a factor with peer-reviewed out-of-sample support, says how often that pattern has worked, and comes from a model that is allowed to stay silent. Held to that standard, the product's real edge is honesty: calibrated probabilities a few points above a coin flip, a public track record, and evidence labels that separate "peer-reviewed factor" from "vendor rule of thumb". This is also the posture that keeps an impersonal publisher on the right side of advice rules.

2026 is the most useful lesson in the notes. It was a live out-of-sample test of the narratives that dominated 2024–2025: the global-M2 lag, the ETF bid, the treasury-company bid and the halving clock. Each of them weakened, reversed or broke. Any product that had hard-coded them as reasons would have been confidently wrong all year. That argues for regime-aware models that are continuously re-validated and allowed to go quiet. It also argues for a news module valued for how fast it re-scores and how honestly it explains, not for foresight, because the price so often moves before the headline does.
