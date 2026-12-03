#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Haengt die SEKUNDAER-Quelle treppenliftwissen.de an das SH-Ledger an (id 20)."""
import json
from pathlib import Path

p = Path("/Users/mac/agentic-business/barrierefrei-leads/research/region-screen-031226-sh-ledger.json")
d = json.loads(p.read_text(encoding="utf-8"))
ids = [s["id"] for s in d["sources"]]
assert 20 not in ids, "id 20 existiert bereits"
d["sources"].append({
    "id": 20,
    "label": "SEKUNDÄR — treppenliftwissen.de (Treppenlift-Anbieter-Portal, TL 21×; kontextualisiert den Alt-Mythos „IB.SH-Zuschuss Wohnen im Alter bis 5.000 €“; keine Zahlen übernommen)",
    "url": "https://www.treppenliftwissen.de/foerderung/schleswig-holstein/",
    "evidence": "SEKUNDAER-treppenliftwissen-sh.txt",
    "quotes": [
        "Treppenlift-Förderung in Schleswig-Holstein: kein Landesprogramm, Pflegekasse und KfW",
        "In Treppenlift-Ratgebern kursiert ein IB.SH-Zuschuss „Wohnen im Alter“ (bis 5.000 €). Auf der IB.SH-Website ist dieses Produkt nicht auffindbar (Stand: Oktober 2026); verlassen Sie sich nicht darauf, sondern fragen Sie im Zweifel direkt bei der IB.SH nach.",
        "Schleswig-Holstein hat kein Landesprogramm, das den Treppenlift-Einbau im bestehenden Zuhause fördert.",
        "Kein offenes Landesprogramm für den Barriereabbau im Bestand; der IB.SH-Modernisierungszuschuss für Selbstnutzer nimmt derzeit keine Anträge an"
    ],
    "needles_absent": {},
    "needles_note": "Treppenlift-Verkaufsinteresse; nur als Mythos-/Lage-Kontext geführt — die amtliche Beleglage (Quellen 1-19) ist identisch: Stopp + kein offener Landes-Zuschussweg. 'Wohnen im Alter'-Produkt auf ib-sh.de nicht auffindbar (auch eigene Products-Sitemap-Prüfung 03.12.2026).",
})
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
check = json.loads(p.read_text(encoding="utf-8"))
print("SH sources now:", len(check["sources"]), "| ids:", [s["id"] for s in check["sources"]])
