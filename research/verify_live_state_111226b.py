#!/usr/bin/env python3
"""Live-State-Verify 11.12. nachm. (Wochenbericht-Lauf 16:47): Live-Site vs. 4er-Stapel.

Prueft: Sitemap-Loc-Zahl live,badumbau-mietwohnung/Brandenburg-Karten live, Einzeln-URLs,
lokale dist-Zahlen zum Abgleich. Keine Mutation.
"""
import json
import re
import urllib.request

BASE = "https://zuhausebleiben-kompass.de"
OUT = {"checked_at": "2026-12-11T16:47+01:00"}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (zk-live-state)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return None, f"ERR {e}"

# 1. Live-Sitemap
st, body = get(BASE + "/sitemap.xml")
locs = re.findall(r"<loc>(.*?)</loc>", body) if st == 200 else []
OUT["live_sitemap"] = {
    "status": st,
    "locs": len(locs),
    "badumbau_mietwohnung": any("badumbau-mietwohnung" in l for l in locs),
    "brandenburg": any("brandenburg" in l for l in locs),
    "region_count": sum(1 for l in locs if "/region-" in l),
}

# 2. Einzeln-URLs
urls = [
    "/",
    "/region-brandenburg.html",
    "/region-saarland.html",
    "/treppenlift-kurvige-treppe.html",
    "/badumbau-mietwohnung.html",
    "/llms-full.txt",
]
OUT["urls"] = {}
for u in urls:
    s, b = get(BASE + u)
    robots = ""
    if s == 200 and u.endswith(".html"):
        m = re.search(r'<meta name="robots" content="([^"]+)"', b)
        robots = m.group(1) if m else "NO-ROBOTS-META"
    OUT["urls"][u] = {"status": s, "robots": robots}

# 3. Lokal zum Abgleich
ls = open("dist/sitemap.xml").read()
llocs = re.findall(r"<loc>(.*?)</loc>", ls)
import glob
OUT["local"] = {
    "dist_html": len(glob.glob("dist/*.html")),
    "sitemap_locs": len(llocs),
    "badumbau_mietwohnung_in_sitemap": any("badumbau-mietwohnung" in l for l in llocs),
}

# 4. Konsistenz live vs lokal (lokale dist ist PREVIEW-Build nach npm test; loc-Set kann abweichen,
#    but article presence in BOTH sitemaps is the deploy-gap signal)
OUT["deploy_gap"] = {
    "article_missing_live": not OUT["live_sitemap"]["badumbau_mietwohnung"],
    "article_in_local_sitemap": OUT["local"]["badumbau_mietwohnung_in_sitemap"],
}

print(json.dumps(OUT, indent=2, ensure_ascii=False))
