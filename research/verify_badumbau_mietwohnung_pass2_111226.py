# -*- coding: utf-8 -*-
"""Second pass 11.12.2026: retry gii 554a (404 transient / wrong shortcode),
print full 555f text, extract SGB XI 40 Abs.4 amounts, KfW 159 applicant passage."""
import html, os, re, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

def clean(raw: str) -> str:
    txt = html.unescape(raw)
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = txt.replace("\u00ad", "")
    txt = re.sub(r"\s+", " ", txt)
    return txt.strip()

def fetch(fname, url):
    path = os.path.join(OUT, fname)
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"### {fname}: FETCH FAIL {e}")
        return None
    with open(path, "w", encoding="utf-8") as f:
        f.write(raw)
    print(f"### {fname} ({len(raw)} bytes raw) saved")
    return clean(raw)

# 1) Retry 554a twice with delays
for attempt in (1, 2):
    txt = fetch("gii-bgb-554a.html", "https://www.gesetze-im-internet.de/bgb/__554a.html")
    if txt is not None:
        idx = txt.find("Zustimmungsfiktion")
        print("--- 554a cleaned:")
        print(txt[:1400])
        break

# 2) Full 555f text (short page)
p = os.path.join(OUT, "gii-bgb-555f.html")
if os.path.exists(p):
    print("\n--- 555f FULL:")
    print(clean(open(p, encoding="utf-8").read()))

# 3) SGB XI 40: Abs.4 with amounts
p = os.path.join(OUT, "gii-sgb11-40.html")
if os.path.exists(p):
    txt = clean(open(p, encoding="utf-8").read())
    i = txt.find("(4)")
    while i >= 0 and "4 180" not in txt[i:i+200]:
        i = txt.find("(4)", i + 1)
    print(f"\n--- sgb11-40 Abs.4 @ {i}:")
    print(txt[i:i+1200] if i >= 0 else "Abs.4 marker not found; searching amounts")
    if i < 0:
        for amt in ["4 180", "16 720"]:
            j = txt.find(amt)
            print(f"'{amt}' @ {j}: ", txt[max(0, j-300):j+300] if j >= 0 else "not found")

# 4) KfW 159 full applicant passage
p = os.path.join(OUT, "kfw-159.html")
if os.path.exists(p):
    txt = clean(open(p, encoding="utf-8").read())
    for marker in ["Wer kann antragen", "kann antragen"]:
        i = txt.find(marker)
        if i >= 0:
            print(f"\n--- kfw-159 '{marker}' @ {i}:")
            print(txt[i:i+1100])
            break
    # Vermieter/Zustimmung mention on KfW page?
    for kw in ["Zustimmung", "Vermieter", "Vermieterin"]:
        j = txt.find(kw)
        print(f"\n--- kfw-159 '{kw}' @ {j}: ", txt[max(0, j-200):j+400] if j >= 0 else "not found")
