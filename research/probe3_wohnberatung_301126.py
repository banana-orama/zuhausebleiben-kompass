import pathlib, subprocess

OUT = pathlib.Path("research/evidence/wohnberatung-301126")

# 1) Rendered Homepage auf PSP-Inhalt prüfen
t = (OUT / "gesundbund-psp-rendered.txt").read_text()
print("gesundbund rendered: 'Stützpunkt' x", t.count("Stützpunkt"), "| 'Pflegeberatung' x", t.count("Pflegeberatung"))

# 2) BMG-Direktseite testen
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for name, url in [
    ("bmg-psp.html", "https://www.bundesgesundheitsministerium.de/pflegestuetzpunkt.html"),
    ("vz-psp-nrw.html", "https://www.verbraucherzentrale.nrw/wissen/digitale-welt/gesundheit-pflege/pflegeberatung-wer-beratet-wen"),
]:
    dest = OUT / name
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "40", "-A", UA,
                        "-o", str(dest), "-w", "%{http_code} %{size_download}", url],
                       capture_output=True, text=True, timeout=60)
    print(f"{name}: {r.stdout.strip()}")

# 3) kleine Bereinigung der neuen HTMLs
import html as H, re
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
for name in ["bmg-psp.html", "vz-psp-nrw.html"]:
    f = OUT / name
    if f.exists() and f.stat().st_size > 500:
        dest = OUT / (f.stem + ".txt")
        dest.write_text(clean(f.read_bytes()), encoding="utf-8")
        print(dest.name, dest.stat().st_size)
