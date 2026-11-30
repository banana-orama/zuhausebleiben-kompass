#!/usr/bin/env python3
"""Quellen für Briefing 17 (Hausnotruf kündigen) abrufen und als Evidenzdateien speichern.
Pipeline: raw HTML -> Tags strippen -> Entities dekodieren -> Whitespace kollabieren -> .txt
(gesetze-im-internet ist ISO-8859-1 mit numerischen Entities und geschützten Leerzeichen.)"""
import html
import os
import re
import urllib.request
import ssl

OUT = "research/evidence/hausnotruf-kuendigen-051126"
os.makedirs(OUT, exist_ok=True)

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"
CTX = ssl.create_default_context()

URLS = {
    "bgb_309": "https://www.gesetze-im-internet.de/bgb/__309.html",
    "bgb_309a": "https://www.gesetze-im-internet.de/bgb/__309a.html",
    "bgb_355": "https://www.gesetze-im-internet.de/bgb/__355.html",
    "bgb_356": "https://www.gesetze-im-internet.de/bgb/__356.html",
    "bgb_620": "https://www.gesetze-im-internet.de/bgb/__620.html",
    "bgb_1922": "https://www.gesetze-im-internet.de/bgb/__1922.html",
    "egbgb_246": "https://www.gesetze-im-internet.de/egbgb/__246.html",
    "vz_hausnotruf": "https://www.verbraucherzentrale.de/wissen/gesundheit-pflege/pflege-zu-hause/hausnotrufsysteme-erklaert-so-helfen-sie-im-notfall-funktionen-vorteile-kosten-10566",
    "vz_widerruf": "https://www.verbraucherzentrale.de/wissen/vertraege-reklamation/kundenrechte/vertraege-wirksam-widerrufen-per-email-sms-oder-fax-das-muessen-sie-beachten-22947",
    "malteser": "https://www.malteser.de/hausnotruf.html",
    "malteser_faq": "https://www.malteser.de/hausnotruf/faq.html",
    "johanniter_hausnotruf": "https://www.johanniter.de/leistungen/hausnotruf/",
}

def strip_to_text(raw, enc="utf-8"):
    raw = raw.decode(enc, errors="replace")
    raw = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<!--.*?-->", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>", "\n", raw)
    raw = re.sub(r"(?i)</(p|div|li|h[1-6]|tr|section|article)>", "\n", raw)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = raw.replace("\xa0", " ")
    raw = re.sub(r"[ \t]+", " ", raw)
    raw = re.sub(r"\n\s*\n+", "\n", raw)
    return raw.strip()

for key, url in URLS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
            body = r.read()
            status = r.status
            enc = r.headers.get_content_charset() or "iso-8859-1" if "gesetze-im-internet" in url else (r.headers.get_content_charset() or "utf-8")
        txt = strip_to_text(body, enc)
        with open(f"{OUT}/{key}.txt", "w") as f:
            f.write(f"URL: {url}\nSTATUS: {status}\nCHARSET: {enc}\nFETCHED: 2026-11-05\n----\n{txt}")
        print(f"OK  {key}: {status}, {len(txt)} chars")
    except Exception as e:
        print(f"ERR {key}: {type(e).__name__}: {e}")
