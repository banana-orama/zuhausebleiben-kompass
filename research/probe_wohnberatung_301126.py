import pathlib, re

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
def show(name, needles, window=320):
    t = (OUT / name).read_text()
    print(f"\n===== {name} ({len(t)} chars) =====")
    for n in needles:
        idx = t.find(n)
        if idx < 0:
            print(f"  -- MISS: {n[:60]}")
            continue
        print(f"  HIT@{idx}: …{t[max(0, idx-40):idx+window]}…")

# 1) § 7a SGB XI Pflegeberatung
show("sgb11-7a.txt", [
    "(1) Die Pflegekassen beraten",
    "Versorgungsplan",
    "häuslichen Umgebung",
], 420)

# 2) § 7b
show("sgb11-7b.txt", [
    "zwei Wochen",
    "Beratungsgutschein",
], 420)

# 3) § 7c PSP
show("sgb11-7c.txt", [
    "Pflegestützpunkte einrichten",
    "(2)",
], 380)

# 4) gesund.bund PSP
show("gesundbund-psp.txt", [
    "Pflegestützpunkt",
    "kostenlos",
    "Wohnung",
], 380)

# 5) Bundesfachstelle
show("bfb-wohnberatung.txt", [
    "Wohnberatung",
    "Barrierefrei Leben",
    "unabhängig",
], 380)

# 6) VZ
show("vz-beratung-angehoerige.txt", [
    "kostenlos und freiwillig",
    "Pflegestützpunkte",
    "kommunale Beratungsstellen",
    "Wohlfahrtsverbände",
], 300)

# 7) NRW
show("wohnberatung-nrw.txt", [
    "Wohnberatung",
    "Impressum",
    "kostenlos",
], 400)
