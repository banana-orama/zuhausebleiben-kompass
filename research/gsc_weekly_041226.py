#!/usr/bin/env python3
"""GSC Wochenpull für den Wochenbericht 04.12.2026.

Fenster: (a) 28.11.–04.12. (Berichtswoche), (b) 05.11.–04.12. (30 Tage).
Totals + Top-10 Queries + Top-10 Pages. ADC-Token via gcloud,
Quota-Project-Header laut Daily-Mining-Konfiguration.
"""
import json
import subprocess
import urllib.request

SITE = "sc-domain%3Azuhausebleiben-kompass.de"
URL = f"https://searchconsole.googleapis.com/webmasters/v3/sites/{SITE}/searchAnalytics/query"
QUOTA_PROJECT = "gen-lang-client-0840820042"


def token():
    r = subprocess.run(["gcloud", "auth", "application-default", "print-access-token"],
                       capture_output=True, text=True, timeout=60)
    return r.stdout.strip()


def query(start, end, dims=None, limit=10):
    body = {"startDate": start, "endDate": end, "rowLimit": limit,
            "dataState": "final"}
    if dims:
        body["dimensions"] = dims
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {token()}",
            "Content-Type": "application/json",
            "x-goog-user-project": QUOTA_PROJECT,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def show(label, d, rows_key=None):
    print(f"== {label} ==")
    print("clicks:", d.get("clicks"), "impressions:", d.get("impressions"))
    for row in (d.get("rows") or []):
        keys = ",".join(row.get("keys", []))
        print(f"  {keys} | imp {row.get('impressions')} | pos {round(row.get('position', 0), 1)} | clicks {row.get('clicks')}")
    print()


for label, (s, e) in {
    "WOCHE 28.11-04.12 totals": ("2026-11-28", "2026-12-04"),
    "30T 05.11-04.12 totals": ("2026-11-05", "2026-12-04"),
}.items():
    show(label, query(s, e))

show("WOCHE top queries", query("2026-11-28", "2026-12-04", ["query"]), None)
show("WOCHE top pages", query("2026-11-28", "2026-12-04", ["page"]), None)
