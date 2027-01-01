# On-chain Metrics and Tokenomics / Fundamental Factors for Crypto Price-Direction Prediction

Research date: 30 Dec 2026. Scope: blockchain-data and token-fundamental signals (definition, formula, what it signals, evidence of predictive power) and the data sources that supply them. This is requirements research for a model, not investment advice.

Evidence labels used below:
- **[PR]** peer-reviewed journal
- **[WP]** working paper / preprint (SSRN, arXiv, NBER)
- **[IND]** industry / vendor research, not peer-reviewed
- **[PRAC]** practitioner belief or vendor rule of thumb, no rigorous out-of-sample test found
- **[DEF]** vendor definition only (no predictive claim)

Chain applicability labels: **[UTXO]** native only to UTXO chains (BTC, LTC, BCH…), **[PoW]** proof-of-work only, **[ACCT]** account-based chains (ETH, SOL…), **[ALL]** any chain with labelled entities.

---

## 1. Bitcoin/UTXO valuation and profitability metrics (MVRV, MVRV-Z, NUPL, SOPR/aSOPR/STH/LTH-SOPR, realized price, Puell, NVT/NVTS, HODL waves, LTH/STH supply, CDD, miner flows, hash ribbons)

### Takeaway
These metrics are well-defined by vendors (Glassnode, CryptoQuant) and are mostly cycle/regime indicators (weeks to months), not hour-level signals. The best formal evidence is one 2025 peer-reviewed ML paper finding realized-value/unrealized-value feature groups (the MVRV/NUPL/SOPR family) had the highest predictive power for next-day BTC direction; most threshold rules (e.g. "MVRV-Z > 7 = top", "Puell > 4 = top") are practitioner beliefs.

### Cited Findings
**Definitions / formulas**
- **MVRV** = Market cap / Realized cap. Above 1 = aggregate holders in profit, below 1 = aggregate loss. MVRV Z-Score standardizes MVRV against its history and is used to spot cycle tops and bottoms. [DEF][UTXO-native] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **MVRV Z-Score** (Glassnode) = (Market cap − Realized cap) / standard deviation of market cap; used to judge whether an asset is over/undervalued relative to "fair value". [DEF] — [Glassnode docs: MVRV Z-Score](https://docs.glassnode.com/further-information/metric-guides/mvrv/mvrv-z-score)
- **NUPL** = (Market cap − Realized cap) / Market cap. Positive = market in net unrealized profit; negative = net unrealized loss. [DEF][UTXO-native] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **SOPR** = realized USD value of a spent output / USD value at creation of the original UTXO; reflects realized profit and loss of all coins moved on-chain. [DEF][UTXO] — [Glassnode docs: SOPR](https://docs.glassnode.com/guides-and-tutorials/metric-guides/sopr/sopr-spent-output-profit-ratio)
- SOPR = 1 is the break-even level, which "often acts as support or resistance". [PRAC] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **LTH/STH split**: Glassnode uses 155 days as the age threshold; STH = UTXOs with lifespan < 155 days. STH-SOPR is very similar to aSOPR (both discard outputs with lifespan < 1 hour) and is less susceptible to spikes. [DEF][UTXO] — [Glassnode Insights: STH/LTH SOPR & MVRV](https://insights.glassnode.com/sth-lth-sopr-mvrv)
- **LTH-SOPR** applies SOPR only to outputs older than 155 days; unlike SOPR/aSOPR/STH-SOPR (which oscillate around 1.0), it often reaches > 2.0 and < 0.8. [DEF] — [Glassnode docs: LTH-SOPR](https://docs.glassnode.com/guides-and-tutorials/metric-guides/sopr/lth-sopr)
- Methodology conflict: one Glassnode page describes a hard 155-day cut-off, another describes cohort weights from a logistic function centred at 155 days with a 10-day transition width. [DEF] — [Glassnode docs: Supply held by LTH/STH](https://docs.glassnode.com/guides-and-tutorials/metric-guides/long-and-short-term-holder-supply/supply-held-by-long-and-short-term-holders); [Glassnode docs: LTH-SOPR](https://docs.glassnode.com/guides-and-tutorials/metric-guides/sopr/lth-sopr)
- **Puell Multiple** = daily USD value of coin issuance / its 365-day moving average. Glassnode says values > 4.0 have historically signalled macro tops and < 1.0 suggests miner income stress. [DEF + PRAC][PoW] — [Glassnode docs: Puell Multiple](https://docs.glassnode.com/guides-and-tutorials/metric-guides/coin-issuance/puell-multiple)
- **NVT Ratio** = market cap / on-chain transaction volume ("P/E for blockchains"); high NVT can indicate overvaluation relative to usage. Credited to Willy Woo. [DEF + PRAC][ALL] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary); [Glassnode docs: NVT Ratio](https://docs.glassnode.com/guides-and-tutorials/metric-guides/nvt/nvt-ratio)
- **NVT Signal (NVTS)** = market cap / 90-day moving average of daily transfer volume (smoothing argued by Dmitry Kalichkin, "Rethinking NVT Ratio"). [DEF] — [Glassnode docs: NVT Signal](https://docs.glassnode.com/guides-and-tutorials/metric-guides/nvt/nvt-signal); [CoinGlass NVT Signal](https://www.coinglass.com/legend/indicators/nvt-signal)
- **Coin Days Destroyed (CDD)**: each transaction weighted by coins × days held; a spike signals long-term holders moving coins. [DEF + PRAC][UTXO] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **Miners' Position Index (MPI)** = total miner outflow (USD) / its 365-day MA; high MPI = miners selling more than usual. [DEF + PRAC][PoW] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **Hash Ribbons** (Charles Edwards, Capriole): 1-month SMA of hash rate crossing above the 2-month SMA marks the end of miner capitulation; the full buy signal adds a price-momentum filter (10/20 SMA cross). Capriole calls it "perhaps the best performing long-term buy signal" but states its backtest returns are hypothetical. [PRAC/IND][PoW] — [Capriole: Hash Ribbons & Bitcoin Bottoms](https://capriole.com/hash-ribbons-bitcoin-bottoms)
- A community TradingView re-implementation claims it reproduced all 16 historical buy signals 2016–Aug 2025 and notes the original TradingView hash-rate feed stopped updating in Aug 2025 (not an independent audit). [PRAC] — [TradingView: Hash Ribbons Backtest](https://www.tradingview.com/script/4d0HQmoy-Hash-Ribbons-Backtest-Bitcoin-Beats-YT)

**Evidence of predictive power**
- Dubey & Enke (2025), *Machine Learning with Applications* vol. 20, 100674, "Bitcoin price direction prediction using on-chain data and feature selection": CNN-LSTM/TCN models for **next-day direction**; on-chain features in the "realized value" and "unrealized value" categories (MVRV/NUPL/SOPR family) had the highest predictive power. [PR] — [DOAJ record](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa)
- Baroiu et al. (2023), PeerJ Computer Science: combined on-chain metrics with Twitter sentiment in an LSTM to study BTC volatility in bull vs bear markets; cites prior work using 26 on-chain metrics in an LSTM for ETH price prediction. [PR] — [PeerJ CS 1750](https://peerj.com/articles/cs-1750)
- arXiv 2403.00770 uses blockchain metrics as Random Forest / ML features for crypto trading. [WP] — [arXiv 2403.00770](https://arxiv.org/html/2403.00770v1)
- Glassnode's own research uses SOPR-by-age and MVRV-by-age as ML features ("Systematic Feature Discovery for Digital Asset Markets"). [IND] — [Glassnode Research](https://research.glassnode.com/systematic-feature-discovery-for-digital-assets/)
- Vendors extend UTXO-style metrics to account chains: Glassnode Studio publishes MVRV Z-Score for SOL and NVT Signal for BNB, UNI, LINK, SOL. [DEF] — [Glassnode Studio MVRV-Z SOL](https://studio.glassnode.com/charts/market.MvrvZScore?a=SOL&u=1778716800); [Glassnode Studio NVTS BNB](https://studio.glassnode.com/charts/indicators.Nvts?a=BNB)

### Inferences
- Use MVRV-Z / NUPL / LTH-SOPR / Puell as **regime features** (risk-on/overheated vs capitulation) that condition short-horizon models, rather than as direct hour-level triggers. Threshold rules should be learned from data, not hard-coded from vendor folklore.
- STH-SOPR and aSOPR (realized P/L of recent movers) are the closest to a short-horizon (days) signal in this family because they react daily around the 1.0 break-even.
- Puell, hash ribbons and MPI are only meaningful for PoW coins (BTC, LTC, etc.); they do not exist for ETH (PoS) or SOL.
- For account-based chains, "realized cap"-type metrics are vendor approximations (cost basis inferred per address/entity), so they will be noisier and vendor-specific; the product should record which vendor/method computed them.

### Gaps
- No peer-reviewed out-of-sample test of specific MVRV-Z / Puell / NUPL thresholds was found; the threshold interpretations are practitioner beliefs.
- Exact effect sizes (accuracy, AUC) from Dubey & Enke (2025) were not retrieved; only the abstract-level finding.
- Formal source definitions for **realized price** (realized cap / supply), **HODL waves** and **Reserve Risk** were not retrieved in this pass; check [Glassnode On-chain Glossary](https://docs.glassnode.com/guides-and-tutorials/on-chain-concepts/on-chain-glossary) before implementing.
- Hash-rate-derived signals for 2025-26 may be affected by the TradingView feed outage noted above; no data on how vendors fixed it.

---

## 2. Exchange flows (net flows, reserves, whale deposits, exchange whale ratio)

### Takeaway
Evidence is mixed and asset-specific: falling BTC exchange reserves are associated with higher future returns in one SSRN paper, but a 2024-25 intraday study finds BTC net inflows mostly have **no** predictive power, while ETH net inflows predict **lower** ETH returns and **USDT inflows predict higher** BTC/ETH returns at 1–6h horizons. Whale-deposit alerts explain very little variance (R² ≤ 0.054).

### Cited Findings
- **Exchange netflow** = inflow − outflow; large inflows can signal intent to sell, large outflows accumulation. **Exchange reserve** = coins held in known exchange wallets; falling reserve suggests self-custody/accumulation. [DEF][ALL, depends on entity labelling] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **Exchange Whale Ratio** = share of the top-10 largest inflow transactions in total exchange inflow; a high ratio "often" precedes volatility. [DEF + PRAC] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- **Fund Flow Ratio** = share of on-chain volume involving exchanges; **Estimated Leverage Ratio** = exchange open interest / exchange reserve. [DEF] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- Hoang & Baur, "Effects of Bitcoin Exchange Reserves on Bitcoin Returns and Volatility" (SSRN 3902504; CryptoQuant data on 20 exchanges, 1 Jan 2016–1 Jun 2021, 1,979 days): daily reserve changes are **negatively** related to current and future BTC returns, significant at all horizons; only reserve **decreases** associate with positive long-term returns; absolute reserve changes raise volatility (increases more than decreases); extreme negative returns are followed by reserve increases next day (panic selling). Exchanges held ~12% of BTC on average. No coefficient sizes or backtest in the summary. [WP] — [Quantpedia summary](https://quantpedia.com/bitcoin-returns-and-volatility-predicted-by-bitcoin-exchange-reserves/)
- Chi, Chu & Hao, "Return and Volatility Forecasting Using On-Chain Flows in Cryptocurrency Markets" (arXiv 2411.06327, v2 Sep 2025; BTC/ETH/USDT flows 2017–2023, 1–6 hour intervals): **USDT net inflows** to exchanges positively predict BTC and ETH returns; **ETH net inflows** negatively predict ETH returns at all intraday intervals; **BTC net inflows** generally lack predictive power (exception: 4-hour interval). Effect sizes not in abstract. [WP] — [arXiv 2411.06327](https://arxiv.org/abs/2411.06327)
- "Loaded for bear: Bitcoin private wallets, exchange reserves and prices", *Journal of Banking & Finance* vol. 144 (2022) studies the same reserve-price link (content not retrieved). [PR] — [IDEAS/RePEc](https://ideas.repec.org/a/eee/jbfina/v144y2022ics0378426622002023.html)
- Presto Research, "Whale Alerts: Are They Tradable?" (BTC/ETH/SOL deposits to Binance 2021–2024): regression R² between 0.0017 and 0.0537; whale deposits explain past moves but are poor short-term forecasters and "not a reliable trade signal". [IND] (page fetch failed; figures from search-result extract) — [OKX/Presto Research](https://www.okx.com/en-us/learn/prestoresearch-datafocus01092025)
- Makarov & Schoar (2021, as summarised in a 2026 review): a sizable share of volume sent to exchanges comes from other exchanges or large participants (arbitrage), which complicates reading raw inflows as "selling intent". [PR via review] — [Borri, Liu, Tsyvinski & Wu, Annual Review of Financial Economics 2026 (arXiv 2510.14435)](https://arxiv.org/html/2510.14435v4)

### Inferences
- Model exchange flows **per asset**, not as one universal rule; stablecoin inflows to exchanges look like the more reliable short-horizon "buying power" signal than BTC inflows.
- Treat whale-deposit alerts as low-information explanatory events (good for "why" narratives), not as primary predictors.
- Flow metrics depend entirely on the vendor's exchange-wallet labelling; values differ between CryptoQuant, Glassnode, Nansen, Arkham. Pin one vendor per feature for consistency.

### Gaps
- No peer-reviewed study with out-of-sample effect sizes for exchange whale ratio was found.
- Coefficient magnitudes for Hoang & Baur and Chi et al. not retrieved (abstract/summary level only).

---

## 3. Whale and smart-money tracking (large transactions, entity labelling, supply concentration)

### Takeaway
Entity labelling (Nansen, Arkham) is the infrastructure layer that exchange-flow and "smart money" features depend on; no rigorous public evidence was found that following labelled "smart money" wallets predicts returns. Large-deposit alerts have very low explanatory power (see Section 2).

### Cited Findings
- Presto Research: whale exchange deposits (BTC/ETH/SOL, Binance, 2021–24) give R² 0.0017–0.0537 — weak predictors. [IND] — [OKX/Presto Research](https://www.okx.com/en-us/learn/prestoresearch-datafocus01092025)
- Exchange Whale Ratio (top-10 inflows / total inflows) is CryptoQuant's whale-deposit metric; interpretation is volatility, not direction. [DEF + PRAC] — [CryptoQuant glossary](https://docs.cryptoquant.com/guides/glossary)
- Nansen API: credit-based, historical endpoints cost 5 credits per call; Pro plan $49/mo (annual) or $69/mo (monthly); Flexi-Credits $0.001 each; free tier credit grants are inconsistent across Nansen pages (100 one-time vs 1,000). [DEF/pricing] — [Nansen docs: Credits & Pricing](https://docs.nansen.ai/getting-started/credits); [Nansen Academy: Plans & Pricing](https://academy.nansen.ai/articles/1287744-plans-and-pricing)
- Nansen reportedly added an x402 pay-per-call API (USDC on Base/Solana) in 2026; secondary coverage. [IND] — [KuCoin news flash](https://www.kucoin.com/news/flash/nansen-launches-pay-per-use-model-with-base-or-solana-usdc-settlement)
- Arkham: core platform free; Enterprise listed at $1,500/mo; API "from $100/mo"; API also on Google Cloud Marketplace (third-party, unverified). [IND] — [unchaindata.xyz comparison](https://unchaindata.xyz/blog/web3-analytics-platforms); [Wikipedia: Arkham](https://en.wikipedia.org/wiki/Arkham_(cryptocurrency_exchange))

### Inferences
- Build whale/smart-money features as **aggregates** (net flow of labelled cohorts, % supply held by top holders, change in top-100 concentration) rather than single-transaction alerts, and backtest them before using them as "reasons".
- Whale alerts are still valuable as human-readable explanation text attached to a prediction.

### Gaps
- No academic/industry study with measured predictive power for Nansen "Smart Money" or Arkham entity flows was found.
- No source retrieved on supply-concentration (top-holder share / Gini) as a return predictor.
- Arkham API pricing is from a third-party comparison only; Arkham's own pricing page was not retrieved.

---

## 4. Network usage (active/new addresses, transactions, fees) and Metcalfe-style valuation

### Takeaway
This is the best-evidenced on-chain family in peer-reviewed finance: user adoption (new addresses) significantly moves prices, and a "network value" ratio (price relative to new addresses) negatively predicts weekly cross-sectional returns. Metcalfe-law fair value helps flag bubbles when combined with LPPLS.

### Cited Findings
- Liu & Tsyvinski, "Risks and Returns of Cryptocurrency", *Review of Financial Studies* 34(6):2689–2727 (2021): crypto returns are exposed to crypto-specific **network factors** (user adoption) but not production-cost factors; strong time-series momentum; investor-attention proxies strongly forecast returns. [PR] — [IDEAS/RePEc](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html); [SSRN 3226806](https://papers.ssrn.com/abstract=3226806)
- Liu, Tsyvinski & Wu (2021), as summarised in Borri, Liu, Tsyvinski & Wu (Annual Review of Financial Economics vol. 18, 2026): new-user growth explains ~**8%** of variation in crypto returns and **>10%** for the largest coins in time-series tests; prices react sharply when weekly adoption data is released, with no post-announcement drift. [PR/WP via review] — [arXiv 2510.14435](https://arxiv.org/html/2510.14435v4)
- Same review, Table 2: weekly long-short on the **price-to-new-address ratio (CVALUE)** (lowest − highest value quintile) is reported as −3.5%/week (t = −3.50) over 2014–2025 and −2.3% (t = −2.32) post-2020; the review states the price-to-new-address ratio **negatively predicts** returns and that sign and significance hold post-2020. (The sign of the long-short figure depends on the table's sort convention, which was not verified; check Table 2 before implementing.) Momentum (past 2-week return, CMOM) long-short: +2.6%/week (t = 3.89) full sample, +2.1% (t = 3.70) post-2020. [Review of PR/WP] — [arXiv 2510.14435](https://arxiv.org/html/2510.14435v4)
- Liu, Tsyvinski & Wu (2022) C-4 model (market, size, momentum, value) explains 47.3% of cross-sectional return variation (adj. R²) vs 4.6% for a CAPM-style C-1. [PR via review] — [arXiv 2510.14435](https://arxiv.org/html/2510.14435v4)
- Cong, Karolyi, Tang & Zhao, "Crypto Value, Factor Pricing, and Market Segmentation", *Management Science* (published version of "Value Premium, Network Adoption, and Factor Pricing of Crypto Assets"): strong crypto **value** and **network-adoption** premia; five-factor "C-5" model outperforms benchmarks; value premium plausibly compensates on-chain activity risk; significant segmentation across token categories. [PR] — [INFORMS Management Science](https://pubsonline.informs.org/doi/10.1287/mnsc.2024.05875); [NTU summary, 14 Dec 2026](https://www.ntu.edu.sg/business/news-events/news/story-detail/unlocking-the-secrets-of-cryptocurrency-pricing--why--usability--and-market-segments-hold-the-key)
- Liebi (2021) reportedly defines value as active addresses / network value and finds a large value premium (different measure, not comparable to Cong et al.); attribution from a search summary, not verified on the page. [WP] — [Duke FinReg Blog](https://sites.duke.edu/thefinregblog/2021/02/01/is-there-a-value-premium-in-cryptoasset-markets/)
- Wheatley, Sornette, Huber, Reppen & Gantner, "Are Bitcoin Bubbles Predictable? Combining a Generalized Metcalfe's Law and the LPPLS Model", *Royal Society Open Science* (2019), DOI 10.1098/rsos.180538: fundamental value from a generalized Metcalfe's law (active users, log-linear fit) was heavily exceeded in at least four BTC bubbles; when Metcalfe overvaluation and an LPPLS super-exponential signature coincide, it indicates a bubble and impending correction. [PR] — [PMC6599809](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599809); [arXiv 1803.05663](https://arxiv.org/pdf/1803.05663)
- A 2025 ARDL study (*Economics*, De Gruyter; daily 2019–2024) finds a long-run relationship between off-chain demand and BTC price, and a separate relationship with blockchain transactions through a different channel. [PR] — [De Gruyter Economics](https://www.degruyterbrill.com/de/document/doi/10.1515/econ-2025-0169/html)

### Inferences
- **Implement**: weekly new-address growth, active addresses, and a price-to-new-address (or market-cap-to-active-address) value ratio as cross-sectional features for ranking altcoins over a 1–4 week horizon. These have the strongest academic backing among on-chain features.
- Adoption data is incorporated fast (no drift after weekly release), so the edge comes from **cross-sectional ranking** and factor exposure, not from trading the release.
- Metcalfe deviation is a medium/long-horizon "overvaluation" flag, not a short-term trigger.
- Address counts are gameable (airdrop farming, spam on low-fee chains); prefer entity-adjusted or fee-weighted counts where available.

### Gaps
- Effect sizes for transaction count and fees as standalone predictors were not found.
- Original Liu-Tsyvinski-Wu (2021) on-chain paper full text was not retrieved; figures come from the 2026 review's summary.

---

## 5. Stablecoin supply (USDT, USDC) and stablecoin supply ratio

### Takeaway
Stablecoin flows matter: peer-reviewed work links Tether issuance to BTC price rises (2017), and a 2024-25 working paper finds USDT net inflows into exchanges positively predict BTC and ETH returns at 1–6 hour horizons.

### Cited Findings
- Griffin & Shams, "Is Bitcoin Really Un-Tethered?", *Journal of Finance* 75(4):1913–1964 (2020): Tether purchases are timed after market downturns and are followed by sizable BTC price increases during the 2017 boom; patterns most consistent with unbacked issuance inflating prices; significant negative end-of-month abnormal return of 6% in months with strong Tether issuance. [PR] — [SSRN 3195066](https://papers.ssrn.com/abstract=3195066); [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:75:y:2020:i:4:p:1913-1964)
- Critique: the buying pattern alone does not prove manipulation (Alex Kruger). [PRAC] — [The Block](https://www.theblock.co/amp/post/7800/was-bitcoin-really-manipulated)
- Chi, Chu & Hao (arXiv 2411.06327): USDT net inflows into exchanges positively predict BTC and ETH returns at multiple intraday intervals (2017–2023). [WP] — [arXiv 2411.06327](https://arxiv.org/abs/2411.06327)
- Stablecoin yield products (e.g. Ethena) depend on perpetual funding; carry-trade Sharpe fell from 6.45 (full sample) to 4.06 from 2024 and turned negative in 2025. [Review] — [arXiv 2510.14435](https://arxiv.org/html/2510.14435v4)
- DefiLlama exposes stablecoin supply data on a free keyless host (stablecoins.llama.fi). [DEF] — [DefiLlama API docs](https://api-docs.defillama.com/)

### Inferences
- Stablecoin **exchange net inflow** (dry powder arriving at exchanges) is one of the most promising short-horizon on-chain features for BTC/ETH; aggregate stablecoin mint/burn is a slower liquidity regime feature.
- The 2017 Griffin & Shams result is regime-specific; re-test on post-2020 data before relying on issuance as a signal.

### Gaps
- No source retrieved defining the **Stablecoin Supply Ratio** (commonly BTC market cap / total stablecoin market cap) or testing its predictive power; verify definition with CryptoQuant/Glassnode docs before implementing.
- No study found on USDC vs USDT differential effects.

---

## 6. DeFi / L1-L2 fundamentals for altcoins (TVL, fees, revenue, DEX volume, users, staking, developer activity)

### Takeaway
Data for these fundamentals is easy to get (DefiLlama free, Token Terminal paid), but direct evidence that TVL/fees/revenue predict short-horizon returns was not found in this pass. Developer activity has some academic links to prices (forks/watches matter more than commits), and the 2025 developer data shows a sharp drop in activity.

### Cited Findings
- DefiLlama free API: keyless, rate-limited hosts for TVL/protocols (api.llama.fi), prices (coins.llama.fi), stablecoins and yields; Pro uses pro-api.llama.fi with an API key. [DEF] — [DefiLlama API docs](https://api-docs.defillama.com/)
- Token Terminal Pro $350/mo ($292/mo annual); API listed at 250,000 requests/day; API pricing quoted per customer (third-party). [IND] — [eco.com comparison](https://eco.com/support/en/articles/14800365-artemis-vs-token-terminal-compared); [unchaindata.xyz](https://unchaindata.xyz/blog/web3-analytics-platforms)
- **Artemis shut down its crypto data business** (Classic Terminal, Sheets plugin, API, Snowflake share) after a deal with Token Terminal (reported 29 Dec 2026); Artemis customers offered 60 days of free Token Terminal Pro + API. [News] — [The Crypto Times, 29 Dec 2026](https://www.cryptotimes.io/2026/12/29/artemis-shuts-down-crypto-data-platform-after-token-terminal-acquisition/); [CoinLaw](https://coinlaw.io/artemis-shuts-crypto-data-tools/); [Blockchain Reporter](https://blockchainreporter.net/artemis-crypto-data-shutdown-token-terminal/)
- Bartolucci et al., "From code to market: Network of developers and correlated returns of cryptocurrencies", *Science Advances* (2020): the first coding event linking two crypto projects via a shared developer leads to synchronization of their returns (GitHub 2014–2019). [PR] — [arXiv 2004.07290](https://arxiv.org/pdf/2004.07290)
- EPJ Data Science (2020): adding developer-sentiment ("affect") time series from GitHub significantly improves LSTM prediction error for BTC/ETH. [PR] — [EPJ Data Science](https://epjdatascience.springeropen.com/track/pdf/10.1140/epjds/s13688-020-00239-6)
- Petryk et al. (Journal of Management Information Systems): a "virtuous circle" where promising cryptos attract more developer attention; the price-positive impact of **forks and watches was ~6× stronger** than pull requests and commits. [PR] — [George Mason University summary](https://business.gmu.edu/news/2024-01/cryptocurrencys-surprising-transparency-advantage)
- Electric Capital 2025 data (secondary coverage): Solana +83% YoY active developers to 17,708; Bitcoin 11,036 active developers; monthly active crypto developers peaked at 45,864 (June 2025) and later fell to 24,531; weekly commits fell ~75% from early-2025 peaks (~850k to ~210k). Solana Foundation disputes undercounting by ~7,800 developers. Annual reports ran 2018–2024; data now published as "Open Dev Data". [IND, secondary] — [Coinpedia](https://coinpedia.org/research-report/crypto-developer-activity-falls-as-active-developers-drop-to-24531/); [FinanceFeeds](https://financefeeds.com/crypto-with-the-most-developers/); [Electric Capital Developer Report](https://www.developerreport.com/developer-report)

### Inferences
- Use TVL, fees, revenue, DEX volume and staking ratio mainly as **medium-horizon (weeks) cross-sectional quality features** and as explanation text ("fees up 40% MoM"), and backtest them; no evidence was found for hour/day predictive power.
- GitHub "attention" metrics (stars/forks/watches) may be more price-relevant than commit counts; commit counts are easy to game.
- Vendor consolidation (Artemis → Token Terminal) is a data-supply risk; design the pipeline to swap fundamentals vendors.

### Gaps
- No peer-reviewed or rigorous industry study retrieved on TVL, protocol revenue, P/F or P/S ratios predicting token returns.
- Electric Capital's 2025 primary publication was not retrieved; numbers are secondary and partly inconsistent ("December 2026" date in one source looks erroneous).
- Staking ratio as a predictor: no source found.

---

## 7. Tokenomics: supply, emissions, unlocks, burns/buybacks, insider allocation, airdrops

### Takeaway
Token unlocks are the best-documented tokenomics signal: Keyrock's study of 16,000+ unlock events finds ~90% create negative price pressure, starting ~30 days before the unlock, worst for team unlocks, mildly positive for ecosystem unlocks, with prices stabilising ~14 days after. This is industry research, not peer-reviewed.

### Cited Findings
- Keyrock, "From Locked to Liquidity: What 16,000+ Token Unlocks Teach Us" (5 Dec 2024, updated 8 Jul 2025): 16,000+ unlock events across 40 tokens, prices normalised vs ETH; ~90% of unlocks create negative price pressure regardless of size/type; price impact often begins ~30 days before (team unlocks earlier), accelerates in the final week; volume often peaks 14 or 28 days before; prices generally stabilise within ~14 days after large unlocks. [IND] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)
- Keyrock by category: **team** unlocks largest drawdowns (cites −25%); **investor** unlocks slow, minimal declines (106 events; hedged via OTC/options); **community/airdrop** gradual declines before and after; **ecosystem** least damaging, average **+1.18%** post-unlock. [IND] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)
- Keyrock by size (as % of circulating supply: Nano < 0.1%, Micro 0.1–0.5%, Small 0.5–1%, Medium 1–5%, Large 5–10%, Huge > 10%): bigger unlocks drop more sharply (2.4×), but once scaled, frequency matters more than size; Huge unlocks performed as well as or better than Large. Case: ApeCoin team linear unlock 0.7% of supply/month, APE −77% over seven months vs ETH −9%. [IND] — [Keyrock](https://keyrock.com/from-locked-to-liquidity-what-16000-token-unlocks-teach-us/)
- Caveat: KuCoin notes the "90% negative" statistic is unverified and the methodology is not fully public. [News] — [KuCoin](https://www.kucoin.com/news/flash/token-unlock-mechanics-and-the-90-negative-price-pressure-statistic)
- Tokenomist (formerly Token Unlocks): free plan with limited unlock events (3 historical, 1 future) and ~1 month of emission data; Pro includes API access with 1,000 API credits/month (up from 300); listed API plans "Standard $249.95/mo" and "Elite $449.95/mo" in one page, Pro $69–$99/mo on another (conflicting). Docs: all data "intended for personal or non-commercial, non-redistribution use only" — commercial use needs an enterprise agreement. [DEF/pricing] — [Tokenomist pricing](https://www.tokenomist.ai/pricing); [Tokenomist API docs](https://docs.tokenomist.ai/api-documents/introduction); [Tokenomist changelog](https://docs.tokenomist.ai/changelog); [tokenomist.ai/llms.txt](https://tokenomist.ai/llms.txt)
- Messari's Token Unlocks API (5 endpoints) is Enterprise-gated (third-party). [IND] — [cryptomarkets.tools: Messari](https://cryptomarkets.tools/tools/messari)
- CryptoRank: unlock and funding data sit behind paid plans; free Sandbox excludes tokenomics data. [IND] — [CryptoRank blog](https://cryptorank.io/insights/blog/best-free-crypto-api-in-2026)

### Inferences
- Implement an **unlock calendar feature**: days-to-next-unlock, unlock size as % of circulating supply, recipient category (team/investor/ecosystem/community), and unlock frequency. Expected sign: negative in the ~30-day pre-unlock window, strongest for team unlocks; neutral-to-positive for ecosystem.
- Unlocks give a clean, explainable "reason" string for a bearish call (e.g. "4.2% of circulating supply unlocks to team in 12 days").
- Low float / high FDV (circulating/total supply ratio) should be a feature because it determines future unlock overhang.

### Gaps
- No peer-reviewed study of unlock price impact was found; Keyrock's period and data source are not stated.
- No source retrieved on **burns/buybacks** (e.g. fee-burn, buyback programs) or **airdrop** price impact, or on **low-float/high-FDV** performance (e.g. Binance Research's 2024 low-float report was not retrieved).
- Insider/VC allocation share as a predictor: no source found.

---

## 8. Exchange listing / delisting effects

### Takeaway
Listing announcements on major exchanges generate large positive short-run abnormal returns (Coinbase > Binance), often with a pre-announcement run-up and a fade within about a week. Most evidence is working papers / theses / industry pieces with varying samples.

### Cited Findings
- AFT 2025 (LIPIcs vol. 354, paper 11): Coinbase and Binance listing announcements both produce significantly positive returns on announcement day; average first-day returns **32.8% on Coinbase** and **22.7% on Binance**; short-run abnormal returns positive on both, larger on Coinbase; attributed mainly to higher community awareness. [PR conference] — [Dagstuhl LIPIcs AFT 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.11/LIPIcs.AFT.2025.11.html)
- Across 250 listings on 22 exchanges (ICO tokens): abnormal returns of 6.51% on listing day and 9.97% over seven days; lower prior volume and smaller market cap raise listing returns (attribution to the Springer paper is from a search summary; verify). [PR] — [Springer, Decisions in Economics and Finance](https://link.springer.com/article/10.1007/s10203-021-00323-0)
- RockawayX: bullish effect within 1–2 days of listing that fades within ~7 days, with exploitable pre-listing run-ups when announcements are public. [IND] — [RockawayX](https://rockawayx.com/insights/bullish-or-bearish-what-really-happens-when-tokens-list-on-a-cex)
- "Binance effect": press reports a 41% price spike for newly listed tokens (headline) / 73% in first 30 days (body, Ren & Heinrich) — figures conflict and are secondary. [News] — [Yahoo News](https://malaysia.news.yahoo.com/binance-effect-means-41-price-173526978.html)
- Cross-listing thesis: significant positive abnormal returns before the event that turn negative from day one after listing. [Thesis] — [Erasmus thesis](https://thesis.eur.nl/pub/65625/Laucht_603384_Thesis.pdf)

### Inferences
- Listing **announcements** (not the listing itself) are the tradable event; the news module should capture announcement timestamps from exchange announcement feeds and model a 1–7 day positive drift that fades.
- Expected listing effect is larger for small-cap / low-volume tokens and for Coinbase vs Binance.

### Gaps
- No retrieved study measuring **delisting** announcement effects or Binance "monitoring tag" effects.
- No post-2024 evidence on whether the listing premium has decayed (e.g. Binance Alpha / pre-market listings).

---

## 9. Academic evidence summary with effect sizes

### Takeaway
The strongest peer-reviewed on-chain predictors are cross-sectional factors (network adoption/value, momentum, size, attention). Exchange-flow and stablecoin-flow evidence is mostly working-paper level and asset-specific. Vendor indicators (MVRV, SOPR, Puell, hash ribbons) have only limited formal testing.

### Cited Findings
- Network factors + momentum + attention (Liu & Tsyvinski, RFS 2021). [PR] — [IDEAS/RePEc](https://ideas.repec.org/a/oup/rfinst/v34y2021i6p2689-2727..html)
- New-user growth ~8% of return variation (>10% for largest coins); CVALUE weekly long-short reported as −3.5% (t −3.50) 2014–25, −2.3% (t −2.32) post-2020 (sort convention unverified); CMOM +2.6% (t 3.89) / +2.1% (t 3.70); C-4 adj. R² 47.3%. [Review of PR/WP] — [Borri, Liu, Tsyvinski & Wu 2026](https://arxiv.org/html/2510.14435v4)
- Value and network-adoption premia; C-5 model (Cong, Karolyi, Tang & Zhao, Management Science). [PR] — [INFORMS](https://pubsonline.informs.org/doi/10.1287/mnsc.2024.05875)
- Retail investors trend-chase in crypto (Kogan et al. 2024). [via review] — [arXiv 2510.14435](https://arxiv.org/html/2510.14435v4)
- Tether issuance timed after downturns precedes BTC rises (Griffin & Shams, JF 2020). [PR] — [SSRN](https://papers.ssrn.com/abstract=3195066)
- Exchange reserves negatively related to returns (Hoang & Baur, SSRN). [WP] — [Quantpedia](https://quantpedia.com/bitcoin-returns-and-volatility-predicted-by-bitcoin-exchange-reserves/)
- USDT inflows (+), ETH inflows (−), BTC inflows (≈0) at 1–6h (Chi, Chu & Hao, arXiv 2024/25). [WP] — [arXiv 2411.06327](https://arxiv.org/abs/2411.06327)
- Realized/unrealized-value on-chain features most predictive for next-day BTC direction (Dubey & Enke 2025). [PR] — [DOAJ](https://doaj.org/article/39d48fcbd6834f35b3fa1c730cf61cfa)
- Metcalfe + LPPLS bubble detection (Wheatley et al., RSOS 2019). [PR] — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599809)
- Developer network → return synchronization (Science Advances 2020). [PR] — [arXiv 2004.07290](https://arxiv.org/pdf/2004.07290)

### Inferences
- Model architecture implication: a **cross-sectional weekly ranker** (adoption value, momentum, size, unlock overhang) for "which altcoins" plus an **intraday/daily BTC-ETH model** (stablecoin exchange inflows, ETH inflows, STH-SOPR, funding/leverage) for "up/down in hours–days".
- Every reason shown to users should carry its evidence label so the product can distinguish "peer-reviewed factor" from "vendor rule of thumb".

### Gaps
- Out-of-sample accuracy/Sharpe for on-chain features at hour/day horizons is largely unreported in the sources retrieved.
- Much academic evidence ends before 2024; ETF-era (2024+) BTC flows may have weakened on-chain signals for BTC (no source tested this).

---

## 10. Data sources (as of Dec 2026)

### Takeaway
Free/cheap tiers are enough to prototype (DefiLlama free, Coin Metrics Community, Etherscan free, CryptoQuant Basic/Advanced, Glassnode Advanced "API Light", Nansen Pro), but almost all free/personal tiers prohibit commercial use or redistribution. A commercial product showing derived signals to users needs commercial licences (Glassnode Professional, CryptoQuant Enterprise, Tokenomist Enterprise, etc.). Note recent consolidation: Coin Metrics → Talos, Artemis data shut down after Token Terminal deal, Messari reportedly acquired by Blockworks.

### Cited Findings
| Source | Data | Free tier | Paid (2026) | API / limits | Commercial use | Source |
|---|---|---|---|---|---|---|
| **Glassnode** | 300+ (Advanced) to 1,500+ metrics: on-chain, spot, futures, options, ETFs | None free listed | Advanced $49/mo (annual): 24h resolution, 4y history; Professional from $584/mo (annual): up to 10-min resolution, 15y+ history | Advanced: "API Light" 14 days history, 50 calls/day; Professional: API is a credit add-on (1 credit BTC, 2 altcoins; tiers 50 to unlimited/mo) | Advanced = personal use; Professional = commercial use, redistribution custom | [Glassnode pricing](https://studio.glassnode.com/pricing?billingCycle=yearly) |
| **CryptoQuant** | Exchange flows, miner, on-chain, market data | Basic: daily, 3y history, 10K credits/mo, market data only | Advanced $39/mo ($29 annual, 300K credits, market data); Professional $109/mo ($99 annual): on-chain API, 500K credits, 120 req/min; Premium $799/mo annual, unlimited | See left | CSVs under "personal-use licence of your plan"; 1 user/account; multi-user/institutional = Enterprise | [CryptoQuant pricing](https://cryptoquant.com/pricing) |
| **Santiment** | On-chain, social, dev activity | Free | Sanbase Pro $49/mo, Max $249/mo (third-party); SanAPI plans priced separately ("Business Pro"), not published | Per-account limits per minute/hour/month; one source lists free 1,000/mo, 500/h, 100/min (ambiguous) | Not retrieved | [Santiment API plans](https://academy.santiment.net/products-and-plans/sanapi-plans); [Rate limits](https://academy.santiment.net/sanapi/rate-limits); [comparedge](https://comparedge.com/tools/santiment/pricing) |
| **Coin Metrics** (now owned by Talos) | Network data (addresses, tx, fees, supply), market data | Community API: 10 requests / 6 s per IP, max 10 parallel; Creative Commons licence; reportedly limited assets; no client support | Pro API: quote-based | — | CC licence (exact variant/non-commercial clause not confirmed) | [Coin Metrics rate limits](https://docs.coinmetrics.io/cm-api-spec/rate-limits); [Community data package](https://docs.coinmetrics.io/packages/coin-metrics-community-data) |
| **Nansen** | Wallet labels, smart money, token flows | Small one-time credit grant (100 or 1,000 — conflicting) | Pro $49/mo annual or $69/mo monthly; Flexi-Credits $0.001; x402 pay-per-call (2026) | Credit-based; historical endpoints 5 credits/call | Not retrieved | [Nansen credits](https://docs.nansen.ai/getting-started/credits) |
| **Arkham** | Entity labels, transfers | Core platform free | Enterprise $1,500/mo; API from $100/mo (third-party) | Also on Google Cloud Marketplace | Not retrieved | [unchaindata.xyz](https://unchaindata.xyz/blog/web3-analytics-platforms) |
| **Dune** | SQL over decoded chain data | View-only after trial (no API exports) | Analyst $75/mo, Plus $399/mo, Enterprise custom (third-party) | API price not separately published | Not retrieved | [unchaindata.xyz](https://unchaindata.xyz/blog/web3-analytics-platforms) |
| **Flipside** | SQL analytics | Listed as free developer access with API key (one catalog only) | — | — | — | [GitHub free-crypto-apis](https://github.com/digitalmosaic/free-crypto-apis) |
| **DefiLlama** | TVL, fees/revenue, DEX volume, stablecoins, yields, prices, unlocks/emissions | Keyless free hosts (api/coins/stablecoins/yields.llama.fi), rate-limited | Pro ~$300/mo (one source $250) | Pro: 1,000 req/min, 1M calls/mo, $0.60 per extra 1,000 | Not retrieved | [DefiLlama API docs](https://api-docs.defillama.com/); [DefiLlama Pro API](https://defillama.com/pro-api) |
| **Token Terminal** | Protocol fees, revenue, P/F, P/S, users | — | Pro $350/mo ($292 annual); API quote-based, 250K req/day (third-party) | — | — | [eco.com comparison](https://eco.com/support/en/articles/14800365-artemis-vs-token-terminal-compared) |
| **Artemis** | (was) fundamentals for chains/apps | **Shut down** Dec 2026 after Token Terminal deal | — | API and Snowflake share discontinued | — | [Crypto Times](https://www.cryptotimes.io/2026/12/29/artemis-shuts-down-crypto-data-platform-after-token-terminal-acquisition/) |
| **Tokenomist** (ex Token Unlocks) | Unlock schedules, emissions, allocations | Free: 3 historical + 1 future unlock events, ~1 month emissions | Pro (API, 1,000 credits/mo); API plans $249.95 / $449.95 per month (conflicting pages) | — | Personal / non-commercial / no redistribution on all standard plans | [Tokenomist docs](https://docs.tokenomist.ai/api-documents/introduction); [pricing](https://www.tokenomist.ai/pricing) |
| **CryptoRank** | Prices, funding rounds, unlocks | Sandbox: 34 endpoints, 10K credits/mo, 400 calls/day, 10/min; excludes historical, fundraising, tokenomics | From $29/mo | — | Not retrieved | [CryptoRank blog](https://cryptorank.io/insights/blog/best-free-crypto-api-in-2026) |
| **Messari** | Research, metrics, unlocks | Free Basic; free key reportedly 200 req/min | Enterprise Individual ~$4,500–$5,000/yr (conflicting); old ~$29 Pro discontinued; Token Unlocks API Enterprise-gated; reportedly acquired by Blockworks June 2026 (unconfirmed) | — | — | [comparedge Messari](https://comparedge.com/tools/messari/pricing); [cryptomarkets.tools](https://cryptomarkets.tools/tools/messari) |
| **Etherscan** (API V2, multichain) | Raw account/tx/token data for EVM chains | 3 calls/s, 100K calls/day, selected chains only, no PRO endpoints | Lite 5/s 100K/day; Standard 10/s 200K; Advanced 20/s 500K; Professional 30/s 1M; Pro Plus 30/s 1.5M; overage $3 per 100K calls (prices on etherscan.io/api/pricing, not retrieved) | — | Not retrieved | [Etherscan rate limits](https://docs.etherscan.io/resources/rate-limits) |
| **Blockchair** | Multi-chain raw data | Testing plan ~1,000 calls/day without key | Pay-as-you-go / monthly per 1,000 calls | — | — | [CoinStats free API list](https://coinstats.app/blog/best-free-crypto-api/) |
| **Own node** | Full raw data, compute your own UTXO metrics | Hardware/ops cost only | — | No vendor limits | No licence restriction | (no source retrieved) |

### Inferences
- **Prototype stack (low cost)**: DefiLlama free (TVL/fees/stablecoins), Coin Metrics Community (addresses, tx, fees), CryptoQuant Professional ($99–109/mo, on-chain API incl. exchange flows), Tokenomist Pro (unlocks), Etherscan free, own BTC node for UTXO metrics.
- **Production (commercial)**: budget for Glassnode Professional (from ~$7k/yr + API credits) or CryptoQuant Enterprise, plus commercial licences for unlock data; personal-use tiers do not allow showing derived data to paying users.
- Running your own BTC node (and computing realized cap, SOPR, CDD, LTH/STH yourself) removes licensing risk for the UTXO metric family; exchange-flow metrics still need labelled exchange addresses, which is the hard, licensed part.

### Gaps
- Commercial-use terms for Santiment, Nansen, DefiLlama, Dune, Arkham, CryptoRank, Etherscan free tier were not retrieved; check each Terms of Service before launch.
- Glassnode Professional API credit prices are not published; Etherscan paid prices not retrieved.
- Several prices (Arkham, Dune, Token Terminal, Messari, Santiment Sanbase, Blockchair) come from third-party comparison sites and conflict; verify on official pages.
- Coin Metrics Community licence variant (CC BY vs CC BY-NC) and asset/history limits after the Talos acquisition were not confirmed (docs URL now redirects to a Talos login page).
- Flipside's 2026 status and pricing could not be confirmed.
