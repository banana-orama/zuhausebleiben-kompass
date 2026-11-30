#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Runde-8-Scan: IBB-VVI-Staende, WEG/WRM-Quotes, Senat-Wohnen-Links."""
import re

BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-271126"

# 1) Stand-Datum je IBB VVI
for f in ["ibb-kfw-altersgerecht-vvi", "ibb-altersgerecht-wohnen-vvi", "ibb-wohnraum-modernisieren-vvi"]:
    txt = open(BASE + f"/berlin/{f}.txt", encoding="utf-8", errors="replace").read()
    stands = re.findall(r"Stand\s*[0-9]{1,2}/[0-9]{4}|Stand\s*[0-9]{2}\.[0-9]{2}\.[0-9]{4}", txt)
    print(f, "Stand-Tokens:", stands[:6], "| Len:", len(txt))

# 2) IBB Wohnraum Modernisieren VVI: Selbstnutzer/Zweck/Zins
txt = open(BASE + "/berlin/ibb-wohnraum-modernisieren-vvi.txt", encoding="utf-8", errors="replace").read()
for pat in [r"Zweck", r"Zinssatz", r"zins", r"Sollzins"]:
    for m in list(re.finditer(pat, txt, flags=re.I))[:3]:
        s = max(0, m.start() - 120)
        print(f"[WRM-VVI {pat}]", re.sub(r"\s+", " ", txt[s:m.end() + 200])[:300])

# 3) IBB WEG Seite: Treppenlift + Selbstnutzer-Kontext
txt = open(BASE + "/berlin/ibb-weg-finanzierung.txt", encoding="utf-8", errors="replace").read()
for m in list(re.finditer(r"Treppenlift\w*", txt, flags=re.I))[:2]:
    s = max(0, m.start() - 260)
    print("[WEG-SEITE]", re.sub(r"\s+", " ", txt[s:m.end() + 120])[:420])

# 4) Senat root html: /sen/bauen/-Links sammeln
raw = open(BASE + "/berlin/senbauen-root.html", encoding="utf-8", errors="replace").read()
seen = set()
for m in re.finditer(r'href="(/sen/bauen/[^"#]+)"[^>]*>(.{0,80}?)</a>', raw, flags=re.S):
    u = m.group(1)
    t = re.sub(r"<[^>]+>", "", m.group(2)).strip()
    if u in seen:
        continue
    seen.add(u)
    if any(k in u for k in ["wohnen", "modern", "neubau", "bestand"]):
        print("SEN-LINK:", u, "|", t[:60])
