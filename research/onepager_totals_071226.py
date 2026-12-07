#!/usr/bin/env python3
"""Totals/Count-Extraktion aus dem Weekly-Roh-JSON fuer den Lifta-One-Pager (07.12.)."""
import json

SRC = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/lifta-onepager-071226/gsc_weekly_raw.json"

with open(SRC) as f:
    data = json.load(f)

for key in ("WOCHE 30.11-06.12", "30T 07.11-06.12", "VORFENSTER 31.10-29.11"):
    d = data[key]
    rows = d.get("rows") or []
    imp = sum(r.get("impressions", 0) for r in rows)
    clicks = sum(r.get("clicks", 0) for r in rows)
    pos = round(sum(r.get("position", 0) * r.get("impressions", 0) for r in rows) / imp, 1) if imp else None
    print(f"{key}: rows={len(rows)} imp={imp} clicks={clicks} pos={pos}")

for label in ("WOCHE 30.11-06.12 queries", "30T 07.11-06.12 queries", "VORFENSTER 31.10-29.11 queries"):
    week = data[label].get("rows") or []
    print(label, "->", len(week), "Queries | Top5:",
          [(r["keys"][0], r["impressions"], round(r["position"], 1)) for r in week[:5]])
pages = data["WOCHE pages"].get("rows") or []
print("WOCHE-Pages:", [(r["keys"][0].replace("https://zuhausebleiben-kompass.de", ""), r["impressions"], round(r["position"], 1)) for r in pages])
