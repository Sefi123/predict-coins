# 12-hour crypto calls — 2027-01-01 10:00 UTC (15:00 Pakistan)

Window: until 2027-01-01 22:00 UTC (03:00 PKT). Basket: the 40 most-traded Binance coins. Model calculation for product research, not financial advice; I am not a licensed adviser.

> **Off-schedule run (10:00 UTC).** Hit rates below were measured only at 00:00 and 12:00 UTC; treat this run as untested.

## What the calls mean and how often they were right (2025–26, out-of-sample)

- **DOWN** (bottom 5): these coins fell over the next 12h 55.2% (95% range 53–57%) of the time, against 52.9% for any coin. They lagged the median coin 54.8% (95% range 54–56%) of the time. **This is the strongest part of the model.**
- **UP** (top 5): these coins beat the median coin 52.1% (95% range 51–53%) of the time, but rose only 47.4% (95% range 46–49%) of the time against 47.1% for any coin. So UP means *likely to do better than the other coins*, not *likely to rise*.
- **Market direction (BTC up or down): NO CALL.** None of the formulas tested (including funding rates and Fear & Greed) predicted BTC's direction in both periods.
- **Not a money-maker as it stands:** in 2025–26 the top 5 averaged -6.4 bp vs the basket per 12h and top-minus-bottom was -13.5 bp, because the jumpy DOWN coins occasionally spike hard. Fees are ~20 bp per round trip.

## How the score is calculated

1. For each coin, compute 41 formulas that passed the 2023–24 test (|t| ≥ 3): recent returns and distance from short averages (reversal), volatility, biggest recent spike, illiquidity, volume surge, RSI/CCI/MFI/MACD, plus the trader rules that survived testing: coin age since listing, the 55-hour breakout, Ichimoku cloud and Smart-Money fair-value gaps (`reports/Popular crypto traders strategy review.md`).
2. Each formula becomes a z-score across the basket (capped at ±3), flipped so that *higher = expected to do better*. Most point the same way: what just jumped, is jumpy or is thinly traded has tended to lag over the next 12 hours. Two point the other way: coins near their 55-hour high and coins listed over a year ago have tended to do better.
3. The score is the average of those z-scores. Highest 5 = UP, lowest 5 = DOWN, the rest = NO CALL.
4. Expected 12h range = the coin's 10th–90th percentile 12-hour move over the last 90 days.

## DOWN calls (most likely to lag or fall)

### STRK — **DOWN** (score -1.03, rank 40 of 40)

- Price 0.07817 USDT · expected 12h range -6.7% to +8.9%
- Why:
  - ▼ Price 46.5% above its 20-day average — stretched prices have tended to snap back [R][B]
  - ▼ Up 43.0% over the last 3 days — recent moves have tended to reverse [R][B]
  - ▼ Price 18.0% above its 5-day average — stretched prices have tended to snap back [R][B]

### NEAR — **DOWN** (score -0.87, rank 39 of 40)

- Price 2.631 USDT · expected 12h range -5.1% to +4.9%
- Why:
  - ▼ Price 3.6% above its 12-hour average — stretched prices have tended to snap back [R][B]
  - ▼ Price 2.8% above its 24-hour average — stretched prices have tended to snap back [R][B]
  - ▼ Up 4.7% over the last 12 hours — recent moves have tended to reverse [R][B]

### ZEC — **DOWN** (score -0.82, rank 38 of 40)

- Price 1028 USDT · expected 12h range -5.6% to +5.7%
- Why:
  - ▼ Up 25.6% over the last 7 days — recent moves have tended to reverse [R][B]
  - ▼ Price 20.9% above its 10-day average — stretched prices have tended to snap back [R][B]
  - ▼ Price 36.3% above its 20-day average — stretched prices have tended to snap back [R][B]

### PUMP — **DOWN** (score -0.67, rank 37 of 40)

- Price 0.00366 USDT · expected 12h range -5.0% to +5.3%
- Why:
  - ▼ RSI(14) on day bars +70.5, above most coins — high readings have tended to fall back over 12h [T]
  - ▼ Up 16.7% over the last 7 days — recent moves have tended to reverse [R][B]
  - ▼ Price 13.7% above its 10-day average — stretched prices have tended to snap back [R][B]

### HYPE — **DOWN** (score -0.48, rank 36 of 40)

- Price 71.16 USDT · expected 12h range -3.5% to +3.4%
- Why:
  - ▼ Listed on Binance 99 days ago — newer listings have tended to lag older coins [L][T]
  - ▼ RSI(14) on hour bars +63, above most coins — high readings have tended to fall back over 12h [T]
  - ▼ Return skew +0.91 (big upside spikes) — spiky coins have tended to lag [T]

## UP calls (most likely to beat the other coins)

### FET — **UP** (score +0.51, rank 1 of 40)

- Price 0.0719 USDT · expected 12h range -4.5% to +3.4%
- Why:
  - ▲ Money Flow Index(14) on day bars +26.2, below most coins — low readings have tended to bounce over 12h [T]
  - ▲ RSI(14) on day bars +29.4, below most coins — low readings have tended to bounce over 12h [T]
  - ▲ Directional movement(14) on day bars -0.2, below most coins — low readings have tended to bounce over 12h [T]

### ONDO — **UP** (score +0.49, rank 2 of 40)

- Price 0.1383 USDT · expected 12h range -4.2% to +3.2%
- Why:
  - ▲ Directional movement(14) on day bars -0.395, below most coins — low readings have tended to bounce over 12h [T]
  - ▲ Money Flow Index(14) on day bars +19.6, below most coins — low readings have tended to bounce over 12h [T]
  - ▲ RSI(14) on day bars +25.7, below most coins — low readings have tended to bounce over 12h [T]

### ARB — **UP** (score +0.45, rank 3 of 40)

- Price 0.0948 USDT · expected 12h range -4.3% to +3.8%
- Why:
  - ▲ Price -1.5 standard deviations from its 20-day average [R]
  - ▲ Return skew -0.20 (no big upside spikes) — spiky coins have tended to lag [T]
  - ▲ CCI(20) on day bars -109, below most coins — low readings have tended to bounce over 12h [T]

### XLM — **UP** (score +0.44, rank 4 of 40)

- Price 0.1071 USDT · expected 12h range -3.1% to +2.5%
- Why:
  - ▲ CCI(20) on day bars -149, below most coins — low readings have tended to bounce over 12h [T]
  - ▲ Price -1.7 standard deviations from its 20-day average [R]
  - ▲ Money Flow Index(14) on day bars +35.7, below most coins — low readings have tended to bounce over 12h [T]

### FF — **UP** (score +0.42, rank 5 of 40)

- Price 0.02339 USDT · expected 12h range -5.7% to +3.4%
- Why:
  - ▲ Price 31.7% below its 10-day average — stretched prices have tended to snap back [R][B]
  - ▲ Down 45.3% over the last 7 days — recent moves have tended to reverse [R][B]
  - ▲ 7 unfilled bearish Smart-Money fair-value gap(s) on day bars — in our test, coins with bearish gaps went on to do better (the opposite of the usual rule) [T]

## Full ranking

| Rank | Coin | Score | Call | 24h | 12h range |
|---|---|---|---|---|---|
| 1 | FET | +0.51 | UP | -2.8% | -4.5% to +3.4% |
| 2 | ONDO | +0.49 | UP | -4.1% | -4.2% to +3.2% |
| 3 | ARB | +0.45 | UP | -4.2% | -4.3% to +3.8% |
| 4 | XLM | +0.44 | UP | -1.3% | -3.1% to +2.5% |
| 5 | FF | +0.42 | UP | +2.8% | -5.7% to +3.4% |
| 6 | LTC | +0.38 | NO CALL | -3.8% | -3.0% to +2.5% |
| 7 | HBAR | +0.37 | NO CALL | -3.9% | -3.5% to +2.5% |
| 8 | INJ | +0.36 | NO CALL | -5.4% | -4.6% to +4.5% |
| 9 | ZRO | +0.36 | NO CALL | -4.7% | -6.2% to +5.4% |
| 10 | ALGO | +0.31 | NO CALL | -5.5% | -4.2% to +4.3% |
| 11 | DOGE | +0.26 | NO CALL | -3.1% | -3.0% to +2.3% |
| 12 | XRP | +0.23 | NO CALL | -1.6% | -2.9% to +2.3% |
| 13 | TAO | +0.23 | NO CALL | +0.4% | -3.7% to +3.4% |
| 14 | BNB | +0.22 | NO CALL | -2.1% | -2.3% to +1.8% |
| 15 | AVAX | +0.20 | NO CALL | -2.0% | -3.2% to +2.8% |
| 16 | PEPE | +0.17 | NO CALL | -3.1% | -4.0% to +4.2% |
| 17 | BTC | +0.17 | NO CALL | -2.7% | -2.5% to +1.9% |
| 18 | TRUMP | +0.17 | NO CALL | -2.2% | -4.4% to +3.5% |
| 19 | BCH | +0.11 | NO CALL | -2.7% | -3.2% to +3.0% |
| 20 | SUI | +0.11 | NO CALL | -1.3% | -3.6% to +2.9% |
| 21 | ASTER | +0.10 | NO CALL | -1.9% | -2.5% to +2.2% |
| 22 | LINK | +0.08 | NO CALL | -2.5% | -3.1% to +2.6% |
| 23 | GRAM | +0.04 | NO CALL | -0.1% | -3.4% to +2.7% |
| 24 | ADA | +0.01 | NO CALL | -2.6% | -3.2% to +2.7% |
| 25 | TRX | -0.01 | NO CALL | +0.2% | -0.9% to +0.9% |
| 26 | XPL | -0.04 | NO CALL | -3.8% | -4.6% to +3.8% |
| 27 | UNI | -0.15 | NO CALL | -2.4% | -4.1% to +3.9% |
| 28 | MMT | -0.16 | NO CALL | +1.9% | -7.1% to +5.7% |
| 29 | HOME | -0.16 | NO CALL | -13.4% | -4.3% to +4.7% |
| 30 | ETH | -0.16 | NO CALL | -1.4% | -3.0% to +2.6% |
| 31 | SOL | -0.17 | NO CALL | -0.0% | -3.0% to +2.5% |
| 32 | WLD | -0.18 | NO CALL | -7.2% | -4.7% to +4.1% |
| 33 | AAVE | -0.22 | NO CALL | -1.2% | -3.9% to +3.4% |
| 34 | ENA | -0.40 | NO CALL | -1.2% | -5.1% to +5.0% |
| 35 | CKB | -0.47 | NO CALL | +3.7% | -4.9% to +4.5% |
| 36 | HYPE | -0.48 | DOWN | +1.9% | -3.5% to +3.4% |
| 37 | PUMP | -0.67 | DOWN | +1.1% | -5.0% to +5.3% |
| 38 | ZEC | -0.82 | DOWN | -2.0% | -5.6% to +5.7% |
| 39 | NEAR | -0.87 | DOWN | -0.3% | -5.1% to +4.9% |
| 40 | STRK | -1.03 | DOWN | -0.5% | -6.7% to +8.9% |

## Best time to trade (from 2023–26 hourly data, `reports/tests/Trading times.md`)

- **No hour of the day reliably goes up or down**: none of the 24 hours kept the same direction in both 2023–24 and 2025–26.
- **Deepest liquidity / biggest moves:** 13:00–16:00 UTC (18:00–21:00 PKT): about 19% of daily volume in those 3 hours, vs 12.5% if spread evenly. Cheapest fills, but most news-driven swings.
- **Thinnest:** 03:00–06:00 UTC (08:00–11:00 PKT, about 10% of volume) and weekends (~0.7× weekday volume): wider spreads, more slippage.
- **Scheduled risk (US times follow US daylight saving):** US CPI/jobs 13:30 UTC (18:30 PKT); Fed decisions 19:00 UTC (00:00 PKT); Binance funding 00:00/08:00/16:00 UTC (05:00/13:00/21:00 PKT); Deribit expiry Fridays 08:00 UTC (13:00 PKT). No event calendar is wired in yet, so check whether one of these falls inside this window.
- The hit rates above were measured from the run time itself. Acting later than the run means a different, untested window.

## Not included

- News, token unlocks and listings (phase 2 live news module). A headline can override any call.
- Coins outside Binance's top ~40 by volume; delisted coins are missing from the test history (survivorship bias).

## Sources

- [R] [Wu & Pinsky 2026, 12-hour reversal](https://www.mdpi.com/1911-8074/19/9/692)
- [B] [Bianchi & Babiak 2021, short-term reversal](https://ideas.repec.org/a/eee/finana/v78y2021ics1057521921002349.html)
- [L] [Keyrock 2024: 88.7% of airdropped tokens lower after 90 days](https://dlnews.com/articles/snapshot/keyrock-study-says-most-token-airdrops-crash-after-launch/)
- [P] [Merkley et al. 2024, crypto-influencer calls reverse](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4412017)
- [T] this project's test: chosen on 2023–24; lines marked * did not hold up on their own in 2025–26 (`reports/tests/Formula tests.md`)
