#!/usr/bin/env python3
"""Live news feed for the app: crypto publishers, exchange announcements, regulators and world news.

Every run pulls the latest headlines, finds which basket coins each one names, rates it, and writes new items
to the backend (server/, POST /api/news). The app then flags or suspends the twice-daily calls for those coins.

Levels (keyword rules on the headline):
  alert = a coin in the basket is named together with hack / exploit / delisting / lawsuit / depeg ...
          The model cannot see news, so the app suspends that coin's call.
  watch = a basket coin is named with listing / unlock / ETF / upgrade ..., or a market-wide theme
          (Fed, rates, inflation, tariffs, war, sanctions ...). Shown as a flag, the call stands.
  info  = everything else.

Run:  python3 news.py            (scheduled every 2 minutes)
      python3 news.py --selftest
"""
import email.utils, glob, json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

import api
from predict import OUT, get

ROOT = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (compatible; crypto-prediction research)"}
BINANCE = "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo=1&pageSize=15"
SOURCES = [  # (name, category, parser, url). CoinDesk blocks bots (HTTP 429); GDELT refused this IP, so BBC covers world news.
    ("Cointelegraph", "crypto", "rss", "https://cointelegraph.com/rss"),
    ("Decrypt", "crypto", "rss", "https://decrypt.co/feed"),
    ("The Block", "crypto", "rss", "https://www.theblock.co/rss.xml"),
    ("Binance", "exchange", "binance", BINANCE),
    ("Bybit", "exchange", "bybit", "https://api.bybit.com/v5/announcements/index?locale=en-US&limit=50"),
    ("OKX", "exchange", "okx", "https://www.okx.com/api/v5/support/announcements?annType=announcements-new-listings"),
    ("OKX", "exchange", "okx", "https://www.okx.com/api/v5/support/announcements?annType=announcements-delistings"),
    ("Upbit", "exchange", "upbit", "https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=20&category=trade"),
    ("Federal Reserve", "regulator", "rss", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("SEC", "regulator", "rss", "https://www.sec.gov/news/pressreleases.rss"),
    ("BBC World", "world", "rss", "https://feeds.bbci.co.uk/news/world/rss.xml"),
    ("BBC Business", "world", "rss", "https://feeds.bbci.co.uk/news/business/rss.xml"),
]
BINANCE_KEEP = {48: "listing", 161: "delisting", 157: "maintenance", 49: "news"}
BYBIT_KEEP = {"new_crypto", "delistings", "maintenance_updates", "latest_bybit_news"}
UPBIT = (  # Upbit (Korea's largest exchange) writes notices in Korean: phrase -> English headline, checked in this order
    ("해제", "Upbit lifts the investment warning on {}"),           # "warning lifted", before the plain "warning" phrase
    ("거래지원 종료", "Upbit will delist {}"),                        # "end of trading support"
    ("신규 거래지원", "Upbit will list {}"),                          # "new trading support"
    ("디지털 자산 추가", "Upbit will list {}"),                       # "digital asset added" to a market
    ("유의 종목 지정", "Upbit puts {} on delisting watch (investment warning)"),  # designation or extension
    ("유의 촉구", "Upbit issues a caution notice on {}"),
)  # other notice types (market rules, maintenance) are skipped

# ponytail: keyword rules on headlines only; upgrade to an LLM or CryptoPanic's coin tags when the false-flag rate matters
ALERT = re.compile(r"\b(hack(s|ed|er|ers)?|exploit(s|ed)?|drain(s|ed)?|stolen|breach(ed)?|attack(s|ed|er)?|delist(s|ed|ing)?|"
                   r"cease support|depeg(s|ged)?|insolven\w*|bankrupt\w*|rug ?pull|sues|sued|lawsuit|charges against|"
                   r"monitoring tag|halts? (trading|withdrawals|deposits))\b", re.I)
WATCH = re.compile(r"\b(list(s|ed|ing)?|will add|launchpool|airdrops?|unlocks?|etfs?|approv(al|es|ed)|reject(s|ed)?|"
                   r"upgrade|mainnet|hard ?fork|burn|buyback|liquidat\w*|whales?|suspend\w*|partnership)\b", re.I)
MACRO = re.compile(r"\b(fed|fomc|interest rates?|rate (cut|hike)s?|inflation|cpi|jobs report|payrolls?|"
                   r"tariffs?|sanctions?|war|invasion|missiles?|ceasefire|recession|treasur(y|ies)|bond yields?|"
                   r"oil prices?|opec|central bank|monetary policy)\b", re.I)
STOP_SYMBOLS = {"US", "AI", "ETF", "CEO", "SEC", "IT", "UK", "EU", "UN", "GDP", "CPI", "FED", "USD", "NFT", "DAO", "API",
                "IPO", "ATH", "TVL", "NEW", "ALL", "ONE", "OK", "ME", "AT", "ON", "IN", "OR", "TO", "BY", "IS"}
CHAINS = {"BTC", "ETH", "SOL", "BNB"}  # named as the venue in most hack headlines ("Solana lender exploited"), rarely the victim
STOP_NAMES = {"near", "home", "pump", "story", "sonic", "gram", "world", "official", "trump", "hyper", "eden", "move"}


def basket():
    """Coins in the latest twice-daily run, as tickers (BTC, ETH, ...): local file, else the backend's latest run."""
    runs = sorted(glob.glob(os.path.join(OUT, "12h", "*.json")))
    if runs:
        with open(runs[-1]) as fh:
            return {s[:-4] for s in json.load(fh)["calls"]}
    try:
        return {s[:-4] for s in api.get("/api/run")["calls"]}
    except Exception:  # no run yet, or backend not configured
        return {"BTC", "ETH"}


def names(symbols):
    """lower-case coin name -> ticker, from CoinGecko's top 250 (cached for the day)."""
    top = get("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=250&page=1",
              "coingecko_top250")
    out = {}
    for c in top:  # highest market cap first, so it wins a shared ticker
        s, n = c["symbol"].upper(), c["name"].lower()
        if s in symbols and n not in out and len(n) >= 3 and n not in STOP_NAMES:
            out[n] = s
    return out


def coins_in(title, symbols, name_map, category="crypto"):
    found = {s for s in symbols if s not in STOP_SYMBOLS and re.search(rf"(?<![A-Za-z0-9])\$?{re.escape(s)}(?![A-Za-z0-9])", title)}
    if category == "world":  # general news: coin names are everyday words there ("avalanche" is not AVAX), so tickers only
        return sorted(found)
    low = title.lower()
    found |= {s for n, s in name_map.items() if re.search(rf"(?<![a-z0-9]){re.escape(n)}(?![a-z0-9])", low)}
    return sorted(found)


def rate(title, coins):
    """(level, tags) for one headline."""
    words = lambda rx: sorted({m.group(0).lower() for m in rx.finditer(title)})
    alert, watch, macro = words(ALERT), words(WATCH), words(MACRO)
    if alert and set(coins) - CHAINS:
        return "alert", alert
    if coins and (watch or alert):
        return "watch", alert + watch
    if macro:
        return "watch", ["macro"] + macro
    return "info", alert + watch


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read(4_000_000)


def parse(name, kind, body):
    """-> [(title, url, published datetime)], web links only (a javascript: link would run in the web app)."""
    return [x for x in _parse(kind, body) if x[1].lower().startswith(("https://", "http://"))]


def _parse(kind, body):
    if kind == "rss":
        if b"<!DOCTYPE" in body or b"<!ENTITY" in body:  # feeds never need a DTD; refusing it blocks entity attacks
            raise ValueError("DTD in feed")
        out = []
        for it in ET.fromstring(body).iter("item"):
            title, link, date = (it.findtext(k, "").strip() for k in ("title", "link", "pubDate"))
            if title and link and date:
                out.append((title, link, email.utils.parsedate_to_datetime(date)))
        return out
    data = json.loads(body)
    if kind == "binance":
        return [(a["title"], f"https://www.binance.com/en/support/announcement/detail/{a['code']}",
                 datetime.fromtimestamp(a["releaseDate"] / 1000, timezone.utc))
                for c in data["data"]["catalogs"] if c["catalogId"] in BINANCE_KEEP for a in c["articles"]]
    if kind == "okx":
        return [(a["title"], a["url"], datetime.fromtimestamp(int(a["pTime"]) / 1000, timezone.utc))
                for page in data["data"] for a in page["details"]]
    if kind == "upbit":
        out = []
        for n in data["data"]["notices"]:
            tickers = re.findall(r"[^\s(]\(([A-Z0-9]{2,12})\)", n["title"])  # 팝캣(POPCAT); skips "(BTC, USDT 마켓)" and dates
            en = next((t for k, t in UPBIT if k in n["title"]), None)
            if tickers and en:
                out.append((en.format(", ".join(tickers)), f"https://upbit.com/service_center/notice?id={n['id']}",
                            datetime.fromisoformat(n.get("first_listed_at") or n["listed_at"])))
        return out
    return [(a["title"], a["url"], datetime.fromtimestamp(a["publishTime"] / 1000, timezone.utc))
            for a in data["result"]["list"] if a["type"]["key"] in BYBIT_KEEP]


def main():
    symbols = basket()
    name_map = names(symbols)
    rows, failed = [], []
    cutoff = datetime.now(timezone.utc) - timedelta(days=14)
    for name, cat, kind, url in SOURCES:
        try:
            items = parse(name, kind, fetch(url))
        except Exception as e:  # one dead feed must not stop the others
            failed.append(f"{name}: {e}")
            continue
        for title, link, when in items:
            when = when if when.tzinfo else when.replace(tzinfo=timezone.utc)
            if when < cutoff:
                continue
            c = coins_in(title, symbols, name_map, cat)
            level, tags = rate(title, c)
            rows.append({"url": link, "title": title, "source": name, "category": cat, "coins": c, "level": level,
                         "tags": tags, "published_at": when.isoformat()})
    try:
        sent = api.post("/api/news", rows) if rows else False  # the backend skips URLs it has and prunes > 14 days
    except Exception as e:  # backend down: try again next run
        sent = False
        failed.append(f"backend: {e}")
    alerts = sum(r["level"] == "alert" for r in rows)
    print(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC  {len(rows)} headlines ({alerts} alert) "
          f"{f"{sent['added']} new on the backend" if sent else 'NOT sent'}" + (f"  failed: {failed}" if failed else ""))


def selftest():
    syms = {"BTC", "ETH", "SOL", "XRP", "HOME", "FF", "ONE"}
    nm = {"bitcoin": "BTC", "ethereum": "ETH", "solana": "SOL"}
    assert coins_in("Bitcoin slips as $ETH and XRP rally", syms, nm) == ["BTC", "ETH", "XRP"]
    assert coins_in("Buyers return home as ONE thing changes", syms, nm) == []  # common words are not coins
    assert coins_in("Binance Will List Falcon Finance (FF)", syms, nm) == ["FF"]
    assert coins_in("Solanaceae plants", syms, nm) == []  # whole words only
    assert coins_in("At least 60 dead after avalanche buries Kashmir village", syms | {"AVAX"}, nm | {"avalanche": "AVAX"}, "world") == []
    assert rate("Bittensor drained in $40M exploit", ["TAO"]) == ("alert", ["drained", "exploit"])
    assert rate("Binance Will List Falcon Finance (FF)", ["FF"]) == ("watch", ["list"])
    assert rate("Fed holds interest rates steady", []) == ("watch", ["macro", "fed", "interest rates"])
    assert rate("Hackers steal from a bank", [])[0] == "info"  # no basket coin, not macro
    assert rate("Solana lender drained after exploit", ["SOL"])[0] == "watch"  # the chain is the venue, not the victim
    assert rate("Federal Reserve Board announces enforcement action", [])[0] == "info"
    try:
        parse("x", "rss", b'<!DOCTYPE r [<!ENTITY a "aaaa">]><rss/>')
        raise AssertionError("DTD accepted")
    except ValueError:
        pass
    rss = b"<rss><channel><item><title>T</title><link>https://x/1</link><pubDate>Wed, 30 Dec 2026 10:00:00 GMT</pubDate></item></channel></rss>"
    assert parse("x", "rss", rss) == [("T", "https://x/1", datetime(2026, 12, 30, 10, tzinfo=timezone.utc))]
    evil = rss.replace(b"https://x/1", b"javascript:alert(1)")
    assert parse("x", "rss", evil) == []
    up = lambda t: json.dumps({"data": {"notices": [{"id": 1, "title": t, "listed_at": "2026-12-31T13:27:48+09:00"}]}}).encode()
    when = datetime(2026, 12, 31, 4, 27, 48, tzinfo=timezone.utc)
    assert parse("x", "upbit", up("유에스디고(USDGO), 팝캣(POPCAT) 신규 거래지원 안내 (BTC, USDT 마켓)")) == [
        ("Upbit will list USDGO, POPCAT", "https://upbit.com/service_center/notice?id=1", when)]
    assert parse("x", "upbit", up("이니시아(INIT) 거래지원 종료 안내 (1/25 15:00)"))[0][0] == "Upbit will delist INIT"
    assert parse("x", "upbit", up("사이버(CYBER) 거래 유의 종목 지정 해제 안내"))[0][0] == "Upbit lifts the investment warning on CYBER"
    warn = parse("x", "upbit", up("비트텐서(TAO) 거래 유의 종목 지정 안내"))[0][0]
    assert rate(warn, ["TAO"])[0] == "alert"  # a delisting warning suspends the call
    assert rate("Upbit will list POPCAT", ["POPCAT"])[0] == "watch"
    assert parse("x", "upbit", up("원화 마켓 거래 수수료 안내")) == []  # untranslated notice types are skipped
    okx = b'{"data":[{"details":[{"title":"OKX to delist SOPH and LRC spot trading pairs","url":"https://www.okx.com/help/a","pTime":"1798700412345"}]}]}'
    assert parse("x", "okx", okx)[0][:2] == ("OKX to delist SOPH and LRC spot trading pairs", "https://www.okx.com/help/a")
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
