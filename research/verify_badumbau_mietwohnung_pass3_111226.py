# -*- coding: utf-8 -*-
"""Third pass: find correct gii slug for Zustimmungsfiktion via neighbor links,
fetch 555d, extract SGB XI Abs.4 intro + KfW applicant block fully."""
import html, os, re, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

def clean(raw):
    txt = html.unescape(raw)
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = txt.replace("\u00ad", "")
    return re.sub(r"\s+", " ", txt).strip()

# 1) neighbor links of 554
raw = open(os.path.join(OUT, "gii-bgb-554.html"), encoding="utf-8").read()
links = re.findall(r'href="(__[a-z0-9]+\.html)"[^>]*>([^<]+)<', raw)
print("--- 554 neighbor links:", links[:8])

def fetch_save(fname, url):
    path = os.path.join(OUT, fname)
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            rawb = r.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"### {fname}: FETCH FAIL {e}")
        return None
    with open(path, "w", encoding="utf-8") as f:
        f.write(rawb)
    print(f"### {fname} saved ({len(rawb)} bytes)")
    return clean(rawb)

# 2) 554a via what neighbor says
for slug, _ in links:
    if "554" in slug and slug != "__554.html":
        txt = fetch_save("gii-bgb-" + slug.replace("__", "").replace(".html", "") + ".html",
                         "https://www.gesetze-im-internet.de/bgb/" + slug)
        if txt:
            print("--- " + slug + " cleaned:")
            print(txt[:1500])

# 3) 555d Modernisierung definition
txt = fetch_save("gii-bgb-555d.html", "https://www.gesetze-im-internet.de/bgb/__555d.html")
if txt:
    print("\n--- 555d cleaned:")
    print(txt[:1200])

# 4) SGB XI Abs.4 intro
txt = clean(open(os.path.join(OUT, "gii-sgb11-40.html"), encoding="utf-8").read())
i = txt.find("4 180")
print("\n--- sgb11-40 Abs.4 intro (before amounts):")
print(txt[max(0, i-1100):i+120])

# 5) KfW applicant block
txt = clean(open(os.path.join(OUT, "kfw-159.html"), encoding="utf-8").read())
i = txt.find("unabhängig vom Alter")
print("\n--- kfw-159 applicant block:")
print(txt[max(0, i-800):i+500])
# 455 status on page?
for kw in ["455", "Investitionszuschuss", "gestellte"]:
    j = txt.find(kw)
    print(f"\n--- kfw-159 '{kw}' @ {j}: ", txt[max(0, j-250):j+350] if j >= 0 else "not found")
