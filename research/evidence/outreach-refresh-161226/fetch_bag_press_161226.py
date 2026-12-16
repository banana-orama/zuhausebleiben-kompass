# BAG-Ansprechpartner-Struktur + pressengers-Angebot genauer lesen
import re, html, urllib.request, ssl

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
CTX = ssl.create_default_context()

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
        return r.getcode(), r.read().decode("utf-8", "replace")

for name, url in [
    ("BAG", "https://www.wohnungsanpassung-bag.de/seite/259750/regionale-ansprechpartner.html"),
    ("PRESS", "https://pressengers.de/"),
]:
    try:
        status, raw = get(url)
    except Exception as e:
        print(name, "ERROR", e); continue
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S))))
    print("=====", name, status, len(text))
    # Links extrahieren (fuer BAG: die Ziellinks der Ansprechpartner)
    links = sorted(set(re.findall(r'href="(https?://[^"]+)"', raw)))
    ext = [l for l in links if 'wohnungsanpassung-bag' not in l][:20]
    print("EXTERNAL LINKS:", ext)
    print("TEXT:", text[:2200])
    print()
