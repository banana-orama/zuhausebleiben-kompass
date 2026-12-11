# -*- coding: utf-8 -*-
"""Fresh source pull for badumbau-mietwohnung (11.12.2026).
Fetches gii BGB 554/554a/555f, SGB XI 40, KfW 159 page into evidence dir,
cleans entities/soft-hyphens (html.unescape BEFORE U+00AD strip per skill rule),
prints the passages needed for needle selection. No assertions yet."""
import html, os, re, sys, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

TARGETS = [
    ("gii-bgb-554.html", "https://www.gesetze-im-internet.de/bgb/__554.html"),
    ("gii-bgb-554a.html", "https://www.gesetze-im-internet.de/bgb/__554a.html"),
    ("gii-bgb-555f.html", "https://www.gesetze-im-internet.de/bgb/__555f.html"),
    ("gii-sgb11-40.html", "https://www.gesetze-im-internet.de/sgb_11/__40.html"),
    ("kfw-159.html", "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-(159)/"),
]

def clean(raw: str) -> str:
    txt = html.unescape(raw)
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"\s+", " ", txt)
    return txt.strip()

for fname, url in TARGETS:
    path = os.path.join(OUT, fname)
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode("utf-8", errors="replace")
    except Exception as e:  # noqa
        print(f"### {fname}: FETCH FAIL {e}")
        continue
    with open(path, "w", encoding="utf-8") as f:
        f.write(raw)
    txt = clean(raw)
    print(f"### {fname} ({len(raw)} bytes raw, {len(txt)} chars clean)")

# Print key passages
for fname, marker, span in [
    ("gii-bgb-554.html", "(1) Der Mieter kann verlangen", 2600),
    ("gii-bgb-554a.html", "als erteilt", 1600),
    ("gii-bgb-555f.html", "bauliche Ma", 700),
    ("gii-sgb11-40.html", "wohnumfeldverbessernde", 900),
]:
    path = os.path.join(OUT, fname)
    if not os.path.exists(path):
        continue
    txt = clean(open(path, encoding="utf-8").read())
    idx = txt.find(marker)
    if idx < 0:
        print(f"\n--- {fname}: marker '{marker}' NOT FOUND (cleaned len {len(txt)})")
        continue
    print(f"\n--- {fname} @ {idx}")
    print(txt[idx:idx + span])

# KfW: applicant scope
path = os.path.join(OUT, "kfw-159.html")
if os.path.exists(path):
    txt = clean(open(path, encoding="utf-8").read())
    for marker in ["Antragsberechtigt", "antragsberechtigt", "Eigent", "Mieter"]:
        idx = txt.find(marker)
        print(f"\n--- kfw-159 '{marker}' @ {idx}")
        if idx >= 0:
            print(txt[idx:idx + 800])
            break
