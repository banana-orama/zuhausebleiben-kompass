# PressePort + openPR + lk-wohnberatung.nrw live pruefen
import re, html, urllib.request, ssl

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}
CTX = ssl.create_default_context()

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
        return r.getcode(), r.read().decode("utf-8", "replace")

for name, url in [
    ("PRESSPORT", "https://www.pressport.com/de/"),
    ("PRESSPORT_SIGNUP", "https://www.pressport.com/de/signup/journalist"),
    ("OPENPR_JOURNALISTEN", "https://www.openpr.de/journalisten/"),
    ("LKW_NRW", "https://lk-wohnberatung.nrw/"),
]:
    try:
        status, raw = get(url)
    except Exception as e:
        print("=====", name, "ERROR", type(e).__name__, e); continue
    text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S))))
    emails = sorted(set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', text)))[:8]
    print("=====", name, status, "len", len(text), "emails", emails)
    for kw in ("journalist", "redaktion", "anfrage", "kontakt", "anmelden", "registrier", "kostenlos", "abo"):
        i = text.lower().find(kw)
        if i >= 0:
            print(f"  [{kw}]", text[max(0,i-70):i+180])
    print()
