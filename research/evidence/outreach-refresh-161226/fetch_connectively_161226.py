# connectively-Domain + Oberberg-"Mitwirken"-Prämisse pruefen
import re, html, urllib.request, ssl

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
CTX = ssl.create_default_context()

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
        return r.getcode(), r.read().decode("utf-8", "replace")

for name, url in [
    ("CONNECTIVELY_IO", "https://www.connectively.io/"),
    ("CONNECTIVELY_APP", "https://connectively.io/"),
]:
    try:
        status, raw = get(url)
    except Exception as e:
        print("=====", name, "ERROR", type(e).__name__, e); continue
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S))))
    print("=====", name, status, "len", len(text))
    print("  HEAD:", text[:600])
    for kw in ("journalist", "request", "source", "free", "expert", "german", "deutsch"):
        i = text.lower().find(kw)
        if i >= 0:
            print(f"  [{kw}]", text[max(0,i-60):i+160])
    print()

try:
    status, raw = get("https://www.oberberg-nachrichten.de/")
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S))))
    print("===== OBERBERG MITWIRKEN-Pruefung, status", status, "len", len(text))
    for kw in ("mitwirken", "bürgerzeitung", "leserreporter"):
        cnt = text.lower().count(kw)
        i = text.lower().find(kw)
        print(f"  [{kw}] x{cnt}", ("| " + text[max(0,i-80):i+200]) if i >= 0 else "")
except Exception as e:
    print("OBERBERG ERROR", e)
