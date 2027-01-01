---
version: 1
slug: "src-app-tabs-index-tsx"
primary_target: "src/app/(tabs)/index.tsx"
related_targets: ["src/app/(tabs)/news.tsx","src/app/(tabs)/method.tsx","src/app/coin/[symbol].tsx"]
---

Scope: the whole app (Calls, News, How it works, coin page). Visitor mode: Operate. Android phone at night first, web second.
Audience: the owner, a Binance spot trader, deciding in under a minute before buying. Task: see what to buy now, when, for how long, why, and what to avoid; run a fresh analysis on demand.
Constraints: honest odds stay visible; spot only (avoid = don't buy / take profit, never short); not financial advice.

## Direction contract
THESIS: Each buy call is dispensed like a prescription label: what to buy, when, how long to hold, and the warnings. Refuses the exchange-app grid of green/red ticker rows.
OWN-WORLD: Amber-bottle dark ground (#17110A, tonal #221A0F), dimmed ivory label stock (#D8CEB7) with near-black ink, amber dispense button (#E0912F), Rx red warnings, pharmacist green for holds. Hairline rules divide; no boxes in boxes. Tabular figures for every number. State is a mark in a fixed cell: filled active, hollow expired, struck suspended. Material Symbols icons. System sans (Roboto).
STORY: The trader opens the app, reads tonight's top buy label (coin, buy window, hold, exit by, usual move, one reason, warnings), checks the honest odds, taps Analyze now if the call is stale, then scans the other buys and the avoid half.
FIRST VIEWPORT: Top bar with run time and live mark. Then the #1 buy as a full-width ivory label: header strip (SPOT BUY, rank mark), coin ticker at display size with price, a 2x2 field grid (buy window / now, hold, exit by, usual 2h move), one WHY line, a red caution strip for news/pump/odds. Directly below, the full-width amber Analyze now button. The remaining buys start at the fold.
FORM: Night Pharmacy Label, position 5 on the ordered list, seed key 18de20f1.
FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
