#!/usr/bin/env python3
"""GSC Wochenpull fuer den Wochenbericht 18.12.2026 (Cron 16:47).

Fenster (dataState=final): (a) Berichtswoche Mo-So 07.12.-13.12.,
(b) Vorwoche 30.11.-06.12. (Vergleich), (c) 30T 14.11.-13.12.
Top-Queries/Pages je Vollwoche. Run:
CLOUDSDK_PYTHON=/opt/homebrew/bin/python3.11 python3 research/gsc_weekly_181226.py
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
                        "evidence", "wochenbericht-181226", "gsc_weekly_raw.json")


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
    print("clicks:", d.get("clicks", 0), "impressions:", d.get("impressions", 0),
          "pos:", round(d.get("position", 0), 1) if d.get("position") else "-")
    for row in (d.get("rows") or []):
        keys = ",".join(row.get("keys", []))
        print(f"  {keys} | imp {row.get('impressions')} | pos {round(row.get('position', 0), 1)} | clicks {row.get('clicks')}")
    print()


def main():
    tok = token()
    windows = {
        "WOCHE 07.12-13.12": ("2026-12-07", "2026-12-13"),
        "VORWOCH 30.11-06.12": ("2026-11-30", "2026-12-06"),
        "30T 14.11-13.12": ("2026-11-14", "2026-12-13"),
    }
    out = {}
    for label, (s, e) in windows.items():
        out[label] = query(tok, s, e)
        show(f"{label} totals", out[label])
    for label in ("WOCHE 07.12-13.12", "VORWOCH 30.11-06.12"):
        s, e = windows[label]
        out[label + " queries"] = query(tok, s, e, ["query"])
        show(f"{label} top queries", out[label + " queries"])
    out["WOCHE pages"] = query(tok, "2026-12-07", "2026-12-13", ["page"])
    show("WOCHE top pages", out["WOCHE pages"])
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(out, f)
    print("RAW ->", OUT_JSON)


if __name__ == "__main__":
    main()
