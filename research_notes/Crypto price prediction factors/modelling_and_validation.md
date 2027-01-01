# Modelling, Validation, Calibration and Explainability for Crypto Price-Direction Prediction

Research date: 30 Dec 2026. Evidence-strength tags used on every finding:
**[PR]** peer-reviewed journal/conference, **[WP]** working paper / arXiv preprint / thesis (not peer-reviewed), **[IND]** industry research or news, **[PRAC]** practitioner blog / vendor glossary (belief, not evidence), **[REG]** regulator or statute text, **[DOC]** official software documentation.
Where a figure came only from a search-result abstract/snippet and the full paper was not read, that is stated. Items dated before 2024 are marked "(older)".

---

## Q1. Which model families are used for crypto direction/return prediction, and what do they report?

### Takeaway
Every model family (linear, tree ensembles, RNN/LSTM, hybrids, Transformers, time-series foundation models, LLM agents) has been applied, but no family shows robust out-of-sample superiority over naive/persistence or buy-and-hold baselines once evaluation is chronological and costs are charged. Gradient-boosted trees and RNNs are the most consistently "better than random" for short-horizon classification; zero-shot foundation models and LLM trading agents have so far been weak or inconclusive in live/chronological tests.

### Cited Findings
**Systematic reviews**
- [PR] John, Binnewies & Stantic (Forecasting 6(3), Aug 2024) systematic review screened 2,323 records (Feb 2014 – 1 May 2024) down to 93 studies; families covered: statistical (ARIMA/ARIMAX, Granger, Bayesian regression), ML (Naive Bayes, logistic regression, SVM, random forest), DL (DNN, RNN, CNN, GRU, LSTM, ConvLSTM), hybrids (LSTM-GRU, CNN-GRU, ARIMA-CNN) and Transformers (mostly flagged as future work) — [MDPI Forecasting](https://www.mdpi.com/2571-9394/6/3/34)
- [PR] Same review: results are mixed — ARIMA was best for Ethereum in one study (61.17% accuracy), ARIMAX beat LSTM-RNN on MSE for Bitcoin; overall it favours hybrid DL but warns "a more complex model is not always the best method"; profitability testing is rare and it calls the gap between accuracy and real trading reliability "a critical gap" — [MDPI Forecasting](https://www.mdpi.com/2571-9394/6/3/34)
- [PR] Same review flags that many price models "have an element of lag" (they mostly echo the previous day's price) and that open code/data are scarce — [MDPI Forecasting](https://www.mdpi.com/2571-9394/6/3/34)
- [WP] A systematic mapping study of ML on blockchain data found 30 papers on crypto price prediction, 9 of which framed it as direction (classification) rather than price level — [arXiv 2403.17081](https://arxiv.org/pdf/2403.17081)
- [WP] Another 2024 review categorises 234 articles across ML, DL, deep RL and statistical methods (search-snippet only) — [Preprints.org 202406.1864](https://www.preprints.org/manuscript/202406.1864/v1)
- [WP] A 2024 DL review + implementation study states it is "not clear which models are suitable" given volatility (snippet) — [arXiv 2405.11431](https://arxiv.org/html/2405.11431v1)

**Classical ML / tree ensembles / RNNs**
- [PR] Jaquart, Dann & Weinhardt (J. Finance & Data Science, 2021): bitcoin direction at 1–60 min horizons; all models beat a random classifier; recurrent nets and gradient-boosting classifiers were best suited; accuracy tends to rise with horizon within that range (abstract/snippet; exact accuracies not retrieved) — [KIT repository](https://publikationen.bibliothek.kit.edu/1000150665)
- [PR] Jaquart, Köpke & Weinhardt (J. Finance & Data Science, Nov 2022), daily direction across many coins: average accuracy 52.9%–54.1%, rising to 57.5%–59.5% on the 10% most-confident predictions per class and day (from abstract via search snippet; DOAJ page returned HTTP 403 to fetch) — [DOAJ](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)
- [WP] SHAP + gradient-boosted trees (CatBoost with a direction-aware GMADL loss) on limit-order-book microstructure features; same feature families dominate for large-cap and long-tail coins and explanations are stable across assets — [arXiv 2602.00776](https://arxiv.org/html/2602.00776v1)

**Naive baselines**
- [PR conference / WP] Puoti, Pittorino & Roveri (AIMLSystems 2024; arXiv Feb 2025), LTC/BNB/BTC/ETH/XRP: "simpler models such as Naive models consistently outperform the more complex machine and deep learning ones"; univariate series "closely resemble Brownian noise" — [arXiv 2502.09079](https://arxiv.org/abs/2502.09079)
- [WP] Baquero (May 2026) survey of peer-reviewed BTC prediction literature: "no peer-reviewed study has shown robust superiority over the naive baseline across multiple market regimes"; daily predictability is real but does not extend to hourly or monthly horizons and "may not survive transaction costs"; stock-to-flow failed formal out-of-sample testing; Metcalfe valuations challenged as spurious (abstract only) — [arXiv 2606.00071](https://arxiv.org/abs/2606.00071)

**Time-series foundation models (TSFMs: Chronos, TimesFM, Moirai, TiRex, etc.)**
- [WP] Wołyniak & Ślepaczuk (2 Dec 2026): 45 frozen forecast streams from 7 model families, hourly BTC, 65,646 return intervals 2018–2025, one-minute-delayed execution, 10 bp per exposure change. Every family had higher 1-hour MAE than price persistence; all 7 annual-selected procedures lost net capital (−47.03% to −6.84%) vs buy-and-hold +918.57%; cash beat all of them; all simultaneous intervals vs controls include zero (abstract; the families include Chronos/Chronos-2/Moirai/TimesFM/TiRex per search snippet) — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)
- [WP] Rahimikia, Ni & Wang (v1 Nov 2025, v2 Nov 2026) on large-scale global daily excess returns: "Off-the-shelf TSFMs generally perform poorly"; finance-native pre-training improves long-window gross portfolio performance; TSFMs do not consistently beat strong benchmarks — [arXiv 2511.18578](https://arxiv.org/abs/2511.18578)
- [WP] A study of Chronos/TimesFM on daily excess returns reports zero-shot TSFMs underperform CatBoost/LightGBM ensembles (search snippet; appears to be this paper — verify) — [arXiv 2507.07296](https://arxiv.org/pdf/2507.07296)
- [PR] MDPI Forecasting 2025 study on crypto: fine-tuned Chronos did best for daily predictions; zero-shot TimeGPT/Chronos were tens of times faster than training DL models (search snippet) — [MDPI Forecasting 7(3) 48](https://www.mdpi.com/2571-9394/7/3/48)
- [WP thesis] Polimi thesis over BTC, ETH, ADA, DOGE, XMR, XRP: linear ridge and Chronos-2 were the strongest on average; compact Transformers were less stable (snippet) — [Polimi](https://www.politesi.polimi.it/handle/10589/253774)
- [PRAC] Blog test on 4-hour BTC bars (Oct–Dec 2024): a 200M-parameter TSFM lost to a 3-parameter ARIMA on error; TimesFM had the best Sharpe (4.11) but the author says it "might just be luck" on that slice — [blog](https://jeromeetienne.github.io/blog/2026-06-15-post-06-pretrained.html)
- [WP] FinCast proposes a finance-specific foundation model (results not reviewed here) — [arXiv 2508.19609](https://arxiv.org/pdf/2508.19609)

**LLM-based forecasting and agentic trading**
- [PR] CryptoTrade (Li et al., EMNLP 2024): multi-agent LLM (market analyst, news analyst, trader, reflection agent) on BTC/ETH/SOL using CoinMarketCap prices, Dune on-chain data and GNews news; beats Informer/PatchTST but only "comparable" to a MACD rule on return and Sharpe across bull/sideways/bear — [ACL Anthology](https://aclanthology.org/2024.emnlp-main.63/); [arXiv 2407.09546](https://arxiv.org/abs/2407.09546v1)
- [IND] Nof1 "Alpha Arena" Season 1 (ended 3 Nov 2025): six frontier LLMs each traded $10k of crypto perpetuals on Hyperliquid autonomously; Qwen 3 Max won (~+22%), GPT-5 ended ~ $3,733 — [GN Crypto](https://www.gncrypto.news/news/qwen-wins-alpha-arena-season-1-with-22-percent-returns/); four of six finished in loss — [Protos](https://protos.com/?p=108637); organisers acknowledged short context, no memory, and that one run cannot crown a "best" model — [BestHub](https://www.besthub.dev/articles/can-llms-trade-crypto-profitably-inside-the-alpha-arena-competition-ace3b75ceaa5); [CCN](https://www.ccn.com/news/crypto/can-ai-trading-bots-really-deliver-crypto-profits-this-competition-just-proved-it/)
- [WP] Crypto-specific sentiment model trained on BTC/crypto tweets with labels from price outcomes via triple-barrier labelling ("market-derived sentiment") — [arXiv 2502.14897](https://arxiv.org/html/2502.14897v2)

**Linear factor models (cross-section)**
- [PR] Liu, Tsyvinski & Wu (Journal of Finance 77(2), 2022): a three-factor model (crypto market, size, momentum) captures most of the cross-section of expected coin returns; of 25 stock-style factors, they group into size, momentum, volume, volatility — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177); [NBER w25882](https://www.nber.org/papers/w25882.pdf)
- [PR] Momentum works better among larger coins per LTW; another study finds it stronger in small coins (conflict) — [Alpha Architect summary](https://alphaarchitect.com/factors-investing-in-cryptocurrency/); [ANU](https://researchportalplus.anu.edu.au/en/publications/common-risk-factors-in-the-returns-on-cryptocurrencies/)

### Inferences
- A sensible baseline ladder for the product: naive/persistence and buy-and-hold → logistic regression on a small set of factors (momentum, size, volume, volatility) → gradient-boosted trees (LightGBM/XGBoost/CatBoost) with engineered chart/on-chain/derivatives/sentiment features. Deep nets, TSFMs and LLM agents should have to beat the tree baseline on the same chronological, cost-aware protocol before shipping.
- LLMs are better positioned as feature extractors (news → structured, timestamped events/sentiment scores) and explanation writers than as the decision model itself, given Alpha Arena and CryptoTrade results.
- Cross-sectional framing ("which coins will outperform others") has the strongest peer-reviewed footing (LTW factor model) relative to absolute direction calls.

### Gaps
- No large, multi-coin, multi-regime head-to-head of Chronos vs TimesFM vs Moirai vs LightGBM on crypto direction with costs was found.
- Exact accuracy numbers of Jaquart et al. (2021) minute-level study were not retrieved.
- No meta-analysis that pools crypto direction accuracies across studies (with effect sizes) was found.

---

## Q2. What accuracy / Sharpe / AUC is realistic out-of-sample, how inflated are published results, and is crypto becoming more efficient?

### Takeaway
Honest out-of-sample directional accuracy for daily crypto prediction clusters around 52–55%, reaching high-50s only on the most confident subset; high reported accuracies (70–90%+) are usually artefacts of leakage, lag, random splits or no costs. Market efficiency in BTC is time-varying rather than monotonically improving, with short horizons showing more predictability that is often consumed by transaction costs.

### Cited Findings
- [PR] Daily multi-coin direction: 52.9%–54.1% average accuracy; 57.5%–59.5% for the top-10% confidence predictions — [DOAJ, Jaquart et al. 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)
- [PR] Minute-level BTC: long-short strategy up to 39% monthly before costs, negative after costs due to short holding periods — [KIT, Jaquart et al. 2021](https://publikationen.bibliothek.kit.edu/1000150665)
- [WP] Hourly BTC 2018–2025: all model-driven procedures lost money net of 10 bp costs; no statistically distinguishable edge vs buy-and-hold or simple controls — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)
- [PR] Review finds high accuracy rates and "impressive error statistics" do not translate into positive results as often as implied — [MDPI Forecasting 2024](https://www.mdpi.com/2571-9394/6/3/34)
- [PR/WP] Kapoor & Narayanan: leakage is a widespread cause of irreproducible ML-based science; in their case study, once leakage was fixed complex ML no longer beat decades-old logistic regression (general, not crypto) — [arXiv 2207.07048](https://arxiv.org/pdf/2207.07048); [PMC (Patterns)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10499856/)
- [PR] Technical trading rules on BTC/LTC/ETH/XRP: many remain significant after data-snooping corrections, breakeven costs exceed typical crypto costs (abstract) — [Annals of OR, Springer](https://link.springer.com/article/10.1007/s10479-019-03357-1) (older, 2019/2021). Related work reports no out-of-sample predictability for Bitcoin while some remains in other coins (abstract-level; attribution between these two papers not fully verified) — [Hull repository](https://hull-repository.worktribe.com/OutputFile/2639834)
- [WP] Stricter Lucky-Factors / Superior Predictive Ability tests: only a short-term log moving-average ratio and a hashrate index show genuine in- and out-of-sample profitability — [Glasgow eprints](https://eprints.gla.ac.uk/302711/1/302711.pdf); a Glasgow thesis concludes much crypto technical-rule profitability may be data-snooping — [Glasgow thesis](https://theses.gla.ac.uk/82986/1/2021WeiMingzhePhD.pdf)
- [PR] Selecting the best of many backtests inflates Sharpe: the distribution of the maximum Sharpe across trials is not that of a randomly chosen trial — [Deflated Sharpe Ratio, SSRN 2460551](https://papers.ssrn.com/abstract=2460551)
- [PR/WP] Bailey et al. show that after only ~45 strategy variations, an in-sample Sharpe ≥1.0 is likely by chance even if the true SR is zero (from search summary of the Bailey/López de Prado series; exact source document not pinned) — [Significance 2021](https://academic.oup.com/jrssig/article/18/6/22/7038278); [eScholarship PBO](https://escholarship.org/content/qt2329p290/qt2329p290.pdf)
- [WP] Noda: BTC/ETH market efficiency varies over time (time-varying AR model) — [arXiv 1904.09403](https://www.arxiv.org/abs/1904.09403)
- [WP] Takaishi & Adachi: after 2013, as liquidity rose, BTC's Hurst exponent moved to ~0.5 (more efficient) — [arXiv 1902.09253](https://arxiv.org/pdf/1902.09253v1.pdf) (older)
- [PR] BTC alternates between efficiency and inefficiency more frequently and irregularly than earlier studies suggested; predictability is more prominent at short horizons/high frequency — [Springer 2022](https://link.springer.com/article/10.1007/s40822-022-00214-8)
- [WP] BTC tends toward efficiency, but information asymmetries and behavioural anomalies occasionally create exploitable inefficiencies — [arXiv 2504.18982](https://arxiv.org/html/2504.18982v1)
- [WP] Contrary view in the literature: some authors argue BTC becomes less efficient over time (snippet) — [arXiv 2208.07254](https://arxiv.org/pdf/2208.07254)
- [PR] Factor evidence that momentum (positive) and size/value (negative long-short) premia exist in crypto cross-section — [NBER w25882](https://www.nber.org/papers/w25882.pdf); [Cowles PDF](https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf)

### Inferences
- Product targets should be framed as "a few points above 50%, better on high-confidence subsets, net of costs", not "80% accurate". Any internal result above ~60% daily directional accuracy across all coins should trigger a leakage audit before celebration.
- Report AUC, Brier score and cost-adjusted, deflated Sharpe alongside hit-rate; hit-rate alone ignores payoff asymmetry and base rates (bull markets make "always up" look skilful).
- Because efficiency is time-varying, the product should expect edges to appear and disappear by regime, which argues for regime-aware evaluation and continuous live tracking (Q7).

### Gaps
- No source found giving a typical out-of-sample AUC range for crypto direction models.
- No crypto-specific audit quantifying what fraction of published accuracy claims are inflated by leakage (only general ML evidence and qualitative reviews).

---

## Q3. Problem framing: classification vs regression vs ranking, horizons, triple-barrier labels, costs

### Takeaway
Direction classification with a "flat/no-trade" band, cross-sectional ranking, and path-dependent triple-barrier labels are the most defensible framings; whatever the framing, labels must incorporate realistic costs and the horizon must be long enough for the predicted move to exceed costs (daily rather than minute-level, per current evidence).

### Cited Findings
- [PR] López de Prado, *Advances in Financial Machine Learning* (Wiley 2018): Chapter 3 covers the triple-barrier labelling method and meta-labelling (§3.6); Chapter 7 purged k-fold CV; Chapter 12 combinatorial purged CV — [Wiley TOC](https://catalogimages.wiley.com/images/db/pdf/9781119482086.toc.pdf) (older)
- [WP] Triple-barrier labels (profit-take, stop-loss, time-out) are path-dependent and are used to derive crypto sentiment labels from subsequent price outcomes — [arXiv 2502.14897](https://arxiv.org/html/2502.14897v2)
- [PR] Systematic mapping study: 9 of 30 crypto price papers framed the task as direction rather than price level — [arXiv 2403.17081](https://arxiv.org/pdf/2403.17081)
- [PR] Cross-sectional framing: market/size/momentum factors explain most of the cross-section of coin returns — [RePEc, Liu-Tsyvinski-Wu JF 2022](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:2:p:1133-1177)
- [PR] Horizon: at 1–60 min, accuracy rises with horizon; gains are erased by costs at very short holding periods — [KIT, Jaquart et al. 2021](https://publikationen.bibliothek.kit.edu/1000150665)
- [WP] Daily predictability is real but not hourly/monthly — [arXiv 2606.00071](https://arxiv.org/abs/2606.00071)
- [WP] Cost modelling example: execution at one-minute-delayed opens and 10 bp per unit exposure change — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)
- [WP] Decision layer with abstention (no-trade) and adaptive thresholds is part of a rigorous protocol — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)
- [PR] Confidence-filtering raises accuracy (top-10% confidence subset: 57.5–59.5% vs ~53% overall), supporting an abstain/"no-call" option — [DOAJ, Jaquart et al. 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)

### Inferences
- Recommended framing for the product: (a) per-coin 3-class label {up, flat, down} where "flat" = |forward return| below a cost-plus-volatility threshold, or triple-barrier labels scaled by recent volatility; (b) a cross-sectional ranking score ("top-decile vs bottom-decile expected relative performance") for the "which coin" question; (c) explicit abstention when calibrated probability is near 0.5.
- Horizons: short = 1–3 days, medium = 1–4 weeks; sub-hour horizons are unlikely to survive costs for a consumer product.
- Meta-labelling (a second model that decides whether to act on a primary signal and how confident to be) maps naturally onto "confidence level" UX.

### Gaps
- No crypto-specific study comparing classification vs regression vs ranking framings head-to-head on identical data was found.
- No authoritative source on typical retail all-in costs (fees + spread + slippage + funding) per exchange tier was gathered here.

---

## Q4. Validation pitfalls and correct methods

### Takeaway
The main failure modes are look-ahead/leakage (including LLM training-data leakage and news timestamp errors), survivorship bias (dead/delisted coins), multiple testing/backtest overfitting, and regime non-stationarity. The accepted remedies are point-in-time data, walk-forward evaluation, purged and embargoed (combinatorial) cross-validation, naive baselines, Diebold-Mariano tests, and Deflated Sharpe / PBO.

### Cited Findings
**Leakage / look-ahead**
- [PR] Leakage = spurious relationship between inputs and target arising from data collection, sampling or pre-processing; random splits and pre-split normalisation leak future information in time series — [arXiv 2207.07048](https://arxiv.org/pdf/2207.07048)
- [WP] LLM look-ahead bias: an LLM scoring news inside its training window may "know" what happened next; Glasserman & Lin also find a "distraction effect" from general company knowledge and mitigate by anonymising entity names; in their sample distraction hurt more than look-ahead — [arXiv 2309.17322](https://arxiv.org/abs/2309.17322)
- [WP] Mitigation by evaluating only after the LLM's training cutoff (GPT headline study) — [arXiv 2304.07619](https://arxiv.org/html/2304.07619v6)
- [WP] Chronologically consistent LLMs (trained only on data up to each date) find look-ahead bias in news-based return prediction is modest — [arXiv 2502.21206](https://ar5iv.labs.arxiv.org/html/2502.21206)
- [PR] Review notes many crypto models lag the previous day's price (a symptom of persistence, not prediction) — [MDPI Forecasting 2024](https://www.mdpi.com/2571-9394/6/3/34)

**Survivorship bias**
- [WP] 3,904 coins 2014–2021: annualised survivorship bias of 0.93% for value-weighted and 62.19% for equal-weighted portfolios; the size premium is significantly inflated in survivor samples; no positive return–momentum/beta link once bias is controlled — [working paper page](https://diffform.netlify.app/publication/2022_liebi_survivorship); [Univ. St. Gallen repository](https://alexandria.unisg.ch/handle/20.500.14171/108037)
- [WP] Crypto momentum is not evident on survivor-only coins (snippet) — [Univ. Vaasa](https://osuva.uwasa.fi/bitstreams/2a766d58-9fd3-44b8-b1a3-14a048a0b653/download)
- [PR] Definitions of a "dead" coin vary; Feder et al. (2018) treat a coin as abandoned if a month's average daily volume ≤ 1% of its peak (as summarised in) — [par.nsf.gov](https://par.nsf.gov/servlets/purl/10302252) (older)
- [IND] Industry estimate that ~65% of crypto projects had failed by 2023 and ~48% were delisted from trackers like CoinMarketCap (not peer-reviewed) — [Cryptonews](https://cryptonews.com/news/nearly-two-thirds-of-crypto-projects-meet-their-demise-new-research-finds.htm)
- [PRAC] Survivorship bias overstates returns, understates drawdowns and overestimates liquidity; fix with a point-in-time universe including later-delisted instruments — [CoinAPI glossary](https://www.coinapi.io/learn/glossary/survivorship-bias)

**Overfitting / multiple testing**
- [PR] Deflated Sharpe Ratio (Bailey & López de Prado, JPM 40(5) 2014) corrects for selection bias under multiple testing and non-normal returns — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551) (older)
- [PR] Probability of Backtest Overfitting via combinatorially symmetric cross-validation (CSCV), J. Computational Finance 20(4) 2017 — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253); [eScholarship](https://escholarship.org/content/qt2329p290/qt2329p290.pdf) (older)
- [WP] Recommended evaluation hygiene for BTC prediction: walk-forward evaluation, multi-regime hold-out windows, naive-baseline comparison, include zero in hyperparameter grids, Diebold-Mariano significance tests — [arXiv 2606.00071](https://arxiv.org/abs/2606.00071)
- [WP] Block resampling and simultaneous intervals for comparing many procedures — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)

**Purged / embargoed CV and walk-forward**
- [PRAC/encyclopaedic] Purging removes training samples whose label windows overlap the test fold; embargo additionally drops samples immediately after the test fold — [Wikipedia: Purged cross-validation](https://en.wikipedia.org/wiki/Purged_cross-validation)
- [PRAC] Embargo typically 1–2% of samples; with horizon-5 barrier labels and folds of 50, purging removes ~10% of training samples; purged k-fold complements, not replaces, walk-forward (nested protocol) — [quant-lessons blog](https://5x5x5x5.github.io/quant-lessons/backtest/purging-embargo/)
- [DOC] `purgedcv` is a scikit-learn-compatible package implementing purging, embargo and combinatorial purged CV — [PyPI purgedcv](https://pypi.org/project/purgedcv/0.0.3/)
- [WP] Benchmark/pre-training contamination is a live concern for zero-shot TSFM claims (TIME benchmark paper) — [arXiv 2602.12147](https://arxiv.org/pdf/2602.12147)

### Inferences
- Required data discipline for the product: store every feature with an "as-known-at" timestamp (news ingestion time, not article's claimed publish time; on-chain metrics as first published, not later revised); build the coin universe point-in-time including dead/delisted coins.
- Required evaluation protocol: expanding/rolling walk-forward for headline numbers; purged + embargoed (combinatorial) CV for model selection; costs in every backtest; naive + buy-and-hold + simple momentum baselines; log every experiment so the number of trials is known and DSR/PBO can be computed.
- For LLM-derived news features, backtest only on periods after the LLM's training cutoff (or use anonymised entities / point-in-time models), otherwise news-sentiment edges are suspect.

### Gaps
- No crypto-specific quantification of the inflation caused by naive k-fold vs purged CV was found (a blog claim of 10–30% Sharpe overstatement could not be verified and is excluded).
- No source documenting on-chain data revision behaviour of specific providers was gathered here.

---

## Q5. Calibration and confidence: how to produce and present a trustworthy confidence level

### Takeaway
Raw model scores are not probabilities; calibrate them on held-out chronological data (Platt/sigmoid for small samples, isotonic only with ≳1,000 calibration samples), check reliability diagrams and Brier/log-loss, and use adaptive conformal methods for intervals that stay valid under drift.

### Cited Findings
- [DOC] A calibrated classifier's 0.8 should mean ~80% of such cases are positive; reliability diagrams plot observed fraction of positives against predicted probability — [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [DOC] Brier score and log loss are strictly proper scoring rules mixing calibration, discrimination and uncertainty; a lower Brier does not necessarily mean better calibration — [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [DOC] Sigmoid (Platt) suits small samples / under-confident models; isotonic is more flexible but "more prone to overfitting, especially on small datasets" and performs as well or better only with "> ~1000 samples"; isotonic can introduce ties that change ROC-AUC — [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [DOC] The calibrator must be fit on data disjoint from the classifier's training data (CalibratedClassifierCV / FrozenEstimator) — [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [PR] Adaptive Conformal Inference (Gibbs & Candès, NeurIPS 2021) keeps long-run target coverage under arbitrary distribution shift by updating one parameter online; motivated by finance where behaviour shifts with legislation or world events — [NeurIPS 2021](https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html); [arXiv 2106.00170](https://arxiv.org/abs/2106.00170v3)
- [PR] Follow-up (JMLR 25, 2024) tunes the step size automatically and is tested on stock-market volatility forecasting — [arXiv 2208.08401](https://pdf.arxiv.org/pdf/2208.08401)
- [PR] Accuracy rises when restricting to the most confident decile, showing that calibrated confidence carries usable information — [DOAJ, Jaquart et al. 2022](https://doaj.org/article/cfc09801314441198e3e1c92a3914e54)

### Inferences
- UX: show calibrated probability bands (e.g. "58% up over 3 days, historically right 56–60% of the time in this band"), plus a conformal return interval, plus a "no strong signal" state. Do not show raw scores or single-number "confidence %" from LLMs.
- Recalibrate on a rolling window inside the walk-forward loop, since calibration degrades with regime change.

### Gaps
- No crypto-specific study of calibration quality (reliability curves) for direction models was found.
- Conformal libraries (e.g. MAPIE) were not reviewed in this session.

---

## Q6. Explainability: SHAP, scorecards and grounded LLM-written reasons

### Takeaway
For tree models, SHAP (TreeSHAP) gives exact per-prediction feature attributions that can feed a rule-like "reason card"; an LLM may phrase the reason, but only from the computed attributions and retrieved, timestamped news, with verification, because LLMs hallucinate heavily on financial questions even with retrieval.

### Cited Findings
- [PR] SHAP unifies additive feature-attribution methods under Shapley values (Lundberg & Lee, NeurIPS 2017) — [arXiv 1705.07874](https://arxiv.org/abs/1705.07874) (older; not re-fetched this session)
- [PR] TreeSHAP computes exact Shapley values for tree ensembles in polynomial time (Lundberg et al., Nature Machine Intelligence 2020) — [Nature MI](https://www.nature.com/articles/s42256-019-0138-9) (older; not re-fetched this session)
- [WP] Crypto microstructure: SHAP global rankings and local partial-effect curves are stable across large-cap and long-tail coins — [arXiv 2602.00776](https://arxiv.org/html/2602.00776v1)
- [PR] Fior, Cagliero & Garza (Future Internet 2022): SHAP on crypto trading classifiers; feature importance varies considerably across cryptocurrencies — [Politecnico di Torino IRIS](https://iris.polito.it/retrieve/handle/11583/2971267/602655)
- [WP thesis] Random Forest UP/DOWN with SHAP, PDP/ICE and HMM regime analysis, aimed at interpretation rather than profit — [KTU thesis](https://epubl.ktu.edu/object/elaba:300026491/300026491.pdf)
- [PR] Counterfactual explanations applied to crypto price prediction (alternative to SHAP) — [PMC12840074](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12840074/)
- [WP] FinanceBench (Islam et al., 2023): GPT-4-Turbo with retrieval answered incorrectly or refused 81% of a 150-question sample of financial questions (older; modern models likely better) — [arXiv 2311.11944](https://arxiv.org/abs/2311.11944v1)
- [WP] FinReflectKG-HalluBench (Mar 2026): hallucination detectors reach F1 0.82–0.86 on clean inputs but degrade markedly with noisy knowledge-graph triplets — [arXiv 2603.20252](https://arxiv.org/abs/2603.20252)
- [WP] Feb 2026 benchmark of 17 LLMs: accuracy drops 18.60% and 14.35% moving from single-document to longitudinal and cross-entity financial analysis — [arXiv 2602.07294](https://arxiv.org/html/2602.07294v3)
- [WP] LLM "distraction effect": general knowledge about an entity skews LLM sentiment scores; anonymisation mitigates — [arXiv 2309.17322](https://arxiv.org/abs/2309.17322)

### Inferences
- Explanation pipeline: model → TreeSHAP top-k contributions (e.g. "7-day momentum +0.06, funding rate −0.03, ETF-flow news +0.04") → template or constrained LLM that may only cite those features and the IDs/timestamps of retrieved news items → automatic check that every number and every cited article in the text exists in the input payload; reject and fall back to the template otherwise.
- Present attributions as "what the model used", not as causal "why the price will move"; SHAP explains the model, not the market.
- Because importance varies by coin, show per-coin explanations rather than a global feature-importance chart.

### Gaps
- No study evaluating hallucination rates specifically for LLM-written crypto prediction rationales was found.
- No peer-reviewed evaluation of "signal scorecard" UX for retail crypto users was found.

---

## Q7. Production monitoring: drift detection, retraining cadence, live track record

### Takeaway
Monitor both inputs (feature/data drift) and outputs (live hit-rate, Brier, calibration) with change detectors such as ADWIN, Page-Hinkley or DDM; retrain on a schedule inside the same walk-forward protocol plus on detected drift; publish an immutable, timestamped track record of every prediction.

### Cited Findings
- [PR] Learning under concept drift organises the field into detection, understanding and adaptation (Lu, Liu, Dong, Gu, Gama & Zhang) — [arXiv 2004.05785](https://ar5iv.labs.arxiv.org/html/2004.05785)
- [WP] Performance-aware drift detectors focus on model degradation rather than raw distribution change — [arXiv 2203.11070](https://ar5iv.labs.arxiv.org/html/2203.11070)
- [PR] DDM monitors the classifier error rate; Page-Hinkley (a CUSUM variant) flags sudden drift; ADWIN flags gradual drift — [Springer SN Applied Sciences](https://link.springer.com/article/10.1007/s42452-019-1433-0); [PMC table](https://pmc.ncbi.nlm.nih.gov/articles/PMC10909158/table/table-1)
- [WP] On synthetic streams Page-Hinkley had higher recall but lower precision than ADWIN (e.g. ~70.83% vs 14.58% recall in one case) — [arXiv 2311.06396](https://arxiv.org/pdf/2311.06396)
- [DOC/PR] FreqAI (Freqtrade) supports self-adaptive retraining during live deployment in a background thread and a backtest mode that emulates periodic retraining — [JOSS paper](https://joss.theoj.org/papers/10.21105/joss.04864.pdf); [Freqtrade FreqAI docs](https://www.freqtrade.io/en/stable/freqai/)
- [PR] Finance motivates drift-robust uncertainty: market behaviour can shift drastically after legislation or major world events — [NeurIPS 2021, ACI](https://proceedings.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html)
- [WP] Annual configuration re-selection inside a chronological decision layer is one concrete retraining policy used in research — [arXiv 2612.03609](https://arxiv.org/abs/2612.03609)

### Inferences
- Concrete policy: weekly or monthly scheduled retrain for daily models; drift-triggered retrain or "signal suspended" state when live Brier/hit-rate breaches a Page-Hinkley/ADWIN alarm; never let a retrain change history (predictions are append-only, with model version and feature snapshot).
- Publish a public track record: per-coin, per-horizon hit-rate, Brier score, calibration curve and cost-adjusted P&L of a hypothetical follow-the-signal portfolio vs buy-and-hold, including all abstentions and losses.

### Gaps
- No crypto-specific evidence on optimal retraining frequency was found.
- MLOps monitoring tools (e.g. Evidently) were not reviewed this session.

---

## Q8. Open-source tooling worth reusing

### Takeaway
A mature Python stack exists for every layer: data (ccxt), indicators (TA-Lib; pandas-ta has maintenance risk), backtesting (vectorbt, backtrader, Freqtrade), ML research platforms (Qlib, FreqAI, Darts, sktime), validation (purgedcv), calibration (scikit-learn) and tracking (MLflow). Check maintenance status before adopting.

### Cited Findings
- [DOC] TA-Lib Python wrapper is Cython-based; 0.6.x supports TA-Lib C 0.6.x and NumPy 2; listings disagree on the latest version (0.6.8 Oct 2025 per Snyk; 0.7.x July 2026 per piwheels) — verify on PyPI before pinning — [PyPI TA-Lib](https://pypi.org/project/TA-Lib); [Snyk](https://dev.snyk.io/advisor/python/ta-lib); [piwheels](https://www.piwheels.org/project/ta-lib/)
- [DOC] pandas-ta: a PyPI page states support is unsustainable and the library will be archived unless significant support arrives by 1 July 2026 (status after that date not verified); conda-forge listed 0.4.71b on 23 Sep 2025; community fork pandas-ta-classic claims 280+ indicators — [PyPI pandas-ta](https://pypi.org/project/pandas-ta); [conda-forge](https://anaconda.org/conda-forge/pandas-ta/files?page=1); [pandas-ta-classic](https://github.com/TheNeuroDeveloper/pandas-ta-classic)
- [DOC/PR] FreqAI: adaptive ML layer on Freqtrade with live retraining and retraining-aware backtests — [JOSS](https://joss.theoj.org/papers/10.21105/joss.04864.pdf); [docs](https://www.freqtrade.io/en/stable/freqai/)
- [DOC] purgedcv: sklearn-compatible purged/embargoed/combinatorial CV — [PyPI](https://pypi.org/project/purgedcv/0.0.3/)
- [DOC] scikit-learn CalibratedClassifierCV / FrozenEstimator for calibration — [scikit-learn](https://scikit-learn.org/stable/modules/calibration.html)
- [PR] CryptoTrade released code and data (multi-agent LLM baseline) — [ACL Anthology](https://aclanthology.org/2024.emnlp-main.63/)
- [DOC] Official repositories (descriptions from prior knowledge, not re-verified this session): ccxt unified exchange API — [GitHub ccxt](https://github.com/ccxt/ccxt); vectorbt vectorised backtesting — [GitHub vectorbt](https://github.com/polakowo/vectorbt); backtrader event-driven backtesting — [GitHub backtrader](https://github.com/mementum/backtrader); Microsoft Qlib quant research platform — [GitHub qlib](https://github.com/microsoft/qlib); Darts forecasting library — [GitHub darts](https://github.com/unit8co/darts); sktime — [GitHub sktime](https://github.com/sktime/sktime); MLflow experiment tracking — [MLflow docs](https://mlflow.org/docs/latest/index.html); SHAP — [GitHub shap](https://github.com/shap/shap)

### Inferences
- Lean stack: ccxt (+ a point-in-time store) → TA-Lib for indicators → LightGBM + scikit-learn calibration → purgedcv + own walk-forward loop → SHAP → MLflow for every trial (enables DSR/PBO trial counts). Use Freqtrade/FreqAI or vectorbt only for cost-aware backtests; Qlib/Darts only if a research platform is needed.
- Avoid depending on original pandas-ta without checking its current status.

### Gaps
- Current maintenance status (commit activity, licence, last release as of Dec 2026) of ccxt, vectorbt, backtrader, Qlib, Darts, sktime and MLflow was not verified in this session.

---

## Q9. Regulatory and ethical considerations for publishing coin predictions (high level)

### Takeaway
Impersonal, general-circulation analysis is treated very differently from personalised recommendations in all three jurisdictions; in the EU (MiCA) the "advice" perimeter for crypto is broad and market-manipulation rules cover misleading signals and undisclosed positions; in the UK, crypto marketing is a regulated financial promotion with mandatory risk warnings. Legal review is needed before launch; this is not legal advice.

### Cited Findings
**United States**
- [REG/PR] Lowe v. SEC (1985): the Advisers Act's publisher exclusion (§202(a)(11)(D)) covers bona fide publications of general and regular circulation; the Court protected non-personalised newsletters (no fraud alleged) — [Cornell LII](https://www.law.cornell.edu/supremecourt/text/472/181) (older)
- [IND legal] Lingley v. Seeking Alpha (S.D.N.Y., Aug 2024): court held Seeking Alpha was protected by the publisher's exclusion, citing Lowe — [Greenberg Traurig](https://www.gtlaw.com/en/insights/2024/8/no-need-for-seeking-alpha-to-seek-registration); [Katten](https://katten.com/insights/advisories/judge-dismisses-case-against-seeking-alpha-implications-for-publishers-of-financial-information)
- [IND legal] Auto-trading platforms, index and quantitative model-portfolio providers should structure services carefully to avoid crossing into regulated advisory activity — [WSGR](https://www.wsgr.com/en/insights/informationor-advice-sec-regulation-of-information-providers-may-expand-to-include-providers-of-innovative-investment-analytics.html)

**European Union (MiCA)**
- [REG] MiCA Art. 81: crypto-asset advice providers must give suitable recommendations based on the client's knowledge, objectives and financial situation — [ESMA rulebook Art. 81](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-81-providing-advice-crypto-assets)
- [REG] ESMA Q&A: the perimeter of advice on crypto-assets under MiCA is broader than under MiFID II; a recommendation about crypto transactions may count as advice depending on circumstances (via search summary) — [ESMA](https://www.esma.europa.eu/node/232187)
- [REG] MiCA Art. 91(2)(c) prohibits "disseminating information through the media, including the internet" that gives "false or misleading signals as to the supply of, demand for, or price of" a crypto-asset where the person knew or ought to have known it was false; Art. 91(3)(c) covers voicing opinions via media "while having previously taken positions on that crypto-asset" without disclosing the conflict — [ESMA rulebook Art. 91](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-91-prohibition-market-manipulation)
- [REG] MiCA Art. 72 / RTS: CASPs must identify, prevent, manage and disclose conflicts; disclosure alone is not sufficient — [ESMA Final report on RTS on CoIs](https://www.esma.europa.eu/sites/default/files/2024-05/ESMA35-1872330276-1670_MiCA_Final_report_on_RTS_on_CoIs.pdf)

**United Kingdom**
- [REG] FCA PS23/6 crypto financial-promotion rules in force from 8 Oct 2023: personalised risk warnings and a 24-hour cooling-off period for first-time investors on direct-offer promotions (the cooling-off does not apply to each later transaction) — [FCA press release](https://fca.org.uk/news/press-releases/fca-introduces-tough-new-rules-marketing-cryptoassets) (older)
- [REG] FCA review of "back end" compliance: firms struggled most with the cooling-off period and appropriateness assessments; some did not explain the cooling-off or offer an explicit proceed/leave option — [FCA good/poor practice](https://www.fca.org.uk/publications/good-and-poor-practice/assessing-compliance-back-end-cryptoasset-financial-promotions-rules)
- [IND legal] Standard risk-warning wording: do not invest unless prepared to lose all the money invested; high-risk; unlikely to be protected — [Proskauer](https://www.proskauer.com/alert/buyer-beware-fca-publishes-financial-promotion-rules-for-cryptoassets)

**Ethical / product-integrity**
- [IND] Live LLM trading contests show most frontier models lost money, illustrating the risk of presenting AI predictions as reliable — [Protos](https://protos.com/?p=108637)

### Inferences
- Product design choices that reduce regulatory risk: keep output impersonal and identical for all users (no "you should buy X" tailored to holdings); publish on a regular schedule; show methodology, track record and losses; include jurisdiction-appropriate risk warnings; never hold positions in covered coins without disclosure; avoid "guaranteed"/"will go up" language; log every prediction for auditability.
- A "prediction" feature linked to a buy button or exchange referral is more likely to be treated as a financial promotion (UK) or advice/reception-transmission (EU) than standalone analytics.

### Gaps
- Not verified: the UK's post-2025 full cryptoasset regulatory regime and any changes to PS23/6 rules by Dec 2026; US developments in 2025–2026 (SEC/CFTC jurisdiction over specific tokens, CFTC commodity trading advisor treatment of crypto signal publishers, any new market-structure legislation).
- No source checked on whether MiCA's investment-recommendation disclosure requirements (analogous to MAR) apply to non-CASP publishers of crypto predictions.
