#!/usr/bin/env python3
"""GSC Wochenpull fuer den Liftstar-Januar-One-Pager (07.12.2026).

Fenster: (a) 30.11.-06.12. (Berichtswoche), (b) 07.11.-06.12. (30 Tage),
(c) MoM-Vergleich 31.10.-29.11. Top-Queries/Pages je Fenster.
Run: CLOUDSDK_PYTHON=/opt/homebrew/bin/python3.11 python3 research/gsc_weekly_071226.py
"""
import json
import os
import subprocess
import sys
import urllib.request

SITE = "sc-domain%3Azuhausebleiben-kompass.de"
URL = f"https://searchconsole.googleapis.com/webmasters/v3/sites/{SITE}/searchAnalytics/query"
QUOTA_PROJECT = "gen-lang-client-0840820042"
OUT_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "evidence", "lifta-onepager-071226", "gsc_weekly_raw.json")


def token():
    env = dict(os.environ, CLOUDSDK_PYTHON="/opt/homebrew/bin/python3.11")
    r = subprocess.run(["gcloud", "auth", "application-default", "print-access-token"],
                       capture_output=True, text=True, timeout=60, env=env)
    if r.returncode != 0:
        print("TOKEN-FEHLER:", r.stderr[:300], file=sys.stderr)
        sys.exit(2)
    return r.stdout.strip()


def query(tok, start, end, dims=None, limit=10):
    body = {"startDate": start, "endDate": end, "rowLimit": limit,
            "dataState": "final"}
    if dims:
        body["dimensions"] = dims
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {tok}",
            "Content-Type": "application/json",
            "x-goog-user-project": QUOTA_PROJECT,
        }, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def show(label, d):
    print(f"== {label} ==")
    print("clicks:", d.get("clicks", 0), "impressions:", d.get("impressions", 0))
    for row in (d.get("rows") or []):
        keys = ",".join(row.get("keys", []))
        print(f"  {keys} | imp {row.get('impressions')} | pos {round(row.get('position', 0), 1)} | clicks {row.get('clicks')}")
    print()


def main():
    tok = token()
    windows = {
        "WOCHE 30.11-06.12": ("2026-11-30", "2026-12-06"),
        "30T 07.11-06.12": ("2026-11-07", "2026-12-06"),
        "VORFENSTER 31.10-29.11": ("2026-10-31", "2026-11-29"),
    }
    out = {}
    for label, (s, e) in windows.items():
        out[label] = query(tok, s, e)
        show(f"{label} totals", out[label])
    for label, (s, e) in windows.items():
        out[label + " queries"] = query(tok, s, e, ["query"])
        show(f"{label} top queries", out[label + " queries"])
    out["WOCHE pages"] = query(tok, "2026-11-30", "2026-12-06", ["page"])
    show("WOCHE top pages", out["WOCHE pages"])
    with open(OUT_JSON, "w") as f:
        json.dump(out, f)
    print("RAW ->", OUT_JSON)


if __name__ == "__main__":
    main()
