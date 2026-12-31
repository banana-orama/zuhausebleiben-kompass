# 31.12.2026 (Cron 14:23): Fall-A-Primärbeweis — BGBl. 2026 I Nr. 438 (PNOG, verkündet 30.12.2026)
# Direktabruf recht.bund.de (historisch WAF-403; negatives Ergebnis dokumentieren, nicht als Beweis werten)
# + Regelungstext-PDF -> pdftotext -> verbatim-Needles (leerraum-tolerant: Tausender als gesch. Leerzeichen).
import html, re, pathlib, urllib.request, ssl, hashlib

D = pathlib.Path(__file__).parent
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15"}
ctx = ssl.create_default_context()

def fetch(url, dest, note=""):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
            data = r.read()
            (D / dest).write_bytes(data)
            print(f"FETCH {note or dest}: {r.status}, {len(data)} bytes, md5 {hashlib.md5(data).hexdigest()[:12]}")
            return r.status, data
    except Exception as e:
        print(f"FETCH {note or dest}: FAILED -> {e}")
        return None, b""

print("=== 1. recht.bund.de BGBl I 2026 Nr. 438 ===")
st, _ = fetch("https://www.recht.bund.de/bgbl/1/2026/438/VO.html?nn=197276", "bgbl_438_vo.html", "VO.html")
st_pdf, pdf = fetch("https://recht.bund.de/bgbl/1/2026/438/regelungstext.pdf?__blob=publicationFile&v=1", "bgbl_438_regelungstext.pdf", "Regelungstext-PDF")
st_eli, _ = fetch("https://recht.bund.de/eli/bund/BGBl_1/2026/438", "bgbl_438_eli.html", "ELI")

if st_pdf == 200:
    txt = subprocess_pdf = None
print()
print("=== 2. Websuche-Korroboration separat (notes.md), hier keine ====================")
print("done")
