# Macro, cross-asset and regulatory drivers of crypto prices (state as of 30 Dec 2026)

Evidence labels used throughout:
- **[PEER]** peer-reviewed journal article
- **[CB/IFI]** central bank or IMF/BIS research (staff report, working paper, bulletin or quarterly review; not peer-reviewed in a journal unless stated)
- **[WP]** academic working paper or preprint (SSRN/arXiv), or a thesis
- **[IND]** industry research (exchange, asset manager, data vendor)
- **[PRESS]** news reporting of an event or figure
- **[PRAC]** practitioner belief, commentary or blog
- **[OFFICIAL]** primary government or regulator source

Many 2026 figures below come from secondary sources. Where a figure could not be checked against a primary source, the bullet says so.

---

## 1. Monetary policy and liquidity (Fed decisions, real yields, global M2, net liquidity)

### Takeaway
The academic evidence on whether monetary policy moves BTC's direction is mixed. One NY Fed study finds BTC "orthogonal" to monetary news. Other papers find that tightening surprises lower BTC, or that the sign has flipped over time. Practitioners lean heavily on a "global M2 / liquidity leads BTC by roughly 6–16 weeks" heuristic. That rests mainly on level correlations of two trending series. The lag is unstable, and the relationship visibly broke from 2024 to 2026: global M2 hit records while BTC fell more than 50%. In 2026 the Fed was hiking (to 4.00–4.25% in Dec 2026), and BTC's correlation with real yields reportedly turned strongly positive. Treat liquidity as a slow regime feature, not a timing signal.

### Cited Findings
**Policy state as of Dec 2026**
- [OFFICIAL] The FOMC raised the fed funds target range by 25 bp to **4.00–4.25%** on 9 Dec 2026, by a 12-0 vote. The statement says inflation remains elevated and the hike "will help support a timely return of inflation to the Committee's 2 percent goal". It mentions only "maintaining ample reserves" on the balance sheet. — [Federal Reserve press release, 9 Dec 2026](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- [PRESS] Secondary sources say this was the second 2026 hike, with October held at 3.75–4.00%. The December median dot for 2027 was reportedly about 4.6%, and Chair Kevin Warsh reportedly did not submit a dot. None of this was verified on federalreserve.gov. — [Advisor Perspectives](https://www.advisorperspectives.com/dshort/updates/2026/12/09/feds-interest-rate-decision-december-9-2026); [economyfacts.us](https://economyfacts.us/releases/fomc/2026-12); [dca-calculator.com](https://dca-calculator.com/en/guides/fomc-december-2026-results)
- [PRESS] In March 2026 the Fed raised its 2026 PCE inflation projection to 2.7% during the Iran conflict oil shock, when Brent was above $110. — [Cointelegraph Magazine, 25 Mar 2026](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)
- [PRESS] In Oct 2026 the US 10-year nominal yield traded around 5.28–5.34%, and net interest reached about $1T in FY2026 (TFTC, citing Treasury and CBO data). — [TFTC, 15 Oct 2026](https://www.tftc.io/bitcoin-real-treasury-yield-correlation-record-fidelity)

**Academic evidence on policy shocks → BTC**
- [CB/IFI] Benigno & Rosa (NY Fed Staff Report 1052, Feb 2023) ran an intraday event study. They find Bitcoin "orthogonal to monetary and macroeconomic news", unlike other US asset classes, and call it a puzzle because discount-rate shocks should matter. — [NY Fed SR1052](https://www.newyorkfed.org/research/staff_reports/sr1052)
- [CB/IFI → PEER] Karau (Bundesbank DP 41/2021) used a high-frequency-identified weekly proxy VAR. **ECB** disinflationary tightening lowers BTC valuations. After **US** tightening, BTC demand *rises*, driven mainly by emerging markets, a "global digital cash" interpretation. A journal version appears as "Monetary policy and Bitcoin", *J. Int. Money & Finance* vol. 137 (2023). — [EconPapers DP](https://econpapers.repec.org/RePEc:zbw:bubdps:412021); [IDEAS JIMF listing](https://ideas.repec.org/a/eee/jimfin/v137y2023ics0261560623000815.html)
- [PEER] Pietrzak (*Annals of Finance*, 2023) used a time-varying VAR. Until 2013 BTC fell after disinflationary Fed shocks, behaving like an inflation hedge. After 2013 the reaction reversed, so the sign is regime-dependent. — [Springer](https://link.springer.com/article/10.1007/s10436-023-00432-3)
- [PEER] "Monetary policy shocks and Bitcoin prices" (*Research in Int'l Business & Finance* v62, 2022). Per a search-result summary, a 1 bp unexpected tightening in the 2-year Treasury yield on FOMC days is associated with a ~0.25% BTC drop on the meeting day and a larger cumulative effect over following days. The coefficient was not checked in the full text. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S027553192200099X); [IDEAS](https://ideas.repec.org/a/eee/riibaf/v62y2022ics027553192200099x.html)
- [IND, secondhand] Fidelity Digital Assets (reported 15 Oct 2026): the correlation between BTC and the **10-year real** Treasury yield is above **0.6, a record**, having been "historically near zero or negative". The window is not specified, and the report was not publicly linked at the time. TFTC interprets this as a fiscal-risk premium in which BTC rises with yields; that reading is TFTC's, not Fidelity's. — [TFTC](https://www.tftc.io/bitcoin-real-treasury-yield-correlation-record-fidelity); [Cryptonomist](https://en.cryptonomist.ch/2026/10/15/bitcoin-us-treasury-correlation/)

**Global M2 / liquidity and the "lag"**
- [PRAC/IND] Lyn Alden / Sam Callahan (Sept 2024) report a 0.94 correlation between BTC price and global liquidity (May 2013–Jul 2024). BTC moved in the same direction as global M2 in 83% of 12-month periods, versus 68.1% for gold. — cited in [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)
- [IND] BIT Knowledge Hub separates level correlation from change correlation:
  - The level correlation of 0.86–0.94 reflects shared trends.
  - The same-month *change* correlation is about **0.04**.
  - The lagged change correlation peaks at about **0.50 at 1 month** and **0.49 at 2 months**, a central estimate of about 2 months with a 1–3 month range.
  - Rolling 18-month windows show the lag **drifting** from 1–2 months in early 2024 to 2–3 months by late 2025.
  - Fixed-lag overlays ("shift M2 10 weeks", or about 50 days) are called fragile. — [BIT: Global M2 and Bitcoin: Why the Correlation Broke](https://www.bit.com/knowledge-hub/global-m2-decoupling)
- [IND] The same source dates the breakdown from roughly the January 2024 ETF launch:
  - From Jan 2024 to Sept 2025, indexed M2 went 104 → 144.9 while BTC went 102 → 85.
  - In Q4 2025, global M2 grew ~12% YoY while BTC fell ~12%.
  - Regression R² fell to ~0.59 by Feb 2026.
  - By Aug 2026 BTC was ~$62.8k, more than 50% below its high, while composite global M2 was near a record.
  - "Global M2" is a private composite (US, China, Eurozone, Japan, sometimes UK, converted to USD; e.g., CrossBorder Capital, BGeometrics), and different constructions give different lines. — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling)
- [WP] An arXiv forecasting preprint (Dec 2025) shifts global liquidity forward **12 weeks**, describing a roughly one-quarter transmission delay. This is a modelling choice, not a causal test. — [arXiv 2512.22326](https://arxiv.org/html/2512.22326)
- [PRAC] Other lag claims: Tailwind Macro, 13–15 weeks (level corr 0.94, change corr only 0.29); CrossBorder-based estimates, 11–13 weeks; a Coinbase index, ~110 days. — [Tailwind Macro](https://tailwindmacro.com/guide/global-m2-bitcoin); [Pierce & Pierce](https://pierce-pierce.ghost.io/macro-mechanics-5-global-m2-the-liquidity-lag/); [BlockPhi lead-lag record](https://www.blockphi.com/methodology/liquidity-lead-lag)
- [PRAC] Analysts quoted in March 2026 still name global liquidity as the dominant BTC driver, and describe BTC as reacting "more to financial tightening than to geopolitical stress". — [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)

**Common crypto factor**
- [CB/IFI] IMF WP/23/163: a single "crypto factor" explains about 80% of the variation in crypto prices. Its rising correlation with equities coincided with institutional entry. Implication: macro shocks hit BTC and altcoins together, and altcoins mostly carry higher beta to that factor. — [IMF WP 2023/163](https://imf.org/-/media/Files/Publications/WP/2023/English/wpiea2023163-print-pdf.ashx)

### Inferences
- The 2026 environment broke the simple "liquidity up → BTC up" model. Fed hikes, ~5.3% 10-year yields, oil shocks and ETF outflows pushed BTC down while global M2 hit records. A model should carry **price-of-money** features (real yields, 2-year yield surprises, dollar, credit spreads, oil), not just **quantity-of-money** features (M2, balance sheet).
- Use liquidity measures as slow regime or context features for a medium (weeks) horizon. Estimate any lag with rolling windows and expect it to drift. Do not hard-code a 10- or 12-week shift.
- The sign of the BTC–real-yield relationship flipped in 2026, according to Fidelity as reported. The model's macro sensitivities must be time-varying (rolling betas or regime-switching). A reason like "real yields rose → bearish" can be wrong in a fiscal-risk regime.
- "Net liquidity" = Fed total assets (FRED `WALCL`) − Treasury General Account (`WTREGEN`) − overnight reverse repo (`RRPONTSYD`) is a practitioner construct. No source found in this session tests it rigorously against BTC, so label it [PRAC] in product explanations.

### Gaps
- No peer-reviewed causal study of global M2 → BTC lead-lag was found. All lag numbers are industry or practitioner estimates.
- No primary study of Fed "net liquidity" (balance sheet − TGA − RRP) vs BTC was found. The FRED series IDs above come from prior knowledge and were not individually fetched this session.
- The Fed's 2026 balance-sheet actions (end of QT, reserve-management purchases) were not confirmed. The Dec 2026 statement only says "ample reserves".
- The Fed chair's identity (Warsh) comes only from secondary sources.
- The full text of the Fidelity real-yield report was not accessible.

---

## 2. Macro data releases (CPI, PCE, NFP, GDP, PMI): intraday BTC reaction to surprises

### Takeaway
Scheduled releases reliably raise BTC **volatility and volume** in the first hour. The evidence that they produce **predictable direction** is weak and conflicting. FOMC and CPI matter most. NFP, PCE, GDP and PMI have little crypto-specific published evidence. One study finds the initial FOMC move tends to reverse within about 4 hours. A product should treat release times as volatility events, and use the surprise sign (actual − consensus) only as a weak directional input.

### Cited Findings
- [PEER] Yang & Wang (*Finance Research Letters* v101, 2026), 41 scheduled FOMC statements: BTC mean absolute return rises from **0.66% to 1.25% in the first post-statement hour**. — [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1544612326006021); [IDEAS](https://ideas.repec.org/a/eee/finlet/v101y2026ics1544612326006021.html)
- [WP] Johansson & Vilhelmsson (SSRN 4478184), covering the high-inflation era: FOMC and CPI announcements have a large impact on BTC realized volatility and volume. The initial FOMC price move tends to **reverse over the following four hours**, unlike in equities. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4478184)
- [CB/IFI] Benigno & Rosa (NY Fed SR1052): BTC is orthogonal to macro news. According to a search-result summary, CPI was the only significant coefficient, and only at the 5% level. — [NY Fed SR1052](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1052.pdf?sc_lang=en)
- [WP] "Bitcoin Does Not Hedge Inflation" (arXiv 2301.10117), using Bloomberg-sourced announcement surprises: BTC announcement-window returns are centered around zero, with no strong announcement premium. — [arXiv](https://arxiv.org/pdf/2301.10117)
- [IND, secondhand] Block Scholes, as reported by FinanceFeeds: CPI surprises explained about **25% of BTC's first-hour return variation** in a sample starting in 2020. The original was not checked. — [FinanceFeeds](https://financefeeds.com/how-macro-events-move-crypto/)
- [WP, thesis] Kyiv School of Economics thesis (2026): volatility rises around CPI and FOMC. CPI produces a sharp one-day spike; the FOMC effect is more persistent. — [KSE thesis PDF](https://kse.ua/wp-content/uploads/2026/05/illia-nazaruk_268722_assignsubmission_file_nazaruk_final_thesis.pdf)

### Inferences
- **Short-horizon (hours) feature design:**
  - Flag pre-release windows (e.g., T−1h to T+4h) for CPI, FOMC statement and press conference, NFP and PCE.
  - Predict higher variance rather than direction.
  - Compute a standardized surprise, (actual − consensus) / historical σ.
  - Learn the sign with a time-varying coefficient, because the 2022–23 "hot CPI = BTC down" pattern may not hold in 2026's fiscal-risk regime.
- For FOMC events, model the 4-hour mean-reversion documented by Johansson & Vilhelmsson as a candidate feature.
- Altcoins likely react with higher beta through the common crypto factor (IMF WP/23/163, Q1). This is an inference, not directly measured for macro releases in these sources.

### Gaps
- No crypto-specific peer-reviewed estimates were found for NFP, PCE, GDP or PMI surprises separately. The NY Fed SR1052 PDF could not be parsed this session to extract per-release coefficients.
- The Block Scholes primary report was not located.
- No 2025–2026 study measures whether CPI sensitivity changed after spot ETFs launched.

---

## 3. Cross-asset correlations (Nasdaq/S&P 500, gold, DXY, yields, VIX), 2020–2026

### Takeaway
BTC–equity correlation went from about zero before 2020 to persistently positive after COVID, according to the IMF. In 2025–2026 it became highly unstable:
- The 30-day BTC–Nasdaq correlation reportedly swung from −0.68 to +0.74 within weeks in early 2026.
- The BTC–gold correlation went from about −0.88 (March 2026) to about +0.8 (Sept 2026) in secondary reports.
- Long-window (5-year) BTC–S&P correlation is only about 0.3 (Fidelity).

Short-window correlations are regime indicators, not stable parameters. DXY and VIX relationships were not well sourced in this session.

### Cited Findings
- [CB/IFI] IMF (Iyer, GFSN Jan 2022), covering 2017–2021:
  - BTC–S&P 500 correlation was about **0.01 in 2017–19**, then rose sharply after the pandemic, exceeding equities' correlation with gold, IG bonds or major currencies.
  - Spillovers from BTC volatility to the S&P 500 and MSCI EM rose by about **12–16 pp**.
  - BTC volatility explains about **1/6 of S&P 500 volatility** and about **1/10 of S&P 500 return variation** during the pandemic.
  - Spillovers intensify in stress episodes. — [IMF blog](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks); [IMF GFSN "Cryptic Connections"](https://www.imf.org/en/publications/global-financial-stability-notes/issues/2022/01/10/cryptic-connections-511776/index.md)
- [IND, secondhand] Kaiko (2026):
  - The 30-day BTC–SPX correlation "strengthened decisively" in positive territory from mid-March 2026, with BTC behaving as a macro risk asset.
  - In a later window (after June 2026), the S&P rose ~12.8% while BTC fell ~27.3%. Over that stretch Coinbase stock's correlation with BTC was ~0.76 and with the S&P 500 ~0.33. — [TokenPost/Kaiko](https://tokenpost.com/news/insights/22587); [TokenPost/Kaiko](https://www.tokenpost.com/news/insights/20321)
- [IND, secondhand] Fidelity (Jurrien Timmer, 2 Oct 2026): the **5-year** BTC–S&P 500 correlation is about **30%**, and the BTC–Treasuries correlation is about zero. — [MoneyCheck](https://moneycheck.com/bitcoin-shows-30-correlation-with-sp-500-fidelity-analysis-reveals-portfolio-diversification-potential)
- [PRAC] Reported 30-day BTC–S&P figures vary by source:
  - 0.74 on 5 Nov 2026 (a 2026 high), with a full-year figure of 0.47 — [DC Forecasts](https://www.dcforecasts.com/analysis/bitcoin-vs-stocks-sp500-correlation-2026-high/)
  - +0.74 (30-day) vs +0.28 (1-year), from a compilation citing Coin Metrics — [Spark](https://www.spark.money/tools/bitcoin-correlation-calculator)
- [PRAC, unverified] 30-day BTC–Nasdaq went from −0.68 (Feb 2026) to +0.74 (Mar 2026), and was reportedly 0.22 in Aug 2026. Another page claims 0.85–0.88 in Jul 2026. These conflict and come from low-quality aggregators. — [FinanceFeeds](https://financefeeds.com/gold-and-digital-asset-correlation/); [onedayadvisor](https://www.onedayadvisor.com/2025/01/bitcoin-nasdaq-correlation-correlation.html); [coinalertnews](https://coinalertnews.com/news/2026/09/01/bitcoin-gold-correlation-crosses)
- [PRAC, unverified] BTC–gold:
  - 30-day correlation of −0.88 in March 2026, a four-year low (attributed to CryptoQuant).
  - 30-day +0.8 on 1 Sept 2026, an all-time high.
  - 90-day BTC–Nasdaq-100 correlation fell to about 33% from above 60% (attributed to Grayscale).
  - The Sept figures come from a site at "coindesk.cc", which is **not** coindesk.com, so treat them as unverified. — [FinanceFeeds](https://financefeeds.com/gold-and-digital-asset-correlation/); [coindesk.cc](https://coindesk.cc/bitcoin-decouples-from-nasdaq-aligns-more-with-gold-109172.html)
- [PRESS] Episode divergence: gold rallied to records while BTC drifted lower in late 2025 and early 2026. In the week to 25 Mar 2026, gold fell 11%, its worst week since 1983, while BTC rose about 12% off its war low. — [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)
- [IND, secondhand] BTC vs 10-year real yields: a record >0.6 correlation in Oct 2026, previously ≤0 (see Q1). — [TFTC](https://www.tftc.io/bitcoin-real-treasury-yield-correlation-record-fidelity)

### Inferences
- Compute rolling correlations and betas (e.g., 30d/90d/1y) of BTC and each alt vs Nasdaq-100, S&P 500, gold, DXY, US 2y/10y nominal and real yields, and VIX. Feed both the **level** and the **change** of these correlations as regime features. Don't assume fixed signs.
- Equity futures, gold and FX trade when crypto-native news is quiet. Large equity, rates or gold moves during US hours are a plausible short-horizon lead for BTC in high-correlation regimes. This is an inference to backtest.
- The evidence supports a "risk-on/risk-off" regime classifier, e.g., VIX level plus BTC–SPX correlation sign. Sources here (Q4) show BTC selling off with equities in acute shocks even when its long-run correlation is low.

### Gaps
- No primary 2025–2026 data on BTC–DXY or BTC–VIX correlations was found. Compute these directly from data.
- Primary Kaiko, Coin Metrics and Grayscale reports were not accessed. The figures above are via secondary outlets.

---

## 4. Geopolitics and shocks (wars, tariffs, banking crises): measured crypto reactions

### Takeaway
In acute shocks BTC has mostly traded as a **high-beta risk asset on impact**, falling with equities. Examples:
- Oct 2025 tariff threat: about −10% in 30 minutes.
- April 2025 tariffs: low of about $74.5k.
- Feb 2026 Iran strikes: low of $63.2k.

Recoveries are often fast once the policy shock is reversed or paused. **Banking-system** stress (SVB 2023) is the main exception, where BTC rallied on "bank risk / rate-cut" expectations. **Leverage** amplifies the moves: the record ~$19B liquidation on 10–11 Oct 2025. Academic GPR-index evidence is mixed and leans "not a safe haven".

### Cited Findings
**10–11 Oct 2025: China tariff threat**
- [PRESS] China tightened rare-earth export controls on 9 Oct. Trump posted a 100% tariff threat at 4:50 pm ET on 10 Oct, after TradFi markets closed.
  - BTC fell about 10% within about 30 minutes, briefly below $105k. ETH and altcoins fell more, and TRUMP memecoin more than 60%.
  - Liquidations totalled **~$19B**, the largest on record, across ~1.6M traders, mostly on Hyperliquid, Bybit and Binance. Early tallies were about $9.55B.
  - Total crypto market cap fell more than 9% (about $125B shed).
  - Some large holders reportedly sold more than an hour before the post. — [The Block](https://www.theblock.co/post/374266); [The Block, mkt cap](https://www.theblock.co/post/374261/total-crypto-market-cap-tanks-over-9-following-trumps-latest-round-of-retaliatory-tariffs-on-china); [The Block, $125B](https://www.theblock.co/news/macro/2025-10-10-crypto-market-sells-off-trump-threatens-more-tariffs-china-374202); [Decrypt](https://decrypt.co/343941/bitcoin-ethereum-dogecoin-down-record-19-billion-crypto-liquidations); [Bloomberg Law](https://news.bloomberglaw.com/crypto/crypto-sees-more-than-3-billion-in-liquidations-in-past-hour); [Molly White](https://www.citationneeded.news/anatomy-of-a-crypto-meltdown/)

**April 2025: "Liberation Day" tariffs**
- [PRESS] BTC dipped below $75k on Mon 7 Apr 2025, with an intraday low of about $74.5–74.6k.
- [PRESS] After the 9 Apr 90-day tariff pause (10% baseline kept), BTC went from about $75k to $83k and was up more than 6% within 24 hours, around $81.6k on 10 Apr. — [Decrypt](https://decrypt.co/313614?amp=1); [Nairametrics](https://nairametrics.com/2025/04/07/bitcoin-dips-below-75k-amid-trade-war-turmoil); [The Block](https://www.theblock.co/news/markets/2025-04-09-crypto-reel-china-europe-tariff-us-350257); [CoinMarketCap](https://coinmarketcap.com/academy/article/bitcoin-soars-to-dollar82k-as-trump-halts-tariffs-for-90-days-on-most-nations); [Fortune](https://fortune.com/crypto/2025/04/09/crypto-prices-rise-trump-tariff-pause-announcement)

**March 2023: US banking crisis (SVB)**
- [PRESS] BTC hit its lowest level since mid-January on 10 Mar 2023, the day SVB failed, and held the ~$20k level on 11 Mar.
- [PRESS] By 13 Mar BTC was back above $23k, and total crypto market cap was back above $1T, up about 14% day over day.
- [PRESS] USDC depegged to about **$0.87–0.88** after Circle disclosed $3.3B of its ~$40B reserves at SVB, then repegged.
- [PRESS] Outlets later called BTC a "clear winner" of the banking crisis. — [The Block](https://www.theblock.co/news/markets/2023-03-13-bitcoin-hurtles-back-above-23000-as-crypto-prices-buoyed-amid-us-banking-woes-219217); [The Block](https://www.theblock.co/news/business/2023-03-11-silvergate-grayscale-and-usdc-depeg-three-big-stories-this-past-week-219031); [TechCrunch](https://techcrunch.com/2023/03/13/bitcoin-rallies-18-percent-in-wake-of-svb-crisis/amp); [Yahoo/CoinDesk](https://news.yahoo.com/bitcoin-clear-winner-u-banking-152621627.html)

**Feb–Mar 2026: US/Israel–Iran war**
- [PRESS] After the first strikes on 28 Feb 2026, BTC fell to **$63,176**, then rose about 12% to $71,012 by 25 Mar.
- [PRESS] Brent went above $110. Gold had its worst week since 1983 (−11%).
- [PRESS] Analysts said BTC "sells off with equities during shocks" and was already down more than 40% from its October 2025 highs before the war. — [Cointelegraph Magazine](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)

**Academic and industry views on geopolitical risk (GPR)**
- [PEER, via review] Aysan et al. (2019): rises in the Caldara–Iacoviello GPR index have a significant negative effect on BTC returns and a positive effect on volatility.
- [PEER, via review] Bouri et al. (2022): BTC price jumps depend on GPR jumps (hedge-like).
- [PEER, via review] Mamun et al. (2020): BTC is not a gold-like safe haven.
- [PEER, via review] COVID-19 studies (McGee 2020; Chemkha et al. 2021): BTC failed as a safe haven.
- [PEER, via review] Khalfaoui et al. (2023): BTC's response to the Russia–Ukraine war depends on conflict-related attention. — [Aston review "Cryptocurrency dynamics during global crises"](https://publications.aston.ac.uk/id/eprint/47939/1/Cryptocurrency_dynamics_during_global_crises.pdf); [arXiv 2409.17057](https://arxiv.org/html/2409.17057v1)
- [IND] WisdomTree (2024): BTC and the GPR index are uncorrelated over the long term, and BTC "is not a hedge against geopolitical events". — [WisdomTree](https://www.wisdomtree.com/es/insights/blog/is-bitcoin-a-safe-haven-asset-in-a-geopolitically-uncertain-world)

### Inferences
- **News-module requirements**:
  - Classify shock type: trade/tariff, military, banking/financial-stability, sanctions, or energy.
  - Record the release time relative to TradFi market hours. Weekend and after-hours shocks hit crypto first and hardest, because crypto is the only open liquid market.
  - Join shock events to a real-time **leverage/liquidation state** (open interest, funding rates), since leverage scaled the Oct 2025 move.
- Shock *reversals* (tariff pauses, ceasefires) have produced rapid rebounds in 2025–2026. The news module should track follow-up and de-escalation headlines, not just the initial event.
- Banking-system stress is a distinct class: BTC rose in 2023, while stablecoin depeg risk spiked. Model stablecoin peg deviations separately.
- The Caldara–Iacoviello GPR index (daily, newspaper-count based) is a quantifiable geopolitical feature. Its sign is unstable per the literature.

### Gaps
- There is no systematic intraday event study of 2025–2026 tariff or war headlines on BTC and altcoins. The figures above are press-reported prices, not abnormal returns.
- The June 2025 Israel–Iran strikes and the Feb 2022 Russia invasion reactions were not retrieved this session.
- No primary data was found on the alleged pre-announcement selling before the 10 Oct 2025 post.

---

## 5. Regulation and policy as of Dec 2026: status, price impact, upcoming calendar

### Takeaway
The evidence on price impact comes mostly from the BIS (2018). News about **legal status** (bans, securities-law treatment) and about **access to regulated finance or AML** moves prices most. Generic warnings barely move them.

Status at end-2026:
- **United States.** The **GENIUS Act** (stablecoins) is law and takes effect **18 Jan 2027**, with OCC and FDIC final rules done and the Fed rule pending. The **CLARITY Act** failed Senate cloture 49–50 on 15 Sept 2026 and dies with the 119th Congress. The SEC/CFTC issued a joint token taxonomy (Mar 2026) and the SEC proposed "Regulation Crypto Assets" (Aug 2026). The **Strategic Bitcoin Reserve** exists by executive order with no purchases reported.
- **EU.** The **MiCA** transition ended on 1 Jul 2026.
- **UK.** The FCA authorisation gateway opened on 30 Sept 2026, and the regime goes live in Oct 2027.
- **Asia.** Hong Kong licensed its first stablecoins, and Japan moved crypto under the FIEA (Cabinet approval in Apr 2026). China's ban is unchanged.

### Cited Findings
**Price impact of regulatory news**
- [CB/IFI] Auer & Claessens (*BIS Quarterly Review*, Sept 2018):
  - News on **legal status** has the largest effects. Bans and securities-law treatment are most adverse, followed by AML/CFT and limits on links to regulated finance.
  - News of tailored legal frameworks is followed by gains.
  - Generic warnings have little discernible effect.
  - Example: the SEC's March 2017 BTC ETF rejection was followed by a **−16% BTC move within 5 minutes**. Japan FSA orders to six exchanges (June 2018) depressed prices over several hours. — [BIS QR](https://www.bis.org/publ/qtrpdf/r_qt1809f.htm); [VoxEU](https://cepr.org/voxeu/columns/regulating-cryptocurrencies-assessing-market-reactions); [CESifo WP 8228 update](https://www.cesifo.org/DocDL/cesifo1_wp8228.pdf)
- [PRESS] Decrypt's 2026 policy review reports **no price moves tied to the 2026 policy events**. No measured reaction to the 15 Sept 2026 CLARITY cloture failure was found. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)

**US legislation**
- [PRESS] **CLARITY Act** (market structure):
  - Senate Banking advanced it 15–9 in May 2026; it was placed on the calendar on 1 Jun 2026.
  - Cloture failed **49–50 on 15 Sept 2026**: all Democrats present plus Collins, Hawley and Moran voted no.
  - The sticking points were an ethics/divestment clause covering the President's family crypto businesses, stablecoin rewards (bank deposit-flight concerns) and developer protections.
  - The bill expires with the 119th Congress and must be reintroduced in Jan 2027. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change); [DeFi Rate](https://defirate.com/odds/clarity-act/)
- [PRESS] **GENIUS Act** (stablecoins):
  - Signed July 2025; **effective 18 Jan 2027**.
  - The OCC finalized issuer rules in Oct 2026.
  - The FDIC final rule of 10 Dec 2026 requires 2-business-day redemption and confirms no pass-through deposit insurance.
  - The Fed's backing rule was proposed but not final, and Treasury proposed AML/freeze-capability rules.
  - Open question: how far the interest ban extends to affiliates. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)
- [PRESS] Tax: House Ways & Means approved a crypto tax bill 38–5 in Sept 2026, including a de minimis exemption for network fees of $10 or less. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)
- [PRESS, verify] 2026 midterms: Decrypt cites an AP count (23 Dec 2026) of Democrats 56 Senate seats and 260 House seats. These figures are unusually large and should be verified. Crypto PACs spent about $176M, about $150.8M of it from Fairshake. Sen. Warren is expected to chair Senate Banking from Jan 2027. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)

**US agencies**
- [OFFICIAL/PRESS] SEC:
  - **17 Mar 2026:** SEC–CFTC joint interpretive release with a token taxonomy: digital commodities, collectibles, tools, payment stablecoins and digital securities. Secondary sources say BTC and ETH are classed as non-security digital commodities.
  - **18 Aug 2026:** SEC proposed **"Regulation Crypto Assets"**, an offering regime with a conditional investment-contract safe harbor. Reported fundraising-exemption sizes (~$75M per 12 months) are secondary and unverified.
  - The proposal is not finalized. — [SEC press release 2026-76](https://www.sec.gov/newsroom/press-releases/2026-76-sec-proposes-new-regulation-crypto-assets); [Baker Donelson](https://www.bakerdonelson.com/a-potential-turning-point-in-crypto-regulation-seccftc-joint-interpretation-caps-a-decade-of-shifting-sec-policy); [Government Enforcement Report](https://www.governmentenforcementreport.com/2026/08/sec-proposes-regulation-crypto-assets-a-new-offering-regime-for-token-issuers/)
- [PRESS] Within 48 hours of the CLARITY failure, the SEC unveiled an "innovation exemption" for on-chain trading of tokenized US stocks. The CFTC issued no-action relief for wallet apps and sent a broader crypto rulemaking to the White House.
- [PRESS] On 20 Dec 2026 the Senate confirmed SEC commissioners Levine (R) and Johnson (D), giving a 3–1 Republican majority, and CFTC commissioners Anonick (R) and Rowland (D) alongside Chair Michael Selig. — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)
- [PRESS] **Strategic Bitcoin Reserve:**
  - Created by EO 14233 (Mar 2025) from forfeited BTC, with Treasury and Commerce directed to study budget-neutral acquisition. No funding source.
  - **No federal purchase reported as of 16 Nov 2026.**
  - H.R. 8957 (American Reserve Modernization Act: 20-year hold, study of acquisition) advanced in House Financial Services 28–21 on 16 Sept 2026 and has not passed Congress.
  - Holdings estimates conflict: ~198k BTC vs ~328k BTC. — [The Block Learn](https://www.theblock.co/learn/407371/what-is-the-u-s-strategic-bitcoin-reserve); [Wikipedia](https://en.wikipedia.org/wiki/U.S._Strategic_Bitcoin_Reserve); [Coinpedia](https://coinpedia.org/research-report/u-s-strategic-bitcoin-reserve-why-328372-btc-isnt-the-full-story/amp/); [Crypto Impact Hub](https://cryptoimpacthub.com/strategic-bitcoin-reserve-reality-check-2026/)

**EU, UK and Asia**
- [PRAC/compliance blogs] **EU MiCA:** grandfathered CASPs could operate only until **1 Jul 2026**, and ESMA said there would be no extension. The Netherlands, Latvia, Hungary, Slovenia and Finland ended transition early. — [Anvesan](https://www.anvesan.org/blog/mica-transitional-period); [Verifyo](https://verifyo.com/insights/mica-transitional-period-end); [Sumsub](https://sumsub.com/blog/crypto-regulations-in-the-european-union-markets-in-crypto-assets-mica/)
- [PRAC] **UK FCA:** the authorisation gateway opened on 30 Sept 2026 (PS26/18 / CP26/13), and the perimeter goes live on **25 Oct 2027**. A reported window closing on 28 Feb 2027 is uncorroborated. — [The Industry Spread](https://theindustryspread.com/mica-july-1-cliff-uk-cp26-13-clarity-act-divergence/); [crypto.news](https://crypto.news/regulation-squeeze-mica-deadline-clarity-act-and-uk-jp-hardening/)
- [PRAC, single source] **Japan:** the Cabinet approved a bill on **10 Apr 2026** reclassifying crypto as financial instruments under the FIEA. The effective date is unknown. Another source mentions a ~20% tax secured. — [crypto.news](https://crypto.news/regulation-squeeze-mica-deadline-clarity-act-and-uk-jp-hardening/); [Atlabyte](https://atlabyte.com/en/news/asia-reached-a-new-level-of-crypto-regulation-in-2026-hong-kong-issued-first-stablecoin-licenses-japan-secu)
- [PRAC] **Hong Kong:**
  - The Stablecoins Ordinance has been in force since 1 Aug 2025.
  - The HKMA granted its first two issuer licences on **10 Apr 2026** (HSBC, Anchorpoint) out of 36 applicants.
  - LegCo passed crypto tax incentives for funds and family offices in Dec 2026.
  - A bill licensing dealers and custodians was reportedly set for first reading on 2 Dec 2026 (unconfirmed).
- [PRAC] **Singapore:** MAS consulted until 16 Oct 2026 on putting the stablecoin framework into the PSA. A tracker's "in force 1 Jul 2026" date conflicts with this.
- [PRAC] **South Korea:** a draft Digital Asset Act covering ICOs and won-stablecoins was unveiled on about 24 Nov 2026. Phase 2 is reportedly planned for 2027.
- [PRAC] **China:** the 2021 PBOC trading and mining ban is unchanged. — [Bitkub](https://www.bitkub.com/en/blog/asia-crypto-regulations-reach-new-maturity-in-2026-5Nra03BtBRLFPdKOuQqm6B); [Stablecoin Insider](https://stablecoininsider.org/apac-stablecoin-regulation/); [Coinstori](https://coinstori.com/knowledge/crypto-regulation-2027/)

**Known upcoming calendar (as of 30 Dec 2026)**

| Date | Event | Source |
|---|---|---|
| ~3 Jan 2027 | 120th Congress convenes. CLARITY must be reintroduced. Warren expected to chair Senate Banking. | [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change) |
| 18 Jan 2027 | GENIUS Act effective date | [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change) |
| TBD 2027 | Fed GENIUS backing rule (final); Treasury AML/freeze rule (final); SEC Regulation Crypto Assets (final); CFTC crypto rulemaking (at White House) | [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change); [SEC](https://www.sec.gov/newsroom/press-releases/2026-76-sec-proposes-new-regulation-crypto-assets) |
| TBD | H.R. 8957 (SBR) House floor action | [Crypto Impact Hub](https://cryptoimpacthub.com/strategic-bitcoin-reserve-reality-check-2026/) |
| 28 Feb 2027 (unverified) | UK FCA application window reportedly closes | [crypto.news](https://crypto.news/regulation-squeeze-mica-deadline-clarity-act-and-uk-jp-hardening/) |
| 26 Apr 2027 | Roman Storm (Tornado Cash) retrial | [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change) |
| 25 Oct 2027 | UK crypto regime perimeter goes live | [The Industry Spread](https://theindustryspread.com/mica-july-1-cliff-uk-cp26-13-clarity-act-divergence/) |
| 2027 | South Korea Digital Asset Act phase 2 / stablecoin FX framework (reported) | [Bitkub](https://www.bitkub.com/en/blog/asia-crypto-regulations-reach-new-maturity-in-2026-5Nra03BtBRLFPdKOuQqm6B) |
| 2027 FOMC | 26–27 Jan; 16–17 Mar*; 27–28 Apr; 8–9 Jun*; 27–28 Jul; 14–15 Sep*; 26–27 Oct; 16–17 Nov* (*SEP) | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |

The 2027 FOMC dates are taken as listed on the official calendar page and are tentative until confirmed at the preceding meeting. The page lists no December 2027 meeting; a 26–27 Oct meeting labelled "Monetary Policy Strategy Meeting" appears in its place.

### Inferences
- Design a regulatory-news taxonomy that mirrors the BIS categories:
  - legal status: ban or securities classification vs. a tailored framework
  - AML/CFT
  - access to banking and regulated finance (ETFs, custody, bank charters, stablecoin licensing)
  - generic warnings, which get low weight
- Score each item by jurisdiction weight and binding status (proposal < final rule < law in force).
- Token-specific classification news (e.g., an asset named as a "digital commodity" vs a "security") should map to **coin-level** predictions. Macro news maps to market-level predictions.
- The calendar above gives scheduled event-risk dates. Unscheduled agency actions (no-action letters, exemptions, enforcement) need real-time news ingestion. SEC, CFTC, FCA, ESMA and HKMA press-release feeds are natural primary sources.

### Gaps
- No measured price reactions were found for 2025–2026 regulatory events (GENIUS signing, CLARITY cloture failure, Mar 2026 token taxonomy, MiCA cliff).
- The status of SEC generic ETF listing standards and altcoin ETF approvals in 2025–2026 was not retrieved.
- Japan FIEA effective date, Singapore final rule date and Korea bill dates come from single secondary sources.
- The midterm seat counts look anomalous and need primary verification.
- The 2026 Republican-to-Democrat shift in Congress and its effect on CLARITY reintroduction is inference, not sourced fact.

---

## 6. Bitcoin halving / four-year cycle thesis: evidence and the 2024–2026 cycle

### Takeaway
The **timing** pattern held in cycle 4. The peak came about 534 days after the 20 Apr 2024 halving (6 Oct 2025, about $126k), close to the 525 and 549 days of the prior two cycles, followed by a 2026 bear market. The **magnitude** compressed: about +100% from halving to peak, the smallest on record. The evidence for the halving as the *cause* is weak. The issuance cut is now tiny relative to ETF flows, and macro and liquidity explain much of the cycle. With only four observations, the thesis cannot be statistically confirmed or rejected. It is practitioner belief, not established finding.

### Cited Findings
- [IND] Halving → peak history:

| Cycle | Halving | Peak | Days from halving | Bear drawdown |
|---|---|---|---|---|
| 1 | 28 Nov 2012 | 30 Nov 2013 ($1,127) | 368 | −83% |
| 2 | 9 Jul 2016 | 16 Dec 2017 ($19,665) | 525 | −84% |
| 3 | 11 May 2020 | 10 Nov 2021 ($69,044) | 549 | −77% |
| 4 | 20 Apr 2024 | 6 Oct 2025 ($126,296) | ~534 | −47% by mid-2026 (ongoing) |

  - Prior bear markets lasted 385 days (2018) and 381 days (2022).
  - The source projects a bottom window of Oct 2026–Jan 2027.
  - The next halving is around Apr 2028. — [BIT Knowledge Hub](https://www.bit.com/knowledge-hub/bitcoin-cycle)
- [IND] Supply argument against the thesis:
  - The 2012 halving cut issuance by about 3,600 BTC/day; 2024's cut about **450 BTC/day (~$28M)**.
  - Daily ETF inflows often exceed twice daily mining output.
  - Bitwise's Matt Hougan reportedly says cycle forces "are weaker" and macro matters more.
  - James Check reportedly argues adoption, not the halving, drives the cycle.
  - CryptoQuant's Ki Young Ju reportedly called cycle theory "dead". — [BIT Knowledge Hub](https://www.bit.com/knowledge-hub/bitcoin-cycle)
- [PRAC] Sources disagree on whether the cycle "held" (intact but smaller vs. weakened). One notes four cycles are too few to confirm or reject. — [Caleb & Brown](https://calebandbrown.com/blog/is-bitcoins-four-year-cycle-broken/); [Spark](https://www.spark.money/research/bitcoin-four-year-cycle-dead); [Benjamin Cowen, Oct 2026](https://benjamincowen.com/reports/bitcoin-and-the-cycle-clock-october-2026)
- [PRESS/IND] 2026 price path (from different sources at different dates):
  - ~$74k in Feb 2026 — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling)
  - $63,176 low after 28 Feb strikes — [Cointelegraph](https://cointelegraph.com/magazine/bitcoin-iran-war-behaves-like-risk-asset)
  - ~$62.8k in Aug 2026 — [BIT](https://www.bit.com/knowledge-hub/global-m2-decoupling)
  - About 63% below the $126,198 ATH as of 19 Dec 2026, per a BIT page summarized in search results — [BIT bear market page](https://www.bit.com/insights/knowledge-hub/bitcoin-cycles)
  - A late-Dec 2026 page ticker shows BTC ~$48.5–48.7k (undated ticker, not tied to an event) — [Decrypt](https://decrypt.co/384816/the-year-in-crypto-policy-2026-clarity-act-stalls-as-washington-braces-for-change)
  - If the ~$48k figure holds, the 2026 drawdown is about −61%, deeper than the "shallower bear" narrative from mid-2026. This is an inference from the above.
- [PRAC] Cited cycle-bottom heuristic: prior bottoms formed with MVRV between 0.8 and 1.0. — [BIT Knowledge Hub](https://www.bit.com/knowledge-hub/bitcoin-cycle)

### Inferences
- Encode the cycle as context features rather than a deterministic driver: days since halving, drawdown from ATH, days since ATH, MVRV. Let the model learn its weight. Do not present "halving cycle says X" as a solid reason on its own.
- The 2026 bear market coincided with Fed hikes, rising real yields, ETF outflows (>$3B in Jan 2026, per BIT) and corporate-treasury unwinds. Many cycle "confirmations" are confounded with macro.

### Gaps
- No peer-reviewed study testing the halving effect out-of-sample was retrieved.
- The exact Dec 2026 BTC price and 2026 cycle low need confirmation from a price API.

---

## 7. Data sources for macro, cross-asset and calendar inputs (URLs, coverage, cost, limits, licensing as of 2026)

### Takeaway
A free core stack is feasible:
- **FRED** for rates, real yields, the dollar index, VIX and Fed balance-sheet series.
- **Fed, BLS and BEA** official calendars for release times.

Consensus forecasts, which are needed to compute *surprises*, require a paid calendar API: Trading Economics, a Finnhub premium plan, or FMP. Real-time cross-asset prices need a paid market-data plan. Most low-cost plans are **personal-use only**, so a commercial product needs commercial licences. FedWatch probabilities are available from CME for about $25/month (end-of-day).

### Cited Findings
- [OFFICIAL] **FRED API** (St. Louis Fed), https://fred.stlouisfed.org/docs/api/fred/
  - Free with an API key.
  - Rate limit is about **120 requests/min per key**, returning HTTP 429 when exceeded. The official error page only says rate limiting exists; the number is from third-party docs.
  - Terms of use:
    - Apps must display "This product uses the FRED® API but is not endorsed or certified by the Federal Reserve Bank of St. Louis".
    - Apps must not replicate the FRED experience.
    - **Third-party copyrighted series cannot be used beyond personal use without the owner's permission**, which FRED cannot grant. This likely affects equity index series.
  - Useful series (IDs from prior knowledge): WALCL, WTREGEN, RRPONTSYD (net liquidity); DFII10 (10y real); DGS2, DGS10; DTWEXBGS (broad dollar); VIXCLS; M2SL. — [FRED Terms](https://fred.stlouisfed.org/docs/api/terms_of_use.html); [FRED errors](https://fred.stlouisfed.org/docs/api/fred/v2/errors.html); [apis.io FRED rate limits](https://apis.io/rate-limits/fred/fred-rate-limits/)
- [OFFICIAL] **Fed FOMC calendar**: 2026 and 2027 meeting dates, with SEP meetings marked. — [federalreserve.gov](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- [OFFICIAL] **BLS Public Data API**, https://www.bls.gov/developers/
  - v1 is open with no registration; v2 requires a (free) registration and offers more data, calculations and series metadata.
  - Daily limits are not stated on the landing page.
  - The CPI and NFP release schedule is at https://www.bls.gov/schedule/news_release/ and the BEA (GDP, PCE) schedule at https://www.bea.gov/news/schedule. Neither URL was fetched this session. — [BLS developers](https://www.bls.gov/developers/)
- [IND] **Trading Economics API**, https://tradingeconomics.com/api/pricing.aspx
  - Covers indicators, an economic **calendar with consensus/forecast**, and markets.
  - The trial is limited to 100 requests and 100k data points; the trial fee is non-refundable and auto-renews.
  - Paid plan prices were not visible on the page.
  - No refunds for unused days.
  - Commercial terms were not shown. — [Trading Economics pricing](https://tradingeconomics.com/api/pricing.aspx)
- [IND] **Finnhub**, https://finnhub.io/pricing
  - Free tier: 60 calls/min.
  - The **economic calendar endpoint is reportedly "Premium Access Required"** (third-party report).
  - All-in-One plan reported at **$3,500/month billed annually** (third-party, conflicting with another ~$50 "Starter" listing).
  - Free key reportedly for personal, non-commercial use. — [Finnhub pricing](https://finnhub.io/pricing); [financecalendar.com](https://www.financecalendar.com/?p=2927); [ROIC.ai comparison](https://www.roic.ai/blog/finnhub-alternative-roic-ai-vs-finnhub-api)
- [IND] **Financial Modeling Prep**, https://site.financialmodelingprep.com/pricing-plans
  - Basic (free): 250 calls/day.
  - Starter: $29/month, 300 calls/min.
  - Premium: $69/month, 750 calls/min.
  - Ultimate: $139/month, 3,000 calls/min.
  - These are personal-use plans; separate **commercial** pricing exists (`?planType=commercial`).
  - Which tier includes the economic calendar is unconfirmed. — [FMP pricing (md)](https://site.financialmodelingprep.com/api/pricing-md); [FMP commercial](https://site.financialmodelingprep.com/pricing-plans?planType=commercial)
- [IND] **Alpha Vantage**, https://www.alphavantage.co/premium/
  - Free: **25 requests/day**.
  - Premium: $49.99/mo (75 req/min), $99.99 (150), $149.99 (300), $199.99 (600), $249.99 (1,200). No daily cap on premium.
  - A second, unlabelled price column ($499–$2,499/mo) also appears.
  - Realtime and delayed US market data is personal-use and requires a separate entitlement. — [Alpha Vantage premium](https://www.alphavantage.co/premium/)
- [IND] **Massive (massive.com; formerly Polygon.io, rebrand per prior knowledge)**
  - "Stocks Advanced" costs $199/month and is **"Individual use only"**.
  - Business plans are on a separate page; annual billing saves 20%.
  - Crypto, forex and indices prices were not shown. — [Massive pricing](https://massive.com/pricing)
- [OFFICIAL/IND] **CME FedWatch API**
  - Official subscription; entry end-of-day tier about **$25/month**.
  - History back to 2015.
  - Forecasts refresh on business days at 01:45 UTC.
  - Requires an OAuth API ID via CME's self-service portal or Global Account Management.
  - CME's 2027 fee notice applies a +3.5% increase to Appendix-1 products; whether FedWatch is listed was not confirmed. — [CME FedWatch API](https://www.cmegroup.com/market-data/market-data-api/fedwatch-api.html); [CME 2027 fee notice](https://www.cmegroup.com/market-data/files/2027-market-data-fee-notice-august-10-2026.pdf)

### Inferences
- **Minimum viable macro feed**:
  - FRED (daily rates, real yields, dollar, VIX, Fed H.4.1 balance-sheet items)
  - Official FOMC, BLS and BEA calendars for event timestamps
  - One paid consensus calendar (Trading Economics or FMP) to compute surprises
  - CME FedWatch end-of-day for implied policy-path changes
  - A licensed equity/futures/gold/FX price feed (Massive business plan, Alpha Vantage premium or an FMP commercial plan) for cross-asset correlations
- Licensing is the main constraint for a commercial product. FRED third-party series, Alpha Vantage realtime data, Massive individual plans and Finnhub's free tier all restrict commercial or redistributed use. Budget for business licences.

### Gaps
- **Yahoo Finance, Investing.com, Forex Factory** were not researched this session. Practitioner understanding, unverified here: none offers an official public API, their terms restrict automated scraping and commercial reuse, and Forex Factory's unofficial weekly JSON calendar feed is widely used but has no published licence.
- Exact Trading Economics plan prices, Finnhub's current plan list, FMP's economic-calendar tier, Massive crypto/indices/business prices and BLS v2 daily limits could not be confirmed from the official pages fetched.
- **Investing.com** and **Forex Factory** licensing should be checked directly before any use.
