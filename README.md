# Crypto prediction

Live: **https://crypto-prediction-liard.vercel.app** (web app + API). Android: APK from Expo (see below).
Everything runs on free tiers: Vercel Hobby (non-commercial use only), Upstash Redis and QStash free plans, Expo free builds.

| Part | What it does | Runs on |
|---|---|---|
| `server/` + `api/index.js` | NestJS backend: JSON API under `/api`. Data in Upstash Redis (cloud) or `server/data/kv.json` (local) | Vercel project `crypto-prediction`, region Mumbai (bom1) |
| `app/` | Expo app (web, Android, iPhone), "Night Pharmacy Label" design (`app/PRODUCT.md`, brief in `app/.impeccable/`): top spot buy as a label with buy window, hold, sell-by and usual 2 h move; other buys; avoid list; Analyze now; news; method. Polls the API every 30 s | web build served by the same Vercel project; Android APK via EAS |
| `news.py` | Live news (crypto publishers; Binance, Bybit, OKX and Upbit announcements; Fed, SEC, BBC). Tags coins, rates alert / watch / info, posts to the API | `jobs/` → Vercel project `crypto-jobs` (bom1), called by QStash every 2 minutes |
| `predict12h.py` | Twice-daily 12-hour calls (5 Up, 5 Down of 40 coins) with reasons, pump warnings and the spot trade plan (`plan`, `range2h`); posts each run to the API | `jobs/`, called by QStash at 00:10 and 12:10 UTC (05:10 / 17:10 PKT) |
| `review.py`, `predict.py` | Research: formula tests (incl. popular traders' rules), pump-spike study, trading-time study, spot timing (`python3 review.py timing-plan`, ~10 min, writes `reports/tests/timing.json`), model build (`python3 review.py build 0 12`), old 7-day rule | by hand, on the Mac |

Reads are public (`GET /api/run`, `/api/news`, `/api/health`). `POST /api/analyze` is public but runs at most once per 10 minutes: the
backend calls the jobs project's `/run_calls` (env `JOBS_URL`) and returns the fresh run (~1 min). Writes and the two job URLs need
`Authorization: Bearer <API_TOKEN>`.
Secrets: `.env` (root, `API_TOKEN`), `.env.local` and `jobs/.env.local` (pulled by the Vercel CLI); never commit or upload them.
The token is also stored in both Vercel projects (`API_TOKEN`) and in the QStash schedules (forwarded header).

## Deploy

Code lives at https://github.com/Sefi123/predict-coins. Work on a `feature/*` branch, open a pull request, merge into `main`:

- **Web app + API** (`crypto-prediction`): Vercel's GitHub connection deploys every merge to `main`; each pull request gets a
  preview link. Previews read the live data but can't write or analyze (`API_TOKEN` and `JOBS_URL` are production-only).
- **Jobs** (`crypto-jobs`): `.github/workflows/deploy-jobs.yml` runs `jobs/deploy.sh` when `news.py`, `predict*.py`, `review.py`,
  `api.py`, `reports/tests/*.json` or `jobs/` change on `main`. It runs only from `main`, in the GitHub environment
  `production` (deployment branches limited to `main`), which holds the secret `VERCEL_TOKEN`. Run it by hand from the Actions
  tab (workflow_dispatch) after rebuilding the model or the spot timing table.
- **Android**: `cd app && EAS_NO_VCS=1 npx eas-cli build -p android --profile preview` after app changes.

Manual deploy from a checkout (same result):

```bash
npm ci                                         # once: the Vercel CLI, pinned in package-lock.json
npx vercel deploy --prod --yes                 # backend + web app (remote build: server tsc + expo web export)
./jobs/deploy.sh                               # jobs: copies the Python modules and model into jobs/, then deploys
```

Pushing from the Mac uses a deploy key for this repo only (`~/.ssh/sefi123_github`, set in the repo's local `core.sshCommand`).
The main project ignores `jobs/`. Vercel no longer turns loose `api/*.py` files into functions in new projects, so the
Python jobs are their own project with a WSGI entrypoint (`jobs/app.py`).

Schedules (Upstash QStash, in the Vercel dashboard → Storage → crypto-qstash): `crypto-fetch-news` `*/2 * * * *`,
`crypto-run-calls` `10 0,12 * * *` (UTC, 2 retries). Free plan: 1,000 messages a day; these use about 722.

## Checks

```bash
cd server && npm run build && npm test          # backend
cd app && npm test && npm run typecheck && npm run lint
python3 news.py --selftest && python3 review.py --selftest
curl -s https://crypto-prediction-liard.vercel.app/api/health
```

Local development: `cd server && npm run build && npm start` (port 8095, file storage) and `cd app && npm start` (reads `app/.env`, the Mac's LAN
address, so a phone on the same Wi-Fi works in Expo Go).

## Phone apps

```bash
cd app
EAS_NO_VCS=1 npx eas-cli build -p android --profile preview     # installable APK; API address is set in eas.json
EAS_NO_VCS=1 npx eas-cli build -p ios --profile production      # needs an Apple Developer account ($99/year)
```

## Limits

- Vercel Hobby is for personal, non-commercial use. A public or paid product needs Vercel Pro ($20/month).
- The address is `*.vercel.app`; a custom domain needs a domain you own.
- Each job run fetches its data fresh (no cache between runs): about 60 s for the calls, 1–2 s for news.
