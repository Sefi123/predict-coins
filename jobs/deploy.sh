#!/bin/sh
# Deploy the scheduled jobs to the Vercel project `crypto-jobs`: copy in the current Python modules and model, then deploy.
set -e
cd "$(dirname "$0")"
cp ../api.py ../news.py ../predict.py ../predict12h.py ../review.py .
mkdir -p reports/tests && cp ../reports/tests/model12h.json ../reports/tests/passed.json ../reports/tests/timing.json reports/tests/
npx vercel deploy --prod --yes "$@"
