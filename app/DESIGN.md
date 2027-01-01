---
name: Crypto Prediction
description: Twice-daily Binance spot buy and avoid calls, dispensed like prescription labels on an amber-bottle night ground.
colors:
  bottle: "#17110A"
  bottle-2: "#221A0F"
  bottle-3: "#2E2314"
  rule: "#3A2E1D"
  text: "#EFE6D2"
  text-sub: "#B3A386"
  text-faint: "#908168"
  label-stock: "#D8CEB7"
  ink: "#1C170F"
  ink-sub: "#5A503E"
  label-rule: "#B0A58C"
  amber: "#E0912F"
  amber-pressed: "#C97E22"
  on-amber: "#1A1107"
  amber-tonal: "#3A2A12"
  rx-red: "#E0674F"
  rx-red-ink: "#9E2E1C"
  rx-red-band: "#A8321F"
  on-red: "#F6ECDA"
  pharmacist-green: "#86C99C"
  pharmacist-green-ink: "#1F5E39"
  watch: "#E8B659"
  watch-ink: "#6B4400"
  watch-bg: "#2E2210"
typography:
  display:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "44px"
    fontWeight: 800
    lineHeight: "48px"
    letterSpacing: "-1px"
  headline:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: "30px"
    letterSpacing: "-0.3px"
  title:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "18px"
    fontWeight: 700
    lineHeight: "24px"
  body:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: "23px"
  meta:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: "21px"
  field:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "12px"
    fontWeight: 700
    lineHeight: "16px"
    letterSpacing: "0.9px"
  nav-label:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "12px"
    fontWeight: 600
  app-bar:
    fontFamily: "system-ui, Roboto, sans-serif"
    fontSize: "20px"
    fontWeight: 700
rounded:
  xs: "4px"
  sm: "8px"
  indicator: "16px"
  pill: "30px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "32px"
components:
  plan-label:
    backgroundColor: "{colors.label-stock}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "16px"
  caution-strip:
    backgroundColor: "{colors.rx-red-band}"
    textColor: "{colors.on-red}"
    typography: "{typography.meta}"
    padding: "12px 16px"
  caution-strip-watch:
    backgroundColor: "{colors.watch-ink}"
    textColor: "{colors.on-red}"
    typography: "{typography.meta}"
    padding: "12px 16px"
  button-analyze:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.on-amber}"
    typography: "{typography.title}"
    rounded: "{rounded.pill}"
    padding: "10px 22px"
    height: "60px"
  button-analyze-pressed:
    backgroundColor: "{colors.amber-pressed}"
    textColor: "{colors.on-amber}"
  button-analyze-busy:
    backgroundColor: "{colors.bottle-3}"
    textColor: "{colors.text}"
  button-tonal:
    backgroundColor: "{colors.amber-tonal}"
    textColor: "{colors.amber}"
    typography: "{typography.title}"
    rounded: "{rounded.pill}"
    padding: "10px 22px"
    height: "60px"
  chip-filter:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    padding: "0 16px"
    height: "40px"
  chip-filter-selected:
    backgroundColor: "{colors.amber-tonal}"
    textColor: "{colors.amber}"
  chip-coin-tag:
    backgroundColor: "{colors.bottle-3}"
    textColor: "{colors.text}"
    typography: "{typography.field}"
    rounded: "{rounded.xs}"
    padding: "3px 8px"
  coin-row:
    backgroundColor: "transparent"
    textColor: "{colors.text}"
    typography: "{typography.title}"
    padding: "12px 4px"
    height: "64px"
  coin-row-pressed:
    backgroundColor: "{colors.bottle-2}"
  market-strip:
    backgroundColor: "{colors.watch-bg}"
    textColor: "{colors.watch}"
    typography: "{typography.meta}"
    rounded: "{rounded.sm}"
    padding: "10px 14px"
  nav-bar:
    backgroundColor: "{colors.bottle-2}"
    textColor: "{colors.text-sub}"
    typography: "{typography.nav-label}"
    height: "80px"
  nav-indicator-active:
    backgroundColor: "{colors.amber-tonal}"
    textColor: "{colors.amber}"
    rounded: "{rounded.indicator}"
    padding: "4px 20px"
---

# Design System: Crypto Prediction

## Overview

**Creative North Star: "The Night Pharmacy Label"**

Each buy call is dispensed like a prescription label: a slab of dimmed ivory label stock, inked near-black, laid on an amber-bottle dark ground. The label says what to buy, when the buy window opens, how long to hold, when to sell by, the usual move, one plain-language reason, the honest odds, and any warning in a red strip across its foot. Everything around the label (the other buys, the avoid list, news, method) sits directly on the bottle ground, divided by hairline rules rather than boxed. The system refuses the exchange-app grid of green and red ticker rows.

It is built for one trader reading an Android phone at night, deciding in under a minute. Density is roomy: body text 16px, the smallest reading text 15px, rows at least 48 to 64px tall, one amber action per screen. Numbers are always tabular. Call state is a small mark in a fixed cell, never a coloured row background. Material 3 furniture (tonal navigation pill, navigation rail on wide screens, pill-shaped primary button) keeps it native to Android; the label keeps it its own.

Evidence note: all verification so far is from the web build of the same Expo code. Android has not been rendered on a device or emulator.

**Key Characteristics:**
- One ivory label per screen at most, on an amber-bottle ground.
- Hairline rules divide; no boxes inside boxes.
- State as a mark in a fixed cell: filled active, hollow expired, struck suspended.
- Tabular figures for every number.
- Honest odds printed on every label, permanently.
- One amber pill action (Analyze now).

## Colors

A warm, low-glare night palette: amber-brown grounds, ivory paper, one amber action colour, and pharmacy red, green and caution yellow reserved for call meaning.

### Primary
- **Dispense Amber** (amber): the Analyze now button fill, the selected navigation icon and label, selected filter chip text and outline, pull-to-refresh spinner, and tappable source links. Pressed state darkens to amber-pressed; text on it is on-amber.
- **Amber Tonal** (amber-tonal): Material 3 tonal containers: the navigation active-indicator pill, the selected filter chip fill, the Try again button.

### Secondary
- **Rx Red** (rx-red on the dark ground, rx-red-ink on label stock, rx-red-band as a filled strip with on-red text): avoid calls, suspended calls, "weak hours now" timing, negative after-fee returns, news that suspends a call. The navigation badge uses rx-red-band.
- **Pharmacist Green** (pharmacist-green on the dark ground, pharmacist-green-ink on label stock): active buy marks, the Live mark, "Now is inside it" timing, positive results.

### Tertiary
- **Caution Yellow** (watch on dark, watch-ink as a filled strip, watch-bg behind the market-wide strip): "check the news first", pump-like spikes, market-wide news, expired-calls notice on the label.

### Neutral
- **Amber Bottle** (bottle): the page ground on every screen, the splash and adaptive-icon background.
- **Bottle Tonal** (bottle-2): app bar, bottom bar and rail, row hover/pressed state.
- **Bottle Deep** (bottle-3): coin tag chips, the busy Analyze button, skeleton of the label.
- **Bottle Rule** (rule): hairline dividers between rows on the dark ground.
- **Ivory Text** (text), **Aged Text** (text-sub), **Faint Text** (text-faint): primary reading text; secondary meta and section notes; rank numbers, chevrons, expired marks, the info dash and the disclaimer. Faint is 4.9:1 on bottle; it is the floor, never go dimmer.
- **Label Stock** (label-stock), **Label Ink** (ink), **Label Ink Soft** (ink-sub), **Label Rule** (label-rule): the prescription label's paper, primary ink, captions and secondary ink, and its internal hairlines.

### Named Rules
**The Meaning-Only Colour Rule.** Red, green and caution yellow mean call state or risk, nothing else, and never alone: every coloured signal is paired with a word ("skip to", "hold", "Suspended", "News") or a mark shape.

**The Ink-On-Paper Rule.** On the label, use the ink family (ink, ink-sub, rx-red-ink, pharmacist-green-ink); on the ground, use the light family. Never put a ground-side colour on label stock.

**The One Amber Rule.** Amber fill belongs to the Analyze now button. Elsewhere amber appears only as text, outline or a tonal container.

## Typography

**Display Font:** system sans (Roboto on Android, the platform sans on web)
**Body Font:** the same system sans
**Label/Mono Font:** none distinct; tabular figures (`tabular-nums`) stand in for mono on every number.

**Character:** a single utilitarian family, like the printer font on a pharmacy label, carried by weight and size contrast rather than a second face. Web deliberately uses the platform sans: the target is Android, and loading Roboto on web would add a font download for no gain there.

### Hierarchy
- **Display** (800, 44px, 48px line, -1px tracking): the coin ticker on the label only.
- **Headline** (700, 24px, 30px line): full-screen states such as "Can't reach the server".
- **Title** (700, 18px, 24px line): section titles, field values on the label, coin tickers in rows, price, button text.
- **Body** (400, 16px, 23px line): reasons, headlines, method prose.
- **Meta** (400, 15px, 21px line): notes, timings, odds line, caution text, row meta. 15px is the floor for anything read.
- **Field** (700, 12px, 16px line, 0.9px tracking, uppercase): label field captions (Buy window, Hold, Sell by, Usual 2 h move, Why), the label's header strip, coin tags, table column heads. Always short, always naming the value beside or below it.
- **App bar** (700, 20px) and **nav label** (600, 12px): navigation chrome only.

### Named Rules
**The Tabular Rule.** Every number (price, percent, time, rank, hours) renders with tabular figures so columns and re-renders do not jitter.

**The Caption Rule.** The uppercase field style captions a value. It never floats above a section title as decoration.

## Layout

A single column, centred and width-capped at 640px with 16px page padding and 16px gaps between blocks. At 960px and wider the Calls screen widens to 1120px and splits into two columns 32px apart: buy side (label, Analyze now, other buys) left, avoid side (avoid list, folded no-call list) right. News and coin pages keep the 640px column.

Navigation follows Material 3: a bottom bar (80px, tonal indicator pill behind the active icon) under 960px wide, a navigation rail on the left at 960px and wider. The app bar is bottle-2 with no shadow.

Inside the label, fields sit in a two-up wrapping grid (each field about 45% basis, 16px row and column gaps). List rows use fixed furniture: mark, a 28px rank cell, ticker, a right-aligned 92px cell for hold or skip time, chevron; second and third lines indent 66px to align under the ticker. Tap targets are at least 44px (source links), 48px (fold rows), 60px (Analyze now).

## Elevation & Depth

Flat tonal layering on the ground (bottle, bottle-2, bottle-3) with one exception: the prescription label lifts off the bottle with a single soft ambient shadow, so it reads as a paper object laid on the counter. Nothing else casts a shadow; app bar and bars have shadows turned off.

### Shadow Vocabulary
- **Label lift** (`0 8px 18px rgba(0,0,0,0.45)`, Android elevation 8): the PlanLabel only.

### Named Rules
**The One Paper Rule.** Only the label is paper and only paper casts a shadow. Rows, strips and chips stay flat on the ground.

## Shapes

Gentle, printed corners. The label is softly rounded (8px) and clips its header strip and caution strip flush to its edges. Chips and the market strip share the 8px corner; coin tags and row hover fields use 4px. Action shapes are Material pills: the Analyze and Try again buttons are full pills (60px tall, 30px radius), the navigation indicator a 16px-radius pill. State marks are 14px circles with a 2px ring: filled, hollow, or crossed by a 20px strike at -45 degrees. Informational news uses a 12 by 2px dash instead of a mark, so a hollow circle only ever means expired. Dividers are hairlines.

## Components

### Prescription Label (signature)
The #1 buy, and every coin page, leads with it.
- **Shape:** label stock, 8px corners, label-lift shadow, clipped.
- **Header strip:** pills icon, field-style heading ("Spot buy · top pick", "Spot buy · rank N", "Avoid · don't buy"), state mark, and "until HH:MM" or the state word; hairline label-rule below.
- **Body:** display ticker left, title price and meta "USDT · 24h" right; field grid (buy: Buy window / Hold / Sell by / Usual 2 h move; avoid: Skip until / If you hold it / Usual 2 h move). Sell by is computed from the entry time. Each field is icon plus caption, title value, optional meta note whose colour carries timing meaning.
- **Why:** one plain-language reason after a label-rule hairline. Omitted on the coin page, where the Why section carries the full reasons and indicator values.
- **Odds line:** always present on buy and avoid labels, warning icon plus meta text stating the measured hit rate against the base rate.
- **Caution strip:** full-width band at the foot, on-red text, rx-red-band for suspension or pump spikes, watch-ink for "check the news" or expired.

### Buttons
- **Primary (Analyze now):** amber pill, 60px min height, refresh icon 22px plus two lines (title "Analyze now", meta subline) in on-amber. Pressed: amber-pressed. Busy: bottle-3 with an amber spinner and ivory text. Expired calls change the title to "Calls expired: Analyze now".
- **Tonal (Try again):** amber-tonal pill, amber icon and title text.

### Chips
- **Filter chips (News):** 40px tall, 8px corners, 1px outline in rule, meta text; selected is amber-tonal fill, amber outline and amber text. News opens on Flagged when anything is flagged.
- **Coin tags:** bottle-3, 4px corners, field-style text, in news rows.

### Lists
- **Coin row:** 64px min, hairline rule below, pressed/hovered fills bottle-2. Mark, rank, title ticker, coloured right cell with words, chevron; then price meta and one plain-language reason (2 lines max); then an optional warning line.
- **News row:** mark or info dash, body headline, meta source line ("source · category · age · suspends calls / market-wide"), coin tags.
- **Fold row:** 48px, "N more coins with no call" with expand chevron; expanded rows show rank, ticker and 24h change.
- **Data rows (How it works):** key, title value, base rate right-aligned in meta.

### Strips
- **Market-wide strip:** watch-bg, 8px corners, warning icon, two-line watch text, chevron; links to News.

### Navigation
- Bottom bar: bottle-2, rule top border, 80px, 24px icons inside a 16px-radius tonal pill when active; active tint amber, inactive text-sub; 12px/600 labels; badge in rx-red-band counts suspended coins on News.
- At 960px+: the same tabs as a left navigation rail on bottle-2 with a rule border.

### States
- **Loading:** label-shaped skeleton (340px block in bottle-3, pill placeholder, three row blocks in bottle-2).
- **Error:** offline icon, headline, sub text, tonal Try again button.

## Do's and Don'ts

### Do:
- **Do** lead a calls screen with one prescription label, then the Analyze now pill directly below it.
- **Do** print the odds line on every buy and avoid label, in plain words against the base rate.
- **Do** show state as a mark in a fixed cell: filled active, hollow expired, struck suspended, and a dash for plain information.
- **Do** use tabular figures for every number and 15px as the smallest reading size.
- **Do** write reasons in plain language on labels and rows; keep indicator values one tap down on the coin page.
- **Do** divide lists with hairline rules on the bottle ground.
- **Do** switch the bottom bar to a navigation rail and split Calls into two columns at 960px wide.

### Don't:
- **Don't** build exchange-style ticker grids with green/red row backgrounds; colour goes on marks and words only.
- **Don't** put boxes inside boxes: the label is the only card, and strips run flush to its edges.
- **Don't** use a hollow circle for anything but an expired call.
- **Don't** set text dimmer than text-faint on the ground or ink-sub on label stock.
- **Don't** use amber as a fill for anything other than the Analyze now button.
- **Don't** word any call as a short or sell-short; avoid means don't buy or take profit.
- **Don't** give anything but the label a shadow.
