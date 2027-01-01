"""Talk to the backend (server/, NestJS) over HTTP (stdlib only).

API_URL and API_TOKEN come from the environment (cloud) or .env next to this file (Mac). Not set = nothing is sent.
The token lets the jobs write; it never goes in the app, which only reads.
"""
import json, os, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))


def env():
    path, v = os.path.join(ROOT, ".env"), {}
    if os.path.exists(path):
        with open(path) as fh:
            v = dict(l.strip().split("=", 1) for l in fh if "=" in l and not l.startswith("#"))
    v.update({k: os.environ[k] for k in ("API_URL", "API_TOKEN") if os.environ.get(k)})
    return v if v.get("API_URL") and v.get("API_TOKEN") else None


def get(path):
    """GET JSON from the backend; None if not configured."""
    e = env()
    if not e:
        return None
    with urllib.request.urlopen(f"{e['API_URL']}{path}", timeout=30) as r:
        return json.load(r)


def post(path, body):
    """POST JSON to the backend. False if not configured; raises on HTTP or network errors."""
    e = env()
    if not e:
        return False
    req = urllib.request.Request(f"{e['API_URL']}{path}", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {e['API_TOKEN']}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
