#!/usr/bin/env python3
"""Nach-fetch: bgb_310 aus /tmp, bgb_312k direkt; ISO-8859-1-Pipeline wie im Hauptfetch."""
import html
import re
import ssl
import urllib.request

OUT = "research/evidence/hausnotruf-kuendigen-051126"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0 Safari/537.36"
CTX = ssl.create_default_context()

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

def save(key, url, body, enc="iso-8859-1"):
    txt = strip_to_text(body, enc)
    with open(f"{OUT}/{key}.txt", "w") as f:
        f.write(f"URL: {url}\nSTATUS: 200\nCHARSET: {enc}\nFETCHED: 2026-11-05\n----\n{txt}")
    print(f"OK  {key}: {len(txt)} chars")

save("bgb_310", "https://www.gesetze-im-internet.de/bgb/__310.html", open("/tmp/bgb310", "rb").read())

req = urllib.request.Request("https://www.gesetze-im-internet.de/bgb/__312k.html", headers={"User-Agent": UA})
with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
    body = r.read()
    print("status", r.status)
save("bgb_312k", "https://www.gesetze-im-internet.de/bgb/__312k.html", body)
