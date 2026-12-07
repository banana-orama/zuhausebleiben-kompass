#!/usr/bin/env python3
"""Live-Readback: kuendigen-Crosslink auf sturzerkennung (Commit d8d9519, Deploy via fa0620d).

Poll bis der Related-Link live ist (GitHub-Pages-Lag), dann Absenz-Checks auf Fremdseiten.
"""
import sys
import time
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
TARGET_PAGE = BASE + "/hausnotruf-sturzerkennung-oder-knopf.html"
FREMD = [
    BASE + "/bad-umbau-barrierefrei.html",
    BASE + "/region/hamburg.html",
    BASE + "/regional.html",
]
NEEDLE = "hausnotruf-kuendigen.html"
ANCHOR_HINT = "Hausnotruf kündigen"

passed, failed = 0, 0


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (readback)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


# 1) Deploy-Poll: bis zu 8 Versuche, 20 s Abstand
page = None
for attempt in range(1, 9):
    page = fetch(TARGET_PAGE)
    if NEEDLE in page and 'class="related"' in page:
        print(f"Poll {attempt}: kuendigen-Related LIVE")
        break
    print(f"Poll {attempt}: noch nicht live (Deploy-Lag), warte 20 s")
    time.sleep(20)
else:
    print("FAIL: kuendigen-Related nach 8 Polls nicht live")
    sys.exit(1)

# 2) Related-Sektion extrahieren und Reihenfolge pruefen
start = page.find('<section class="related">')
end = page.find("</section>", start)
related = page[start:end]
items = []
pos = 0
while True:
    pos = related.find("<li>", pos)
    if pos == -1:
        break
    li_end = related.find("</li>", pos)
    items.append(related[pos:li_end])
    pos = li_end
print(f"Related-Items: {len(items)}")
ok = False
for i, it in enumerate(items, 1):
    has = NEEDLE in it
    if has:
        ok = True
    print(f"  {i}. {'[KUENDIGEN]' if has else '          '} {it[:110]}")
if not ok:
    print("FAIL: kuendigen fehlt in der Related-Liste")
    sys.exit(1)
if ANCHOR_HINT not in related:
    print("FAIL: Anker-Text ohne Query-Phrase")
    sys.exit(1)
passed += 2

# 3) Absenzen auf Fremdseiten (keine ungezielte Ausbreitung)
for url in FREMD:
    body = fetch(url)
    rel_start = body.find('<section class="related">')
    rel = body[rel_start:body.find("</section>", rel_start)] if rel_start != -1 else ""
    if NEEDLE in rel:
        print(f"FAIL: unerwarteter kuendigen-Related auf {url}")
        failed += 1
    else:
        print(f"PASS: {url.split('.de')[1]} ohne kuendigen-Related")
        passed += 1

print(f"ERGEBNIS: {passed} PASS / {failed} FAIL")
sys.exit(1 if failed else 0)
