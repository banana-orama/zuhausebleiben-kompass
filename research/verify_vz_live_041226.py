#!/usr/bin/env python3
"""Live-Re-Verify VZ-Quelle [1] fuer die Kostenuebernahme-Needles (04.12.).
Reutiliziert ONLY figures, die der Artikel bereits fuehrt: 'bis zu 27 Euro monatlich' + Begutachtung/MD."""
import urllib.request, re, html, sys, ssl

URL = "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/hausnotrufsysteme-erklaert-so-helfen-sie-im-notfall-funktionen-vorteile-kosten-10566"
ctx = ssl.create_default_context()
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"})
try:
    body = urllib.request.urlopen(req, timeout=30, context=ctx).read().decode("utf-8", "replace")
except Exception as e:
    print("FETCH-FAIL:", e); sys.exit(2)

text = html.unescape(re.sub(r"<[^>]+>", " ", body))
text = re.sub(r"\s+", " ", text)

fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    if not cond:
        fails.append(name)

check("Seite 200 + Substanz (>20k chars)", len(text) > 20000)
check("27-Euro-Monatsneedle live", re.search(r"27\s?Euro", text) is not None)
check("Kontext 'monatlich' + Hausnotruf nahe 27", bool(re.search(r"(Hausnotruf|Grundgebühr|monatlich).{0,220}27\s?Euro", text)) or bool(re.search(r"27\s?Euro.{0,220}(monatlich|Hausnotruf)", text)))
check("Medizinischer Dienst / Begutachtung-Needle", bool(re.search(r"(Medizinische[rn]? Dienst|MDK|Begutachtung)", text)))
check("Voraussetzungen-Kontext (allein / Pflegegrad)", bool(re.search(r"(Alleinsein|Pflegegrad|allein zu Hause|allein wohnen)", text)))

print()
if fails:
    print(f"{len(fails)} FAILS: {fails}"); sys.exit(1)
print("VZ-LIVE-VERIFY: ALL PASS (checked 2026-12-04)")
