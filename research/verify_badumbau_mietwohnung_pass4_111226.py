# -*- coding: utf-8 -*-
"""Pass 4: resolve gii BGB 554a via TOC; also raw-href inspection of 554 page."""
import html, os, re, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

raw = open(os.path.join(OUT, "gii-bgb-554.html"), encoding="utf-8").read()
print("--- raw hrefs on 554 page:", re.findall(r'href="([^"]*55[0-9]+[^"]*)"', raw)[:8])

url = "https://www.gesetze-im-internet.de/bgb/index.html"
try:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        idx = r.read().decode("utf-8", errors="replace")
    print(f"--- bgb index fetched ({len(idx)} bytes)")
    with open(os.path.join(OUT, "gii-bgb-index.html"), "w", encoding="utf-8") as f:
        f.write(idx)
    # find 554a and neighbors in TOC
    hits = re.findall(r'href="(__[^"]+\.html)"[^>]*>([^<]*(?:554|555)[^<]*)<', idx)
    for h in hits[:14]:
        print("TOC:", h)
except Exception as e:
    print("index fetch fail:", e)
