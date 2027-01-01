# Twice-daily model: selection and out-of-sample test

Formulas chosen using **2023–24 only** (|t| ≥ 3 at the 12h cross-sectional test): 41. Sign = direction of their discovery IC (−1 means high values lagged). The composite is the equal-weight average of their sign-aligned z-scores; it is ranked across the basket at each run.

| Formula | Sign |
|---|---|
| D·age | +1 |
| D·amihud20 | −1 |
| D·bbw20 | −1 |
| D·cci20 | −1 |
| D·dmi14 | −1 |
| D·fvg | −1 |
| D·liqwick | +1 |
| D·macdh | −1 |
| D·max20 | −1 |
| D·mfi14 | −1 |
| D·psma10 | −1 |
| D·psma20 | −1 |
| D·psma5 | −1 |
| D·psma50 | −1 |
| D·roc1 | −1 |
| D·roc14 | −1 |
| D·roc3 | −1 |
| D·roc7 | −1 |
| D·rsi14 | −1 |
| D·rv20 | −1 |
| D·skew20 | −1 |
| D·volz20 | −1 |
| D·z20 | −1 |
| H·amihud20 | −1 |
| H·bbw20 | −1 |
| H·brk55 | +1 |
| H·cci20 | −1 |
| H·dmi14 | −1 |
| H·ichi | −1 |
| H·max20 | −1 |
| H·psma12 | −1 |
| H·psma24 | −1 |
| H·psma72 | −1 |
| H·roc1 | −1 |
| H·roc12 | −1 |
| H·roc24 | −1 |
| H·roc4 | −1 |
| H·rsi14 | −1 |
| H·rv20 | −1 |
| H·skew20 | −1 |
| H·z20 | −1 |

## Results (top/bottom 5 of the basket, 12 hours ahead)

| Measure | 2023–24 (used to choose) | 2025–26 (out-of-sample) |
|---|---|---|
| Runs | 1462 | 1460 |
| Rank IC (t) | +0.059 (+10.6) | +0.057 (+9.7) |
| Top 5 beat the median coin | 53.6% (52–55%) | 52.1% (51–53%) |
| Bottom 5 lagged the median coin | 54.2% (53–55%) | 54.8% (54–56%) |
| Any coin rose (baseline) | 49.2% (47–51%) | 47.1% (45–49%) |
| Top 5 rose | 50.8% (49–53%) | 47.4% (46–49%) |
| Bottom 5 fell | 53.5% (52–55%) | 55.2% (53–57%) |
| Top minus bottom, per 12h (t) | -16.8 bp (-2.7) | -13.5 bp (-1.9) |
| Top 5 minus basket average, per 12h | -3.1 bp | -6.4 bp |

## Which daily run did better (2025–26 only)

| Run | Rank IC (t) | Top 5 beat median | Bottom 5 fell (baseline: any coin fell) | Top − bottom per 12h |
|---|---|---|---|---|
| 00:00 UTC (05:00 PKT) | +0.062 (+7.4) | 52.4% (51–54%) | 55.2% (53–58%) (base 51.9%) | -8.1 bp |
| 12:00 UTC (17:00 PKT) | +0.051 (+6.3) | 51.7% (50–53%) | 55.1% (53–57%) (base 54.0%) | -18.9 bp |

**Costs:** at 10 bp per trade, buying and later selling a coin costs ~20 bp, and a long-top/short-bottom switch every 12h costs up to ~40 bp. Compare those with the per-12h edges above before treating any of this as tradable.

