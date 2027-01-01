# Derivatives, Leverage and Fund-Flow Factors for Crypto Price-Direction Prediction (state as of 30 Dec 2026)

Evidence labels used throughout: **[PR]** peer-reviewed journal, **[WP]** working paper / preprint / dissertation, **[IND]** industry or vendor research, **[PRAC]** practitioner belief / blog / news commentary, **[DOC]** official exchange, vendor or regulatory document. Market context: Dec 2026 is a drawdown year. US spot BTC ETFs are heading for their first annual net outflow ([Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/us-spot-bitcoin-etfs-head-162950203.html)), and BTC risks its first back-to-back annual losses ([Bitbase](https://www.bitbase.com/news/bitcoin-price-historic-annual-loss-etf-outflows)). The 25 Dec 2026 Deribit expiry reportedly settled at about $49,697 ([DEV/perptool](https://dev.to/perptool/why-bitcoins-60000-max-pain-for-the-106b-dec-25-expiry-is-a-math-illusion-python-deribit-5fam), [24/7 Wall St](https://247wallst.com/investing/cryptocurrency/2026/12/26/how-reliable-is-bitcoin-options-max-pain-for-predicting-btcs-price/)). These figures were not checked against an exchange print.

## 1. Perpetual futures funding rates: definition, how extremes relate to later returns and reversals, evidence

### Takeaway
Funding is the periodic payment between longs and shorts that keeps a perpetual near spot. The best evidence says it works as a **contrarian or crash-risk signal at the extremes**, mainly in the negative tail (short squeezes), and adds little to a general 24-hour direction model. The funding rate itself can be forecast. Its ability to predict price direction is weak to moderate and changes with the market regime.

### Cited Findings
- **Definition [WP]:** Perpetuals do not converge to spot. To keep the two prices close, "long investors periodically pay shorts a funding rate" tied to the perp–spot gap. Deviations from no-arbitrage prices are larger in crypto than in FX, move together across coins, shrink over time, and an implied arbitrage strategy has high Sharpe ratios. Source: He, Manela, Ross & von Wachter, *Fundamentals of Perpetual Futures*, v7 Sep 2026 — [arXiv 2212.06888](https://arxiv.org/abs/2212.06888)
- **Extreme negative funding → positive 24 h return [journal of uncertain quality]:** Data is Binance BTCUSDT, Sep 2019–Aug 2026, 15-minute bars. Funding is called "extreme" if it falls in the top or bottom decile of the prior 180 days, ranked ex ante. Extreme **negative** funding is followed by an average **+0.506% 24-hour BTC return**, or **+0.491 pp** after controlling for the 4-hour pre-settlement move (HAC regression). The result holds under t-tests, Wilcoxon tests, directional-frequency tests and FDR adjustment. Extreme **positive** funding shows **no comparable effect**. The authors say the relationship is nonlinear and asymmetric. Memon, Anklesaria-Dalal & Mishra, AIJMR 4(4), 29 Aug 2026 — [AIJMR](https://www.aijmr.com/research-paper.php?id=1493). The journal is multidisciplinary and its quality is unclear, so treat this roughly as a working paper.
- **Funding is forecastable [WP]:** Double-autoregressive (DAR) models beat a no-change benchmark out of sample on Binance and Bybit BTC funding, on both forecast error and directional accuracy. Inan, *Predictability of Funding Rates* — [SSRN 5576424](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5576424)
- **Cross-section [WP]:** Across 30 Binance perpetuals, the most negatively funded contracts do **not** underperform on price, and funding costs weigh on a low-volatility factor strategy. Liu, *What Funding Does to Crypto Factor Returns* — [SSRN 7736138](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7736138)
- **Null result for general direction forecasting [WP]:** The study forecasts the sign of hourly BTC 24-hour returns with 25 features and 20 learners, using an out-of-sample period of 2023–2026 that was frozen before testing. Adding funding (last print, 3-day mean, 30-day z-score), OI changes, long/short ratios and taker ratios gave **no significant improvement in any of 10 model–period tests**. The authors write: "Funding-rate, ETH and open-interest data add nothing." Best out-of-sample accuracy was **≤51.4%**. The 1-hour and 4-hour horizons reach AUC ≈0.54–0.56, but that comes from short-term reversal effects, not derivatives positioning — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)
- **Granger-causality evidence on BitMEX inverse perps [WP, older, 2019]:** tests whether funding relates to BTC price and could signal trends — [arXiv 1912.03270](https://www.arxiv.org/pdf/1912.03270)
- **Funding-rate design [WP]:** Kim & Park, on how funding rates should be designed to anchor perps to spot (mechanism design, not forecasting) — [RePEc/arXiv 2506.08573](https://ideas.repec.org/p/arx/papers/2506.08573.html)
- **Link to crash risk via carry [WP, BIS]:** Futures carry or basis, which funding reflects for perps, reaches up to ~60% p.a. and averages >10% p.a. **High carry predicts future crash risk** and coincides with higher prices for crash insurance. It is driven by trend-chasing smaller investors who want leveraged upside, together with limited arbitrage capital. Schmeling, Schrimpf & Todorov, BIS WP 1087, Apr 2023 — [BIS](https://www.bis.org/publ/work1087.htm)

### Inferences
- Model funding as **nonlinear features**: a rolling percentile or z-score versus the past 180 days, and flags for the top and bottom decile. Do not use the raw level linearly. The asymmetric result (negative tail matters, positive tail does not on 24 h) points to short-squeeze dynamics. Read high positive funding as **crash-risk or fragility context** (BIS), not as a timing signal.
- Funding should give the product its *reason text* (for example, "funding in the bottom 10% of its 180-day range; historically followed by short squeezes"). It should not be expected to carry directional accuracy alone, given the arXiv null result.
- Aggregate funding across venues, weighted by OI, because the cited studies are mostly Binance-only.

### Gaps
- I could not retrieve the exact formulas for each exchange (premium index, interest component, caps, 8 h vs 1 h settlement), so they are not reproduced here. Get them from each exchange's own docs.
- No peer-reviewed study with altcoin-level effect sizes for extreme funding turned up. The SSRN abstracts (Inan, Liu) could not be opened in full (HTTP 403).

## 2. Open interest (OI), OI change versus price, and the estimated leverage ratio

### Takeaway
OI is most useful as a **measure of leverage and fragility**: how much could be force-liquidated. Rigorous evidence that OI changes predict direction is **thin or null**. The widely used "rising OI + rising price = strong trend" matrix is practitioner lore with no supporting study found.

### Cited Findings
- **OI added nothing to a 24 h BTC direction model (2023–2026 out of sample) [WP]** — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)
- **Estimated Leverage Ratio (ELR) definition [DOC]:** ELR = exchange open interest ÷ that exchange's coin reserve, i.e. BTC OI ÷ BTC held on exchanges. A rising ELR means OI is growing faster than its collateral — [CryptoQuant docs](https://docs.cryptoquant.com/data-guide/market/estimated-leverage-ratio.md), [CryptoQuant BTC ELR chart](https://cryptoquant.com/asset/btc/chart/market-indicator/estimated-leverage-ratio)
- **ELR caveat [IND]:** CryptoQuant's own analysts call ELR "a bit misleading". OI can fall just because price falls, and the reserve denominator moves for reasons unrelated to leverage — [CryptoQuant Quicktake](https://cryptoquant.com/insights/quicktake/61f550138fadee069e9f4f25-Why-the-Estimated-Leverage-Ratio-is-a-bit-misleading)
- **OI build-up before the Oct 2025 crash [IND/news]:** Crypto was near **record-high OI with crowded longs** going into 10 Oct 2025. Total perp OI fell from **$217B to $123B (−43%)** between 10 and 11 Oct 2025, and Hyperliquid OI fell 57% ($14B→$6B). CoinDesk Research citing CoinGlass — [CoinDesk](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto). Other vendors give different OI figures because their coverage and windows differ: −$36.71B (−25%) on a Kaiko-based measure ([Amberdata/Kaiko blog](https://blog.amberdata.io/how-3.21b-vanished-in-60-seconds-october-2025-crypto-crash-explained-through-7-charts)), and $187B→$152B per [Lever](https://news.lever.io/crypto-liquidation-2025-cascading-crash-marketing-opportunity/)
- **OI normalized by market cap [news]:** About a year later, BTC OI had rebuilt to **~3.2% of BTC market cap** versus **~3.7% just before the 10 Oct 2025 crash**, with BTC near $83,100 — [FinanceFeeds](https://financefeeds.com/one-year-after-cryptos-19-billion-liquidation-bitcoin-sits-near-83100-and-leverage-is-creeping-back/). In Dec 2025, OI was still >40% below the October highs (FTI Consulting, via [TheCoinRise](https://thecoinrise.com/how-crypto-liquidation-cascades-work/))
- **Liquidation-intensity metric [IND]:** Amberdata's liquidation intensity peaked at **4.82%** in Oct 2025, just under its **5% "extreme-risk" threshold** — [Amberdata](https://blog.amberdata.io/leverage-liquidations-the-31b-deleveraging)
- **Binance OI history limit [DOC]:** `openInterestHist` (Open Interest Statistics) returns **only the latest 30 days**. Omitting `contractType` returns aggregated data — [Binance docs](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Open-Interest-Statistics)

### Inferences
- Use **OI/market cap** and **OI z-score** as fragility features that scale the *size or confidence* of a call and the crash-risk flag, rather than as a directional vote.
- Build the OI×price quadrant (OI up/price up, etc.) as an *explanatory* label for users. Mark it as practitioner heuristic until it has been backtested in-house.
- The 30-day API cap means OI history must be **archived from day one** or bought from a vendor (CoinGlass, Velo, Tardis).

### Gaps
- No peer-reviewed effect size found for "OI change × price change" predicting forward returns.
- No consensus on the threshold at which OI/market cap signals danger. The 3.7% pre-crash figure is a single observation.

## 3. Liquidations: liquidation data, heatmaps and clusters, cascades, predictive use

### Takeaway
Liquidation cascades are the main mechanism behind crypto crash days. Realized liquidations are good for *explaining* moves and flagging exhaustion. "Liquidation heatmaps" are **model estimates**, not observed data, and are used in ML studies, though no independent validation turned up. Early-warning signals for cascades **differ from event to event**.

### Cited Findings
- **Oct 10–11, 2025 (largest event on record):** **>$19B** of leveraged positions liquidated in 24 h (CoinGlass via [CoinDesk](https://www.coindesk.com/research/market-spotlight-the-19-billion-liquidation-that-shook-crypto)). About 1.6M traders were hit, with ~**$16.7B from longs**. The trigger was a US announcement of a 100% tariff on Chinese imports ([Bitcoin.com](https://news.bitcoin.com/learning-insights/crypto-liquidation-cascades-explained/)). Binance oracle failures are cited as a contributing factor ([RockawayX](https://rockawayx.com/insights/crypto-market-update-october-2025)). Amberdata's narrower measure gives $2.3B of forced closures, 86% longs, so the figures are not comparable across vendors ([Amberdata](https://blog.amberdata.io/leverage-liquidations-the-31b-deleveraging))
- **Early-warning signals differ across 7 BTC-perp cascades [WP]:** No single signal works across all events, and the Oct 2025 cascade was far from a "critical boundary" — [arXiv 2607.27070](https://arxiv.org/html/2607.27070v1), with a companion paper on cascade branching dynamics — [arXiv 2608.03616](https://arxiv.org/html/2608.03616)
- **Order-book-based liquidity risk (Slippage-at-Risk) [WP]:** A forward-looking measure built from order-book depth, tested on Hyperliquid around the Oct 10, 2025 cascade, and modeling liquidations that are correlated across tokens — [arXiv 2603.09164](https://arxiv.org/pdf/2603.09164)
- **Heatmap distances as ML features [WP, Zenodo, not peer-reviewed]:** A perp-trading ML paper uses the distance to liquidation-heatmap levels as a feature and finds **liquidation volume among the top predictive features** — [Zenodo 19132841](https://zenodo.org/records/19132841/files/main.pdf)
- **Liquidation data is under-reported [DOC]:** Binance's `@forceOrder` / `!forceOrder@arr` streams push, per symbol, "only the largest one liquidation order within 1000ms". Raw exchange feeds therefore **under-count** liquidations, and vendor totals are estimates — [Binance docs](https://developers.binance.com/docs/derivatives/usds-margined-futures/websocket-market-streams/All-Market-Liquidation-Order-Streams)
- **Heatmap products [IND]:** Hyblock Capital includes a liquidation heatmap in its $69/month Advanced plan (no API). API access starts at $399/month — [Aperiodic vendor comparison](https://aperiodic.io/compare/pricing). CoinGlass also sells liquidation-heatmap endpoints within its API tiers ([CoinGlass pricing](https://coinglass.com/pricing))

### Inferences
- Use realized liquidations (long vs short split, z-scored by OI) as **exhaustion or reversal context**. A large long-liquidation flush that pushes funding negative overlaps with the negative-funding signal in §1.
- Treat heatmap "magnet levels" as hypotheses. They are built from assumed leverage distributions, so label them as estimates in user-facing reasons.
- Macro or news shocks (the tariff headline) plus high OI were the 2025 recipe. The news module and the leverage module should **interact**: news shock × leverage = cascade risk.

### Gaps
- No peer-reviewed validation that liquidation heatmaps predict price paths was found.
- CoinGlass's and Hyblock's heatmap methodologies are not published in the sources reviewed.
- Not reviewed: *Delayed Marks, Funding Memory, and Forecasting Liquidation-Tail Risk in Crypto Perpetual Futures* (Forecasting, MDPI) — [MDPI](https://www.mdpi.com/2571-9394/8/5/76). Its findings were not checked.

## 4. Long/short ratios (account- and position-based, top traders) and taker buy/sell volume

### Takeaway
Long/short and taker ratios are free, high-frequency positioning gauges. Formal evidence finds **no out-of-sample lift** for BTC direction. Practitioner data suggests "smart money" (top-trader) positioning and "crowd" positioning point in opposite directions, which needs in-house validation.

### Cited Findings
- **No significant lift from long/short and taker ratios (2023–2026) [WP]** — [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1)
- **Practitioner analysis [PRAC, small sample]:** The taker buy/sell ratio is market-buy volume ÷ market-sell volume. It measures **flow**, not open positions. On BTC/ETH, returns were higher after top traders were relatively long and lower after extreme crowd-long positioning. The sample was 376 days — [DEV Community](https://dev.to/deanding/how-to-read-the-longshort-ratio-in-crypto-what-it-counts-and-what-42420-days-of-data-show-1f2d)
- **Binance endpoints [DOC]:** Top Trader Long/Short Ratio (Positions) is `GET /futures/data/topLongShortPositionRatio`. Periods run 5m–1d, the limit defaults to 30 (max 500), and **only the last 30 days** are available — [Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Top-Trader-Long-Short-Ratio). Related endpoints: Top Trader (Accounts) ([Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Top-Long-Short-Account-Ratio)), Global Long/Short Ratio ([Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Long-Short-Ratio)), and Taker Buy/Sell Volume, which has a 30-day cap and an IP limit of 1,000 requests per 5 min ([Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Taker-BuySell-Volume)). Limits apply per IP. Ignoring 429s leads to automatic IP bans (HTTP 418) — [Binance general info](https://developers.binance.com/docs/derivatives/futures-data/general-info)

### Inferences
- Account-based ratios (share of accounts net long) measure **retail crowding**. Position-based top-trader ratios measure **large-account exposure**. Keep both, and test them as a *divergence* feature (top traders minus crowd).
- Taker imbalance is already a standard spot order-flow feature. The arXiv study's base set included it, and its short-horizon AUC of ~0.54–0.56 came partly from such features, so expect value mainly at 1–4 h horizons.

### Gaps
- No peer-reviewed effect sizes for long/short ratios were found.
- Long/short definitions differ by exchange (Bybit and OKX use their own). No cross-venue harmonization study was found.

## 5. Futures basis / annualized premium (CME and offshore) and CME gaps

### Takeaway
Basis (carry) has the **strongest academic support** of the derivatives signals. High carry predicts **crash risk** (BIS), and log-basis is a dominant **cross-sectional** factor for perps (SSRN). CME basis is now heavily shaped by the ETF cash-and-carry trade, which unwound through 2026. **CME gaps are practitioner lore**, and since CME moved to 24/7 trading on 29 May 2026, **no new weekend gaps form**.

### Cited Findings
- **BIS "Crypto carry" [WP, central-bank research]:** Carry is the futures–spot spread, annualized. It reaches up to ~60% p.a., averages >10% p.a., and varies strongly over time. **High carry predicts future crashes and liquidations.** Interest-rate differentials explain "very little" of it. The proposed drivers are trend-chasing small investors and limited arbitrage capital — [BIS WP 1087](https://www.bis.org/publ/work1087.htm)
- **Cross-section of 170 perp predictors [WP]:** A two-factor model of **log-basis** plus a price-volume factor explains all 63 significant strategies. Cao, Luo, Cheng & Dong — [SSRN 6365329](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6365329)
- **Basis factor earns significant excess returns; basis-momentum is subsumed by basis [WP]** — Chi, Hao, Hu et al. — [ACFR PDF](https://acfr.aut.ac.nz/__data/assets/pdf_file/0010/686755/6b-Yeguang-Chi.pdf)
- **Carry-trade Sharpe 7–10, in sample and from an earlier period [WP]** — Christin, Routledge, Soska & Zetlin-Jones — [WFA portal](https://westernfinance-portal.org/viewpaper?n=853216). **Profitability has compressed sharply since 2024** — [arXiv 2510.14435](https://arxiv.org/pdf/2510.14435)
- **CME positioning via CFTC data [DOC/IND]:** In the CFTC Traders in Financial Futures (TFF) report, "leveraged funds" (hedge funds and CTAs) are usually net short CME BTC futures because they run cash-and-carry trades: long spot or ETF, short futures. The aggregate report **cannot separate** outright shorts from basis hedges — [SwoleCharts COT explainer](https://swolecharts.com/learn/cot-report). Leveraged-fund net shorts fell to **1,084 contracts on 24 Nov 2026, the lowest since Jan 2023**, as the basis trade unwound — [PrimeXBT news](https://primexbt.com/news/leveraged-funds-cut-cme-bitcoin-shorts-to-lowest-level-since-january-2023-as-bas/). Hedge funds trimmed ~68,000 BTC (~$5.4B) of spot-ETF holdings between Sep 2025 and Jun 2026 — [Institutional Asset Journal](https://www.iajournal.net/bitcoin-basis-trade-smaller-largest-position/)
- **CME 24/7 [DOC]:** CME launched 24/7 crypto futures and options trading (going live 29 May 2026), including BTC volatility futures — [CME press release, 1 Jun 2026](https://www.cmegroup.com/media-room/press-releases/2026/6/01/cme-group-announceslaunchof247cryptocurrencyfuturesandoptionstra), [CME 24/7 page](https://cmegroup.com/markets/cryptocurrencies/24-7-crypto-trading.html). CME also added **Avalanche and Sui** contracts — [The Block](https://www.theblock.co/post/396534/cme-group-24-7-crypto-derivatives-trading-may-29-avalanche-sui-contracts)
- **CME gaps [PRAC]:** A TradingView count of front-month gaps from Dec 2017 to May 2026 finds **12 open gaps below price and 2 above**, and notes that 24/7 trading ends new weekend gaps — [TradingView](https://www.tradingview.com/chart/BTC1!/Zyos408K-Bitcoin-s-CME-gaps-96-filled-14-are-still-open/). The "~95% fill" claim has no traceable study. Another post finds 80% of the last 10 gaps filled (90% within 30 days) — [TradingView](https://in.tradingview.com/chart/BTC1!/jGfFy0xq-Mind-The-Gap-An-In-Depth-Analysis-on-CME-Gaps). Median time to fill fell from 36 h (2024) to 19 h (2025) — [CryptoSlate](https://cryptoslate.com/?p=476499)

### Inferences
- Compute **annualized basis = (F/S − 1) × 365/days-to-expiry** for dated futures (CME, Deribit, OKX), alongside perp funding. Use the **level** (BIS) as a crash-risk or regime feature and the **cross-sectional rank** (Cao et al.) for altcoin selection.
- Since mid-2026, CME basis and leveraged-fund shorts also measure *institutional basis-trade appetite*. A falling basis plus ETF outflows was the 2026 pattern, so link this feature to the ETF-flow module.
- Retire CME-gap logic for new gaps. Track only legacy open gaps, and only as a labelled practitioner heuristic.

### Gaps
- The BIS full paper (54 pages) could not be text-extracted here, so its exact crash-probability coefficients are missing.
- CME historical data (DataMine) pricing was not researched.

## 6. Options: implied volatility (DVOL), 25-delta skew / risk reversal, put/call ratio, max pain, large expiries, gamma exposure (GEX)

### Takeaway
Options metrics are better documented for forecasting **volatility** than **direction**. One recent dissertation finds the risk reversal (skew) predicts daily BTC returns. A tick-data study finds IV slopes do not predict returns but do predict realized volatility. **Max-pain pinning is not supported** in crypto (practitioner tests and the Dec 2026 counter-example). GEX is a plausible amplifier but is inferred and noisy.

### Cited Findings
- **DVOL [DOC/IND]:** Deribit's 30-day implied-volatility index, computed across the full listed strike range ([Glassnode Studio](https://studio.glassnode.com/charts/derivatives.DvolOhlc?a=BTC&e=deribit), [Deribit Medium](https://medium.com/deribitofficial/dvol-deribit-implied-volatility-index-72bda8b22ce6)). Rule of thumb: DVOL/√365 ≈ expected daily move ([Deribit Insights](https://insights.deribit.com/?p=1813)). Public WebSocket channel `deribit_volatility_index.{index_name}` — [Deribit docs](https://docs.deribit.com/subscriptions/market-data/deribit_volatility_indexindex_name.md)
- **Risk reversal predicts daily returns [WP, dissertation]:** On Deribit data from Apr 2021 to Dec 2025, the risk-reversal spread predicts daily BTC returns at the 1% level after controls, with a higher RR read as bullish. SMU — [SMU INK](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll). The full text could not be retrieved, so this comes from the search abstract.
- **IV slopes do not predict returns but do forecast realized volatility [PR]:** On tick-level Deribit data, left and right IV slopes "lack the predictive capability for returns" but forecast **weekly realized volatility**. 25-delta skew adds little to RV forecasts — [ScienceDirect (Operations Research Letters, 2024)](https://www.sciencedirect.com/science/article/abs/pii/S0167637724000713)
- **Net buying pressure / informed options trading [WP]:** Evidence of informed trading in Deribit options flow, from regressions of returns, RV and IV on lagged volume — [arXiv 2109.02776](https://arxiv.org/pdf/2109.02776)
- **Max pain [PRAC/news]:** For the 25 Dec 2026 expiry (~$10.6B notional), max pain was **$60,000** while settlement was **$49,697**. The author concedes that one expiry proves nothing — [DEV/perptool](https://dev.to/perptool/why-bitcoins-60000-max-pain-for-the-106b-dec-25-expiry-is-a-math-illusion-python-deribit-5fam). Bitfinex called max pain "a distraction" and argued that dealers who are **short gamma** will *amplify* directional moves — [Yahoo Finance](https://finance.yahoo.com/markets/options/articles/bitcoin-faces-record-10-6b-163215964.html), [CCN](https://www.ccn.com/news/crypto/bitcoin-10-6b-options-expiry-bitfinex-max-pain-distraction/). In equities, Ni, Pearson & Poteshman (2005) found only **modest** pinning (cited in [24/7 Wall St](https://247wallst.com/investing/cryptocurrency/2026/12/26/how-reliable-is-bitcoin-options-max-pain-for-predicting-btcs-price/)). A blog tabulation of the Mar, Jun and Sep 2026 quarterlies found price moving **away** from max pain — [Publish0x](https://www.publish0x.com/tugathecat/max-pain-on-christmas-day-does-an-options-expiry-really-pull-xnjgwvk). ETF flows ($6B of outflows) overwhelmed the expiry in June 2026 — [TechTimes](https://www.techtimes.com/articles/319043/20260625/bitcoin-options-expiry-debunks-max-pain-theory-etf-outflows-rewrite-playbook.htm)
- **Expiry sizes as event features [news]:** A $7.9B BTC expiry on 24 Apr 2026 had heavy positioning at $75,000 — [CoinDesk](https://www.coindesk.com/markets/2026/04/20/here-s-how-bitcoin-s-usd7-9-billion-options-expiry-impact-prices)

### Inferences
- Use **DVOL** and **skew** mainly to set *expected move size and confidence bands* (well supported), and **risk reversal** as a candidate directional feature (supported by one dissertation, pending replication).
- Model **quarterly and monthly expiries** as scheduled calendar events (notional, dealer-gamma sign estimate). Show "max pain" only as context, never as a target.
- Standard definitions, not separately sourced here: 25Δ risk reversal = IV(25Δ call) − IV(25Δ put). Put/call ratio = put OI (or volume) ÷ call OI. GEX = Σ gamma × OI × contract size × S², with a dealer-side sign *assumed*.

### Gaps
- **Put/call ratio:** no crypto-specific predictive study was found.
- **GEX:** no peer-reviewed crypto study. Dealer-positioning sign assumptions vary by vendor.
- Coverage of ETH and altcoin options (Deribit, OKX, CME SOL/XRP options) was not researched for predictive power.

## 7. Spot BTC/ETH ETF flows, other institutional flows (Strategy and treasury companies), and 2025–2026 altcoin ETFs

### Takeaway
ETF flows show a **robust same-day association** with BTC returns (about 40–53 bp per $100M in working papers), but the direction of causality is contested. Industry data shows flows **follow** past price more than they lead future price. In 2026, US spot BTC ETFs posted their **first annual net outflow (~$7.45B)** and ETH ETFs lost ~$1.7B, while the new **SOL and XRP ETFs** (launched Oct–Nov 2025) took in net inflows. Strategy's buying slowed sharply in late 2026 as its mNAV compressed.

### Cited Findings
**Evidence on price impact**
- **$100M net inflow ↔ +53 bp same-day BTC return [WP]:** Each day's impact is temporary, but flow autocorrelation stacks the effects, so the 10-day cumulative impact is roughly double. Lim — [SSRN 6592830](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830). A GitHub version under the same author's name conflicts: **+0.41% per $100M, no reversal up to 12 months**, with a placeholder SSRN ID, so treat it as less reliable — [GitHub](https://github.com/boonchuan/btc-etf-price-impact)
- **Short-run influence, long-run independence [journal, Economic Studies 2026]:** Shalvardjiev, *How Bitcoin Spot ETFs Affect Spot Prices* — [RePEc](https://ideas.repec.org/a/bas/econst/y2026i2p175-196.html)
- **Cointegration of ETF AUM and BTC price [PR, Ledger 2025]:** Data runs 11 Jan 2024–16 May 2025 (352 days). Long-run elasticity is **~1.27–1.32** (FMOLS, DOLS and CCR, all p<0.01), meaning a 1% rise in ETF net assets goes with a ~1.3% higher BTC price. Cointegration is significant only at **10%**, causality was **not tested**, and the authors note that AUM mechanically moves with price — [Guliyev & Ahmadova, Ledger](https://ledgerjournal.org/ojs/ledger/article/download/393/333)
- **Flows follow price [IND, DWF Labs]:** Flows correlate **0.54** with the *prior* 5-day BTC move and only **0.03** with the *next* 5 sessions — [BigGo Finance summary](https://finance.biggo.com/news/0a251ec3-8a07-49e6-ac84-7a7a8f25aade)

**2026 US flows (Farside-based tallies, news)**
- BTC ETFs: **−$7,448.7M in 2026 through 24 Dec**, the first-ever net-outflow year. The year-to-date figure peaked at **+$3.20B on 6 May**. IBIT has +$59.66B cumulative since launch versus a market-wide +$49.15B. In 2026, GBTC lost −$3.29B and FBTC −$2.16B. Late-Dec inflows: +$281.7M on 24 Dec — [Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/us-spot-bitcoin-etfs-head-162950203.html), [CoinReporter](https://www.coinreporter.io/2026/12/us-spot-bitcoin-etfs-first-annual-outflow-7-45-billion/), [FinanceFeeds](https://financefeeds.com/bitcoin-etfs-attract-449-million-in-three-sessions-but-face-first-annual-outflows-as-blackrocks-fund-assets-halve/). Other tallies give −$7.67B through 21 Dec and ~−$7.7B ([Bitbase](https://www.bitbase.com/news/bitcoin-price-historic-annual-loss-etf-outflows)), depending on cutoff.
- ETH ETFs: **−$1.74B from 1 Jan to 18 Dec 2026**, with AUM down 58% to $7.5B. October (−$1.61B) and November (−$1.49B) were the worst months on record. BlackRock's staking ETF **ETHB** took +$619.1M from 12 Mar to 18 Dec — [CoinOtag](https://en.coinotag.com/ethereum-eth-spot-etfs-2026-net-redemptions-1-74b). In late Dec there were 3 days of inflows (+$119M) after an 11-week outflow streak, with AUM at $7.38B — [Cointelegraph](https://cointelegraph.com/markets/ether-etf-three-day-inflow-bitcoin-outflows)
- Global ETPs (CoinShares weekly): −$1.7B in one January week, and cumulative −$4.0B over 5 straight outflow weeks by 23 Feb 2026 — [CoinShares 19 Jan](https://coinshares.com/lu/insights/research-data/fund-flows-19-01-26), [CoinShares 23 Feb](https://etp.coinshares.com/us/insights/research-data/fund-flows-23-02-26/), [The Block](https://www.theblock.co/news/markets/2026-02-16-global-crypto-etp-outflows-extend-to-fourth-week-as-3-7-billion-exits-in-past-month-coinshares-390001)

**Altcoin ETFs (2025–2026)**
- The **SEC approved generic listing standards for commodity-based trust shares on 17 Sep 2025**. Nasdaq, NYSE Arca and Cboe can now list qualifying spot-crypto ETPs without a separate rule filing for each. Eligibility tests include ≥6 months of CFTC-regulated futures trading — [CryptoCited](https://cryptocited.com/trading/crypto-etfs-beyond-bitcoin/), [Bex](https://bex.co/blog/2026/01/25/altcoin-etf-explosion-sec-solana-xrp-cardano). Bex lists DOGE, BCH, LTC, LINK, XLM, AVAX, SHIB, DOT, SOL and HBAR as qualifying. A Phemex article dates the standards to 2026, which conflicts with the other sources — [Phemex](https://phemex.com/blogs/sec-fast-tracked-crypto-etfs-implications)
- **SOL:** Bitwise BSOL opened the US spot SOL ETF market in late Oct 2025. Seven SOL funds have taken ~$1.4B cumulative. **XRP:** Canary launched the first spot XRP ETF on 13 Nov 2025. Five XRP funds have taken **$1.76B** cumulative, ~$615M of it in 2026 — [KuCoin News](https://www.kucoin.com/news/flash/xrp-and-solana-lead-2026-altcoin-etf-inflows-as-zcash-and-hyperliquid-gain-ground), [GazeWire](https://gazewire.com/economy/fintech-and-crypto/xrp-and-solana-lead-2026-altcoin-etf-flows-as-bitcoin-funds-turn-negative), [Cryptopolitan](https://www.cryptopolitan.com/solana-etfs-trail-xrp-360m-earlier-start/). 2026 year-to-date figures differ by source: XRP $589M–$596M, SOL ~$623M ([BSC News](https://bsc.news/news/xrp-solana-etf-inflows-bitcoin-outflows)). In the week of 30 Nov–4 Dec, SOL ETFs saw −$5.42M and XRP ETFs +$2.83M — [TokenPost](https://www.tokenpost.com/news/investing/70122). Issuer filing example: [Invesco Galaxy Solana ETF 424B3 (SEC)](https://www.sec.gov/Archives/edgar/data/0002074409/000119312526452988/d154004d424b3.htm)
- **ZEC and HYPE** (Zcash, Hyperliquid) ETFs emerged as 2026 "winners" — [Bitcoin.com News](https://news.bitcoin.com/altcoins/altcoin-etfs-2026-how-zcash-hyperliquid-emerged-wall-street-winners/)

**Corporate treasuries / Strategy**
- Strategy's mNAV issuance policy [DOC]: below 2.5x mNAV it limits common-stock issuance (mainly to debt interest and preferred dividends). It issues opportunistically between 2.5x and 4x and actively above 4x. mNAV = EV ÷ BTC NAV — [Strategy 8-K, Aug 2025](https://www.sec.gov/Archives/edgar/data/1050446/000095017025109566/mstr-20250818.htm). This is the filing identified from search results; re-check that it is the exact one.
- In 2025 Strategy added ~225,027 BTC to ~672,497 BTC. mNAV had compressed to ~1.05 and the stock had fallen 53% over the year at the time of writing — [CryptoSlate](https://cryptoslate.com/how-strategy-used-half-its-stock-price-to-buy-225000-bitcoin-in-2025/) [article is ~1 year old]
- Dec 2026 [DOC]: the 8-K for 21–27 Dec reports **no BTC purchases or sales**, with stock-sale proceeds going to repurchases of STRC preferred and to USD cash. Earlier December weeks put only $23.8M and $68.3M into BTC — [8-K 28 Dec](https://www.sec.gov/Archives/edgar/data/0001050446/000119312526509243/mstr-20261228.htm), [8-K 21 Dec](https://www.sec.gov/Archives/edgar/data/0001050446/000119312526504333/mstr-20261221.htm), [8-K 14 Dec](https://www.sec.gov/Archives/edgar/data/0001050446/000119312526495265/mstr-20261214.htm). Holdings are reported at ~855,000 BTC (cost ~$64.42B). Strategy and BitMine halted buying and shifted $270M into their own stock — [CoinCodex](https://coincodex.com/article/97633/strategy-and-bitmine-halt-bitcoin-and-ethereum-buying-shift-270m-into-own-stocks). The holdings figure was not verified against the 8-K table.
- Other treasury companies diverged: Strive bought ~758 BTC (to 44,210). The Smarter Web Company sold 805 BTC to repay a Coinbase credit facility. Metaplanet dropped its 100k-BTC target and said it may sell ~15% — [Cointelegraph](https://cointelegraph.com/news/bitcoin-treasury-firms-split-strategy-market-downturn)

### Inferences
- Model ETF flows as **(a)** a same-day/next-day impact feature (bp per $100M, scaled by flow persistence), and **(b)** a *confirmation or regime* feature. Given the DWF Labs finding, do not present flows alone as a forward-looking reason.
- **Treasury-company buying power is an mNAV function.** When mNAV approaches 1, the reflexive bid disappears and treasury firms may become sellers (Metaplanet, Smarter Web). Track mNAV and weekly 8-K purchases as a "corporate bid" feature.
- Altcoin ETF flows (SOL, XRP, ZEC, HYPE) are a new **coin-specific** demand signal that matters for the user's altcoin calls. Normalize them by coin market cap, since Seyffart notes XRP ETF penetration is low relative to market cap.

### Gaps
- No peer-reviewed estimate of Strategy's price impact on BTC was found.
- Non-US ETF flows (Hong Kong, EU ETPs) were not quantified beyond CoinShares' early-2026 weekly reports. No CoinShares totals for May–Dec 2026 were found.
- The Lim SSRN paper could not be opened (HTTP 403), so its sample period and specification are unverified.

## 8. Stablecoin flows into exchanges and stablecoin market-cap growth as a liquidity / buying-power signal

### Takeaway
Stablecoin supply growth is widely cited as "dry powder". The more rigorous 2026 VAR evidence finds **causality runs from crypto returns to stablecoin issuance**, not the reverse, with supply shocks explaining <1.5% of BTC/ETH return variance. Its value is regime context (state-dependent), not a standalone timing signal. Supply **fell ~7% in 2026**, consistent with the bear market.

### Cited Findings
- **Returns → issuance, not the reverse [journal, 2026]:** In daily data for 2023–2025, BTC and ETH returns Granger-cause stablecoin growth. Supply shocks explain **<1.5%** of the 10-day-ahead forecast-error variance of BTC/ETH returns. Kauser & Haseen — [Saudi Journal of Business & Management Studies](https://saudijournals.com/articles/13289/)
- **Regime-dependent [WP, preprint]:** In hidden-Markov regimes, stablecoin **volume** growth is positively associated with returns in medium-volatility regimes, and transaction-count growth negatively. The effect is strongest for BTC/ETH (also tested on SOL) — [Research Square](https://www.researchsquare.com/article/rs-9715935/v1)
- **Older peer-reviewed result (2021, *Finance Research Letters*), via summary:** No evidence that issuance boosts prices, and issuance follows positive returns — [TurboStrategy review](https://www.turbostrategy.io/blog/can-stablecoin-supply-predict-bitcoin-price)
- **Practitioner claims [PRAC]:** Stablecoin liquidity inflows "preceded or accompanied" BTC surges — [LookIntoBitcoin](https://www.lookintobitcoin.com/bitcoin-research/the-markets-that-predict-bitcoins-next-move/). An informal comparison found ~+5% BTC over the next 30 days when supply was expanding versus ~+1% when contracting — [BeInCrypto](https://beincrypto.com/coinbase-stablecoin-forecast-cut-bitcoin-demand/)
- **2026 state:** Total supply was **$282.86B on 14 Dec 2026** (DefiLlama, via [Stablecoin Insider](https://stablecoininsider.org/stablecoin-supply-snapshot-2026-12-14/)). It was down from $301.7B on 1 Dec 2025 to $281.5B on 1 Dec 2026 (−6.7%) — [CoinPerps](https://www.coinperps.com/learn/stablecoin-statistics). The record peak was ~$322.5B ([KuCoin News](https://www.kucoin.com/news/flash/stablecoin-market-hits-record-322-5b-surpassing-fx-reserves-of-95-countries)), and supply is ~12% below that peak ([SSBCrack](https://news.ssbcrack.com/stablecoins-entered-the-financial-mainstream-in-2026-as-supply-fell-12-from-its-peak/)). USDT is 61.3% ($170B) and USDC ~$69B — [Crypto Briefing](https://cryptobriefing.com/tether-usdt-holds-61-stablecoin-market/). Coinbase Institutional reports **transfer volume +62% in 2026 while supply fell 7%** — [Crypto Briefing](https://cryptobriefing.com/stablecoin-transfer-volume-rises-supply-falls-2026/)

### Inferences
- Use **stablecoin supply change (7d/30d)** and **exchange stablecoin netflow** (CryptoQuant-type data) as *liquidity-regime* features that gate confidence, not as directional triggers.
- Because usage (volume) and supply diverged in 2026, keep supply and on-chain velocity as **separate** features.
- Distinguish chains (Ethereum 46%, Tron 33% per the DefiLlama snapshot) and issuers. Tron USDT flows mostly reflect payments, not exchange buying power.

### Gaps
- No current (Dec 2026) figure for stablecoins held **on exchanges** was found from a citable primary source.
- No peer-reviewed study isolates *exchange stablecoin inflows* (as opposed to total supply) as a return predictor.

## 9. Academic / industry evidence on each signal's predictive power (cross-signal summary with effect sizes)

### Takeaway
No derivatives or flow signal is a reliable standalone direction predictor at the 24 h horizon. One rigorous out-of-sample test finds funding, OI, long/short and taker ratios add nothing. The best-supported uses are (1) **carry/basis and leverage as crash-risk predictors** (BIS), (2) **log-basis as a cross-sectional altcoin factor** (SSRN), (3) **extreme negative funding as a short-squeeze signal** (+~0.5% over 24 h), (4) **ETF flows as a same-day impact or confirmation signal** (~40–53 bp per $100M), and (5) **options IV and skew for volatility sizing**.

### Cited Findings
| Signal | Best evidence | Effect size / result | Strength |
|---|---|---|---|
| Funding extremes | Memon et al. 2026 ([AIJMR](https://www.aijmr.com/research-paper.php?id=1493)) | Bottom-decile funding → +0.506% avg 24 h BTC return; top decile: no effect | Journal of uncertain quality |
| Funding/OI/LS/taker as direction features | [arXiv 2612.18797](https://arxiv.org/html/2612.18797v1) | No significant lift; OOS accuracy ≤51.4% | WP, rigorous OOS design |
| Carry/basis level | [BIS WP 1087](https://www.bis.org/publ/work1087.htm) | High carry predicts crashes; carry up to 60% p.a. | WP (central bank) |
| Log-basis cross-section | [SSRN 6365329](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6365329) | Two-factor (log-basis + price-volume) explains 63 significant strategies | WP |
| Risk reversal (skew) | [SMU dissertation](https://ink.library.smu.edu.sg/cgi/viewcontent.cgi?article=1885&context=etd_coll) | Predicts daily BTC returns at 1% significance | WP (dissertation) |
| IV slopes | [ScienceDirect 2024](https://www.sciencedirect.com/science/article/abs/pii/S0167637724000713) | No return predictability; forecasts weekly RV | PR |
| ETF flows | [SSRN 6592830](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6592830); [Ledger 2025](https://ledgerjournal.org/ojs/ledger/article/download/393/333); [DWF via BigGo](https://finance.biggo.com/news/0a251ec3-8a07-49e6-ac84-7a7a8f25aade) | +53 bp same-day per $100M; long-run elasticity ~1.3; corr. 0.54 with past 5 d vs 0.03 with next 5 d | WP / PR / IND |
| Stablecoin supply | [Kauser & Haseen 2026](https://saudijournals.com/articles/13289/) | <1.5% of 10-day return FEVD; returns → issuance | Journal |
| Liquidation early warnings | [arXiv 2607.27070](https://arxiv.org/html/2607.27070v1) | No universal early-warning signal across 7 cascades | WP |
| Long/short (top vs crowd) | [DEV blog](https://dev.to/deanding/how-to-read-the-longshort-ratio-in-crypto-what-it-counts-and-what-42420-days-of-data-show-1f2d) | Top-trader long → higher returns; crowd extreme long → lower (376 days) | PRAC |
| Max pain | [DEV/perptool](https://dev.to/perptool/why-bitcoins-60000-max-pain-for-the-106b-dec-25-expiry-is-a-math-illusion-python-deribit-5fam) | Dec 2026: max pain $60k vs settle $49,697 | PRAC; not supported |
| CME gaps | [CryptoSlate](https://cryptoslate.com/?p=476499) | Median fill time 36 h (2024) → 19 h (2025); obsolete after 24/7 | PRAC |
| Carry-trade returns | [Christin et al.](https://westernfinance-portal.org/viewpaper?n=853216); [arXiv 2510.14435](https://arxiv.org/pdf/2510.14435) | In-sample Sharpe 7–10, compressed since 2024 | WP |

### Inferences
- The product's "reason" engine should combine signals in **conditional** form (e.g., *negative funding extreme + long liquidation flush + ETF inflow day*) and describe each as historical tendency with its evidence label. Single-signal claims overstate what the literature supports.
- Validate every signal in-house with a **frozen out-of-sample period** (as in arXiv 2612.18797). The literature shows crypto signals decay (carry Sharpe compressed post-2024, perp-spot deviations shrinking).

### Gaps
- Effect sizes for **altcoins** are largely missing. Most studies are BTC-only, and Binance is over-represented.
- No meta-analysis or replication of the funding-extreme result was found.

## 10. Data sources: URL, data, free vs paid tier and price (2026), API, rate limits, commercial-use restrictions

### Takeaway
The free path is the **exchange APIs** (Binance, Bybit, OKX, Hyperliquid, Deribit), plus the **CFTC COT** report and **Coinalyze**. Their history is shallow (Binance stats are capped at 30 days) and Binance's bulk archive is **non-commercial**. A commercial product realistically needs **CoinGlass Standard ($299/mo, commercial use)** or **Velo ($199/mo)**, plus a vendor for options analytics (Laevitas Enterprise $500/seat) and a licensed source for ETF flows. Farside has no official API.

### Cited Findings
| Source | URL | Data | Price / tier (2026) | API & limits | Commercial use |
|---|---|---|---|---|---|
| **CoinGlass** | [coinglass.com/pricing](https://coinglass.com/pricing) | Funding, OI, liquidations, heatmaps, long/short, ETF, options | Hobbyist $29/mo (80+ endpoints, 30 req/min); Startup $79 (130+, 80/min); **Standard $299 (150+, 300/min)**; Professional $699 (160+, 1,200/min); Enterprise custom | One key per account; HTTP 429 on excess; quota headers `API-KEY-MAX-LIMIT`/`API-KEY-USE-LIMIT` ([docs](https://docs.coinglass.com/reference/getting-started-with-your-api), [errors](https://docs.coinglass.com/reference/responses-error-codes)) | Hobbyist and Startup are **personal use only**; Standard and above allow commercial use ([pricing](https://coinglass.com/pricing), [DEV review May 2026](https://dev.to/great-time-flies/coinglass-api-review-2026-is-it-worth-it-for-crypto-quant-traders-2bcf)) |
| **Velo Data** | [velo.xyz](https://captain-trading.com/en/free-trading-course/velo-data) | Futures and options, 2,750+ products, minute-level history 5+ yrs, news feed | API $199/mo; monthly billing = 3 months of history, full history needs yearly billing; News tier $129/mo ([Aperiodic](https://aperiodic.io/compare/pricing), [Captain Trading](https://captain-trading.com/en/free-trading-course/velo-data)) | API key; Python/TS SDKs, MCP | Not stated |
| **Laevitas** | [aperiodic.io/compare/vendors/laevitas](https://aperiodic.io/compare/vendors/laevitas) | Options analytics (skew, term structure, GEX), derivatives | Premium $50/seat/mo (1 yr history, **no API**); **Enterprise $500/seat/mo incl. API**; pay-per-call x402 at $0.001/credit ([Laevitas x402](https://apiv2.laevitas.ch/x402/)) | Enterprise or x402 | Not stated |
| **Amberdata** | [blog.amberdata.io](https://blog.amberdata.io/leverage-liquidations-the-31b-deleveraging) | Derivatives analytics, DVOL/VRP, long/short, liquidations | On request. Self-serve tier lists 250,000 req/day ([Aperiodic](https://aperiodic.io/compare/pricing)). Third-party figures: ~$600/mo, institutional ≥$5k/yr/seat; old pricing page reportedly redirects to Kaiko ([CoinStats](https://coinstats.app/blog/top-amberdata-api-alternatives-for-crypto-data/)) | Request-based | Not stated |
| **Kaiko** | [aperiodic.io/compare/pricing](https://aperiodic.io/compare/pricing) | Institutional market data, derivatives | On request only; no free tier | Contract | Contract |
| **Deribit API** | [docs.deribit.com](https://docs.deribit.com/articles/rate-limits) | Options chain, IV, greeks, DVOL, futures, funding | Free public market data | **Credit-based** limits; error 10028 `too_many_requests` ends the session; web-UI usage draws from the same credits ([Deribit support](https://support.deribit.com/hc/en-us/articles/25944617523357-Rate-Limits)); DVOL channel `deribit_volatility_index.{index}` ([docs](https://docs.deribit.com/subscriptions/market-data/deribit_volatility_indexindex_name.md)) | See Deribit API usage policy ([docs](https://docs.deribit.com/articles/api-usage-policy)), not reviewed in detail |
| **Binance Futures API** | [developers.binance.com](https://developers.binance.com/docs/derivatives/futures-data/general-info) | Funding, OI, long/short (global, top accounts, top positions), taker volume, liquidations stream | Free | Per-IP limits; stats endpoints capped at **30 days**; taker and top-account endpoints 1,000 req/5 min; 418 IP ban after repeated 429s; liquidation stream sends only the largest order per symbol per 1 s ([docs](https://developers.binance.com/docs/derivatives/usds-margined-futures/websocket-market-streams/All-Market-Liquidation-Order-Streams)) | Binance Vision bulk archives are **CC BY-NC-SA 4.0 (non-commercial)**; commercial use needs a written licence ([Aperiodic](https://aperiodic.io/compare/pricing)) |
| **Bybit V5** | [bybit-exchange.github.io/docs/v5/rate-limit](https://bybit-exchange.github.io/docs/v5/rate-limit) | Funding, OI, long/short ratio, tickers | Free | Per-IP; WebSocket recommended for market data; HTTP 403 = IP ban | Not reviewed |
| **OKX** | [OKX public data (third-party doc)](https://cloudquant.github.io/bt_api_py/exchanges/okx/public_data) | Funding, OI, tickers, options | Free | Funding rate 20 req/2 s per IP and instrument type; tickers 20/2 s; order book and candles 40/2 s | Not reviewed |
| **Hyperliquid** | [Hyperliquid docs](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits) | On-chain perps: funding, OI, positions, fills | Free | `/info` capped at **1,200 weight/min per IP**; `fundingHistory` etc. add weight per 20 items ([GoldRush](https://goldrush.dev/docs/goldrush-hyperliquid/info-api/limits)) | Not reviewed |
| **CME / CFTC COT** | [CME 24/7](https://cmegroup.com/markets/cryptocurrencies/24-7-crypto-trading.html); [COT explainer](https://swolecharts.com/learn/cot-report) | CME BTC/ETH/SOL/XRP/AVAX/SUI futures and options; TFF positioning (leveraged funds, asset managers) | COT is free (weekly, CFTC); CME DataMine not priced here | — | COT is public US-government data |
| **Farside Investors** | [farside.co.uk](https://parse.bot/marketplace/d1af202b-4969-4869-bcf2-d16d71525d36/farside-co-uk-api) | Daily US BTC/ETH/SOL ETF flows per fund | Free website | **No official API** (per a third-party reseller); web tables only | Terms of use **not found**; ask Farside before commercial redistribution |
| **SoSoValue** | [SoSoValue API docs](https://sosovalue-1.gitbook.io/sosovalue-api-doc) | Spot ETF daily flows, historical inflow charts, AUM | Launch offer: free for the first 1,000 applicants, described as "limited-time" ([Tiger news](https://www.itiger.com/news/2524323943)); current pricing unverified | API key (`x-soso-api-key`); has a rate-limit page ([ETF endpoint](https://sosovalue.gitbook.io/soso-value-api-doc/api-document/get-etf-historical-inflow-chart)) | Not verified |
| **BitcoinTreasuries.net** | [newsletter](https://newsletter.bitcointreasuries.net/p/upgraded-bitcoin-market-data-is-coming-to-bitcointreasuries-net) | Corporate and government BTC holdings | No public API or pricing found | — | Contact required |
| **Bitbo** | [bitbo.io/treasuries/api](https://bitbo.io/treasuries/api/) | Treasury holdings plus BTC metrics | Requires **Bitbo Pro++** subscription | API key | Not stated |
| Treasury alternatives | [CoinGecko treasuries API](https://www.coingecko.com/en/api/treasuries); [NewHedge](https://docs.newhedge.io/api/treasuries); [bitcoinminingstock.io](https://bitcoinminingstock.io/api); [Glassnode treasuries](https://docs.glassnode.com/basic-api/endpoints/treasuries) | Company and government holdings, history | CoinGecko Demo free (10k credits/mo, attribution), Basic $29/mo ([Aperiodic](https://aperiodic.io/compare/pricing)); bitcoinminingstock Basic $149/mo | Yes | CoinGecko Demo requires attribution |
| **Coinalyze** | [aperiodic.io/compare/pricing](https://aperiodic.io/compare/pricing) | Funding, OI, liquidations, long/short across venues | **Free** | 40 calls/min; intraday history rolls off after ~1,500–2,000 points | Free with credit to Coinalyze when used publicly |
| **Tardis.dev** | [aperiodic.io/compare/pricing](https://aperiodic.io/compare/pricing) | Tick-level historical derivatives (perps, options) | Academic $350/mo; Solo from $700/mo; up to $6,000/mo | Replay API on Pro and Business | Not stated |
| **CryptoQuant** | [CryptoQuant ELR](https://cryptoquant.com/asset/btc/chart/market-indicator/estimated-leverage-ratio) | ELR, exchange reserves, stablecoin exchange flows | Tiered, credit-metered; Basic = daily data, 30 days history ([Aperiodic](https://aperiodic.io/compare/pricing)) | Yes | Not stated |
| **Glassnode** | [Glassnode Studio](https://studio.glassnode.com/charts/derivatives.DvolOhlc?a=BTC&e=deribit) | Derivatives (DVOL, funding, OI), ETF flows, on-chain | Studio free; Advanced $49/mo (personal licence); API is a paid add-on to Professional | Paid add-on | Advanced = personal |
| **Hyblock Capital** | [aperiodic.io/compare/pricing](https://aperiodic.io/compare/pricing) | Liquidation heatmaps and levels | $69/mo (no API); API from $399/mo | Professional | Not stated |

### Inferences
- **Minimum viable commercial stack:** free exchange APIs and WebSockets (Binance, Bybit, OKX, Hyperliquid, Deribit), archived continuously in-house because of the 30-day caps; CoinGlass Standard ($299/mo) for cross-venue aggregates, liquidations and ETF flows with commercial rights; Deribit plus optionally Laevitas Enterprise for options; free CFTC COT; SEC EDGAR 8-K feeds for Strategy and treasury companies; CoinGecko treasuries API.
- Do **not** build a commercial product on Binance Vision archives, Farside scraping, or CoinGlass Hobbyist/Startup tiers without licences.

### Gaps
- The Aperiodic comparison (checked Sep–Dec 2026) is **published by a competing vendor** and is not independent. Verify each price on the vendor's own page before budgeting.
- The Amberdata–Kaiko relationship (the reported redirect) was not confirmed from a primary source.
- Velo's and Laevitas's commercial-use terms were not confirmed. Farside's site terms were not found. CME DataMine pricing was not researched.
- No DefiLlama API terms were reviewed, even though it is the cited stablecoin-supply source.
