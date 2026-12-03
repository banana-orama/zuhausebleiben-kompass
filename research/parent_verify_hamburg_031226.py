#!/usr/bin/env python3
"""Parent-Live-Verifikation Hamburg-Kernzahlen (03.12.2026) — Subagent-Claims gegen LIVE-Originale.
Prüft: RL-PDF (Bausteine 6.230/16.480/3.100/6.110, 12.360, 8.750, Gültig ab 1. Januar 2026),
Flyer (Mieter-Ausschluss-Satz), Produktseite (3.000-20.000-Rahmen, Treppenlift-Nennung).
Exit != 0 bei jedem FAIL."""
import re, sys, html as html_mod, subprocess, urllib.request, os

EV = "research/evidence/region-screen-031226/hamburg/parent_live_031226"
os.makedirs(EV, exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

def fetch(url, dest, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        data = r.read()
    if binary:
        open(dest, "wb").write(data)
    else:
        open(dest, "w", encoding="utf-8", errors="replace").write(data.decode("utf-8", "replace"))
    return data

def clean(raw):
    txt = re.sub(r"<[^>]+>", " ", raw)
    txt = html_mod.unescape(txt)
    txt = txt.replace("\u00ad", "").replace("\u202f", " ").replace("\xa0", " ")
    return re.sub(r"\s+", " ", txt)

results = []
def check(label, haystack, needle, want=True):
    n = haystack.count(needle)
    ok = (n >= 1) if want else (n == 0)
    results.append(("PASS" if ok else "FAIL", label, needle, n))
    return ok

# 1) RL-PDF live
rl_url = "https://www.ifbhh.de/resource/blob/1998/a85bcbcbca067de9d4e6be779f2d774e/foerderrichtlinie-barrierefreier-umbau-von-selbstgenutztem-wohneigentum-data.pdf"
rl_pdf = os.path.join(EV, "rl-live.pdf")
try:
    fetch(rl_url, rl_pdf, binary=True)
    rl_txt = subprocess.run(["pdftotext", "-layout", rl_pdf, "-"], capture_output=True, timeout=60).stdout.decode("utf-8", "replace")
    rl_norm = rl_txt.replace("\u00ad", "").replace("\xa0", " ")
    rl_norm = re.sub(r"[ \t]+", " ", rl_norm)
    check("RL Baustein gerade Treppe", rl_norm, "6.230")
    check("RL Baustein gewendelte Treppe", rl_norm, "16.480")
    check("RL Baustein weiteres Geschoss (3.100)", rl_norm, "3.100")
    check("RL Baustein weiteres Geschoss (6.110)", rl_norm, "6.110")
    check("RL Treppenlift mit Plattform", rl_norm, "12.360")
    check("RL Aufzug (8.750)", rl_norm, "8.750")
    check("RL Gültigkeit", rl_norm, "1. Januar 2026")
    check("RL Treppenlift namentlich", rl_norm, "Treppenlift")
except Exception as e:
    results.append(("FAIL", "RL-PDF fetch/pdftotext", str(e), 0))

# 2) Flyer live (Mieter-Ausschluss)
flyer_url = "https://www.ifbhh.de/resource/blob/2108/4d4a260276b4ec884e9a1aeb8068c0dd/flyer-barrierefreier-umbau-data.pdf"
flyer_pdf = os.path.join(EV, "flyer-live.pdf")
try:
    fetch(flyer_url, flyer_pdf, binary=True)
    flyer_txt = subprocess.run(["pdftotext", flyer_pdf, "-"], capture_output=True, timeout=60).stdout.decode("utf-8", "replace")
    flyer_norm = re.sub(r"\s+", " ", flyer_txt.replace("\u00ad", ""))
    check("Flyer Mieter-Ausschluss", flyer_norm, "Mieter können den Zuschuss nicht beantragen")
except Exception as e:
    results.append(("FAIL", "Flyer fetch/pdftotext", str(e), 0))

# 3) Produktseite live
pg_url = "https://www.ifbhh.de/foerderprogramm/barrierefreier-umbau-von-selbstgenutzten-eigenheimen"
pg_html = os.path.join(EV, "produktseite-live.html")
try:
    raw = fetch(pg_url, pg_html).decode("utf-8", "replace")
    txt = clean(raw)
    check("Produktseite Rahmen 20.000", txt, "20.000")
    check("Produktseite Rahmen 3.000", txt, "3.000")
    check("Produktseite Treppenlift", txt, "Treppenlift")
except Exception as e:
    results.append(("FAIL", "Produktseite fetch", str(e), 0))

fails = 0
for status, label, needle, n in results:
    print(f"{status}  {label}: {needle!r} -> {n}")
    if status == "FAIL":
        fails += 1
print(f"\nERGEBNIS: {len(results) - fails} PASS / {fails} FAIL")
sys.exit(1 if fails else 0)
