"""Vercel project `crypto-jobs`: the scheduled jobs, as one WSGI app (Vercel's Python entrypoint model).

Upstash QStash calls POST /fetch_news every 2 minutes and POST /run_calls at 00:10 and 12:10 UTC, with
`Authorization: Bearer <API_TOKEN>`; anything else gets 403. Each job posts its results to the main app's API
(API_URL), exactly as on the Mac. The job's printed output is the reply, so QStash's log shows what each run did.
The project's Python modules are copied in by deploy.sh; edit them at the project root, not here.
"""
import contextlib, hmac, io, os, traceback

import news, predict12h

JOBS = {"/fetch_news": news.main, "/run_calls": predict12h.main}


def app(environ, start_response):
    job, token = JOBS.get(environ.get("PATH_INFO", "")), os.environ.get("API_TOKEN", "")
    out, status = io.StringIO(), "200 OK"
    if job is None:
        status = "404 Not Found"
    elif not token or not hmac.compare_digest(environ.get("HTTP_AUTHORIZATION", ""), f"Bearer {token}"):
        status = "403 Forbidden"
    else:
        try:
            with contextlib.redirect_stdout(out):
                job()
        except Exception:
            out.write("\n" + traceback.format_exc())
            status = "500 Internal Server Error"
    start_response(status, [("Content-Type", "text/plain; charset=utf-8")])
    return [out.getvalue().encode() or status.encode()]
