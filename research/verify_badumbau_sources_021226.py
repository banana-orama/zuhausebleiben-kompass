# Live-Re-Verifizierung der Bad-Umbau-Quellen [1][2][3] am 02.12.2026 (GSC-Empf. 4 Kosten-Modul)
# § 40 SGB XI: ISO-8859-1 + numerische Entities + Schutzraum-Tausendertrennung ('4 180')
# KfW-Produktseiten: U+00AD Soft-Hyphen strippen, Needle-Checks nur auf bereinigtem Text.
import re, ssl, sys, urllib.request
from html import unescape
from pathlib import Path

EV = Path(__file__).parent / "evidence" / "bad-umbau-gsc-021226"
EV.mkdir(parents=True, exist_ok=True)
CTX = ssl.create_default_context()
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"}
results = []

def fetch(url, name, timeout=45):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        raw = r.read()
    (EV / name).write_bytes(raw)
    return raw

def clean_law(raw):
    t = raw.decode("iso-8859-1", errors="replace")
    t = unescape(t)                      # numerische Entities -> Unicode
    t = re.sub(r"<[^>]+>", " ", t)       # Tags
    t = t.replace("\u00a0", " ")         # nbsp
    t = re.sub(r"\s+", " ", t)           # collapse (Schutzräume -> Einfachraum)
    return t

def clean_kfw(raw):
    t = unescape(raw.decode("utf-8", errors="replace"))  # Entities (&shy;) erst dekodieren
    t = t.replace("\u00ad", "")          # DANN Soft-Hyphen strippen (OFFIZIELLE Produktseiten-Falle)
    t = re.sub(r"<script[^>]*>.*?</script>", " ", t, flags=re.S)
    t = re.sub(r"<style[^>]*>.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("\u00a0", " ")
    t = re.sub(r"\s+", " ", t)
    return t

def check(label, cond, detail=""):
    results.append((label, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + label + (" | " + detail if detail else ""))

# --- [1] § 40 SGB XI ---
try:
    t1 = clean_law(fetch("https://www.gesetze-im-internet.de/sgb_11/__40.html", "gii_sgb11_40_021226.html"))
    check("s40: '4 180 Euro' (Schutzraum-Normalform)", "4 180 Euro" in t1)
    check("s40: '16 720 Euro' (Schutzraum-Normalform)", "16 720 Euro" in t1)
    check("s40: Zweckformel 'häusliche Pflege ermöglicht oder erheblich erleichtert'", "häusliche Pflege ermöglicht oder erheblich erleichtert" in t1)
    check("s40: Subsidiarität im Wortlaut ('subsidiär')", "können subsidiär finanzielle Zuschüsse" in t1)
    check("s40: Zweckformel exakt ('des Pflegebedürftigen wiederhergestellt wird')", "eine möglichst selbständige Lebensführung des Pflegebedürftigen wiederhergestellt wird" in t1)
except Exception as e:
    check("s40: fetch", False, repr(e))

# --- [2] KfW 455-B Stopp ---
try:
    t2 = clean_kfw(fetch("https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestandsimmobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-Investitionszuschuss-(455)/", "kfw_455b_021226.html"))
    check("455-B: Stopp-Signal 'nicht mehr beantragen'", "nicht mehr beantragen" in t2)
    check("455-B: Mittel-Signal 'ausgeschöpft' oder 'Fördermittel'", ("ausgeschöpft" in t2) or ("Fördermittel" in t2))
except Exception as e:
    check("455-B: fetch", False, repr(e))

# --- [3] KfW 159 Kredit ---
try:
    t3 = clean_kfw(fetch("https://www.kfw.de/inlandsfoerderung/Privatpersonen/Bestehende-Immobilie/F%C3%B6rderprodukte/Altersgerecht-Umbauen-(159)/", "kfw_159_021226.html"))
    check("159: '50.000 Euro' je Wohneinheit", "50.000 Euro" in t3)
    check("159: Fachunternehmen-Anforderung", "Fachunternehmen" in t3)
    check("159: Haushaltsmittelvorbehalt (Seiten-Wortlaut)", "Vorbehalt verfügbarer Haushaltsmittel" in t3)
except Exception as e:
    check("159: fetch", False, repr(e))

fails = [r for r in results if not r[1]]
print("\n--- SUMME: %d PASS, %d FAIL ---" % (len(results) - len(fails), len(fails)))
sys.exit(1 if fails else 0)
