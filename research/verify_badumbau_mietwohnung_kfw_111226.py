# -*- coding: utf-8 -*-
"""Re-save KfW evidence as UTF-8 (page is UTF-8; latin-1 pass mojibaked it),
then re-assert both KfW needles verbatim."""
import html, os, re, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
url = "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-(159)/"
req = urllib.request.Request(url, headers=UA)
with urllib.request.urlopen(req, timeout=30) as r:
    rawb = r.read()
raw = rawb.decode("utf-8")  # strict
with open(os.path.join(OUT, "kfw-159.html"), "w", encoding="utf-8") as f:
    f.write(raw)

txt = html.unescape(raw)
txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
txt = re.sub(r"<[^>]+>", " ", txt)
txt = txt.replace("\u00ad", "")
txt = re.sub(r"\s+", " ", txt).strip()

fails = 0
for n in [
    "Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)",
    "Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden.",
    "Altersgerecht Umbauen",
]:
    ok = n in txt
    fails += 0 if ok else 1
    print(("PASS" if ok else "FAIL"), "kfw-159:", n[:70])
print("=== FAILS:", fails)

i = txt.find("Wen fördern wir")
print(txt[i:i+520])
