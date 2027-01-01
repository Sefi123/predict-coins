# Waqar Zaka: crypto prediction approach, calls, track record and context

Research date: 1 January 2027. Price outcomes were checked against Binance BTCUSDT daily candles, pulled from the public endpoint `https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d` and cited below as [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1667174400000&limit=14). TenUp data came from the [CoinGecko API](https://api.coingecko.com/api/v3/coins/tenup?localization=false&tickers=false&community_data=false&developer_data=false). Most coverage of Zaka's "accurate predictions" is promotional Pakistani media that repeats his own framing. None of it is an audited record.

## 1. What methods does he describe using?

### Takeaway
His publicly described method is thin and hard to check. Outlets say he uses "Bitcoin node map with Glassnode data sets" to time pumps and dumps. He gives oddly precise price levels (e.g., $48,888, $49,888–$48,825) with no published derivation. He also trades very high leverage intraday live on stream and gives macro or tech-risk narratives for longer horizons. No indicator set, formula or ruleset has been published in any source found.

### Cited Findings
- ProPakistani (10 Nov 2022) says he "uses the Bitcoin node map with Glass node data sets" to forecast Bitcoin pumps and dumps. That is the only method named for his Nov 2022 call. — [ProPakistani, 10 Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)
- The Aug 2022 article repeats the same description ("Bitcoin node map with Glass node data sets") and claims he can "predict the exact dates of crypto pumps and dumps". It lists no specific predictions and no verification. — [ProPakistani, 4 Aug 2022](https://propakistani.pk/2022/08/04/waqar-zakas-july-2022-crypto-predictions-turned-out-to-be-true/amp/)
- The method is framed as **date-specific** calls (e.g., "bitcoin will see a drop on 6th, 7th and 8th November") plus advice to take profit beforehand. — [ProPakistani, 10 Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)
- The method is also framed as **specific price-level targets** with repeated-digit numbers: a $49,888–$48,825 range "starting June 15, 2024", reported by MM News (6 Aug 2024), and a "minimum" move toward $48,888 in Oct 2026. Neither source explains how the levels were derived. — [MM News, 6 Aug 2024](https://mmnews.tv/did-waqar-zaka-predict-bitcoin-and-crypto-price-crash/); [Finbold, 15 Dec 2026](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- On his live trading, Finbold reports he cited "pre-calculated probability, extensive demo repetition, and a read of market structure". He says he trades live through crashes "to show that a falling market can be traded". — [Finbold, 15 Dec 2026](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- Reported leverage levels are extreme:
  - 200x in live sessions, e.g., "$100 to $1,000" on Instagram live, per a search summary of Samaa/Daily Pakistan coverage (late 2024). — [Samaa](https://www.samaa.tv/2087324865-crypto-guru-waqar-zaka-keeps-winning-turn-100-to-1-000); [Daily Pakistan, 30 Nov 2024](https://en.dailypakistan.com.pk/30-Nov-2024/crypto-genius-waqar-zakas-live-session-turns-heads-with-1000-profit)
  - In Dec 2026, about $2,478 of margin controlling close to $1M notional (~400x implied), with liquidation about 0.25% below entry. — [Finbold, 15 Dec 2026](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- His longer-horizon reasoning is macro and tech-risk narrative, not quantitative. On ARY News (10 Dec 2026) he cited:
  - rapid AI advancement
  - quantum computing as a risk to digital assets
  - rising banking hacks
  - a possible "cyber pandemic" or internet shutdown

  The ARY article cites no technical indicators. — [ARY News, 10 Dec 2026](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)
- His retail advice in the same interview:
  - buy $50 of Bitcoin daily (dollar-cost averaging) and avoid other coins
  - never trade with borrowed money
  - "even if you see me trading, please don't follow me"

  — [ARY News, 10 Dec 2026](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)
- Earlier predictions were thematic rather than price-based, e.g., hydropower Bitcoin mining for Pakistan. Pakistan Observer called it "bang on" after Bhutan's hydro-mining was revealed. — [Pakistan Observer](https://pakobserver.net/waqar-zakas-prediction-about-mining-bitcoin-using-hydro-power-looks-bang-on-after-bhutans-surprise/); [BOL News, Mar 2021](https://www.bolnews.com/business/2021/03/waqar-zaka-all-set-to-establish-pakistans-first-crypto-mining-farm-using-hydropower/amp)
- TechJuice, as summarised by search results, credits him with warning against FTX Token (FTT), calling Celsius's bankruptcy, and saying US CPI would trigger a Bitcoin pump. This is an unverified credit; the TechJuice article itself was not opened. — [TechJuice](https://www.techjuice.pk/waqar-zaka-earns-over-7800-with-bitcoin-on-live-video/)

### Inferences
- **Backtestable:**
  - Specific dated price-level calls (he published target levels and dates). These can be scored on hourly/daily data as "touch within N days" hits.
  - The "$50 per day BTC DCA" advice, which is trivially backtestable.
  - On-chain metrics of the kind Glassnode sells (exchange flows, SOPR, MVRV, realized price), but only as generic features. Zaka's actual Glassnode rules are unknown, so a backtest would test Glassnode metrics, not "his" method.
- **Not backtestable:**
  - His repeated-digit levels (…888), because no generating rule is disclosed.
  - "Node map" timing, because it is undefined.
  - His discretionary 200–400x scalps. These are minutes-long and survivorship-biased: only winning streams get press.
- His record shows two styles: (a) rare big-picture directional or level calls, and (b) live ultra-high-leverage scalping shown to an audience. For a prediction product, only (a) yields testable signals.

### Gaps
- No primary source (his own YouTube, X or course material) was retrieved that documents indicators, timeframes or formulas. Search surfaced no transcript or course syllabus.
- Whether he uses standard TA (RSI, Fibonacci, moving averages, liquidation heatmaps) is not established by any source found.
- The Cointelegraph Oct 2026 Token2049 interview where he gave the $48,888 view was not retrieved directly. That call is sourced secondhand via Finbold.

## 2. Which coins or tokens has he called or promoted, and how did the calls turn out?

### Takeaway
Dated calls found are almost all on BTC. Checked against Binance daily data, three of the four dated calls came true in direction, and in 2024 and 2026 the named level was touched or passed. But each took weeks to months, some coincided with major news shocks (FTX), and there is no record of misses to compare against. His own token, TenUp (TUP), is down about 99.7% from its all-time high.

### Cited Findings
**Call A: drop on 6–8 Nov 2022.**
- The call was made in a Facebook video on 31 Oct 2022 and shared in his private group. He advised taking profit before the dates. — [ProPakistani, 10 Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)
- Outcome on Binance BTCUSDT:

  | Date | Close | Low | Note |
  |---|---|---|---|
  | 5 Nov | 21,299 | | |
  | 6 Nov | 20,906 | | −1.8% |
  | 7 Nov | 20,591 | | −1.5% |
  | 8 Nov | 18,547 | 17,167 | |
  | 9 Nov | | 15,588 | |

  — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1667174400000&limit=14)
- The direction and dates were right. The big move on 8–9 Nov matched the FTX collapse; linking the two is general market history, not something the ProPakistani article states. On 8 Nov he tweeted that "no one predicted or tried saving investors". — [ProPakistani](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)

**Call B: BTC to $49,888–$48,825, "starting June 15, 2024".**
- Made repeatedly, reportedly on YouTube live streams. — [MM News, 6 Aug 2024](https://mmnews.tv/did-waqar-zaka-predict-bitcoin-and-crypto-price-crash/)
- Outcome: BTC closed 66,228 on 15 Jun 2024. The Binance intraday low on 5 Aug 2024 was exactly **49,000**, inside his range, about 51 days later; that day closed at 54,019. — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1718409600000&limit=58)
- MM News wrongly said BTC fell only "to $50,000", while still calling the call precise. Samaa and viralnom ran near-identical stories. — [MM News](https://mmnews.tv/did-waqar-zaka-predict-bitcoin-and-crypto-price-crash/); [viralnom, 6 Aug 2024](https://www.viralnom.com/2024/08/06/followers-hail-waqar-zaka-for-accurate-bitcoin-value-drop/)

**Call C: Dec 2024 warning, reported as coming true when BTC fell below $80,000 "on a Friday".**
- The source is Samaa, as summarised by search results. The original wording of the call was not found. — [Samaa](https://samaa.tv/2087329695-waqar-zaka-s-prediction-comes-true-as-bitcoin-crashes-below-80-000)
- Binance shows the first sub-$80k print after Dec 2024 on Friday **28 Feb 2025** (low 78,259). This is probably the event Samaa meant, though the article date is unconfirmed (page returned 403). — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1740441600000&limit=16)

**Call D: BTC bottom not in; "at minimum" toward $48,888 before durable recovery.**
- Said in a Cointelegraph interview at Token2049 Singapore, Oct 2026, with BTC near $82,000. — [Finbold, 15 Dec 2026](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- Outcome on Binance: BTC was about 82,600–83,000 on 10 Oct 2026. It passed $48,888 during 4 Dec 2026 (low 42,000) and bottomed at 40,833 on 5 Dec 2026. It closed about 49,412 on 1 Jan 2027. — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1790812800000&limit=93)
- The direction was right and the level was passed about 7–8 weeks later.

**Call E: would buy BTC at $38,000; 2028 "the best year for Bitcoin"; turmoil before 2027.**
- Said on ARY News, 10 Dec 2026. — [ARY News](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)
- As of 1 Jan 2027, BTC has not touched $38,000 (period low 40,833). — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1790812800000&limit=93)

**Live trade: Dec 2026 long.**
- Entry $43,278, exit $45,068, about 9 minutes, +$41,015, per Finbold citing his screen, WEEX history and the stream. The trade date is not given explicitly. — [Finbold](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- Binance daily ranges include $43,278 on 4–6 Dec and 16 Dec 2026. — [Binance BTCUSDT 1d klines](https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1790812800000&limit=93)

**Own token: TenUp Smart (TUP).**
- Listed on OKEx 30 Sep 2021. Zaka presented it as powering "our upcoming DeFi and GameFi platform" with NED University's AR/VR lab. — [ProPakistani, 30 Sep 2021](https://propakistani.pk/2021/09/30/okex-officially-lists-pakistans-first-cryptocurrency-token-on-its-exchange/)
- Per CoinGecko as of 1 Jan 2027:
  - ATH $0.915 on 4 Dec 2018
  - ATL about $0.00000001 on 9 Feb 2023
  - current price $0.00245 (−99.7% from ATH)
  - FDV about $139.5k, total supply 57M, circulating supply not reported
  - trades only on Uniswap V2 and MEXC

  — [CoinGecko TenUp](https://www.coingecko.com/en/coins/tenup); [CoinGecko API](https://api.coingecko.com/api/v3/coins/tenup?localization=false&tickers=false&community_data=false&developer_data=false)

**Other:**
- Coinbase "waqarzaka (WAQARZAKA)" price-prediction pages cover an unrelated Base-chain meme token carrying his name. They are automated templates, not his calls, and no source links him to it. — [Coinbase](https://www.coinbase.com/price-prediction/base-waqarzaka-fc38)

### Inferences
- Pattern: his successful dated calls were **bearish BTC level calls** made when BTC was 25–40% above the target. They were hit on a wick weeks to months later (2024: about 51 days, −26%; 2026: about 55 days, −41%). A backtest should score such calls with explicit horizons. Without a horizon, a deep-level bearish call in a volatile asset will often "eventually" hit.
- Call A's timing success overlaps a news-driven crash (FTX). It shows no repeatable on-chain edge.
- Selection bias is severe: coverage reports only hits, so the base rate of his calls is unknown.

### Gaps
- No systematic archive of his calls, including misses, was found. His YouTube and X history was not retrieved, so the hit rate cannot be computed.
- The specific July 2022 month-ahead predictions, the FTT/Celsius warnings, and the CPI-pump call were not located with dates.
- Whether he promoted altcoins or "gems" beyond TenUp was not found. The ARY 2026 interview shows him telling retail to avoid coins other than BTC.
- TenUp's ATH date (2018) predates the 2021 OKEx listing. This may reflect an earlier thin market; unverified.

## 3. What channels and formats does he use, how large is his following, and what time horizons are his calls?

### Takeaway
He is a multi-platform influencer: YouTube live streams with live leveraged trading, Facebook videos, a private paid or course group, X, Instagram live, and Pakistani TV appearances (ARY). He is now also a fixture at exchange events (WEEX, Token2049). His calls range from minutes (live scalps) to weeks or months (level targets) to years (2028 thesis).

### Cited Findings
- Finbold reports more than 11 million followers across social media, and more than 2,000 live viewers on the Dec 2026 trade stream on YouTube. — [Finbold, 15 Dec 2026](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- Cointelegraph (21 Mar 2022) calls him a former reality-TV host with "millions of YouTube followers". During Pakistan's YouTube ban he was paid in BTC via Bitlanders and says his Bitcoin capital gains dwarfed his YouTube earnings. — [Cointelegraph, 21 Mar 2022](https://cointelegraph.com/news/crypto-stories-pakistani-crypto-billionaire-wants-his-country-to-be-less-reliant-on-credit)
- He used a Facebook video and a private group "he uses to guide crypto investors", which also teaches Metaverse/Web3. — [ProPakistani, 10 Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)
- He sold paid crypto courses: the NCCIA investigating officer found "the crypto course payments were voluntary". — [Dawn, 19 Jul 2026](https://www.dawn.com/news/2016582)
- His calls reach audiences on live TV. ProPakistani says he makes "predictions about crypto pumps and dumps on live television" (July 2022). In Dec 2026 he appeared on ARY News. — [ProPakistani, Aug 2022](https://propakistani.pk/2022/08/04/waqar-zakas-july-2022-crypto-predictions-turned-out-to-be-true/amp/); [ARY News](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)
- Competitions:
  - He won the WEEX "TradFi Masters" (stocks, gold, silver, commodities and crypto): a 74% return over 20 days, $74,000 profit on $100,000 starting capital, beating 2,000–3,000 entrants, with a 2026 Mercedes G-Wagon prize in Dubai. He had finished 8th the previous year. — [Express Tribune, 28 Jul 2026](https://tribune.com.pk/story/2620572/pakistani-crypto-expert-waqar-zaka-wins-global-tradfi-competition)
  - WEEX's own post says "12 Days"; Tribune does not reconcile this with its 20-day figure. — [Express Tribune](https://tribune.com.pk/story/2620572/pakistani-crypto-expert-waqar-zaka-wins-global-tradfi-competition)
- He appears at exchange events, per search summaries of listings: BeInCrypto names him among KOLs at WEEX's Token2049 Singapore presence, and WEEX announced a Zaka interview segment with Cointelegraph at its Agentic Day Amsterdam. — [BeInCrypto](https://beincrypto.com/weex-returns-token2049-singapore/); [Traders Union](https://tradersunion.com/news/brokers-news/show/2436045-weex-labs-hosts-ai-trading/)
- Time horizons:
  - minutes: a 9-minute scalp, and "within minutes" profits. — [Finbold](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/); [MM News](https://mmnews.tv/did-waqar-zaka-predict-bitcoin-and-crypto-price-crash/)
  - days: the 6–8 Nov 2022 call made 6 days ahead. — [ProPakistani](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/)
  - month-ahead: July 2022. — [ProPakistani](https://propakistani.pk/2022/08/04/waqar-zakas-july-2022-crypto-predictions-turned-out-to-be-true/amp/)
  - weeks to months: level targets.
  - multi-year: "2028 will be the best year for Bitcoin". — [ARY News](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)

### Inferences
- The live-trading content is a marketing format for the exchange used (WEEX). The competition "return" is a 12–20 day sample, and it is not evidence of a predictive edge on hourly/daily horizons.

### Gaps
- Exact current YouTube, X, Facebook and Instagram follower counts per platform were not retrieved. Only Finbold's aggregate "11M+" was found.
- Whether a paid Telegram or signal group currently exists, and its price, was not found.

## 4. What news sources, data sites and references does he point followers to?

### Takeaway
The only named data source in any coverage is Glassnode (on-chain data / "node map"). Everything else is narrative: FTX/Celsius-type event risk, US CPI, AI, quantum and cyber risk, and gold/silver as a hedge. No source shows him directing followers to specific news sites.

### Cited Findings
- Glassnode datasets and a Bitcoin node map. — [ProPakistani, 10 Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/); [ProPakistani, Aug 2022](https://propakistani.pk/2022/08/04/waqar-zakas-july-2022-crypto-predictions-turned-out-to-be-true/amp/)
- Macro data (US CPI) as a pump trigger, and counterparty-collapse warnings (FTT, Celsius), per a search summary of TechJuice. — [TechJuice](https://www.techjuice.pk/waqar-zaka-earns-over-7800-with-bitcoin-on-live-video/)
- Tech and cyber-risk narrative (AI, quantum computing, banking hacks, a "cyber pandemic") plus physical gold and silver. — [ARY News, 10 Dec 2026](https://arynews.tv/waqar-zaka-warns-of-bitcoin-market-turmoil-advises-investors-to-hold-physical-gold)
- Public debate: Cointelegraph/Token2049 interviews; WEEX trade history shown on stream. — [Finbold](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)

### Inferences
- Features a product could borrow "in his spirit":
  - Glassnode-style on-chain metrics
  - a US CPI release-day event flag
  - exchange or counterparty stress news flags
  - repeated-digit or round-number levels as candidate support/resistance. This last one is testable as a generic "round-number magnet" hypothesis, not as his rule.

### Gaps
- No evidence that he cites CoinGlass liquidation maps, TradingView setups, funding rates, ETF flows, or specific news outlets. This is unconfirmed either way.

## 5. What is reported about conflicts of interest, paid promotions, his own projects, regulatory actions and investigations?

### Takeaway
The FIA/NCCIA cryptocurrency case (Rs86m, opened 2022) ended with his **discharge on 19 Jul 2026**, after the agency withdrew for lack of evidence. He ran his own token (TenUp, −99.7% from ATH) and sold paid courses. His recent trading showcases and trophies are on WEEX, with appearances at WEEX-sponsored events. No formal paid-ambassador deal was found.

### Cited Findings
**FIA case, 2022:**
- The FIA inquiry started from a Financial Monitoring Unit (FMU) source report. Over three years, his account had Rs86.1m in credits and Rs87.1m in debits, via foreign remittances and cheque clearing, moved on to family accounts. — [Dawn, 22 Dec 2022](https://www.dawn.com/news/1727704)
- It also alleged Rs6.8m in social-media charity/crowdfunding and that "the accused also promotes cryptocurrency like Bitcoin". Charges were under PECA 2016, the PPC, AML Act 2020, and FERA 1947. — [Dawn, 22 Dec 2022](https://www.dawn.com/news/1727704)
- A Karachi judicial magistrate issued a non-bailable arrest warrant (22 Dec 2022). Dawn described him as "allegedly absconding". — [Dawn, 22 Dec 2022](https://www.dawn.com/news/1727704); [Geo](https://www.geo.tv/latest/460367-waqar-zakas-non-bailable-arrest-warrant-issued-in-cryptocurrency-scam)
- A further NBW followed. — [Dawn](https://dawn.com/news/1731030/nbw-out-against-waqar-zaka-in-rs86m-crypto-scam)
- The amount is reported differently: Arab News quotes the warrant as citing Rs173m ($7.6m) in transactions, versus Rs86m in Dawn. — [Arab News, 23 Dec 2022](https://www.arabnews.pk/node/2220756/pakistan)

**Earlier ruling, 2022:**
- A May 2022 magistrate ruling criticised the FIA Cyber Crime Wing's money-laundering charges and ordered an impartial investigation. — [ProPakistani, 26 May 2022](https://propakistani.pk/2022/05/26/sindh-court-confirms-fia-cyber-crime-wing-lied-about-waqar-zaka/)

**Zaka's response:**
- He denied any scam and asked, "Any person who is involved in money laundering, does he bring money to a Pakistani bank". He said his wealth was declared to the FBR and that an earlier money-laundering case was dismissed in April 2022. — [Arab News, 23 Dec 2022](https://www.arabnews.pk/node/2220756/pakistan)

**Resolution, 2026:**
- On 19 Jul 2026 Judicial Magistrate (East) Gulraiz Memon allowed the NCCIA to withdraw under CrPC s.494. Zaka was discharged because no charge had been framed. — [Dawn, 19 Jul 2026](https://www.dawn.com/news/2016582)
- The NCCIA said "no admissible digital forensic evidence exists"; the transactions went through regular banking channels; no victim came forward. The IO found course payments "voluntary", with no dishonest intent or PECA-type fraud. — [Dawn, 19 Jul 2026](https://www.dawn.com/news/2016582)

**A second case:**
- ProPakistani reported "another cryptocurrency case" (23 Dec 2022). Its outcome was not established beyond the 2026 discharge in the Rs86m case. — [ProPakistani, 23 Dec 2022](https://propakistani.pk/2022/12/23/waqar-zaka-in-hot-waters-again-in-another-cryptocurrency-case/)

**Own projects:**
- TenUp Smart (TUP) token, listed on OKEx 2021, now about −99.7% from ATH. — [ProPakistani](https://propakistani.pk/2021/09/30/okex-officially-lists-pakistans-first-cryptocurrency-token-on-its-exchange/); [CoinGecko](https://www.coingecko.com/en/coins/tenup)
- A short-lived hydropower mining farm. — [Cointelegraph, 2022](https://cointelegraph.com/news/crypto-stories-pakistani-crypto-billionaire-wants-his-country-to-be-less-reliant-on-credit)
- Proposals for a Pakistan national crypto to pay off debt ("Tehreek-e-Tech", 2019; "$4 billion" claim). — [TechJuice](https://techjuice.pk/if-imran-khan-launches-pakistans-own-cryptocurrency-it-can-pay-foreign-debts-waqar-zaka); [Daily Times](https://dailytimes.com.pk/375662/waqar-zaka-to-launch-cryptocurrency-to-help-pakistan-pay-off-its-debts/amp)

**Exchange ties:**
- The WEEX competition win and trades shown live on WEEX. Finbold's article names WEEX throughout without a sponsorship disclosure. — [Finbold](https://finbold.com/waqar-zaka-makes-41015-with-a-live-bitcoin-long-on-weex-during-the-sell-off/)
- WEEX bills itself as a "most KOL friendly exchange" in its own press release. — [The Defiant press release](https://thedefiant.io/news/press-releases/weex-powers-blockchain-life-2025-in-dubai-strengthening-ties-with-local-community-as-most-kol-friendly-exchange)
- WEEX's named global ambassador is Michael Owen, not Zaka. — [Cointelegraph press release](https://cointelegraph.com/press-releases/weex-partners-with-michael-owen-to-champion-their-crypto-trading-experiences)

**Media tone:**
- A ProPakistani reader alleged the site was paid to promote his group. This is an unverified commenter claim. Much of the "prediction came true" coverage (Samaa, MM News, viralnom) is near-identical promotional copy. — [ProPakistani comments, Nov 2022](https://propakistani.pk/2022/11/10/waqar-zaka-makes-another-successful-prediction-about-crypto-crash/); [MM News](https://mmnews.tv/did-waqar-zaka-predict-bitcoin-and-crypto-price-crash/)

### Inferences
- There is a potential conflict of interest: live high-leverage wins on a specific exchange work as marketing for that exchange, whether or not he is paid. No reputable source establishes paid promotion.
- The legal matter is formally closed (discharge, with no finding on the merits either way). It should not be described as a conviction or an acquittal.

### Gaps
- No SECP action naming Zaka was found.
- The fate of the "second case" (Dec 2022) is unclear.
- There is no disclosure of any WEEX compensation or affiliate arrangement.

## 6. What Pakistani regulatory context (SBP, SECP, PVARA, 2024–2026) is relevant?

### Takeaway
Pakistan moved from hostility to crypto (SBP warnings; virtual assets "not legal tender"; the FIA treating Bitcoin promotion as a red flag in 2022) to formal regulation in 2025. The steps were the Pakistan Crypto Council (Mar 2025) and the PVARA ordinance (Jul 2025), with a reported Virtual Assets Act in 2026. This aligns with what Zaka long campaigned for (legalisation, a national Bitcoin reserve).

### Cited Findings
- In 2022 the SBP said the "risk associated with cryptocurrencies outweighed its benefits". Virtual assets are not legal tender. — [Arab News, 23 Dec 2022](https://www.arabnews.pk/node/2220756/pakistan)
- Zaka petitioned against the 2017/18 Bitcoin ban. Cointelegraph says he "won" and obtained an order that crypto mining or investing is not criminal unless tied to illegal activity. This is his account as relayed by Cointelegraph, not independently verified. — [Cointelegraph, 21 Mar 2022](https://cointelegraph.com/news/crypto-stories-pakistani-crypto-billionaire-wants-his-country-to-be-less-reliant-on-credit)
- Pakistan Crypto Council, launched 14 Mar 2025, per search-result summaries: chaired by Finance Minister Muhammad Aurangzeb, with CZ and Michael Saylor as advisers. — [Cryptonews](https://cryptonews.com/news/pakistan-creates-digital-assets-regulator-pvara-to-oversee-crypto-industry/); [Cointelegraph](https://cointelegraph.com/news/pakistan-launches-crypto-regulator-digital-assets)
- PVARA, per search-result summaries:
  - created by Ordinance No. VII of 2025, signed 8 Jul 2025 (the cabinet approved it the same day)
  - chaired by Bilal bin Saqib, minister of state for crypto and blockchain
  - first board meeting 26 Aug 2025
  - invited licensing applications in Sep 2025, citing about 40 million local users

  — [ProPakistani, 8 Jul 2025](https://propakistani.pk/2025/07/08/cabinet-approves-formation-of-pakistan-virtual-assets-regulatory-authority/); [The Block, 14 Sep 2025](https://www.theblock.co/news/regulation/2025-09-14-pakistans-crypto-regulator-invites-crypto-firms-to-get-licensed-serve-40-million-local-users-370565)
- PVARA's chair outlined market-growth plans at Binance Blockchain Week (Dec 2025). — [Profit/Pakistan Today, 5 Dec 2025](https://profit.pakistantoday.com.pk/2025/12/05/pvara-chair-outlines-pakistans-vision-for-crypto-market-growth-at-binance-blockchain-week/)
- One search-result summary said Parliament enacted a "Virtual Assets Act 2026". It was not verified against a primary source. — [Wikiwand: PVARA](https://www.wikiwand.com/en/articles/Pakistan_Virtual_Assets_Regulatory_Authority)
- Zaka has advocated a national Bitcoin reserve to cut IMF reliance. He was recognised by the Khyber-Pakhtunkhwa government for crypto/blockchain initiatives. — [Express Tribune, 28 Jul 2026](https://tribune.com.pk/story/2620572/pakistani-crypto-expert-waqar-zaka-wins-global-tradfi-competition)

### Inferences
- The regulatory shift probably reduced legal exposure for crypto promotion in Pakistan. The NCCIA's 2026 withdrawal came after PVARA's creation, but no source links the two.

### Gaps
- No source found ties Zaka to any formal PCC or PVARA role.
- The exact text and date of the "Virtual Assets Act 2026" were not verified.
- The SBP's 2018 banking circular and the Sindh High Court crypto-petition proceedings (2021–22) were not retrieved in this pass.
