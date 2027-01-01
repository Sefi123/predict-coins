# News, Scheduled Events and Market Sentiment as Crypto Price-Prediction Signals

Research date: 30 Dec 2026. Scope: what news, events and sentiment mean for price and how to score them. News-feed ingestion engineering is out of scope; another researcher covers it. This is requirements research, not investment advice.

**Evidence-strength labels used throughout:**
- **[PR]** peer-reviewed journal or refereed conference
- **[WP]** working paper or preprint (SSRN, arXiv, NBER, central-bank staff report)
- **[THESIS]** student thesis
- **[IND]** industry or vendor research (possible commercial bias)
- **[PRAC]** practitioner belief, blog, exchange education content or news report
- **[DOC]** official vendor or API documentation

Items marked "(canonical ref, not re-fetched)" are well-known references cited from their stable home URL; I did not re-open them in this session.

---

## Q1. Event taxonomy: which news and events move crypto prices, by how much, how fast, and whether drift continues

### Takeaway
Negative and "hard" events move prices the most and the fastest: bans and securities-law treatment, hacks, exchange insolvency, and supply shocks such as team token unlocks. Reactions happen within minutes to hours. A large share of the move often happens before the news is public, through leakage or a run-up. Positive events such as exchange listings produce short-lived abnormal returns that tend to reverse within days. Macro news effects on BTC have grown over time but remain contested. The model should treat each event type as a prior with a sign, a typical magnitude and a decay half-life, not as a permanent level shift.

### Cited Findings

**Regulatory actions (bans, securities law, legal frameworks)**
- [PR/WP] In Auer & Claessens (BIS Quarterly Review, Sept 2018), news about general bans or about treating crypto under securities law had the largest negative effect. AML/CFT news came next. Vague official warnings and CBDC news had no measurable effect. News establishing tailored legal frameworks for crypto or ICOs coincided with strong gains. — [BIS QR Sept 2018](https://bis.org/publ/qtrpdf/r_qt1809f.htm); updated as [CESifo WP 8228](https://www.cesifo.org/DocDL/cesifo1_wp8228.pdf); [VoxEU summary](https://cepr.org/voxeu/columns/regulating-cryptocurrencies-assessing-market-reactions)
- [PR/WP] Reaction speed: after a 2018 Japanese FSA order to exchanges, bitcoin fell about 16% in the five minutes around the announcement. The paper also shows the 2017 SEC Bitcoin-ETF rejection in intraday data. National actions spill over across borders despite segmented markets and local price premia. — [BIS QR Sept 2018](https://bis.org/publ/qtrpdf/r_qt1809f.htm)
- [WP] A 2025 event study filed as input to the SEC Crypto Task Force finds that reactions to SEC actions vary with market sentiment and with asset traits: size, age, volatility and illiquidity. — [SEC CTF input, 19 Feb 2025](https://www.sec.gov/file/ctf-input-arte-2025-02-19)
- [WP] Bonaparte & Bernile (2023) find no significant long-term price effect of regulatory news, but do find effects on volatility and volume. This comes from a search summary; I did not open the paper. — [SSRN author page](https://papers.ssrn.com/author=3582324)

**Political / US crypto policy (2025–2026)**
- [PRAC/news] Trump signed the Strategic Bitcoin Reserve executive order on 6 Mar 2025. The reserve is funded only with BTC the government already holds from forfeitures, and that BTC will not be sold. — [White House fact sheet](https://www.whitehouse.gov/fact-sheets/2025/03/fact-sheet-president-donald-j-trump-establishes-the-strategic-bitcoin-reserve-and-u-s-digital-asset-stockpile/)
- [PRAC/news] BTC fell about 6% on the order, from $90,400 to $84,979 per CoinMarketCap data, because traders had expected new purchases. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-plunges-trump-strategic-bitcoin-reserve-eo); [Fortune](https://fortune.com/crypto/2025/03/07/bitcoin-price-drop-trump-strategic-crypto-reserve/)
- Other outlets reported about 4% ([Gulf News](https://gulfnews.com/business/markets/trump-signs-order-creating-bitcoin-reserve-and-crypto-stockpile-1.500054447)) and about 5% ([Kitco](https://www.kitco.com/opinion/2025-03-07/bitcoin-strategic-reserve-confirmed-what-it-means-market)). [Euronews](https://www.euronews.com/2025/03/07/bitcoin-falls-as-trumps-executive-order-disappoints-crypto-enthusiasts) partly attributes the fall to trade-war-driven equity weakness.
- *Lesson:* for policy news, the surprise relative to expectations matters more than whether the news sounds bullish.

**Exchange listings (the "Coinbase effect")**
- [PR, extended abstract] Li, Luo, Wang & Wei, "Cryptocurrency Exchange Listings" (AFT 2025): short-run abnormal returns after listings are positive on both Coinbase and Binance, and significantly larger on Coinbase. The authors read this as certification by a better-regulated venue. The extended abstract gives no magnitudes, sample size or reversal tests; the full version is on SSRN. — [Dagstuhl LIPIcs AFT 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html)
- [IND] Messari (2021): Coinbase listings averaged a 91% gain over the first 5 days, the largest post-listing response of any major exchange (Binance, FTX, OKEx, Kraken, Gemini), even after removing outliers. The sample is from the 2021 bull market. — [CoinDesk on Messari](https://www.coindesk.com/markets/2021/04/07/coinbase-effect-means-average-91-token-price-gain-in-5-days-messari-says/)
- [PRAC] One analysis found 5-day average returns of about 29% after Coinbase listing announcements, and slightly negative returns after Binance and Gemini announcements. — [Fortune, Apr 2021](https://fortune.com/2021/04/07/coinbase-ipo-crypto-boom/)
- [IND] Coin Metrics is more sceptical. It finds a brief average bump of about 10% after announcement. Mean and median benchmark-adjusted returns range from -1% to +14%, and 10-day moves mostly follow the broader market trend. — [Coin Metrics, "Digital Alchemy"](https://coinmetrics.io/?p=3693)
- [THESIS] Nine of ten event windows show significantly positive CAARs (Coinbase listings). — [Erasmus thesis](https://thesis.eur.nl/pub/59675/Final-Draft.pdf)
- [THESIS/WP] In 390 cross-listings across 11 centralized exchanges (2020–21), abnormal returns are significantly positive before the event and turn negative from day 1 after. That pattern means a run-up, then reversal. The source attribution is uncertain: it surfaced in a search over [Erasmus thesis (Laucht)](https://thesis.eur.nl/pub/65625/Laucht_603384_Thesis.pdf) and [Loyola/J. Li slides](https://loyola.edu/_media/sellinger-business/documents/academics/departments/finance/wealth-management-conference/speakers/J_Li.pdf). Verify before use.

**Hacks and exploits**
- [WP] New York Fed Staff Report 1153 on DeFi hacks:
  - About 36% of the total 24-hour price decline (about 27%) happens before the news becomes common knowledge.
  - The protocol's governance token shows significant negative returns hours before the announcement.
  - [NY Fed SR 1153](https://newyorkfed.org/medialibrary/media/research/staff_reports/sr1153.pdf)
- [WP] Across 173 breaches of crypto projects (2020–23), abnormal returns are significantly negative, most of all for financial projects and small-cap projects. A 2012–21 study finds a -1.51% BTC price move on the day of a cyberattack on an exchange. Another finds that hacks reduce BTC returns and raise volatility. — [arXiv 2602.07046](https://arxiv.org/html/2602.07046v2); [Brunel WP on cyber-attacks](https://www.brunel.ac.uk/economics-finance-and-accounting/research/pdf/2003-Feb-GMC-Cyber-attacks-and-Cryptocurrencies.pdf); [Tyler Moore et al.](https://tylermoore.utulsa.edu/jfr26.pdf) (these come from a search summary, and each number's attribution to a specific PDF is not individually verified)
- [WP] Contrary evidence:
  - A Tether-focused study of 44 breaches (2017–25) finds no significant effect on the USD/BTC price.
  - A 2026 arXiv paper using block-bootstrap inference on 31 events (2019–25) finds no significant CAR differences across event categories. It argues that earlier parametric tests overstated significance.
  - [arXiv 2602.07046](https://arxiv.org/html/2602.07046v2)
- [WP] Related: DeFi crime events also hurt DAO governance tokens. — [arXiv 2510.00669](https://arxiv.org/pdf/2510.00669)

**Exchange insolvency / contagion (FTX, Terra)**
- [PR] Yousaf & Goodell (FTT/FTX): almost all tokens began a persistent bearish trend on the event day, based on AR and CAR. This is drift, not a one-day shock. — [Kean digital commons](https://digitalcommons.kean.edu/keanpublications/135); [Finance Research Letters via IDEAS](https://ideas.repec.org/a/eee/finlet/v54y2023ics1544612323000788.html)
- [PR] In a 12-day window (t-4 to t+7) across asset classes, average abnormal returns were not significant for equities, FX, or most cryptos other than BTC and ETH. Gold had positive abnormal returns, consistent with a flight to safety. — [Alpha Architect summary](https://alphaarchitect.com/2023/04/ftx-collapse/); [IDEAS](https://ideas.repec.org/a/eee/finlet/v67y2024ipas1544612324007773.html)
- [PR] Galati, Webb & Webb (Finance Research Letters 2024): the FTT collapse spread contagion across exchanges, and the Terra/LUNA collapse around 12 May 2022 spread contagion across major cryptocurrencies. — [Galati et al. 2024 FRL PDF](https://cris.unibo.it/retrieve/f3c23657-1227-46c9-82c1-4df49849a1d4/Galati%20et%20al.%202024b_FRL.pdf); [UOW record](https://ro.uow.edu.au/test2021/12016)

**Influential-person tweets (Musk)**
- [PR] Ante (2023), *Technological Forecasting & Social Change* 186, studies 47 crypto-related Musk tweets. Abnormal returns and volume are significantly positive overall. Price effects are significant only for Dogecoin, because positive and negative BTC tweets cancel out. Single BTC tweets moved price by up to about 16.9% in either direction. — [IDEAS/RePEc](https://ideas.repec.org/a/eee/tefoso/v186y2023ipas0040162522006333.html)
- [WP, Ante's earlier version] Reaction speed:
  - Musk's "#bitcoin" bio change: +6.31% BTC abnormal return in 30 minutes and +18.99% in 4 hours.
  - "One word: Doge": +8.16% DOGE in 5 minutes, peaking at +17.31% after 60 minutes.
  - Not every tweet produced significant returns.
  - [Oxford Business Law Blog](https://blogs.law.ox.ac.uk/business-law-blog/blog/2021/04/musk-effect-cryptocurrency-markets)
- [THESIS] For DOGE tweets (2019–22), meme tweets had -9.43% abnormal returns and non-meme or informative tweets +11.41%. — [Kent undergraduate journal](https://media.www.kent.ac.uk/se/29936/KheireddineAdeyemiCryptocurrancyimpactsofTweeting.pdf)
- [WP] An arXiv statistical-learning study weights influencer tweets by credibility. — [arXiv 2112.08579](https://arxiv.org/pdf/2112.08579)

**Token unlocks (supply events)**
- [IND, market maker with hedging-product incentive] Keyrock studied about 16,000 unlock events across 40 tokens:
  - About 90% of unlocks create negative price pressure, regardless of size or type.
  - Declines often begin about 30 days before the unlock and accelerate in the final week.
  - Prices typically stabilise within about 14 days after large unlocks.
  - Ranked by recipient type: team unlocks are worst (cited at -25%, with the window undefined), investor and community unlocks are moderate, and ecosystem unlocks are mildest (about +1.18% after the unlock).
  - Larger unlocks drop about 2.4x more sharply, but the effect weakens once scaled for relative size. Linear vesting disrupts less than cliffs.
  - The data period, significance tests and mean vs median are not reported.
  - [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)
- [IND/PRAC] Vendor summaries describe the direction as consistently negative but usually modest: a few percentage points against comparable tokens. Linear vesting gives lower volatility than date-specific (cliff) vesting. — [Streamflow](https://streamflow.finance/blog/do-token-unlocks-cause-price-drops); [Offchain Data](https://offchaindata.substack.com/p/the-optimal-token-vesting-schedule)

**Macro news (FOMC, CPI, NFP)**
- [WP] New York Fed Staff Report 1052 (intraday): unlike other US asset classes, Bitcoin is orthogonal to monetary and macroeconomic news. This reflects an earlier sample. — [NY Fed SR 1052](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1052.pdf)
- [WP/PR] A newer intraday study (2015–2025) finds:
  - Volatility, volume and bid-ask spreads rise significantly around FOMC, CPI and NFP releases.
  - Non-headline CPI and NFP surprises matter more than headline surprises.
  - The source attribution comes from a search summary; candidate sources are [RWA Times summary](https://rwatimes.substack.com/p/how-do-cryptocurrencies-price-economic) and a 2025 *Review of Economics & Finance*-type listing at [IDEAS](https://ideas.repec.org/a/eee/reveco/v103y2025ics1059056025006720.html).
- [IND, second-hand] Block Scholes reportedly found that CPI surprises explained about 25% of BTC's first-hour return variation from 2020 onward, and that sensitivity faded to near zero in 2026. I could not verify this against the primary source. — [FinanceFeeds](https://financefeeds.com/how-macro-events-move-crypto/)
- [PRAC] BTC shows abnormal volatility in the hour before and the hour of the FOMC statement (hourly data, 2020). — [Interdax/Medium](https://medium.com/interdax/how-do-fomc-announcements-affect-bitcoin-9f975de87cb3)
- [WP] A related arXiv paper studies monetary policy and monetary-policy uncertainty effects on crypto. — [arXiv 2311.10739](https://arxiv.org/pdf/2311.10739)

**Asymmetry**
- [WP review] Negative events tend to affect crypto prices more than positive ones. — [arXiv 2602.07046](https://arxiv.org/html/2602.07046v2)

### Inferences
- **Event-impact priors table.** Each event type should carry a sign, a magnitude band and a half-life, stored as an `event_type → (sign, magnitude band, half-life)` prior. Illustrative values:
  - Regulatory ban or securities action: negative, large, minutes to hours.
  - Tailored legal-framework news: positive.
  - Vague warnings: about zero.
  - Exchange listing on a top regulated venue: positive, decays and reverses over days.
  - Hack of a protocol: negative for its own token; small or insignificant for BTC.
  - Exchange insolvency: negative, persistent drift, spills over to exchange tokens.
  - Team cliff unlock: negative, starting weeks before.
  - Macro release: raises volatility, sign depends on the surprise.
- **Pre-announcement leakage is large** (36% of DeFi hack moves, listing run-ups). A news-triggered model will often be late. Pair news with price, volume and order-flow anomaly features so the model can explain a move that has already started rather than claim to predict it.
- **Surprise vs expectation.** The Strategic Bitcoin Reserve and ETF examples show that the expectation must be modelled, not only the headline polarity. Sources for expectations include prior news volume, prediction-market odds and price run-up.
- **Effects are larger for small caps and illiquid tokens.** Hacks, Dogecoin and Musk tweets, and listings all show this. Altcoin predictions should weight event signals more heavily than BTC predictions do.

### Gaps
- Stablecoin depegs (USDC/SVB March 2023, UST): no event study with magnitudes was found in this session.
- ETF approvals beyond the BTC spot ETF are not covered: no rigorous study was found for the ETH spot ETF (2024) or for later altcoin ETFs (2025–26).
- Protocol upgrades and hard forks (e.g., Ethereum Merge, Dencun, Pectra): no event study found.
- Partnership announcements: no study found.
- Exchange delistings: no rigorous study found. The listing literature dominates.
- Halving: only industry commentary was found (see Q2). With n=4 events, any statistical claim is weak.
- The often-quoted "first-day return 32.8% Coinbase vs 22.7% Binance" appeared only in a search-engine summary and is not in the Dagstuhl extended abstract. Treat it as unverified.
- The Tie's reported threshold ("unlocks above 100% of average daily volume weigh on price") was seen only second-hand. Unverified.

---

## Q2. "Buy the rumour, sell the news" for scheduled events

### Takeaway
For widely anticipated positive events, the evidence (mostly event-specific, with few systematic tests) shows a pattern: price runs up beforehand and then stalls or falls on or after the event. Examples are the BTC spot-ETF approval in Jan 2024, the Strategic Bitcoin Reserve order in Mar 2025, and exchange listings. Scheduled negative events such as token unlocks show the mirror image: selling begins weeks before. Halving evidence is anecdotal.

### Cited Findings
- [WP/proceedings] An event study of the January 2024 US spot-BTC ETF approval finds:
  - Statistically significant abnormal returns in the pre-event period, which the authors link to "buy the rumor, sell the news".
  - Expectations were largely priced in before the announcement date.
  - This is a single, lightly sourced proceedings paper.
  - [RSU proceedings 2026](https://rsucon.rsu.ac.th/files/proceedings/RSUSOC2026/IN26-111.pdf)
- [PRAC/news] BTC after the ETF approval (approved 10 Jan 2024, trading began 11 Jan):
  - Fell 6.8% between 11 and 12 Jan per [Cointelegraph](https://cointelegraph.com/news/bitcoin-price-sells-off-after-etf-approval-have-investors-turned-bearish).
  - Fell about 12–15% over the same period per [FXStreet](https://fxstreet.com/cryptocurrencies/news/bitcoin-etf-launch-a-turning-point-or-a-teething-stage-202401151200). The sources disagree on magnitude.
  - Analysts attributed the fall to profit-taking by short-term traders and whales after the prior surge. — [Nasdaq](https://www.nasdaq.com/articles/cryptos:-why-did-spot-bitcoin-etf-approval-cause-prices-to-decline)
  - A K33 analyst said the fake-approval tweet "rehearsal" favoured a sell-the-news reaction. — [FXStreet week-ahead](https://fxstreet.com/cryptocurrencies/news/week-ahead-bitcoin-etf-launch-sell-the-news-event-or-bull-rally-extension-202401150519)
- [PRAC] Kitco framed the March 2025 Strategic Bitcoin Reserve dip explicitly as "buy the rumor, sell the news". — [Kitco](https://www.kitco.com/opinion/2025-03-07/bitcoin-strategic-reserve-confirmed-what-it-means-market)
- [THESIS/WP] Exchange cross-listings show positive pre-event abnormal returns that turn negative from day 1 after. (Source attribution uncertain; see Q1.) [Erasmus thesis](https://thesis.eur.nl/pub/65625/Laucht_603384_Thesis.pdf)
- [IND] For token unlocks, price pressure begins about 30 days before, accelerates in the final week and stabilises about 14 days after. — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)
- [IND] Halving: WisdomTree says halvings have historically led to an initial price increase, with the increase multiple declining over time. It gives about 16x from 1.0x by 990 days after the first halving as an example. This is commentary, not a statistical test. — [WisdomTree Jan 2024 review](https://www.wisdomtree.com/us/insights/blog/january-2024-month-in-review-us-spot-bitcoin-etfs-approved)

### Inferences
- Model scheduled events with three phases: an anticipation window (run-up or sell-off, weeks before), the event (often a reversal), and a post-event window (normalisation over days to two weeks).
- Run-up size before the event is a candidate feature. A large run-up raises the probability of a sell-the-news reversal.
- For the product's "reason" text, an honest explanation of a scheduled positive event is often: "event largely priced in; historical pattern is post-event weakness".

### Gaps
- I found no peer-reviewed, multi-event systematic study of sell-the-news across many scheduled crypto events: mainnet launches, ETF decisions, halvings and governance votes.
- No rigorous halving event study was found. The sample (4 halvings) is too small for inference anyway.

---

## Q3. Sentiment and attention measures, and whether they predict returns

### Takeaway
The strongest peer-reviewed evidence concerns attention, not polarity. Liu & Tsyvinski (RFS 2021) show that Google-search and Twitter attention predict next-week BTC returns, while negative attention such as "bitcoin hack" searches predicts lower returns. Twitter polarity results are mixed: one peer-reviewed Granger-causality result is positive, and several working papers find nulls. Tweet volume predicts volume and volatility more reliably than returns. The Crypto Fear & Greed Index is mostly built from price-derived inputs and shows weak, regime-dependent contrarian power. Funding-rate "sentiment" evidence is anecdotal.

### Cited Findings

**Investor attention (Google Trends, Wikipedia, Twitter counts)**
- [PR] Liu & Tsyvinski, "Risks and Returns of Cryptocurrency", *Review of Financial Studies* 34(6):2689–2727 (2021); NBER WP 24877 (2018):
  - Only crypto-specific factors, namely momentum and investor-attention proxies, consistently explain crypto returns. Crypto returns do not co-move with traditional asset classes.
  - A one-standard-deviation rise in this week's Google searches predicts a +1.84% BTC return the next week.
  - A higher "Bitcoin hack" search ratio (negative attention) predicts lower future returns.
  - Twitter is also used as an attention proxy.
  - [NBER w24877](https://www.nber.org/system/files/working_papers/w24877/w24877.pdf); [VoxEU column](https://cepr.org/voxeu/columns/risks-and-returns-cryptocurrencies); [SSRN](https://papers.ssrn.com/abstract=3226806)
- [PR] Kristoufek (2013), "BitCoin meets Google Trends and Wikipedia", *Scientific Reports* 3:3415. Search queries and Wikipedia views are strongly correlated with BTC price, with a bidirectional, bubble-amplifying feedback. (Canonical ref, not re-fetched.) — [Scientific Reports](https://www.nature.com/articles/srep03415)
- [WP] Tweet counts, not sentiment, are the significant driver of next-day BTC trading volume and realised volatility. — [Univ. of Reading PDF](https://centaur.reading.ac.uk/80420/1/Twitter.Bitcoin.pdf)

**Twitter/X polarity**
- [PR] A study in the *Journal of International Financial Markets, Institutions & Money* (2020) of the nine largest cryptocurrencies finds that Twitter sentiment has predictive power under bilateral Granger-causality tests. Which coins carry the effect needs checking in the full text. — [core.ac.uk PDF](https://core.ac.uk/download/391332344.pdf)
- [WP] Kaminski (MIT Media Lab): dynamic Granger analysis does not confirm a causal effect of emotional tweets on BTC prices. — [arXiv 1406.7577](https://www.arxiv.org/pdf/1406.7577v3)
- [WP] A LASSO-VAR study finds that social-media sentiment does not Granger-cause crypto returns. — [arXiv 2210.00883](https://arxiv.org/pdf/2210.00883)
- [THESIS] Some theses find one-way sentiment-to-BTC Granger causality at about a 2-day lag. — [Erasmus thesis](https://thesis.eur.nl/pub/65709/Final.Version.pdf); [Nova SBE thesis](https://run.unl.pt/bitstreams/eb84cb90-7307-4cf0-8ec4-9ce45d23a1cc/download)
- [WP] LLM-detected buy and not-buy signals from crypto news outlets' and influencers' tweets (Alizadeh et al., arXiv Nov 2024):
  - Aggregated over the prior 24 hours, the signal Granger-causes price moves for the top three coins, with a lag of at least 6 hours.
  - Results are mixed across coins and periods. No effect sizes appear in the abstract.
  - [arXiv 2411.05577](https://arxiv.org/abs/2411.05577)

**Crypto Fear & Greed Index (alternative.me)**
- [DOC] Methodology, BTC-only index scored 0–100 and updated daily:
  - Volatility 25%: current volatility and max drawdown compared with 30- and 90-day averages.
  - Market momentum and volume 25%.
  - Social media 15%: Twitter hashtag post counts and interaction rate. Reddit is not yet live.
  - Surveys 15%: currently paused.
  - BTC dominance 10%: a rise means fear.
  - Google Trends 10%.
  - The page does not say how weights are reallocated while surveys are paused. The reading on 30 Dec 2026 was 10 (Extreme Fear).
  - [alternative.me](https://alternative.me/crypto/fear-and-greed-index/)
- [PRAC] A QuantInsti backtest on every daily reading since Feb 2018 finds a forward relationship between -0.08 and +0.30, which could be zero. It is slightly positive, consistent with momentum rather than contrarian behaviour. — [QuantInsti](https://blog.quantinsti.com/crypto-sentiment-analysis/)
- [PRAC] After 7-day streaks, average 90-day forward BTC returns were about +149% after Extreme Greed, +126% after Greed and +5% after Extreme Fear. Every cycle low showed extreme fear, but not every extreme-fear episode was a low. — [MEXC analysis](https://www.mexc.com/news/1197268)
- [IND] CryptoQuant: extreme fear showed positive median 30-day forward returns in 2025–2026 but weaker results in other periods. The relationship is regime-dependent. — [CryptoQuant Quicktake](https://cryptoquant.com/insights/quicktake/6b13d09396dd7559820907db)
- [PRAC] Retail and exchange pieces argue the contrarian "buy extreme fear" case using hand-picked episodes. — [KuCoin](https://www.kucoin.com/blog/what-happens-when-the-crypto-fear-greed-index-hits-extreme-fear); [Bitcoin Magazine](https://bitcoinmagazine.com/markets/how-a-bitcoin-fear-and-greed-index-trading-strategy-beats-buy-and-hold-investing)

**Funding rate as sentiment**
- [IND] K33 Research (Sept 2024): after the 30-day average BTC perpetual funding rate turned negative, the average 90-day return was 79% and the median 55%. It was only the 7th such episode since 2018, so the sample is very small. — [The Block](https://www.theblock.co/post/315831/perp-signal-bitcoin-bottom-bullish-year-end-k33)
- [IND] A later report found funding negative for 66 straight days while BTC rallied. It attributes this to institutional basis and hedging mechanics, not bearishness, so funding mixes plumbing with sentiment. — [Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/bitcoins-81k-rally-comes-amid-124816672.html)
- [WP] The funding mechanism exists to tether the perpetual price to spot. — [arXiv 2212.06888](https://arxiv.org/pdf/2212.06888)
- [PRAC] Exchanges teach elevated funding as a sign of bullish, crowded positioning. — [OKX Learn](https://www.okx.com/en-us/learn/bitcoin-funding-rates-market-sentiment)

### Inferences
- **Attention (volume of mentions or searches) should be a first-class feature,** separate from polarity. It has the best peer-reviewed support, for returns via Liu & Tsyvinski and for volume and volatility via Reading.
- **Topic-conditioned attention adds signal.** Negative-topic attention, such as hack or ban searches and mentions, should be tracked separately because it predicts the opposite sign.
- **Fear & Greed is partly redundant.** About 50% of its weight comes from price-derived volatility and momentum. If the model already uses price features, F&G adds mostly the social and Trends parts, so use it as a regime label or explanation, not as a core predictor.
- **Use F&G and funding extremes only as regime-conditioned, low-weight contrarian flags,** with explicit backtesting per regime.

### Gaps
- No peer-reviewed out-of-sample test of the alternative.me F&G index or of funding-rate predictability was found.
- Reddit- and Telegram-specific return-predictability studies were not reached in this session.
- Wikipedia page views as a separate predictor beyond Kristoufek (2013) are not covered.
- The Gessie (2018–2025) F&G study was seen only via a Binance summary. Not verified.

---

## Q4. NLP / LLM methods to score crypto news and social text

### Takeaway
Use a layered approach:
- Lexicon methods such as VADER: cheap baseline, weak on crypto slang.
- Finance-domain transformers such as FinBERT: news-style text.
- Crypto-social transformers such as CryptoBERT: tweets, Telegram, StockTwits.
- LLM headline scoring: the strongest published stock-market result, Lopez-Lira & Tang. It is decaying as adoption spreads, and crypto-specific evidence is early-stage.

Pump-and-dump detection is well studied: real-time detection takes seconds. Peer-reviewed crypto-specific work is thin for entity linking, deduplication, source-credibility weighting and bot detection.

### Cited Findings

**Lexicon and finance models**
- [PR] VADER (Hutto & Gilbert, ICWSM 2014): a rule- and lexicon-based sentiment model tuned for social-media text. (Canonical ref, not re-fetched.) — [ICWSM](https://ojs.aaai.org/index.php/ICWSM/article/view/14550)
- [WP] FinBERT (Araci 2019): BERT further trained on financial text and fine-tuned on Financial PhraseBank for positive, negative and neutral labels. A public checkpoint exists at ProsusAI. (Canonical ref, not re-fetched.) — [arXiv 1908.10063](https://arxiv.org/abs/1908.10063); [HF ProsusAI/finbert](https://huggingface.co/ProsusAI/finbert)

**Crypto-specific model**
- [DOC/PR] CryptoBERT (ElKulako):
  - Base model: VinAI BERTweet-base, further trained on about 3.2M de-duplicated crypto social posts longer than 4 words.
  - Sources: StockTwits about 1.875M, Telegram about 664K (5 exchange groups), Reddit about 172K, Twitter about 496K.
  - Labels: Bearish, Neutral, Bullish. Recommended max length 128 tokens. MIT licence.
  - No accuracy metrics on the model card. Associated IEEE paper 10223689.
  - [HF model card](https://huggingface.co/ElKulako/cryptobert); [IEEE](https://ieeexplore.ieee.org/document/10223689)

**LLM-based news scoring**
- [WP, widely cited] Lopez-Lira & Tang, "Can ChatGPT Forecast Stock Price Movements?":
  - ChatGPT labels each headline good, bad or neutral for the named firm.
  - These scores significantly predict out-of-sample daily US stock returns and subsume traditional sentiment methods.
  - Predictability is stronger for smaller stocks and after negative news.
  - A later version finds strategy returns decline as LLM adoption rises, consistent with improving price efficiency.
  - [arXiv 2304.07619](https://arxiv.org/abs/2304.07619); [UCLA Anderson PDF](https://www.anderson.ucla.edu/sites/default/files/document/2024-04/4.19.24%20Alejandro%20Lopez%20Lira%20ChatGPT_V3.pdf)
- [WP] LLM-detected signals from crypto news-outlet and influencer tweets Granger-cause prices for the top three coins with a lag of at least 6 hours; results are mixed elsewhere. — [arXiv 2411.05577](https://arxiv.org/abs/2411.05577)
- [PR] Short-term crypto price forecasting from news headlines. — [Frontiers in Blockchain 2025](https://www.frontiersin.org/journals/blockchain/articles/10.3389/fbloc.2025.1627769/pdf)
- [PR] Compares LLMs with NLP models for sentiment on crypto news articles. — [MDPI *Big Data & Cognitive Computing* 8(6):63](https://api.crossref.org/works/10.3390%2FBDCC8060063)
- I did not read these two papers' full results.

**Manipulation, pump-and-dump and credibility**
- [PR] La Morgia et al. (ACM TOIT 2023; ICCCN 2020):
  - Their ML detector flags Telegram-organised pump-and-dumps within 25 seconds of onset, with F1 of 94.5% (journal) or 92% (conference). The prior state of the art took about 30 minutes with F1 of 60.5%.
  - The dataset covers more than 1,000 confirmed events from 20 Telegram groups.
  - Detection uses market microstructure, not message text.
  - [arXiv 2105.00733](https://arxiv.org/abs/2105.00733); [arXiv 2005.06610](https://arxiv.org/html/2005.06610v2)
- [WP] Real-time ML pump detection and Telegram-driven manipulation are studied further in [arXiv 2412.18848](https://arxiv.org/html/2412.18848v2) and [arXiv 2609.01176](https://arxiv.org/pdf/2609.01176). The latter notes that much prior work does not release labelled Telegram messages.
- [WP] Statistical-learning credibility weighting of influencer tweets for crypto valuation. — [arXiv 2112.08579](https://arxiv.org/pdf/2112.08579)
- [PR] Influencer tweet content type (meme vs informative) changes the sign of the effect for DOGE. — [Kent](https://media.www.kent.ac.uk/se/29936/KheireddineAdeyemiCryptocurrancyimpactsofTweeting.pdf)

### Inferences
**Recommended scoring pipeline (requirement level):**
1. **Entity linking.** Map each item to coin IDs using ticker, name, contract address and project handles. Disambiguate tickers that are common words.
2. **Near-duplicate clustering.** Count a story once and keep its first-seen timestamp. Story count across sources becomes an attention feature.
3. **Event-type classification.** Use the Q1 taxonomy so that event-specific priors apply.
4. **Polarity and expected direction per coin.** Use an LLM prompt in the Lopez-Lira style ("good, bad or neutral for coin X in the next N hours, and why"). Cross-check with FinBERT or CryptoBERT.
5. **Novelty and surprise.** Compare against prior coverage and the existing price run-up.
6. **Source credibility weight.** Base it on the source's historical predictive hit-rate.
7. **Manipulation and bot filter.** Look for coordinated bursts, new accounts and pump-group signatures. Down-weight, or emit a "manipulation risk" flag instead of a bullish signal.

**LLM caveats:**
- **Look-ahead bias.** An LLM may have seen post-period outcomes during training, so backtests must use news dated after the model's training cutoff.
- **Alpha decay.** Lopez-Lira & Tang show predictability weakens as LLM adoption spreads.
- **Explanations.** The LLM's own rationale can supply the product's required "reason" text, but it must be grounded in cited news items and measured features.

### Gaps
- No peer-reviewed benchmark was found comparing VADER, FinBERT, CryptoBERT and LLMs on crypto return prediction, as opposed to label accuracy. CryptoBERT publishes no accuracy figures.
- No crypto-specific literature was reached on entity linking, news deduplication or source-credibility scoring. Generic NLP methods would apply.
- Bot-account prevalence in crypto Twitter: I believe the JIFMIM 2020 Twitter study addresses bots, but did not verify it this session.

---

## Q5. Upcoming-event calendars (scheduled-event data)

### Takeaway
Token-unlock schedules are the best-structured forward-looking event data, with a documented API (Tokenomist). Macro calendars (FOMC, CPI, NFP) are public. Coin-level event calendars, governance-vote APIs and exchange listing feeds exist, but their API terms and pricing were not verified in this session.

### Cited Findings
- [DOC] Tokenomist (formerly Token Unlocks; docs still at unlocks.app):
  - Endpoints include Unlock Events and Upcoming Unlock Events.
  - Coverage depth (number of tokens, how far ahead) scales with plan.
  - [Tokenomist API docs](https://docs.tokenomist.ai/api-documents/introduction); [API endpoints](https://docs.tokenomist.ai/api-documents/api-endpoints); [legacy docs](https://docs.unlocks.app/api-documents/introduction)
- [DOC] Tokenomist pricing (prices shown as discounted from list; verify):
  - Free: $0, limited data.
  - Pro: $69/mo ($828/yr), 1,000 API calls/month, ±1 year of supply data. API access was added to Pro on 21 Jul 2026, and credits rose from 300 to 1,000 in Sept 2026.
  - Standard API: $249.95/mo, 50,000 calls/month, 4 years of data. One page shows a struck-through $749.95.
  - Elite: $449.95/mo, 500,000 calls/month.
  - Enterprise: custom.
  - [Tokenomist pricing](https://tokenomist.ai/pricing?redirect=%2Faave); [llms.txt](https://tokenomist.ai/llms.txt); [changelog](https://docs.tokenomist.ai/changelog)
- [DOC] Google Trends API (alpha) is relevant to attention around events (see Q6). — [Google](https://developers.google.com/search/apis/trends)

### Inferences
- Minimum calendar inputs for the product:
  - Token unlocks: date, % of circulating supply, recipient type and cliff vs linear. All of these matter, per Keyrock.
  - Macro release dates.
  - Exchange listing announcements.
  - Governance votes.
  - Network upgrades.
  - ETF and regulatory decision deadlines.
- Each calendar event should open an anticipation window feature (days-to-event) so the Q2 three-phase pattern can be learned.

### Gaps (not verified this session)
- CoinMarketCal API pricing and terms: searches returned only CoinMarketCap. The site is coinmarketcal.com.
- CoinGecko and CryptoRank event or unlock calendars: whether they have an API and what it costs.
- Snapshot (off-chain governance; GraphQL hub) and Tally (on-chain governance) APIs.
- Exchange listing-announcement feeds, such as Binance and Coinbase announcement pages and RSS. These may belong to the news-ingestion researcher.
- Mainnet upgrade schedules, such as Ethereum EIPs and the client release calendar.

---

## Q6. Social and sentiment data sources: URL, data, tiers, API, limits, commercial terms (state as of Dec 2026)

### Takeaway
- **Free and commercially usable with attribution:** alternative.me Fear & Greed.
- **Paid, no free API:** LunarCrush.
- **Free tier lagged by 30 days:** Santiment.
- **Pay-per-use since Feb 2026:** X/Twitter. Basic and Pro are legacy.
- **Free only for approved non-commercial use; commercial access needs a negotiated contract:** Reddit.
- **Invite-only alpha since Jul 2025:** Google Trends API.

Licensing is the binding constraint for a commercial product. Reddit and X terms restrict commercial and AI uses.

### Cited Findings
- **alternative.me Fear & Greed** — [alternative.me](https://alternative.me/crypto/fear-and-greed-index/) [DOC]
  - Data: daily BTC sentiment index 0–100.
  - Endpoint: `GET https://api.alternative.me/fng/` with parameters `limit` (0 returns all history), `format` (json or csv) and `date_format`.
  - Commercial use is allowed if attribution appears right next to the displayed data. The service must not be confusable with alternative.me.
  - Free status and rate limits are not stated on the page.
- **LunarCrush** — social metrics such as Galaxy Score and AltRank.
  - [DOC] No free API: a key requires a subscription. All plans, including pay-as-you-go, include MCP, API keys and all 37 endpoints. — [LunarCrush FAQ](https://lunarcrush.com/support/is-there-a-free-version-of-the-api); [plans](https://lunarcrush.com/support/whats-included-in-each-plan)
  - [DOC] Requests count against per-minute and daily quotas set by plan. — [LunarCrush developers](https://lunarcrush.com/developers/cli)
  - [IND, third-party] G2 lists Discover $0, Individual $90/mo, Builder $300/mo, Scale $900/mo and Enterprise on contact. An older $30/mo figure elsewhere looks outdated. — [G2](https://ai.g2.com/marketplace/tools/lunarcrush); [SoftwareSuggest](https://www.softwaresuggest.com/lunarcrush/pricing)
  - Galaxy Score and AltRank definitions were not verified.
- **Santiment (Sanbase / SanAPI)** — social volume, weighted sentiment, on-chain and dev activity.
  - [IND, third-party, Jul 2026] Free tier, Sanbase Pro $49/mo with a 14-day trial, Sanbase Max $249/mo. — [CompareEdge](https://comparedge.com/tools/santiment/pricing)
  - [DOC] Santiment's own pricing page confirms Max at $249. — [Santiment pricing](https://app.santiment.net/pricing)
  - [IND, unverified] The free plan has a 30-day data lag, 1,000 API calls/month and 3 alerts. — [CryptoAdventure review 2026](https://cryptoadventure.com/santiment-review-2026-on-chain-metrics-social-signals-alerts-and-api-limits/)
  - [DOC] SanAPI business plans are bought via a separate SanAPI pricing page, often with sales contact. Python client: sanpy. — [Santiment Academy SanAPI plans](https://academy.santiment.net/products-and-plans/sanapi-plans); [sanpy GitHub](https://github.com/santiment/sanpy)
  - [DOC] The changelog lists a "Sentiment Weighted" metric. — [changelog](https://academy.santiment.net/changelog)
- **X (Twitter) API**
  - [DOC] Pay-per-usage with no subscriptions. Credits are bought upfront and deducted per request; rates are shown in the Developer Console. — [docs.x.com pricing](https://docs.x.com/x-api/getting-started/pricing)
  - [PRAC/news] The model ran in closed beta from Oct 2025 and launched officially in Feb 2026. — [TechCrunch Oct 2025](https://techcrunch.com/2025/10/21/x-is-testing-a-pay-per-use-pricing-model-for-its-api/); [Gigazine Feb 2026](https://gigazine.net/gsc_news/en/20260209-x-api-pay-per-use)
  - Legacy Basic ($200/mo) and Pro ($5,000/mo) are closed to new sign-ups. — [Open Terms Archive](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/)
  - [PRAC, third-party] About $0.005 per post read. The read cap is 2M/month per one source and 3M/month per others. — [Postproxy](https://postproxy.dev/blog/x-api-pricing-2026.md); [Blotato](https://www.blotato.com/blog/twitter-api-pricing)
  - [PRAC, third-party] Legacy Basic users were reportedly migrated after 1 Jun 2026, and Pro deprecation was announced 14 Aug 2026. Enterprise is reportedly about $42k+/mo but is not published. — [WeAreFounders](https://wearefounders.uk/post/the-x-api-price-hike-a-blow-to-indie-hackers)
- **Reddit Data API**
  - [PRAC, secondary] Free only for approved non-commercial use, at 100 queries/minute per OAuth client ID. Commercial use requires a negotiated contract, and no public rate card exists. The 2023-announced figure was $0.24 per 1,000 calls. — [Data365](https://data365.co/blog/reddit-api-pricing); [TechCrunch 2023](https://techcrunch.com/?p=2530303)
  - [PRAC, secondary] All new API clients have needed Reddit approval since 11 Nov 2025. Data API Terms were reportedly revised 20 Jul 2026 to forbid retaining data beyond the approved use case. Reselling and AI-training uses are restricted. — [CPO Magazine](https://www.cpomagazine.com/digital/reddits-2026-api-changes-what-enterprise-data-and-privacy-teams-need-to-know/); [redditapis.com](https://www.redditapis.com/blogs/reddit-api-commercial-use-licensing-explained-2026)
  - The reported cut-offs for new public API requests (31 Oct 2026, or March 2027) are unverified.
- **Google Trends API**
  - [DOC] Alpha announced 24 Jul 2025, with access granted on a rolling basis to a limited number of developers who apply with a concrete use case.
  - Data: a rolling 5-year window, consistently scaled values that are comparable across requests, and ISO 3166-2 regions.
  - No "Trending Now" feature, and no 1:1 support.
  - [Google Search Central blog](https://developers.google.com/search/blog/2025/07/trends-api); [API page](https://developers.google.com/search/apis/trends); [SEJ](https://www.searchenginejournal.com/google-trends-api-alpha-mueller-confirms-small-pilot-group/554078/)
- **Market-data adjacent (context)**
  - [DOC] CoinMarketCap API: free Basic tier with 15,000 credits/month and 50 requests/minute. Paid tiers from $29/mo up to $699/mo; tier names conflict across CMC pages. — [CMC API pricing](https://coinmarketcap.com/api/pricing)

### Inferences
- **Lowest-risk licensed sentiment stack for an MVP:**
  - alternative.me F&G, with attribution.
  - Santiment or LunarCrush on a paid plan, so licensing for display is explicit.
  - Google Trends: apply for the alpha.
  - LLM-scored news from licensed news feeds.
- **Use X selectively.** Pay-per-read pricing ($0.005/read means 1M reads ≈ $5k) makes broad firehose sentiment expensive. Track curated influencer and project accounts instead, or buy aggregated social metrics from LunarCrush or Santiment.
- **Reddit raw data is likely unusable** for a commercial product without a contract.

### Gaps
- Exact current X per-endpoint rate card: it is visible only in the Developer Console.
- LunarCrush official pricing table and per-plan rate limits: G2 figures need confirmation at lunarcrush.com/pricing.
- SanAPI (business API) prices: not published.
- Telegram: no source fetched on Telegram API terms or commercial use of channel scraping. It is technically accessible via the Bot API and MTProto, but legal and ToS status for commercial sentiment use is unverified.
- pytrends (unofficial Google Trends scraper): status, reliability and ToS were not verified this session.
- Whether the Google Trends API has moved beyond alpha by Dec 2026: not confirmed.
