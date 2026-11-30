#!/usr/bin/env python3
"""digitale-wohnberatung.bayern frisch holen + Bereinigung; Zitat-Fenster der Kernquellen ausgeben."""
import html as H
import pathlib
import re
import subprocess

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

r = subprocess.run(["curl", "-sS", "-L", "--max-time", "45", "-A", UA,
                    "-o", str(OUT / "dwb-bayern.html"), "-w", "%{http_code} %{size_download}",
                    "https://digitale-wohnberatung.bayern/"], capture_output=True, text=True, timeout=60)
print("dwb-bayern:", r.stdout.strip())

def clean(raw: bytes) -> str:
    t = raw.decode("utf-8", errors="replace")
    t = re.sub(r"<script[^>]*>.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style[^>]*>.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = H.unescape(t)
    t = t.replace("\u00ad", "")
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    t = re.sub(r" ?\n ?", "\n", t)
    t = re.sub(r"\n{2,}", "\n", t)
    t = re.sub(r" +([,.;:!?])", r"\1", t)
    return t.strip()

f = OUT / "dwb-bayern.html"
if f.stat().st_size > 500:
    (OUT / "dwb-bayern.txt").write_text(clean(f.read_bytes()), encoding="utf-8")
    t = (OUT / "dwb-bayern.txt").read_text()
    for needle in ["digitale Wohnberatung", "Wohnberatungsstellen", "kostenlos", "Landesamt", "Träger"]:
        i = t.find(needle)
        if i >= 0:
            print(f"\n-- {needle} @{i}: {t[max(0, i-60):i+340]}")
