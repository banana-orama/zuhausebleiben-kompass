import pathlib, subprocess

OUT = pathlib.Path("research/evidence/wohnberatung-301126")

# 1) § 7a + § 7c Kernsätze ausgeben
for name, needle, win in [
    ("sgb11-7a.txt", "(1)", 700),
    ("sgb11-7c.txt", "Pflegestützpunkte", 500),
]:
    t = (OUT / name).read_text()
    i = t.find(needle)
    print(f"== {name} @{needle}: {t[max(0,i-100):i+win]}\n")

# 2) bag-wayback Inhalt
print("== bag-wayback.txt:", (OUT / "bag-wayback.txt").read_text()[:900])

# 3) gesund.bund Varianten probieren
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for path in ["pflegestuetzpunkte", "pflegeberatung", "pflege/pflegestuetzpunkt"]:
    url = f"https://www.gesund.bund.de/{path}"
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "40", "-A", UA,
                        "-o", str(OUT / f"gb-{path}.html"), "-w", "%{http_code} %{size_download}", url],
                       capture_output=True, text=True, timeout=60)
    print(f"gesund.bund/{path}: {r.stdout.strip()}")
