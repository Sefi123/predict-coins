# Live Crypto and World-News Module: Data Feeds, Access Terms and Pipeline Architecture (state as of 30 December 2026)

Scope note: this file covers where live news comes from, what it costs, what you may show to end users, and how to build the ingest, de-duplicate, tag, score and re-predict pipeline. How much news actually moves prices is out of scope (another researcher covers it). Every pricing figure was checked against the provider's page on 30 Dec 2026 where it could be fetched. Where only a third-party source was available, the note says so. Several provider pages are rendered by JavaScript and could not be read (CryptoPanic, CoinDesk Data docs, Finnhub, Benzinga, Reddit help centre, Telegram terms). Those items are marked.

---

## 1. Crypto news aggregator APIs (CryptoPanic, CoinDesk Data, CoinGecko/CMC, Messari/Blockworks, Tree of Alpha, Benzinga, Santiment, The TIE)

### Takeaway
The crypto news-API market changed a lot in 2026. CoinDesk Data (formerly CryptoCompare) **retired its free API tier on 21 May 2026** and all paid plans now go through sales. **Messari was acquired by Blockworks in June 2026**, and the Messari API is now the "Blockworks API". The cheapest realistic starting stack is CryptoPanic (free or cheap, attribution required, cached) plus Tree News (low latency, from $500 per 30 days). CoinGecko and CoinMarketCap are price-data APIs with no real news feed, and both put limits on redistribution.

### Cited Findings

**CryptoPanic** (news aggregator with community votes and "importance" flags)
- Official API page (search snippet; the page itself is JS-rendered and could not be read): the **Free API** has "no metadata (photos & descriptions)", must link back to CryptoPanic, is limited to **5 requests/second**, and allows unlimited requests. **Free API + Pro membership** adds metadata, keeps 5 req/s, and requires "CryptoPanic attribution at the top of the news feed". There is also an Enterprise plan whose details were cut off. — [CryptoPanic API about (search result)](https://cryptopanic.com/developers/api/about)
- Third-party check (vendor pages viewed 7 Nov 2026): **PLUS costs $49/year** and **API Growth costs $50/week**. Real-time news requires a paid plan. The API caches responses, so polling more often than every **30 seconds** gains nothing. The **Enterprise push API sends matching items to your webhook**. There is also a "likely market-impact" flag. — [QuantVPS, "Fastest crypto and TradFi news feeds" (3 Dec 2026)](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Licensing: free and Pro-tier use requires visible attribution and a link back (above). I could not read CryptoPanic's full redistribution terms (see Gaps).

**CoinDesk Data (formerly CryptoCompare), News API**
- "As of May 21, 2026, we will be retiring our free API tier and accounts without a subscription will no longer have API access." The post is dated 17 April 2026, does not list paid prices, and points users to sales. — [CoinDesk Data blog](https://data.coindesk.com/blogs/changes-to-coindesk-data-indices-api-free-tier-access)
- Third-party comparisons say every paid plan, from Start-Up to Enterprise, is "contact sales" with no public price. Older (pre-retirement) descriptions said commercial tiers added news, social and WebSocket endpoints. Treat these as **dated**. — [CoinMarketCap comparison of CoinDesk alternatives (2026)](https://coinmarketcap.com/api/resources/coindesk-api-alternatives-7-crypto-data-feeds-compared-in-2026); [CoinGecko, CoinDesk API alternatives](https://www.coingecko.com/learn/coindesk-api-alternatives)
- The licence is governed by the CoinDesk API License Agreement, dated 6 March 2025. I did not read its terms. — [CoinDesk API License Agreement](https://data.coindesk.com/api-licence-agreement)

**CoinGecko** (prices and metadata, no news endpoint)
- Plans: Demo $0 (10k credits/month, 100 calls/min, attribution required). Basic $35/month (100k, 300/min, 5 WebSockets). Analyst $129 (500k, 500/min). Lite $499 (2M). Pro $999 (5M, 1,000/min). Pro+ $1,598 to $2,997. Enterprise is custom. — [CoinGecko API pricing](https://www.coingecko.com/en/api/pricing)
- Licence: paid plans must "prominently display attribution 'Data provided by Coingecko'" with a link. You **may not** "sell, rent, lease, sub-license, redistribute, or syndicate" API access. Redistribution or white-labelling needs Enterprise. The pricing page mentions no news endpoint. — [CoinGecko API pricing](https://www.coingecko.com/en/api/pricing)

**CoinMarketCap**
- Plans: Basic free (15k credits/month, 50/min). Builder $29. Startup $79. Growth $299. Professional $699. Enterprise is custom. All are listed as "commercial use". The page lists "Community and Content" endpoints (Content Latest, Latest Posts, Top Posts, Post Comments) but does not say which plans include them. — [CoinMarketCap API pricing](https://coinmarketcap.com/api/pricing/)

**Messari, now the Blockworks API**
- Blockworks announced the acquisition of Messari on 12 June 2026. "The Messari API is now the Blockworks API." Docs moved to docs.blockworks.com, messari.io redirects to Blockworks Intel, and the data is also served over an MCP server. The API covers news, research, social sentiment, event monitoring and watchlists. The page gives no pricing. — [Blockworks announcement](https://blockworks.com/insights/blockworks-acquires-messari)
- The reported price was about $10M, against a $300M valuation at its Series B. — [Bitcoin Magazine](https://bitcoinmagazine.com/news/blockworks-acquires-messari); [Cointelegraph](https://cointelegraph.com/news/blockworks-buys-rival-messari-at-fraction-of-2022-valuation)
- messari.io/api now returns 301 to app.blockworks.com/api. That page returned HTTP 429 when fetched, so pricing was not verified. — observed fetch of [messari.io/api](https://messari.io/api)

**Tree News (Tree of Alpha)**, the low-latency headline feed used by traders
- Plans: **Sprout costs 500 credits per 30 days, Sapling 2,500 credits per 30 days (1 credit = $1)**. Every plan includes an API key for the **WebSocket API**, plus web feed and Discord/Telegram bots. Sapling adds SMS, Pushover and Discord DM alerts. On the free feed, some blogs and US government sources arrive **5 seconds late**. Coverage includes exchange listings, government releases, news sites, social posts, court cases, SEC filings and macro/TradFi headlines. A separate Tokyo WebSocket carries mostly exchange-listing news. These are the vendor's own speed claims. — [QuantVPS (3 Dec 2026)](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Arkham partnered with Tree News, describing it as "a leading provider of breaking news to crypto traders". — [Arkham announcement](https://info.arkm.com/announcements/announcing-arkham-x-tree-news)
- One page claiming Tree tiers "from $500/month" with large volume claims looks unreliable and was not used. — [web-5gv.pages.dev (not trusted)](https://web-5gv.pages.dev/resources/tree-of-alpha)

**Benzinga** (crypto plus TradFi news)
- Benzinga's own crypto-news API page returned HTTP 403. — [Benzinga Crypto News API](https://www.benzinga.com/apis/cloud-product/crypto-news-api)
- Benzinga news is resold through **Massive (formerly Polygon.io, renamed 30 Oct 2025)**. Individual Benzinga expansions start at **$99/month**, and business or enterprise pricing is by sales. The endpoint returns annotated headlines, **full text**, tickers, categories, **sentiment tags** and authors. Benzinga News v2 supports real-time delivery. — [Massive: Polygon is now Massive](https://massive.com/blog/polygon-is-now-massive); [Massive: Benzinga partnership](https://ny5.massive.com/blog/benzingadata-partnership); [Massive: new financial news API](https://ny5.massive.com/blog/new-and-improved-financial-news-api)
- The Benzinga Pro terminal costs $37 to $197/month. Bots use the separately sold data APIs (WebSocket and webhooks). Benzinga claims wire exclusives arrive 5 to 15 minutes before mainstream outlets (vendor claim). — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)

**Santiment** (social and on-chain metrics, not a headline feed)
- API call limits: Free 1,000/month (1 year of history, **30-day lag** on restricted metrics). Sanbase Pro 5,000/month. Sanbase Max 80,000/month. Business Pro 600k/month at 600/min. Business Max 1.2M/month. Enterprise is custom. The **`modern_pit:v1` (point-in-time) version requires a paid yearly Business Max plan.** The page lists no prices. — [Santiment Academy, SanAPI plans](https://academy.santiment.net/products-and-plans/sanapi-plans)
- Prices: Sanbase Pro $49/month and Max $249/month are consistently reported. API Business Pro is $420/month and Business Max $999/month per api.santiment.net. One tracker logged "Business Pro removed" on 28 Jun 2026, which **conflicts** with the API page. — [api.santiment.net](https://api.santiment.net/); [ComparEdge change log](https://comparedge.com/tools/santiment/pricing)

### Inferences
- For a product that **shows** headlines to end users, the low-risk pattern is to display title, source name, timestamp and a link out, with the attribution each vendor requires. Do not display stored article bodies. This follows from CryptoPanic's link-back requirement and CoinGecko's redistribution ban.
- Tree News is the realistic latency tier for listing and announcement shocks, but its plans are written for traders. Whether its terms allow headlines to be shown again to your end users must be confirmed with the vendor before launch.
- CoinDesk Data and the Blockworks API are now sales-led. Budget for a sales call, not a self-serve key.

### Gaps
- I could not read CryptoPanic's full API terms (JS-rendered page), so whether paid tiers allow displaying headlines in a commercial app without the CryptoPanic feed frame is unconfirmed.
- **The TIE** and Santiment's news-related endpoints were not checked. No 2026 pricing was found for The TIE.
- Blockworks API pricing and rate limits were not retrieved (HTTP 429).
- Tree News redistribution terms and independently measured latency were not found. Latency figures are vendor claims.
- CoinMarketCap's per-plan access to content endpoints is not stated on the pricing page.

---

## 2. Direct publisher feeds and official announcement channels (RSS, exchange listings, GitHub)

### Takeaway
Publisher RSS feeds are free to poll, but publishers keep copyright. Store and show only headline, link and short snippet, with attribution. For **listing and delisting news**, the fastest legitimate sources are the exchanges' own machine feeds. Binance has a signed WebSocket push for announcements (added July 2025), Bybit has a REST announcements endpoint, and Coinbase Exchange has a `status` WebSocket channel.

### Cited Findings
- Feed URLs: Cointelegraph is `https://cointelegraph.com/rss`, and CoinDesk is `https://www.coindesk.com/arc/outboundfeeds/rss/?outputType=xml` (the URL behind CoinDesk's own RSS button). This comes from a third-party directory. — [Feeder.co crypto RSS list](https://feeder.co/knowledge-base/rss-content/crypto-news-rss-feeds/); [Cointelegraph RSS feeds page](https://cointelegraph.com/rss-feeds)
- Cointelegraph's terms allow quoting only when it is fair use with clear attribution ("Quoting Cointelegraph Content is permitted when it reflects fair use and includes clear attribution"). Nothing grants rights to republish feed items. — [Cointelegraph terms](https://cointelegraph.com/terms-and-privacy)
- **Binance**: topic `com_announcement_en` pushes English announcements to subscribers. Base URL is `wss://api.binance.com/sapi/wss`. It needs an API key and a signed URL. A connection lasts at most 24 hours and needs a PING about every 30 seconds. The feature was added on 21 Jul 2025. The payload (escaped JSON in `data`) contains `catalogId`, `catalogName` (for example "Delisting"), `publishDate` (ms), `title`, `body` and `disclaimer`. — [Binance announcement docs](https://developers.binance.com/en/docs/products/announcements/announcement); [Binance CMS docs](https://developers.binance.com/docs/cms/announcement); [Binance change log](https://developers.binance.com/docs/cms/cms-log)
- **Bybit**: `GET /v5/announcements/index` takes `locale` (required), `type` (for example `new_crypto`), `tag`, `page` and `limit`. It returns title, description, type, tags, url, `dateTimestamp`, start/end timestamps and `publishTime`. The examples show no authentication. — [Bybit v5 announcements](https://bybit-exchange.github.io/docs/v5/announcement)
- **OKX**: SDK types (`AnnouncementItem`, `AnnouncementType`) show that an announcements endpoint exists in API v5, but I did not confirm the official path or `annType` values. — [go-okx package](https://pkg.go.dev/github.com/UnipayFI/go-okx); [OKX v5 docs](https://www.okx.com/docs-v5/en/)
- **Coinbase Exchange**: the WebSocket `status` channel sends all products and currencies "on a preset interval", including trading status and currency status. The example subscription uses no credentials. — [Coinbase Exchange WebSocket channels](https://docs.cdp.coinbase.com/exchange/websocket-feed/channels)

### Inferences
- Coinbase does not appear to have a dedicated listing-announcement push. A practical substitute is to diff successive `status` channel snapshots to detect newly added products or currencies.
- GitHub release Atom feeds (`https://github.com/<owner>/<repo>/releases.atom`) are a standard way to track protocol upgrades. This is a known GitHub convention but was **not verified in this session**.
- Store the exchange's own timestamp (`publishDate` / `publishTime`) and your receive time separately, because Bybit has both an author-set `dateTimestamp` and a `publishTime`.

### Gaps
- RSS URLs and terms for **The Block, Decrypt, Blockworks news, Bitcoin Magazine**, and blog feeds for **Kraken/OKX/Bybit**, were not verified.
- CoinDesk's terms on using RSS items were not found.
- Rate limits for Bybit announcements were not on the fetched page.
- Discord announcement channels were not researched.

---

## 3. World and macro news (GDELT, NewsAPI.org, GNews, Mediastack, NewsData.io, NewsAPI.ai, Finnhub, Massive/Polygon, Alpha Vantage, Reuters/AP/Bloomberg, Fed/SEC/BLS)

### Takeaway
For "anything in world news", **GDELT 2.0** (free, updated every 15 minutes, 65 languages machine-translated) is the broad net. A real-time commercial headline API covers mainstream outlets: GNews at $49/month is the cheapest real-time commercial plan found, and NewsAPI.ai at $90/month and up adds entity linking, sentiment, event clustering and duplicate detection. Official US sources (Fed and SEC RSS, BLS ICS calendar) are free and authoritative for macro events. **Free tiers of NewsAPI.org, GNews and NewsData.io are delayed by 12 to 24 hours and/or barred from commercial use, so they are useless for live prediction.**

### Cited Findings

**GDELT 2.0**
- Events and GKG "now update every 15 minutes". The Mentions table records each mention of an event with the article's publication timestamp. It monitors 65 languages, and GDELT Translingual translates 98.4% of non-English volume in real time. Latest-file pointers are `https://data.gdeltproject.org/gdeltv2/lastupdate.txt` and `lastupdate-translation.txt`. Also available in BigQuery. — [GDELT 2.0 announcement](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)

**Commercial headline APIs** (prices from official pages, 30 Dec 2026)

| Provider | Free tier | Cheapest real-time commercial plan | Notes | Source |
|---|---|---|---|---|
| NewsAPI.org | 100 req/day, **24h delay**, **not allowed in staging or production** | Business **$449/month**, 250k req, real-time, 5-year search | Full article content not returned on any plan | [NewsAPI pricing](https://newsapi.org/pricing) |
| GNews | 100 req/day, **12h delay**, non-commercial only, content cut to 250 characters | Essential **$49/month** ($39 yearly), 1,000 req/day, full content, since 2020 | Business $99, Enterprise $249 | [GNews pricing](https://gnews.io/pricing) |
| Mediastack | 100 req/month, delayed, non-commercial | Standard **$24.99/month**, 10k req, live | Professional $99.99, Business $249.99 | [Mediastack product](https://mediastack.com/product) |
| NewsData.io | 200 credits/day, **12h delay**, 48h archive | Basic **$199.99/month**, 20k credits, real-time, 6-month archive | Crypto news included. Professional $349.99, Corporate $1,299.99. Commercial terms not stated on page | [NewsData pricing](https://newsdata.io/pricing) |
| NewsAPI.ai (Event Registry) | 2,000 one-time tokens | 5K plan **$90/month**, archive since 2014 | Every plan includes entity recognition and disambiguation, sentiment, categorisation, **event clustering, duplicate detection**. Streaming not mentioned | [NewsAPI.ai plans](https://newsapi.ai/plans) |

**Market-data vendors with news**
- **Finnhub**: free plan is 60 calls/minute (official pricing page via search). Third parties say the free key is personal and non-commercial. Paid pricing is **conflicting** across sources ($11.99 vs about $50 vs an "All-In-One" at $3,500/month). — [Finnhub pricing (search snippet)](https://finnhub.io/pricing); [roic.ai comparison](https://www.roic.ai/blog/finnhub-alternative-roic-ai-vs-finnhub-api)
- **Massive (formerly Polygon.io)**: renamed 30 Oct 2025, with api.polygon.io still working alongside api.massive.com. Benzinga news is an add-on from $99/month (see section 1). — [Massive announcement](https://massive.com/blog/polygon-is-now-massive)
- **Alpha Vantage**: the documentation index lists a "News & Sentiments" endpoint under Alpha Intelligence, but the section could not be read in this session. — [Alpha Vantage docs](https://www.alphavantage.co/documentation/)

**Official US macro sources (free)**
- **Federal Reserve RSS**: `press_all.xml`, `press_monetary.xml` (monetary policy), `speeches.xml`, `testimony.xml`, plus per-governor feeds (the feed list names **Chairman Kevin Warsh**). Also `h41.xml` (balance sheet) and `h15.xml` (rates). No FOMC-calendar feed. — [Fed RSS feeds](https://www.federalreserve.gov/feeds/feeds.htm)
- **SEC RSS**: `/news/pressreleases.rss`, `/news/speeches-statements.rss`, litigation releases, administrative proceedings, trading suspensions, and EDGAR latest-filings Atom. — [SEC RSS feeds](https://www.sec.gov/about/rss-feeds)
- SEC fair access: "no more than 10 requests per second, regardless of the number of machines". The SEC may block IPs and does not allow "unclassified" bots. — [SEC developer resources](https://www.sec.gov/about/developer-resources)
- **BLS**: the release calendar is available as ICS at `https://www.bls.gov/schedule/news_release/bls.ics`, times in ET. Market-moving releases (CPI, Employment Situation, PPI) come out at 8:30 a.m. ET. — [BLS schedule](https://www.bls.gov/schedule/)

### Inferences
- Use the BLS ICS calendar and FOMC dates as **scheduled-event features**, so the model knows a CPI print is coming before it happens. Then use the Fed and SEC RSS feeds as **unscheduled-event triggers**.
- GDELT's 15-minute cadence is too slow for minute-level reactions but fine for hours-to-weeks horizons and for "world risk" features such as conflict, sanctions and elections.

### Gaps
- **Reuters, AP and Bloomberg** enterprise feeds were not researched. They are sales-only, with no public pricing found. TradingView's News Flow resells Dow Jones Newswires and Reuters headlines. — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- GDELT terms of use and attribution wording could not be retrieved (the about page redirects to a tools page without terms).
- NewsData.io and NewsAPI.ai redistribution terms were not on their pricing pages.
- Alpha Vantage NEWS_SENTIMENT fields and limits were not confirmed.

---

## 4. Social real-time sources (X, Reddit, Telegram, Discord, Farcaster)

### Takeaway
**X switched to pay-per-use**: $0.005 per post read, a cap of 3M post reads per month, and anything above that goes to Enterprise. That makes targeted monitoring of a few hundred key accounts affordable, but a firehose is not. Reddit's free tier is 100 queries/minute and non-commercial; commercial use needs a negotiated deal. Farcaster through Neynar is cheap and crypto-native. Telegram and Discord terms could not be verified in this session.

### Cited Findings
- **X API rate card**: post reads cost $0.005 per resource, user reads $0.010, "Owned Reads" $0.001. Post create costs $0.015, or $0.200 with a URL. Counts (recent) cost $0.005. Activity API webhook events are billed per event (`post.create` $0.005). The cap is **3 million post reads per monthly billing cycle**, with Enterprise beyond that. Resources are **deduplicated per UTC day** (the same post is charged once). The page states no effective date. — [X API pricing](https://docs.x.com/x-api/getting-started/pricing)
- The billing is per resource returned: a call that returns 100 posts costs $0.005 × 100. Sources **disagree** on when the switch happened (Feb 2026 vs after 1 Jun 2026). — [Open Terms Archive memo](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/); [heise](https://heise.de/-11169806)
- Secondary reports describe an **X policy change in January 2026** that restricted crypto "InfoFi" uses, after which Kaito announced a formal X data agreement (July 2026). — [Crypto Briefing](https://cryptobriefing.com/kaito-ai-data-agreement-x/); [KuCoin blog](https://www.kucoin.com/blog/kaito-ai-x-data-agreement-kaito-rally)
- **Reddit**: 100 queries/minute per OAuth client ID (averaged over 10 minutes). Free access is non-commercial, and commercial use needs Reddit's approval and negotiated terms. The $0.24 per 1,000 calls figure comes from 2023 and is dated. Reports **conflict** on whether new public API requests stop on 31 Oct 2026 or in March 2027. All of this is from third parties; Reddit's help-centre page returned 403. — [Activepieces (2026)](https://www.activepieces.com/blog/reddit-api-access-in-2026-how-to-get-started); [data365](https://data365.co/blog/reddit-api-limits); [Reddit Data API wiki (403)](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)
- **Farcaster (Neynar)**: from June 2026, the Starter ($9) and Growth ($49) plans are closed to new customers. New customers choose **Scale at $249/month with 60M credits** or Enterprise. The new Free tier has the former Growth rate limits. Pay-per-request is also available via x402. — [Neynar rate limits](https://docs.neynar.com/reference/what-are-the-rate-limits-on-neynar-apis); [Neynar x402 blog](https://neynar.com/blog/agents-frames-and-the-future-of-farcaster-neynar-s-vision-for-x402)

### Inferences
- Example X budget: following 500 accounts that post 10 times a day each is about 150k post reads a month, or **about $750/month** at $0.005. That is well under the 3M cap. Arithmetic from the [X rate card](https://docs.x.com/x-api/getting-started/pricing).
- Tree News already relays many key X and Telegram posts (section 1), so buying it may be cheaper than building your own X and Telegram ingestion.

### Gaps
- **Telegram** API terms (`core.telegram.org/api/terms`) timed out. The rules on user-account clients (Telethon) collecting channel messages for a commercial product are unverified.
- **Discord** developer policy on reading announcement channels by bot was not researched.
- X's developer-agreement rules on **displaying** posts (embed vs. copying text) were not fetched.

---

## 5. Pipeline architecture (ingest, de-duplicate, tag, score, store point-in-time, re-predict, push)

### Takeaway
Use a **hybrid ingest** (WebSockets where offered, webhooks where offered, polling elsewhere at each source's useful cadence) into one append-only log. Then de-duplicate in two stages (exact URL/hash, then MinHash or SimHash near-duplicate) and cluster into "stories". Link entities to coin IDs, classify the event type, and score impact. Store **three timestamps** per item. Re-run predictions event-driven for high-impact items and on a schedule for everything else. Push results over SSE or WebSocket.

### Cited Findings

**Ingest modes seen in real sources**
- Push WebSocket: Binance announcements (signed, 24h max connection, PING every 30s). — [Binance CMS docs](https://developers.binance.com/docs/cms/announcement)
- Push WebSocket: Tree News (one key per plan). — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Webhook: CryptoPanic Enterprise push API. — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Webhook: X Activity API events. — [X API pricing](https://docs.x.com/x-api/getting-started/pricing)
- Polling: CryptoPanic's cache makes polling faster than every 30s pointless. — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Polling: GDELT publishes every 15 minutes. — [GDELT](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)
- Polling: SEC allows at most 10 req/s. — [SEC](https://www.sec.gov/about/developer-resources)

**Message log / queue**
- Redis Streams is "an append-only log". `XADD` is O(1). Entry IDs are `<millisecondsTime>-<seq>`, generated from the Redis node's local clock, so they can serve as ingest timestamps and allow time-range queries. Consumer groups (`XREADGROUP`), `XACK`, the pending-entries list, `XAUTOCLAIM` for recovering messages from failed consumers, and `MAXLEN`/`XTRIM` for bounded memory are all built in. — [Redis Streams docs](https://redis.io/docs/latest/develop/data-types/streams/)

**Near-duplicate detection and clustering**
- MinHash LSH (datasketch) returns stored sets whose Jaccard similarity is above a threshold in sub-linear time. `threshold` and `num_perm` are fixed at creation. Redis, Cassandra and MongoDB backends exist, and `insertion_session()` handles bulk inserts. Results are approximate (false positives and negatives), it does **not** support top-k, and candidates should be checked against exact similarity. — [datasketch LSH](https://ekzhu.com/datasketch/lsh.html)
- SimHash for near-duplicate web pages: Manku, Jain and Das Sarma, WWW 2007 (Google). — [Google Research](https://research.google/pubs/detecting-near-duplicates-for-web-crawling/). The paper's abstract (as I recall it, not shown on the fetched page, so verify) recommends 64-bit fingerprints with Hamming distance k = 3 for about 8 billion pages.
- A bought alternative: NewsAPI.ai includes entity disambiguation, sentiment, **event clustering and duplicate detection** on every plan. — [NewsAPI.ai plans](https://newsapi.ai/plans)

**Point-in-time and look-ahead bias**
- Santiment sells a separate **point-in-time** API version (`modern_pit:v1`, Business Max yearly only). This is evidence that ordinary metric history can be revised after the fact. — [Santiment SanAPI plans](https://academy.santiment.net/products-and-plans/sanapi-plans)
- Sources expose different timestamps, for example Bybit's author-set `dateTimestamp` vs `publishTime`, and GDELT Mentions' article publication timestamp. — [Bybit](https://bybit-exchange.github.io/docs/v5/announcement); [GDELT](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)
- Free-tier delays (NewsAPI 24h, GNews and NewsData 12h) mean an item's "published" time can be hours earlier than when your system could actually have seen it. — [NewsAPI](https://newsapi.org/pricing); [GNews](https://gnews.io/pricing); [NewsData](https://newsdata.io/pricing)
- LLM-specific bias: Glasserman and Lin (2023) separate **look-ahead bias** (the model already knows later returns) from a **"distraction effect"** (general knowledge about the company). Anonymising company names in headlines enables de-biased backtests. — [arXiv 2309.17322](https://arxiv.org/abs/2309.17322)

**Pushing to clients**
- The X API and CryptoPanic both offer webhook-style push, which confirms the pattern. For browsers, SSE or WebSocket is standard practice (not separately sourced in this session).

### Inferences

Suggested minimal architecture. This is my synthesis of the cited pieces, not a cited design.

```
[WS: Binance, Tree News, Coinbase status] [Webhooks: CryptoPanic Ent., X Activity]
[Pollers: RSS, Bybit, GDELT 15 min, Fed/SEC RSS, NewsAPI/GNews, BLS ICS]
        -> normalise {source, url, title, snippet, published_at, source_ts}
        -> stamp ingested_at -> Redis Stream "raw_news" (append-only, also persisted to DB)
        -> dedup worker: canonical URL + content hash (exact) -> MinHash LSH (near-dup) -> story_id
        -> enrich worker: coin/entity linking + event type + sentiment (rules first, cheap LLM second)
        -> score worker: relevance x novelty x source credibility -> impact score
        -> if impact >= threshold: publish "recompute(coin)" event (debounced per coin, e.g. 60 s)
           else: wait for the scheduled batch (e.g. hourly)
        -> predictor writes prediction + reason + news ids -> SSE/WebSocket to clients
```

- **Three timestamps per item**: `published_at` (what the source claims), `ingested_at` (when your system first saw it; the Redis ID is enough), and `available_at` (when a live system could legitimately have used it, i.e. `ingested_at` plus any processing delay). Backtests must join on `available_at` only.
- **Ambiguous tickers** (for example tokens whose symbol is a common English word or an equity ticker): link to a coin ID (CoinGecko or CMC ID), not the symbol. Require co-occurring crypto context (exchange name, "token", "price", contract address) before assigning. Keep a manual alias table.
- Start with **Redis Streams**. It covers the log, consumer groups and replay at this scale. Move to Kafka only if you need multi-day retention at high throughput or multiple independent consumer teams. This is a judgment call; no Kafka/NATS/RabbitMQ sources were fetched.
- **Debounce re-prediction per coin.** One story can arrive from 20 outlets in 2 minutes. Clustering by `story_id` and recomputing once per story avoids 20 recomputes.

### Gaps
- No sourced benchmarks were gathered for Kafka vs NATS vs RabbitMQ, for embedding-based dedup thresholds, or for news NER/ticker-linking accuracy.
- No engineering blog from a production crypto-news company describing its pipeline was found in this session.

---

## 6. LLMs in the pipeline (classification and summary, cost per 1,000 headlines, prompt injection, caching)

### Takeaway
Classifying headlines with a small 2026 model costs **cents per 1,000 headlines**, so LLM cost is not the constraint. The real risks are **prompt injection from article text** (OWASP LLM01:2025) and **look-ahead bias** in backtests. Run the LLM only on cluster representatives after dedup, cache by content hash, and treat its output as data validated against a fixed JSON schema.

### Cited Findings
- **Claude Haiku 5.5** (prompts up to 100k tokens): $0.10/MTok input, $0.50/MTok output. Cache hits $0.01/MTok. **Batch API halves prices**: $0.05 in, $0.25 out. Claude 4.7 and later tokenisers produce about 30% more tokens for the same text. The Claude API has **no free tier**. — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- **Gemini 2.5 Flash-Lite**: $0.10/MTok input, $0.40 output. Batch $0.05 in, $0.20 out. A free tier exists, but **free-tier data is used to improve Google's products** (paid tier: no). — [Gemini API pricing](https://aistudio.google.com/docs/pricing)
- OpenAI API per-token prices could not be retrieved (the pricing page showed only ChatGPT seats). — [OpenAI pricing](https://openai.com/api/pricing/)
- **OWASP LLM01:2025** defines indirect prompt injection as instructions hidden in external content such as websites or files. Mitigations: constrain model behaviour, **validate output formats with deterministic code**, filter inputs and outputs, least privilege, human approval for risky actions, **segregate and label untrusted content**, and adversarial testing. — [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- Anonymising entity names in headlines measurably changes LLM-sentiment backtest results (Glasserman and Lin). — [arXiv 2309.17322](https://arxiv.org/abs/2309.17322)

### Inferences
- **Cost per 1,000 headlines** (my arithmetic from the prices above). Assumptions: about 600-token fixed instruction prompt, about 150 tokens of headline plus snippet, about 60 tokens of JSON output.
  - Haiku 5.5, no caching: 750k input × $0.10/M + 60k output × $0.50/M ≈ **$0.105**.
  - Haiku 5.5 with the instruction prefix cached: about $0.006 cache reads + $0.015 input + $0.03 output ≈ **$0.05**.
  - Batch: about half again, but slower. Use it only for backfills.
  - Gemini 2.5 Flash-Lite paid tier: ≈ **$0.10**.
  - Even 100k headlines a day costs about $5 to $10/day before dedup.
- Do not send licensed full-text articles to a free tier whose data is used for training (Gemini free tier). This may breach the news licence.
- Injection guard pattern: put the article text in a clearly delimited "untrusted data" block. Give the model **no tools** in the classification step. Force a fixed JSON schema (coin_ids, event_type, direction, confidence, one-line reason). Reject anything that fails the schema. Never let model output trigger trades or messages directly.
- Use the LLM for *event typing and reason text*, not as the price predictor. Keep the predictor a separate, backtestable model fed by point-in-time features.

### Gaps
- No sourced per-request **latency** figures (p50/p95) for Haiku 5.5 or Flash-Lite were found.
- The minimum cacheable prompt length for Haiku 5.5 was not checked.
- OpenAI 2026 API prices were not retrieved.

---

## 7. Existing products and lessons (CryptoPanic, Santiment, LunarCrush, Messari/Blockworks, Kaito, TradingView, fast-news vendors)

### Takeaway
Existing products split into **speed products** (Tree News, DB News, Benzinga Pro, and terminals that compete on seconds), **aggregation and voting** (CryptoPanic), **social-metric analytics** (Santiment, LunarCrush, Kaito) and **research platforms** (Blockworks/Messari). The pattern worth copying: show a headline with source and time, attach a machine "impact" label, and link the item to the coin. Sell the analytics, not the article.

### Cited Findings
- CryptoPanic: crypto news plus social accounts, a "likely market-impact" flag, bots for Telegram, Discord and Slack, and webhook push on Enterprise. — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- LunarCrush: every plan, including pay-as-you-go, includes API keys, **all 37 API endpoints and MCP access**. — [LunarCrush support](https://lunarcrush.com/support/whats-included-in-each-plan). Third-party tier prices are Individual $90/month, Builder $300, Scale $900 (unverified). — [G2 listing](https://ai.g2.com/marketplace/tools/lunarcrush)
- Kaito: time-series **mindshare, sentiment, mentions and engagement** API, keyed by `x-api-key`, with trial access arranged via Telegram or email. No public price. — [Kaito Mindshare API docs](https://kaito-ai.gitbook.io/product-docs/api/api-documents/mindshare-api)
- Blockworks/Messari: news, research, social sentiment, event monitoring and watchlists, served over both API and MCP. — [Blockworks](https://blockworks.com/insights/blockworks-acquires-messari)
- TradingView News Flow: multi-provider headlines (including Dow Jones Newswires and Reuters), **"15 min delayed" when signed out**, webhook alerts on paid plans. — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- DB News publishes its own timing claims: for a PBOC headline (week of 2 to 6 Nov 2026), Bloomberg was 34 seconds slower and Reuters 5 minutes 45 seconds slower (vendor claim). — [QuantVPS](https://www.quantvps.com/blog/fastest-crypto-and-tradfi-news-feeds)
- Consolidation: Blockworks bought Messari for about $10M in June 2026, and outlets describe a wider crypto-data and media consolidation. — [The Defiant](https://thedefiant.io/news/infrastructure/blockworks-acquires-messari-crypto-data-consolidation)

### Inferences
- Lesson 1: speed products charge $500 to $2,500 per 30 days because seconds matter for listing news. For hours-to-weeks predictions, a 15 to 60 second pipeline is enough. Do not over-invest in latency at the start.
- Lesson 2: every successful product attaches **why** (event type and source) to each signal. That fits the user's requirement that every prediction comes with a concrete reason.
- Lesson 3: vendor churn is high (CoinDesk free tier gone, Messari folded into Blockworks, X repriced, Neynar plans closed). Put each source behind an adapter interface so feeds can be swapped without touching the scorer.

### Gaps
- No public engineering write-ups from CryptoPanic, Santiment, LunarCrush or Kaito on their internal news pipelines were found.
- LunarCrush and Kaito official 2026 prices are unverified.
