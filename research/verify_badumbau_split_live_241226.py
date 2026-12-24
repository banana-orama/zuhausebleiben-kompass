#!/usr/bin/env python3
"""Ready-to-Fire: Live-Readback des bad-umbau H2-/Anchor-Splits (dea5570) NACH Betreiber-Push + Deploy.

Lauf nach `git push origin main`: pollt /bad-umbau-barrierefrei.html bis die neue
Sektion 10 live ist (GitHub-Pages-Lag ~2-10 min), prueft Positive/Absenzen/
robots/canonical/Sitemap/llms-full und reicht 3 URLs per IndexNow nach.
Exit 0 = ALL PASS.

Modi:
  python3 research/verify_badumbau_split_live_241226.py           # Poll auf NEU-Zustand
  python3 research/verify_badumbau_split_live_241226.py --precheck
      # Vorprobe gegen ALT-Stand (vor Push): positive = Alt-Marker, Absenzen umgekehrt
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
ART = "/bad-umbau-barrierefrei.html"

H2 = "Antrag vor dem Umbaubeginn stellen"

# Positive im NEU-Zustand (nach Push, dea5570)
POSITIVE = [
    f'<section id="abschnitt-10"><h2>{H2}</h2>',
    f'<a href="#abschnitt-10">{H2}</a>',
    "<p>Beantragen Sie den Zuschuss nach § 40 Absatz 4 SGB XI, bevor der Umbau beginnt",
    '<ol start="8">',
]
# Absenzen im NEU-Zustand (Lead-in de-dupliziert, alte TOC-Hälfte weg)
ABSENCE = [
    f"{H2}: Beantragen",   # kombinierte Lead-in-Form aus dc5d399
    '<ol start="9">',      # alte zweite TOC-Hälfte (12-Sektionen-Build)
]

# Vorprobe (ALT-Stand, wie live seit 23.12/deploy dc5d399): Erwartungen invertiert
PRE_POSITIVE = [
    f"{H2}: Beantragen",   # Absatz-Leadin noch kombiniert
]
PRE_ABSENCE = [
    f'<section id="abschnitt-10"><h2>{H2}</h2>',
    f'<a href="#abschnitt-10">{H2}</a>',
]

SITEMAP_LOCS = 70
LLMS_POS = [H2]
LLMS_ABS = [f"{H2}: Beantragen"]

INDEXNOW_URLS = [
    BASE + ART,
    BASE + "/llms-full.txt",
    BASE + "/",
]
INDEXNOW_KEY = "0197401362e43b3733658ba62885d702"

fails = []


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "zk-readback/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def check(name, html, positives, absences):
    ok = True
    for needle in positives:
        if needle not in html:
            fails.append(f"POSITIVE fehlt: {name}: {needle[:90]}")
            ok = False
    for needle in absences:
        if needle in html:
            fails.append(f"ABSENZ live (erwartet 0x): {name}: {needle[:90]}")
            ok = False
    return ok


def wait_for_flip(max_minutes=25, nowait=False):
    deadline = time.time() + max_minutes * 60
    n = 0
    while True:
        n += 1
        try:
            html = fetch(BASE + ART)
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"  poll {n}: fetch-Fehler {e}; retry 60 s")
            if time.time() > deadline:
                return None
            time.sleep(60)
            continue
        if all(p in html for p in POSITIVE[:2]):
            print(f"  poll {n}: Sektion 10 live")
            return html
        if nowait or time.time() > deadline:
            print(f"  poll {n}: Flip NICHT live (nowait={nowait})")
            return None
        print(f"  poll {n}: Flip noch nicht live; retry 60 s")
        time.sleep(60)


def main():
    nowait = "--nowait" in sys.argv
    precheck = "--precheck" in sys.argv

    if precheck:
        html = fetch(BASE + ART)
        check("article ALT", html, PRE_POSITIVE, PRE_ABSENCE)
        if fails:
            print("PRECHECK FAILS:")
            for f in fails:
                print("  FAIL:", f)
            sys.exit(1)
        print("PRECHECK PASS: ALT-Stand wie dokumentiert (Lead-in kombiniert, Sektion 10 fehlt) — Script-Logik verifiziert, Flip wartet auf Push.")
        return

    html = wait_for_flip(nowait=nowait)
    if html is None:
        fails.append("Flip/Sektion 10 nicht live geworden")
    else:
        check("article", html, POSITIVE, ABSENCE)
        robots = re.search(r'<meta name="robots" content="([^"]+)"', html)
        print("robots:", robots.group(1) if robots else "FEHLT")
        if not robots or robots.group(1) != "index,follow":
            fails.append(f"robots != index,follow ({robots.group(1) if robots else 'FEHLT'})")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        print("canonical:", can.group(1) if can else "FEHLT")
        if not can or "bad-umbau-barrierefrei.html" not in can.group(1):
            fails.append("canonical falsch/fehlt")

    try:
        smap = fetch(BASE + "/sitemap.xml")
        locs = len(re.findall(r"<loc>", smap))
        print("sitemap locs:", locs)
        if locs != SITEMAP_LOCS:
            fails.append(f"sitemap locs {locs} != {SITEMAP_LOCS}")
    except (urllib.error.URLError, TimeoutError) as e:
        fails.append(f"sitemap fetch-Fehler: {e}")

    try:
        llms = fetch(BASE + "/llms-full.txt")
        check("llms-full", llms, LLMS_POS, LLMS_ABS)
    except (urllib.error.URLError, TimeoutError) as e:
        fails.append(f"llms-full fetch-Fehler: {e}")

    if fails:
        print("ALL FAIL:")
        for f in fails:
            print("  FAIL:", f)
        sys.exit(1)

    print("ALL PASS — Deploy live, llms/sitemap ok.")
    payload = json.dumps({
        "host": "zuhausebleiben-kompass.de",
        "key": INDEXNOW_KEY,
        "keyLocation": f"{BASE}/indexnow-key.txt",
        "urlList": INDEXNOW_URLS,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/IndexNow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read(200).decode("utf-8", "replace")
        print("IndexNow HTTP", r.status, body if body else "(leer)")
        if r.status != 200:
            sys.exit(1)
    except urllib.error.HTTPError as e:
        print("IndexNow HTTP", e.code, e.read(200).decode("utf-8", "replace"))
        sys.exit(1)


if __name__ == "__main__":
    main()
