#!/usr/bin/env python3
"""Ready-to-Fire: Live-Readback des PNOG-FLIP (c670c3d) NACH Betreiber-Push + Deploy.

Lauf nach `git push origin main`: pollt die zwei Flip-Seiten bis der BR-Zustimmungs-
Satz live ist (GitHub-Pages-Lag ~2-10 min), prueft Positive/Absenzen/Sitemap/llms-full
und reicht die 3 URLs per IndexNow nach. Exit 0 = ALL PASS.
Run: python3 research/verify_pnog_flip_live_181226.py [--nowait]
"""
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
VP = "/verhinderungspflege-tagespflege-ueberblick.html"
FOE = "/treppenlift-foerderung-ohne-pflegegrad.html"

POSITIVE = {
    VP: [
        "Der Bundesrat hat das Gesetz am 18. Dezember 2026 passieren lassen",
        "Was sich zum 1. Januar 2027 ändert",
        "begleitende Entschließung",
    ],
    FOE: [
        "Zustimmung des Bundesrates am 18. Dezember 2026",
        "Erstens ist das Gesetz beschlossen — Bundestag 11. Dezember 2026",
    ],
}
ABSENCE = {
    VP: [
        "ist für den 18. Dezember 2026 vorgesehen",
        "können sich noch",
    ],
    FOE: [
        "ist für den 18. Dezember 2026 vorgesehen",
        "können sich noch",
    ],
}
SOURCE_URL = "bundesrat.de/DE/plenum/bundesrat-kompakt/26/1071/1071-pk.html"
LLMS_NEEDLE = "Der Bundesrat hat das Gesetz am 18. Dezember 2026 passieren lassen"
SITEMAP_LOCS_MIN = 69  # Flip fuegt keine Seiten hinzu; nur Gleichstand erzwingen

fails = []


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "zk-readback/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def text_of(html):
    text = re.sub(r"<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", text)


def wait_for_flip(max_minutes=25, nowait=False):
    if nowait:
        return True
    deadline = time.time() + max_minutes * 60
    while time.time() < deadline:
        try:
            t = text_of(fetch(BASE + FOE))
            if "Zustimmung des Bundesrates am 18. Dezember 2026" in t:
                return True
        except Exception:
            pass
        print(f"  Deploy-Lag: Flip-Satz noch nicht live ({time.strftime('%H:%M:%S')}) — weiteres Poll in 120 s")
        time.sleep(120)
    return False


def check(label, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(label)


def main():
    nowait = "--nowait" in sys.argv
    if not wait_for_flip(nowait=nowait):
        print("FAIL Deploy-Lag: Flip-Satz nach 25 min nicht live — Deploy prüfen")
        sys.exit(1)
    for path in (VP, FOE):
        html = fetch(BASE + path)
        t = text_of(html)
        for n in POSITIVE[path]:
            check(f"{path}: enthält '{n[:52]}…'", n in t)
        check(f"{path}: Quelle 1071-pk.html verlinkt", SOURCE_URL in html)
        for n in ABSENCE[path]:
            check(f"{path}: Alt-Formulierung '{n[:44]}…' 0×", n not in t)
    sitemap = fetch(BASE + "/sitemap.xml")
    locs = len(re.findall(r"<loc>", sitemap))
    check(f"Sitemap {locs} locs (>= {SITEMAP_LOCS_MIN})", locs >= SITEMAP_LOCS_MIN)
    llms = fetch(BASE + "/llms-full.txt")
    check("llms-full trägt BR-Zustimmungs-Satz", LLMS_NEEDLE in llms)
    home = text_of(fetch(BASE + "/index.html"))
    check("Homepage robots index,follow",
          'name="robots" content="index,follow"' in fetch(BASE + "/index.html"))
    if fails:
        print(f"\n{len(fails)} FAIL(s) — IndexNow NICHT ausgeführt")
        sys.exit(1)
    key = pathlib.Path("dist/indexnow-key.txt").read_text().strip()
    payload = {
        "host": "zuhausebleiben-kompass.de",
        "key": key,
        "keyLocation": BASE + "/indexnow-key.txt",
        "urlList": [BASE + VP, BASE + FOE, BASE + "/index.html"],
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: HTTP {r.status} für {len(payload['urlList'])} URLs")
    print("\nALL PASS — PNOG-FLIP live verifiziert")


if __name__ == "__main__":
    main()
