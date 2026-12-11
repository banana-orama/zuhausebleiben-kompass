# -*- coding: utf-8 -*-
"""Final source verification for badumbau-mietwohnung (11.12.2026).
Re-fetch all evidence with latin-1 decode (ISO-8859-1 safe), save, clean
(html.unescape BEFORE U+00AD strip), assert the exact needles the article
will quote. Assertions FAIL loudly -> article must not cite them."""
import html, os, re, urllib.request

OUT = "research/evidence/badumbau-mietwohnung-111226"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

TARGETS = [
    ("gii-bgb-554.html", "https://www.gesetze-im-internet.de/bgb/__554.html"),
    ("gii-bgb-555c.html", "https://www.gesetze-im-internet.de/bgb/__555c.html"),
    ("gii-bgb-555d.html", "https://www.gesetze-im-internet.de/bgb/__555d.html"),
    ("gii-bgb-555f.html", "https://www.gesetze-im-internet.de/bgb/__555f.html"),
    ("gii-sgb11-40.html", "https://www.gesetze-im-internet.de/sgb_11/__40.html"),
    ("kfw-159.html", "https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-(159)/"),
]

def fetch_save(fname, url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        rawb = r.read()
    raw = rawb.decode("latin-1")
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(raw)
    return raw

def clean(raw):
    txt = html.unescape(raw)
    txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = txt.replace("\u00ad", "")
    return re.sub(r"\s+", " ", txt).strip()

NEEDLES = {
    "gii-bgb-554.html": [
        "Der Mieter kann verlangen, dass ihm der Vermieter bauliche Veränderungen der Mietsache erlaubt, die dem Gebrauch durch Menschen mit Behinderungen, dem Laden elektrisch betriebener Fahrzeuge, dem Einbruchsschutz oder der Stromerzeugung durch Steckersolargeräte dienen.",
        "Der Anspruch besteht nicht, wenn die bauliche Veränderung dem Vermieter auch unter Würdigung der Interessen des Mieters nicht zugemutet werden kann.",
        "Der Mieter kann sich im Zusammenhang mit der baulichen Veränderung zur Leistung einer besonderen Sicherheit verpflichten",
        "Eine zum Nachteil des Mieters abweichende Vereinbarung ist unwirksam.",
    ],
    "gii-bgb-555c.html": [
        "Die Modernisierungsankündigung hat das Vorhaben zu beschreiben",
    ],
    "gii-bgb-555d.html": [
        "Der Mieter hat eine Modernisierungsmaßnahme zu dulden.",
        "Härte",
        "in Textform",
    ],
    "gii-bgb-555f.html": [
        "Die Vertragsparteien können nach Abschluss des Mietvertrags aus Anlass von Erhaltungs- oder Modernisierungsmaßnahmen Vereinbarungen treffen",
        "künftige Höhe der Miete",
    ],
    "gii-sgb11-40.html": [
        "finanzielle Zuschüsse für Maßnahmen zur Verbesserung des individuellen Wohnumfeldes des Pflegebedürftigen",
        "4 180 Euro je Maßnahme",
        "16 720 Euro",
    ],
    "kfw-159.html": [
        "Privatpersonen (Eigentümer/innen und Mieter/innen, unabhängig vom Alter)",
        "Wird eine Maßnahme (z. B. Badumbau) mit dem Zuschuss der Pflegeversicherung gefördert, können andere Maßnahmen (z. B. Treppenlift) mit dem Kredit der KfW gefördert werden.",
        "Altersgerecht Umbauen",
    ],
}

fails = 0
for fname, url in TARGETS:
    raw = fetch_save(fname, url)
    txt = clean(raw)
    for n in NEEDLES.get(fname, []):
        if n in txt:
            print(f"PASS {fname}: '{n[:60]}...'")
        else:
            fails += 1
            i = txt.find(n[:25])
            print(f"FAIL {fname}: needle missing: '{n[:80]}...'")
print(f"\n=== {fails} FAILS ===")

# 555c full text for quoting
txt = clean(open(os.path.join(OUT, "gii-bgb-555c.html"), encoding="utf-8").read())
i = txt.find("(1)")
print("\n--- 555c (1):")
print(txt[i:i+1000])
