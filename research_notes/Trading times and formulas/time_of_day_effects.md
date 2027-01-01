# Intraday and Calendar Timing Effects in Crypto Markets (state as of 30 Dec 2026)

Scope: when crypto prices move, when liquidity is best, and whether time-of-day returns are predictable. The aim is to pick (a) two prediction issuance times per day for a ~12h-horizon model on BTC/ETH/liquid Binance altcoins and (b) the best execution windows. This is requirements research, not investment advice.

Evidence labels used on every item:
- **[PR]**: peer-reviewed journal
- **[WP]**: working paper or preprint (SSRN/arXiv), not yet peer-reviewed
- **[IND]**: industry research (Kaiko, Amberdata, ParaFi, Block Scholes)
- **[OFF]**: official exchange, central bank or statistics documentation
- **[PRAC]**: practitioner blog or media; weakest evidence

Time convention: UTC, with Pakistan time (PKT = UTC+5, no daylight saving) in brackets. US clocks change, so US-anchored events move by one hour in UTC:
- **US winter (EST, UTC−5):** in force now, until 14 Mar 2027 and again from 7 Nov 2027.
- **US summer (EDT, UTC−4):** 14 Mar to 7 Nov 2027 ([cronista](https://www.cronista.com/en/today/under-the-uniform-time-act-clocks-will-move-forward-one-hour-starting-on-this-date/); [legalunitedstates](https://legalunitedstates.com/?p=89639)).

---

## 1. Hour-of-day effects in returns, volatility, volume and spreads (BTC/ETH/alts), and US vs Asian hours after the spot ETFs

### Takeaway
Volume and volatility follow a robust daily pattern. They are lowest in the late-US-evening/early-Asia hours and highest around the US equity open, and US-hours concentration grew after the Jan 2024 spot ETFs. Return patterns are different. No peer-reviewed study finds a persistent hour-of-day return effect, and practitioner and industry analyses disagree on whether BTC gains come in US hours or overnight/Asian hours. The answer flips by sample period, so a model should not hard-code a session direction bias.

### Cited Findings
**Peer-reviewed baseline (pre-2019 data; whether it still holds is uncertain)**
- **[PR]** Baur, Cahill, Godfrey & Liu (2019), *Finance Research Letters* 31:78–92: >15 million observations from 7 continuously traded Bitcoin exchanges. They find "time-varying effects but no consistent or persistent patterns" in returns and conclude Bitcoin markets are efficient in this respect. Trading activity is persistently lower in local evening hours and on weekends, and higher when US stock exchanges are open. USD-denominated exchanges show stronger patterns than JPY/CNY ones. — [EconPapers](https://econpapers.repec.org/RePEc:eee:finlet:v:31:y:2019:i:c:p:78-92); [UWA repository](https://research-repository.uwa.edu.au/en/publications/bitcoin-time-of-day-day-of-week-and-month-of-year-effects-in-retu/); [UCD working-paper PDF](https://researchrepository.ucd.ie/server/api/core/bitstreams/3fe12e0f-f1c4-4226-937e-b7fc034dfcd9/content); summary at [Quantpedia](https://quantpedia.com/are-there-any-simple-calendar-effects-in-bitcoin-market/)
- **[PR]** Eross, McGroarty, Urquhart & Wolfe (2019), "The intraday dynamics of Bitcoin," *Research in International Business and Finance* 49:71–81. Data: Bitstamp tick data in GMT, aggregated to 5 minutes.
  - Volume builds through the day and drops from roughly 16:00 GMT [21:00 PKT] until midnight, a pattern similar to FX markets.
  - Realised volatility is fairly flat but peaks at the opening times of the three major stock markets.
  - Liquidity is thin in the early morning.
  - Returns rose over the sample, while volume, volatility and liquidity varied substantially over time. The results support the mixture-of-distributions hypothesis.
  - Sources: [Southampton ePrints](https://eprints.soton.ac.uk/429352/); [EconPapers](https://econpapers.repec.org/RePEc:eee:riibaf:v:49:y:2019:i:c:p:71-81)

**Industry and practitioner evidence on US vs Asian/overnight hours (2024–2026)**
- **[IND]** Kaiko (27 Jun 2024), Q1 2024 data:
  - The busiest weekday hour for BTC volume was 15:00–16:00 UTC [20:00–21:00 PKT], around the New York open. The second busiest was 20:00–21:00 UTC [01:00–02:00 PKT], the US close in winter time, with >$17.6bn weekday volume in Q1 2024.
  - The US-close hour's share of all BTC volume rose to 6.7% in Q1 2024 from 4.5% in Q4 2023.
  - Binance's average hourly volume peaks around the US open and falls through the rest of the day.
  - Source: [Kaiko – BTC ETFs' Impact on Spot Market Structure](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)
- **[IND via media]** Kaiko data reported by Bloomberg: 46% of 2024's cumulative BTC volume (Jan–Apr) traded in US hours, a record that Kaiko linked to the spot ETFs. — [Bloomberg, 21 May 2024](https://www.bloomberg.com/news/articles/2024-05-21/share-of-bitcoin-volume-during-us-market-hours-surges-to-record); [Kitco, 2 Jul 2024](https://www.kitco.com/news/article/2024-07-02/bitcoin-etfs-have-fundamentally-changed-crypto-trading-landscape-kaiko)
- **[IND via media; not verified at source]** Kaiko data reported in April 2026:
  - US session about 47% of global BTC spot volume, up from about 38% before the ETFs.
  - Asia-Pacific down from 29.6% to 22.6%; Europe down from about 32% to about 30.5%.
  - The article returned HTTP 403, so these figures come from search snippets only. — [The Crypto Times, 4 Apr 2026](https://www.cryptotimes.io/2026/04/04/blackrock-takes-on-binance-as-bitcoin-trading-shifts-to-etfs/)
  - A different outlet says Asian hours have regained about 30% of BTC/ETH/SOL spot volume. That contradicts the figures above, and its date and method are unclear. — [Yellow.com](https://yellow.com/news/asian-trading-hours-overtake-us-in-bitcoin-ether-and-solana-spot-trading-volumes)
- **[IND]** ParaFi (S. Dramen, 26 Aug 2026). Data: hourly Coinbase BTC/USD, 11 Jan 2021–24 Aug 2026.
  - Of 85 weeks with a ≥10% one-way move, 51 (~60%) had most of their variance in Asia/overnight sessions.
  - US-cash-hours share of variance in those weeks rose from 24% before the Jan 2024 ETF listings to 33% after.
  - Sessions are defined in New York time: NYSE 09:30–16:00 ET; US evening 16:00–20:00 ET (19:00 in winter); Asia/overnight from then until the NYSE open.
  - Source: [ParaFi Signals](https://parafi.com/signals/bitcoin-biggest-moves-market-hours)
- **[PRAC]** Falkenstein (1 Aug 2025), sample from about 2017:
  - Nearly all BTC/ETH total return came outside NYSE hours: about +48 bp overnight vs about −2 bp intraday on average.
  - Intraday returns were negative in the second half of the sample. Night returns "more clearly dominated" over the past ~3 years.
  - The overnight effect is 3–4× larger on weekends.
  - Source: [Falkenblog – Overnight Crypto Returns](https://efalken.substack.com/p/overnight-crypto-returns)
- **[PRAC/media]** Coverage of the Nicholas "AfterDark" bitcoin ETF (NGHT), which holds BTC exposure only outside US hours:
  - A Bespoke/Bloomberg calculation reportedly found cumulative IBIT overnight returns of about +200% since Jan 2024, vs just over +40% buy-and-hold.
  - The same coverage notes the pattern "hasn't been the case for most of the past year."
  - Sources: [MarketScreener](https://www.marketscreener.com/news/why-is-an-etf-seeking-to-capture-bitcoin-s-night-premium-ce7e50dedc8bf221); [Yahoo Finance](https://finance.yahoo.com/news/theres-proposed-etf-people-think-163207083.html)
- **[PRAC/media]** Accounts that contradict the overnight-premium view:
  - Zerocap and others (2024): BTC posted larger gains in US hours than in Asian/European sessions after Nov 2022. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-price-united-states-market-hours-researcher-btc)
  - For 2025: BTC about +8% in US hours, about +3% in European hours and about −1 to −2% in Asian hours (single source). — [CryptoRank](https://cryptorank.io/es/news/feed/5dd4f-bitcoin-us-trading-hours-strength-2025)
- **[PRAC/media]** Bitcoin volatility is more pronounced in US trading hours. — [InvestmentNews](https://www.investmentnews.com/alternatives/bitcoin-volatility-is-more-pronounced-in-us-trading-hours/251428); [Blockworks](https://blockworks.co/news/bitcoin-trading-activity)

**Minute-of-hour microstructure (2021–2024 data)**
- **[WP]** Kim & Hansen (arXiv, Jul 2026), "The Quarter-Hour Effect". Data: Binance USDT-margined perpetuals on BTC, ETH, XRP, SOL, DOGE and ADA, 1 Jan 2021–31 Oct 2024.
  - Volatility and volume burst periodically at 1-minute, 5-minute and quarter-hour marks (:00, :15, :30, :45). The authors attribute this to algorithmic trading, because trade-size roundness drops during the bursts.
  - Opening returns are predictable out of sample.
  - Source: [arXiv 2607.09426](https://arxiv.org/abs/2607.09426); [HTML v2](https://arxiv.org/html/2607.09426v2)

### Inferences
- Treat volume/volatility seasonality as a reliable feature. Treat hour-of-day return direction as unreliable: the sign changed across 2017–2023, 2024 and 2025 depending on source and session definition.
- "US hours = more volatility and volume" is now well supported. "US hours = up, Asia = down", or the reverse, is not.
- Altcoins: Kim & Hansen show the same microstructure seasonality in XRP, SOL, DOGE and ADA perps as in BTC/ETH. Altcoins plausibly share BTC's hourly volume profile, but I found no altcoin-specific hour-of-day return study for 2024–2026.

### Gaps
- No peer-reviewed hour-of-day *return* study using post-ETF (2024–2026) data was found. The newest return claims are industry or practitioner work.
- An unattributed search snippet claimed average overnight BTC returns of 0.093% vs −0.029% in US hours on 2018–2023 5-minute data. I could not identify the original study, so it is excluded from the findings.
- Hour-of-day bid-ask spread figures for Binance after 2024 were not found in public sources (Kaiko and Amberdata publish them behind paywalls).

---

## 2. Session effects: Asia, Europe, US and their overlaps; US equity open and close; CME crypto hours

### Takeaway
The US cash open is the single most active hour for crypto volume:
- **US winter time:** 14:30 UTC [19:30 PKT]
- **US summer time:** 13:30 UTC [18:30 PKT]

The US cash close is the second most active. Asia/overnight still hosts a disproportionate share of the largest weekly moves. Since 29 May 2026, CME crypto futures and options trade 24/7, so the classic weekend "CME gap" should stop forming.

### Cited Findings
**Session clock (UTC [PKT])**

| Session / event | US winter (EST) | US summer (EDT, 14 Mar–7 Nov 2027) | Source |
|---|---|---|---|
| Asia session (brief's definition) | 00:00–08:00 [05:00–13:00] | same | task convention |
| Europe session (brief's definition) | 07:00–16:00 [12:00–21:00] | same | task convention |
| NYSE cash open (09:30 ET) | 14:30 [19:30] | 13:30 [18:30] | NYSE 09:30–16:00 ET per [ParaFi](https://parafi.com/signals/bitcoin-biggest-moves-market-hours); DST dates per [cronista](https://www.cronista.com/en/today/under-the-uniform-time-act-clocks-will-move-forward-one-hour-starting-on-this-date/) |
| NYSE cash close (16:00 ET) | 21:00 [02:00 next day] | 20:00 [01:00 next day] | same |
| Kaiko "US close" volume hour (15:00–16:00 NY) | 20:00–21:00 [01:00–02:00] | 19:00–20:00 [00:00–01:00] | [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure) |

The brief's "US 13:30–21:00 UTC" mixes the summer open with the winter close. The real window is 14:30–21:00 UTC in winter and 13:30–20:00 UTC in summer.

**Findings**
- **[IND]** The busiest BTC hour was 15:00–16:00 UTC in Q1 2024 (winter). The 20:00–21:00 UTC US-close hour was second. Binance hourly volume peaks around the US open. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)
- **[PR]** Volatility peaks at the opening times of the three major stock markets: Asia, Europe and the US. — [Eross et al. 2019](https://eprints.soton.ac.uk/429352/)
- **[IND]** Asia/overnight sessions hosted most of the variance in 51 of 85 large-move weeks (2021–2026). The US-hours share rose after the ETFs, from 24% to 33%. — [ParaFi](https://parafi.com/signals/bitcoin-biggest-moves-market-hours)
- **[OFF]** CME 24/7 crypto trading went live at 16:00 CT on Friday 29 May 2026 on CME Globex [21:00 UTC / 02:00 PKT, 30 May].
  - It covers crypto futures and options; Bitcoin Volatility futures also trade 24/7.
  - Weekend and holiday trades still clear and settle on the next business day.
  - Sources: [CME press release, 1 Jun 2026](https://www.cmegroup.com/media-room/press-releases/2026/6/01/cme-group-announceslaunchof247cryptocurrencyfuturesandoptionstra); [CME 24/7 product page](https://cmegroup.com/markets/cryptocurrencies/24-7-crypto-trading.html)
- **[PRAC/media]** CME keeps at least a two-hour weekly maintenance window over the weekend. Some clients may stay on five-day access. — [Bloomberg, Feb 2026](https://www.bloomberg.com/news/articles/2026-02-19/cme-group-moves-closer-to-24-7-crypto-derivatives-trading); [The Block](https://www.theblock.co/news/business/2026-04-07-cme-group-24-7-crypto-derivatives-trading-may-29-avalanche-sui-contracts-396534)
- **[IND]** US exchanges' share of BTC liquidity was 45% from Oct 2023 onward, vs 35% a year earlier. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)

### Inferences
- The Europe–US overlap concentrates volume and information flow. It runs roughly 12:30/13:30 UTC (US data) to 16:00 UTC [17:30/18:30–21:00 PKT].
- The US close hour is a secondary liquidity spike, driven partly by ETF NAV/closing-auction hedging per Kaiko's framing.
- Practitioner "CME gap fill" features built on pre-June-2026 data will not carry forward. Any model feature based on the CME Friday-close/Sunday-open gap should be retired or restricted to the 2-hour maintenance window.
- Asia/overnight remains a high-risk period. It is not "quiet": the biggest weekly moves still most often unfold there.

### Gaps
- No post-May-2026 study yet measures how 24/7 CME changed weekend volume, volatility or basis.
- The exact CME weekend maintenance window time was not confirmed from CME's own page.
- The CME CF Bitcoin Reference Rate window, used for CME settlement and ETF NAV, was not researched.

---

## 3. Scheduled events and their clock times

### Takeaway
A small set of fixed-time events cluster volatility:
- US CPI and NFP at 08:30 ET
- FOMC statement at 14:00 ET and press conference at 14:30 ET
- Perpetual funding at 00:00, 08:00 and 16:00 UTC
- Deribit expiry at 08:00 UTC, priced as a TWAP of 07:30–08:00 UTC
- The 00:00 UTC daily candle

Of these, CPI is the only macro release with robust high-frequency evidence of moving BTC. Funding-time price effects are statistically detectable but economically small.

### Cited Findings
**Event clock (UTC [PKT])**

| Event | US winter (EST) | US summer (EDT) | Source |
|---|---|---|---|
| US CPI and Employment Situation (NFP), 08:30 ET | 13:30 [18:30] | 12:30 [17:30] | **[OFF]** [BLS 2027 schedule](https://www.bls.gov/schedule/2027/); [BLS CPI schedule](https://www.bls.gov/schedule/news_release/cpi.htm); [BLS Employment Situation schedule](https://www.bls.gov/schedule/news_release/empSit.htm) |
| FOMC statement, 14:00 ET | 19:00 [00:00 next day] | 18:00 [23:00] | **[OFF]** [Federal Reserve, 5 Sep 2025](https://www.federalreserve.gov/newsevents/pressreleases/monetary20250905a.htm) |
| FOMC press conference, 14:30 ET | 19:30 [00:30 next day] | 18:30 [23:30] | same |
| Binance perpetual funding (default 8h) | 00:00, 08:00, 16:00 [05:00, 13:00, 21:00] | same | **[OFF]** [Binance FAQ](https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031) |
| Deribit options and futures expiry (daily, weekly on Fridays, monthly on the last Friday) | 08:00; settlement = 30-min index TWAP 07:30–08:00 [13:00; 12:30–13:00] | same | **[OFF]** [Deribit support](https://support.deribit.com/hc/en-us/articles/25944688876957-Contract-Introduction-Policy) |
| Daily candle close (UTC day boundary) | 00:00 [05:00] | same | inference, see Gaps |

**FOMC 2027 dates [OFF]** (revised tentative schedule; decisions announced on day 2): Jan 26–27, Mar 16–17, Apr 27–28, Jun 8–9, Jul 27–28, Sep 14–15, Oct 26–27 and Nov 16–17. The Oct meeting is a strategy meeting, and the Fed says it will not announce a decision then. — [Federal Reserve, 12 Nov 2026](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261112a.htm); [FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- An earlier schedule included Dec 7–8 2027 but the revision omits it.

**BLS 2027 dates [OFF]** (all 08:30 ET; check the live calendar because listings showed some inconsistencies):
- **CPI:** Dec-2026 CPI on 13 Jan 2027; Jan CPI on 11 Feb; Feb CPI on 10 Mar.
- **NFP (Employment Situation):** Jan NFP on 5 Feb 2027.
- Source: [BLS 2027 schedule](https://www.bls.gov/schedule/2027/)

**Macro-news effects**
- **[WP, NY Fed Staff Report 1052]** Using intraday data, Bitcoin is "orthogonal" to all macro news considered except CPI. BTC does not respond to unexpected short-rate changes, and its response to policy-path news is not robust. — [NY Fed SR 1052](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1052.pdf); [Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2023/02/is-there-a-bitcoin-macro-disconnect/)
- **[IND, secondary]** Block Scholes, as reported by FinanceFeeds:
  - CPI surprises explained about a quarter of BTC's first-hour return variation in a sample starting 2020.
  - A 1-point upside surprise was associated with about a −5.5% next-hour move.
  - The sensitivity has since faded.
  - Source: [FinanceFeeds](https://financefeeds.com/how-macro-events-move-crypto/)
- **[WP, secondary summary]** A 2015–2025 study using CoinDesk data finds crypto volatility, volume and bid-ask spreads rise around FOMC, CPI and NFP releases. Non-headline CPI/NFP surprises matter more than headline ones. — [RWA Times summary](https://rwatimes.substack.com/p/how-do-cryptocurrencies-price-economic)
- **[PRAC]** Interdax (hourly BTC-USD from 2019): abnormal volatility in the hour before and during FOMC statements. — [Interdax / Medium](https://medium.com/interdax/how-do-fomc-announcements-affect-bitcoin-9f975de87cb3)
- **[WP, thesis]** A NOVA thesis finds no significant BTC reaction to Fed/ECB announcements. — [NOVA RUN](https://run.unl.pt/server/api/core/bitstreams/a28b97c5-2eea-4448-96bb-db7526af22ed/content)
- **[PR]** A 2025 study comparing BTC and ETH volatility around US, German and Japanese releases finds ETH more sensitive to US news. — [IDEAS/RePEc](https://ideas.repec.org/a/eee/reveco/v103y2025ics1059056025006720.html)

**Funding mechanics and funding-time behaviour**
- **[OFF]** Binance funding mechanics:
  - Only positions open at the funding timestamp pay or receive; settlement can deviate up to 15 seconds.
  - Funding = averaged premium index + clamp(interest − premium, ±0.05%). Interest is 0.01% per 8h for most contracts.
  - Binance can move a contract to 4-hour or 1-hour funding when the rate hits its cap or floor.
  - Source: [Binance FAQ](https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031); [Binance funding-frequency announcement, 2025](https://www.binance.com/en/support/announcement/3243c81a35bd4f0c86a37315c3dc96cc)
- **[WP]** Binance funding is a time-weighted average of the premium over the 8h period, not a single-instant print. This weakens the incentive for last-minute manipulation. — [He, Manela & Ross, "Fundamentals of Perpetual Futures"](https://arxiv.org/pdf/2212.06888)
- **[PR, MDPI]** Intraday funding-rate spreads show statistically significant patterns tied to settlement mechanics and peak about 2 hours after standard settlement times. The effects are "statistically significant but economically modest." — [IJFS 14(5):103](https://www.mdpi.com/2227-7072/14/5/103)
- **[WP]** Excluding the three funding-settlement quarter-hours (00:00, 08:00, 16:00 UTC) leaves the quarter-hour return/volatility pattern "essentially unchanged." Funding times are therefore not the source of the clock-time effects. — [Kim & Hansen 2026](https://arxiv.org/html/2607.09426v2)
- **[PRAC]** A 14-week event-study log failed to isolate a causal price-pressure effect at funding settlement. The 00:00 UTC slot is confounded with the generic hour/day boundary. — [GitHub: funding-rate-event-study](https://github.com/jienotas/funding-rate-event-study)

**Deribit settlement**
- **[OFF]** Deribit runs a daily 08:00 UTC mark-to-market for futures and perpetuals. Orders are rejected during that settlement window. — [Deribit support](https://support.deribit.com/hc/en-us/articles/29734325712413)

### Inferences
- 08:00 UTC [13:00 PKT] stacks three events: Deribit expiry/settlement, Binance funding and the European morning. 00:00 UTC [05:00 PKT] stacks the daily candle close and funding.
- These are poor *issuance* instants because of price noise at a mechanical boundary. They are good *anchors*: issue a few minutes after them, once settlement prices are known.
- For a 12h horizon, CPI days are the main scheduled risk; FOMC is weaker for BTC per the NY Fed. Both should be modelled as event flags or calendar features fed from the BLS and Fed calendars, not ignored.

### Gaps
- I did not fetch an official Binance kline/API page confirming that daily candles close at 00:00 UTC. The convention is near-universal, but it is unsourced here.
- I found no study isolating BTC price drift specifically in the 30 minutes before Deribit's 08:00 UTC expiry, the so-called max-pain or pinning effect. Claims about it are media commentary only.
- I did not check Bybit and OKX funding timestamps directly. They are commonly also 00:00, 08:00 and 16:00 UTC, but that is unverified.

---

## 4. Day-of-week, weekend, month-of-year and turn-of-month effects

### Takeaway
Weekend *activity and liquidity* effects are robust and strengthened after the ETFs: weekends fell to 16% of BTC volume in 2024. Day-of-week *return* effects are unstable and mostly vanish when the sample changes. Weekend crypto volatility has carried information for Monday TradFi risk since late 2023. Month and turn-of-month evidence is thin and contradictory.

### Cited Findings
**Weekend activity and liquidity**
- **[PR]** Baur et al. (2019): lower weekend trading activity on all exchanges and no persistent day-of-week return pattern. One summary notes a "higher Monday return" effect in some sub-samples. — [Quantpedia summary](https://quantpedia.com/are-there-any-simple-calendar-effects-in-bitcoin-market/); [EconPapers](https://econpapers.repec.org/RePEc:eee:finlet:v:31:y:2019:i:c:p:78-92)
- **[IND]** Weekend share of BTC volume was 16% in 2024, an all-time low and down from a 28% peak in 2019. Kaiko partly attributes the drop to ETFs trading only on weekdays. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)
- **[IND, secondary, conflicting]** Amberdata (Sep 2025; Binance BTC/FDUSD, 1 Jul–12 Aug 2025) reportedly found weekend order-book depth slightly *above* the weekday average.
  - Other Amberdata notes say liquidity "thins" on weekends and shrinks outside overlapping financial-centre office hours.
  - The original report URL now redirects to Kaiko's announcement of its Amberdata acquisition, so it could not be read.
  - Sources: [Amberdata report landing page](https://go.amberdata.io/the-rhythm-of-liquidity-temporal-patterns-in-market-depth-amberdata-1); [Amberdata weekly snapshot](https://blog.amberdata.io/amberdata-digital-asset-snapshot-crypto-markets-tighten-as-btc-funding-flips-positive); [Kaiko–Amberdata acquisition](https://www.kaiko.com/news/kaiko-acquires-amberdata-in-landmark-digital-asset-data-consolidation)

**Day-of-week returns and volatility**
- **[PR]** Kinateder & Papavassiliou (2021, *FRL*):
  - No classical day-of-week effect in BTC returns, but significantly lower risk over the weekend.
  - No Halloween effect; a *reverse* January effect.
  - Sources: [Quantpedia summary](https://quantpedia.com/are-there-any-simple-calendar-effects-in-bitcoin-market/); [UNED – calendar anomalies](https://portalcientifico.uned.es/documentos/653bfc548e0df037b36df52b?lang=eu)
- **[PR]** Ma & Tanizaki (2019, *RIBAF* 49:127–136): significantly high volatility on Monday and Thursday. The return day-of-week effect "varies with sample periods." — [DOI 10.1016/j.ribaf.2019.02.003](https://doi.org/10.1016/j.ribaf.2019.02.003); [IDEAS](https://ideas.repec.org/a/eee/riibaf/v49y2019icp127-136.html)
- **[PR]** Aharon & Qadan (2019, 2010–2017 data): day-of-week anomaly in both returns and volatility, with Monday prominent. — [Haifa CRIS](https://cris.haifa.ac.il/en/publications/bitcoin-and-the-day-of-the-week-effect/)
- **[WP]** Stochastic-volatility study (2013–2019): larger returns on Friday, higher volatility on Thursday, smaller volatility on Saturday and Sunday. — [arXiv 2111.15351](https://arxiv.org/pdf/2111.15351)
- **[PRAC]** Falkenstein:
  - Overnight (non-NYSE-hours) crypto returns are 3–4× larger on weekends.
  - Night returns are smaller on Wednesday and Thursday nights.
  - Low intraday returns are driven by Tuesday and Thursday.
  - Source: [Falkenblog](https://efalken.substack.com/p/overnight-crypto-returns)

**Weekend crypto volatility and Monday risk (post-2024)**
- **[WP]** Ebadollahyvahed & Umeorah (arXiv, 26 Oct 2026); daily data for BTC, ETH, XRP vs the S&P 500, gold and Treasuries, 2017–2026:
  - Weekend crypto volatility's predictive content for Monday TradFi variance is "weak before 2024 but significant thereafter."
  - A 1-standard-deviation rise in the weekend crypto factor goes with 27–54% higher fitted Monday variance, and it cuts out-of-sample QLIKE loss by 11–22%.
  - The structural break falls in late 2023.
  - Source: [arXiv 2610.35702](https://arxiv.org/abs/2610.35702)
- **[WP, cited secondhand]** Mourey et al. (2025): weekend crypto returns predict Monday equity returns, with a structural change around the 2022 LUNA collapse. — cited in [arXiv 2610.35702](https://arxiv.org/abs/2610.35702)

**Month and turn-of-month**
- **[PR]** Vasileiou (2023, *IJBAAF* 13(3):388–402): BTC/ETH's most profitable 4-day windows straddle month-end and the first days of the next month, found by optimisation and therefore at risk of data-mining. — [IDEAS](https://ideas.repec.org/a/ids/injbaf/v13y2023i3p388-402.html); [Inderscience](https://www.inderscience.com/info/inarticle.php?artid=129336)
- **[PR]** A 2024 study of BTC and NFT-related coins found a turn-of-month effect only for Stacks; the others, including BTC, show none. — [IDEAS](https://ideas.repec.org/a/ahs/journl/v9y2024i1p43-60.html)
- **[PR]** Baur et al. (2019) also test month-of-year and find no persistent effect. — [UWA](https://research-repository.uwa.edu.au/en/publications/bitcoin-time-of-day-day-of-week-and-month-of-year-effects-in-retu/)

### Inferences
- Use day-of-week and weekend flags as *volatility/liquidity* features, for example to widen confidence intervals and raise slippage estimates on weekends. Do not use them as directional return signals.
- "Weekend pump/dump" claims have no robust peer-reviewed support for a consistent sign. The one robust weekend finding is thinner volume and liquidity, which raises the risk of exaggerated moves.
- Predictions issued on Friday evenings and weekends should carry lower-confidence labels.

### Gaps
- No peer-reviewed post-2024 BTC day-of-week *return* study was found.
- No study yet covers weekend dynamics after CME went 24/7 in May 2026.
- Altcoin-specific weekend effects were not found.

---

## 5. Liquidity by hour: order-book depth, spreads and slippage

### Takeaway
Public evidence points to the deepest and most active markets in the European late morning through the US open:
- **Depth peak (Binance BTC, summer 2025):** about 11:00 UTC [16:00 PKT]
- **Volume peak:** about 15:00 UTC [20:00 PKT]

Liquidity is thinnest after the US close and into early Asia, around 21:00–00:00 UTC [02:00–05:00 PKT], and on weekends. Exact hourly spread and slippage figures for 2025–2026 are behind vendor paywalls.

### Cited Findings
- **[IND, secondary]** Amberdata, "The Rhythm of Liquidity" (Sep 2025). Data: 50,526 minutes of Binance BTC/FDUSD order books, 1 Jul–12 Aug 2025 (US summer time).
  - Depth reportedly peaked around 11:00 UTC [16:00 PKT].
  - Depth was thinnest around 21:00 UTC [02:00 PKT].
  - Only secondary summaries were available. — [Amberdata landing page](https://go.amberdata.io/the-rhythm-of-liquidity-temporal-patterns-in-market-depth-amberdata-1); search-result summaries of [timezoneconverter.co](https://www.timezoneconverter.co/blog/crypto-market-hours) and [markitel.com](https://markitel.com/blog/bitcoin-sessions-liquidity)
- **[IND via media]** Binance consistently provides about $30M of BTC depth within 1% of mid, vs $16–20M on Coinbase. Weekend depth has "hollowed out" as institutions dominate weekdays. — [CryptoSlate (Kaiko data)](https://cryptoslate.com/how-institutions-made-bitcoin-a-weekday-market-so-retail-takes-on-all-the-weekend-risk/); [CryptoSlate "toxic hours" (Amberdata data)](https://cryptoslate.com/bitcoin-trades-bleed-cash-during-these-toxic-hours-because-market-depth-is-a-total-illusion-right-now/). Both pages returned HTTP 403, so the figures come from search snippets.
- **[IND]** Kaiko's standard liquidity metric is 1% market depth (bids plus asks within 1% of mid), available at 1-minute, hourly or daily granularity. — [Kaiko – centralized exchange liquidity](https://www.kaiko.com/resources/understanding-centralized-exchange-liquidity-data)
- **[IND, older]** Kaiko 2021–2022 chartbooks plot hourly average 2% depth, bid-ask spread and slippage for BTC-USD on Coinbase, Bitstamp and Kraken. This predates the ETF-era pattern. — [Kaiko chartbook 7 Jun 2022](https://marketing.kaiko.com/hubfs/Kaiko_Weekly_Cryptocurrency_Chartbook_07_06_2022.pdf)
- **[IND]** After the ETF launch, spreads narrowed on Coinbase, Bitstamp and Kraken, widened in March 2024, then declined in Q2 2024. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)
- **[IND]** Recent BTC spreads are often about 0.1 bp on major venues, per Amberdata weekly snapshots, which give no hourly breakdown. — [Amberdata blog](https://blog.amberdata.io/amberdata-digital-asset-snapshot-crypto-markets-tighten-as-btc-funding-flips-positive)
- **[PR]** Bitcoin is illiquid in the early morning GMT. — [Eross et al. 2019](https://eprints.soton.ac.uk/429352/)
- **[WP]** The quarter-hour marks (:00, :15, :30, :45) carry bursts of volatility and algorithmic order flow on Binance perps. Executing exactly on a boundary means trading into the burst. — [Kim & Hansen 2026](https://arxiv.org/html/2607.09426v2)
- **[WP]** Binance standard-tier futures fees over 2021–2024 were 5.0 bp taker and 2.0 bp maker. — [Kim & Hansen 2026](https://arxiv.org/html/2607.09426v2)

### Inferences
- Depth and volume peak at different hours. Depth (resting liquidity) was highest around the European late morning; volume (aggressive flow) is highest at the US open.
- For order sizes typical of a retail product, BTC/ETH spreads are near-negligible most hours. Slippage risk is dominated by:
  - thin hours, about 21:00–00:00 UTC [02:00–05:00 PKT];
  - weekends;
  - the minutes around scheduled news releases;
  - quarter-hour boundaries.
- Thinner altcoins likely show larger hourly variation than BTC. This is unmeasured here.

### Gaps
- No free, primary 2025–2026 hour-by-hour Binance spread or slippage table was found. Kaiko and Amberdata (now one company) sell this data.
- The Amberdata Sep 2025 depth-by-hour figures could not be read at source. The weekend-depth result is contradicted elsewhere.
- Altcoin depth-by-hour was not found.

---

## 6. Intraday (hours to ~12h) return predictability: intraday momentum, hourly time-series momentum, short-term reversal, and survival after costs

### Takeaway
Academic studies find statistically significant intraday momentum in BTC, where the first half-hour of a volume-defined day predicts the last half-hour, and also intraday reversal. A 2026 preprint finds that order-flow imbalance at quarter-hour openings predicts 4–12h returns on Binance perps.

Economic magnitudes are tiny relative to fees:
- about 0.5 bp per quarter-hour boundary, vs a 5 bp taker fee;
- 5–17 bp on 4–12h horizons.

One practitioner backtest of hourly intraday momentum lost money before costs in Dec 2024–Dec 2026. Nothing found shows a robust net-of-cost edge.

### Cited Findings
**Intraday momentum and reversal**
- **[PR]** Shen, Urquhart & Wang (2022, *Financial Review*), "Bitcoin intraday time-series momentum":
  - The first half-hour return significantly predicts the last half-hour return, in sample and out of sample.
  - The authors attribute this to liquidity provision rather than late-informed trading.
  - The effect is strongest when the first session has the highest volume or volatility, and in falling markets.
  - Because BTC trades 24/7, the "trading day" is defined by volume, not clock time.
  - Sources: [Birmingham research portal](https://research.birmingham.ac.uk/en/publications/bitcoin-intraday-time-series-momentum/); [Reading accepted manuscript](https://reading-9.eprints-hosting.org/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf); [ResearchGate](https://www.researchgate.net/publication/355603160_Bitcoin_intraday_time_series_momentum)
- **[PR]** Wen, Bouri, Xu & Zhao (2022, *North American Journal of Economics and Finance*), "Intraday return predictability in the cryptocurrency markets: Momentum, reversal, or both":
  - Half-hour analysis supports both intraday momentum and intraday reversal in Bitcoin.
  - Reversal predictability concentrates in periods of high volume, high volatility and low liquidity.
  - Keywords include "market timing strategy." I could not read the full text, so the exact strategy results are unverified.
  - Sources: [ResearchGate](https://www.researchgate.net/publication/361202793_Intraday_return_predictability_in_the_cryptocurrency_markets_momentum_reversal_or_both); [EconBiz record](https://www.econbiz.de/Record/intraday-return-predictability-in-the-cryptocurrency-markets-momentum-reversal-or-both/10013534113)
- **[PR, MDPI JRFM 2026]** "On the Performance of Lagged Momentum and Reversal Strategies Across Daytime and Overnight Sessions in BTC and ETH":
  - BTC shows conditional reversal in both sessions.
  - ETH combines positive overnight drift with daytime reversal.
  - Short-horizon predictability after extreme moves appears only for ETH after positive shocks.
  - The authors conclude intraday seasonality and asset-specific momentum are the more robust regularities.
  - Sources: [MDPI JRFM 19(9):692](https://www.mdpi.com/1911-8074/19/9/692); [ResearchGate](https://www.researchgate.net/publication/414070255_On_the_Performance_of_Lagged_Momentum_and_Reversal_Strategies_Across_Daytime_and_Overnight_Sessions_in_Bitcoin_and_Ethereum_Cryptocurrencies)

**Order-flow predictability at quarter-hour openings**
- **[WP]** Kim & Hansen (arXiv, Jul 2026); Binance perps on BTC, ETH, XRP, SOL, DOGE and ADA; out-of-sample period Jul 2021–Oct 2024:
  - Opening order imbalance predicts returns over 4–12 hours. It is significant at 95% for four of six contracts at every horizon.
  - The lagged-flow component contributes a stable 5–6 bp. The public-signal component grows from <1 bp at 4h to 9.8 bp at 8h and 16.9 bp at 12h (interquartile effects).
  - Out-of-sample R² for the 10-second opening-return forecast is 2.1–3.4%.
  - The realised forecast target averages about 0.5 bp per boundary, about one-tenth of the 5 bp taker fee. The authors present it as "an input to execution and liquidity provision rather than … a standalone trading strategy."
  - Source: [arXiv 2607.09426 v2](https://arxiv.org/html/2607.09426v2)

**Decay and survival after costs**
- **[PRAC]** An open-source research log reports that its "crypto-intraday-momentum" strategy (UTC days, hourly bars) lost money *before* costs from Dec 2024 to Dec 2026. That suggests the Shen et al. effect may not transfer to clock-time hourly bars or may have decayed. — [GitHub open-familyoffice issue #1210](https://github.com/8W9aG/open-familyoffice/issues/1210)
- **[PR, equities reference only]** The first-half-hour → last-half-hour pattern was first documented for S&P 500 ETFs by Gao et al. (2018), and a separate end-of-day reversal has been documented in US stocks. These are equities, not crypto. — [Notre Dame EOD paper](https://www3.nd.edu/~zda/EOD.pdf)

### Inferences
- For a 12h-horizon model, the evidence supports using intraday *features* rather than standalone timing rules:
  - session-level returns, with a momentum vs reversal regime conditioned on volume and volatility;
  - order-flow imbalance at session or quarter-hour openings;
  - realised volatility by session.
- Expected per-trade edges from pure time-of-day effects (single-digit to low-double-digit bp) are of the same order as round-trip costs. Binance futures standard tier is 4–10 bp round trip depending on maker/taker. Any time-of-day signal must be validated net of fees and slippage before the product presents it as a reason.
- Regime dependence (stronger in high-volume, high-volatility or falling markets) argues for conditioning on volatility regime rather than a fixed clock rule.

### Gaps
- Full-text effect sizes and net-of-cost results for Wen et al. (2022) and Shen et al. (2022) could not be retrieved; the publisher and repository pages blocked bots.
- No study of hourly-frequency time-series momentum across a broad Binance altcoin universe after 2024 was found.
- Lee & Wang's crypto variance-decomposition return-prediction paper (JFQA) was surfaced but not read. — [Georgia Tech PDF](https://www.scheller.gatech.edu/directory/research/finance/lee/pdf/crypto_variance_leewang_5feb2024.pdf)

---

## 7. Practical recommendation logic: when to issue a prediction vs when to execute

### Takeaway
Issue predictions a few minutes *after* a high-information boundary has passed and its settlement prices are known. For example:
- just after the 00:00 UTC daily close, funding settlement and the digested US close;
- or just after the European morning or US data and open.

Execute during the deep-liquidity Europe–US overlap. Stay away from the minutes around scheduled US releases, funding/expiry timestamps, quarter-hour boundaries, the post-US-close thin hours, and weekends.

Two equally spaced runs at about 00:10 and 12:10 UTC [05:10 and 17:10 PKT] fit the evidence, provided an event gate handles CPI, NFP and FOMC days.

### Cited Findings
These are the evidence anchors the logic rests on, all cited above:
- **Volume peak:** about 15:00–16:00 UTC (US open, winter time); second peak at the US close, 20:00–21:00 UTC winter. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)
- **Depth:** peak about 11:00 UTC and trough about 21:00 UTC (Binance BTC, summer 2025; secondary). — [Amberdata](https://go.amberdata.io/the-rhythm-of-liquidity-temporal-patterns-in-market-depth-amberdata-1)
- **Big moves:** Asia/overnight hosts most large-move weeks. — [ParaFi](https://parafi.com/signals/bitcoin-biggest-moves-market-hours)
- **Macro:** CPI is the macro release BTC reliably reacts to. — [NY Fed SR 1052](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1052.pdf)
- **Event times:**
  - CPI/NFP at 08:30 ET. — [BLS](https://www.bls.gov/schedule/2027/)
  - FOMC at 14:00 ET, press conference 14:30 ET. — [Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20250905a.htm)
  - Funding at 00:00, 08:00 and 16:00 UTC. — [Binance](https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031)
  - Deribit expiry at 08:00 UTC, 07:30–08:00 TWAP. — [Deribit](https://support.deribit.com/hc/en-us/articles/25944688876957-Contract-Introduction-Policy)
- **Quarter-hour bursts:** periodic algorithmic bursts at :00, :15, :30 and :45. — [Kim & Hansen](https://arxiv.org/html/2607.09426v2)
- **Weekends:** weekend volume is at a record low share. — [Kaiko](https://www.kaiko.com/resources/btc-etfs-impact-on-spot-market-structure)

### Inferences
**Candidate issuance schedules.** These are design options for backtesting, not advice. Make issuance time a configurable parameter and backtest each option.

**Schedule A (suggested default): 00:10 UTC [05:10 PKT] and 12:10 UTC [17:10 PKT]**
- **Run 1, 00:10 UTC:** issued after:
  - the US cash close (20:00 or 21:00 UTC) and the US-close volume spike;
  - same-day FOMC statement and press conference (18:00–19:30 UTC);
  - the 00:00 UTC daily candle close and funding settlement.

  The 10-minute offset avoids the boundary burst and funding noise. The 12h horizon covers Asia and the European morning and ends before the 12:30/13:30 UTC US data releases. It deliberately covers the Asia/overnight window where ParaFi finds most large moves start.
- **Run 2, 12:10 UTC:** issued after the European morning depth peak and before the US session. The horizon covers the US data releases, the US open (the volume peak), the 16:00 UTC funding and the US close.
  - **Event gate:** on CPI or NFP days, delay Run 2 to about 45 minutes after the release, or mark it "event-risk."
    - US summer: 13:15 UTC [18:15 PKT]
    - US winter: 14:15 UTC [19:15 PKT]
  - **FOMC days:** add an event-risk flag. The statement falls inside the horizon, at 18:00 UTC in summer and 19:00 UTC in winter.
- **Pros:** equal 12h windows that do not overlap; anchored to the UTC day and funding grid; both runs fall at reasonable PKT hours.

**Schedule B: 08:10 UTC [13:10 PKT] and 20:10 UTC (summer) / 21:10 UTC (winter) [01:10 / 02:10 PKT]**
- **Run 1:** issued after Deribit expiry, 08:00 funding and the Europe open.
- **Run 2:** issued after the US cash close.
- **Cons:** Run 2 lands in the Pakistani night. Run 1's horizon contains every US event.

**Schedule C (event-anchored): 00:10 UTC, plus the US open + 30 minutes**
- **US open + 30 minutes:** 14:00 UTC [19:00 PKT] in summer, 15:00 UTC [20:00 PKT] in winter.
- **Run 2:** exploits the post-open information and the first-half-hour signal reported by Shen et al. (2022).
- **Cons:** unequal windows (about 14h and 10h); fixed 12h horizons would overlap.

**Execution-window logic** (for users acting on predictions, or for paper-trade evaluation)
- **Preferred:** about 10:00–16:00 UTC [15:00–21:00 PKT] on weekdays, covering the depth peak and the Europe–US overlap. Avoid these exclusions:
  - ±15–30 minutes around 12:30/13:30 UTC (CPI/NFP);
  - ±30 minutes around 18:00/19:00 UTC on FOMC days;
  - 07:30–08:05 UTC if using Deribit (TWAP window and settlement rejections);
  - the minute around 00:00, 08:00 and 16:00 UTC funding when holding perps, since only positions open at the timestamp pay or receive;
  - exact :00, :15, :30 and :45 boundaries; offset orders by a few minutes.
- **Least favourable:** about 21:00–00:00 UTC [02:00–05:00 PKT], the post-US-close thin book, and weekends, especially Friday 21:00 UTC to Sunday evening UTC.

**Model-design implications**
- Store every prediction with its issuance timestamp, session and event flags (CPI, NFP, FOMC, funding, expiry, weekend). That lets the product explain its timing choice with its own out-of-sample hit rates per slot.
- Re-evaluate whenever US daylight saving time changes, because US-anchored events shift by one hour in UTC while funding and Deribit times do not:
  - 14 Mar 2027 (winter → summer)
  - 7 Nov 2027 (summer → winter)
- Do not use a fixed session-direction prior such as "Asia sells, US buys." The evidence flipped sign across 2017–2025.

### Gaps
- No academic study directly optimises forecast *issuance time* for a 12h crypto direction model. The schedules above are reasoned from the evidence and need the product's own backtest.
- Actual Binance hour-by-hour slippage for the specific altcoins in the product's universe is unknown. It should be measured from Binance order-book snapshots, which the API provides, before finalising the execution windows.
