# Product

<!-- impeccable:product-schema 1 -->

## Platform

android

## Users
One person (the owner), trading crypto on the Binance **spot** market with their own money. Checks the app on an Android phone, mostly in the evening or at night in low light, for a quick decision right before placing a spot buy. Sometimes opens the web version. Personal use only; no accounts, no other audiences.

## Product Purpose
Tell the user, twice a day or on demand, which coins are the best spot buy candidates right now, why (the calculated reasons and the studies behind them), when to enter, how long to hold, and which coins to avoid. Success: the user can decide in under a minute, and can check afterwards whether the calls worked.

## Positioning
Every call is calculated from tested formulas on Binance spot data (rank of 40 liquid coins), with its measured hit rate shown next to it, including when it does not beat chance. Nothing is hyped or hidden: reasons cite sources, news that could break a call flags or suspends it, and the timing advice comes from backtests on spot prices, not rules of thumb.

## Operating Context
- Calls run at 00:10 and 12:10 UTC (05:10 / 17:10 Pakistan time), plus an "Analyze now" button (at most once per 10 minutes).
- The user buys on Binance spot; there is no shorting, so a "down" call means avoid or take profit, not sell short.
- Live news every 2 minutes (crypto publishers, exchange notices, Fed/SEC, world news) tags coins and can suspend a call.
- Times shown in the phone's local time (Pakistan, UTC+5).

## Capabilities and Constraints
- Screens: Calls (buy candidates first, then avoid list), News, How it works (method, track record, sources), coin detail.
- Data from the NestJS API on Vercel; app polls every 30 s. Expo (React Native + web), Android APK via EAS, web on Vercel.
- The model's measured edge is small (about 55% for avoid calls vs 53% base; buy calls roughly beat the median, not guaranteed to rise). This must stay visible.
- Not financial advice; disclaimer stays.

## Evidence on Hand
Live run payload (`/api/run`): calls with rank, price, 24h change, usual 12h range, reasons with source tags, warnings; track record; sources. News feed (`/api/news`). Backtest reports in `../reports/tests/`. No testimonials, users or performance claims beyond the measured backtests.

## Product Principles
1. Decision first, detail on tap: the buy list and its timing lead; numbers live one tap down.
2. Honest odds: every call shows how often that kind of call worked.
3. Spot only: language and actions fit buying and holding, never shorting.
4. Readable at night on a phone: large text, roomy rows, big tap targets.

## Accessibility & Inclusion
Comfortable reading in low light on a phone: dark theme, text at least 15px for body, tap targets at least 44px, colour never the only signal for up/down.
