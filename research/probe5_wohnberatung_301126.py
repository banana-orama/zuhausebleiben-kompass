import pathlib

OUT = pathlib.Path("research/evidence/wohnberatung-301126")

def show(name, needle, back=80, win=430):
    t = (OUT / name).read_text()
    i = t.find(needle)
    print(f"== {name} :: {needle[:40]} @ {i}")
    if i >= 0:
        print(f"   {t[max(0, i-back):i+win]}\n")
    return i

# DWB Bayern: Träger/Förderung + Intro
t = (OUT / "dwb-bayern.txt").read_text()
for n in ["Staatsministerium", "gefördert", "Landesamt", "Digitales Bayern", "Aktion Zukunft", "Impressum", "Integrierte"]:
    i = t.find(n)
    if i >= 0:
        print(f"DWB :: {n} @ {i}: {t[max(0, i-120):i+300]}\n")

# KBV: Ablauf/Hausbesuch/Anbieterneutral
show("wohnberatung-nrw.txt", "anbieterneutral", 150, 500)
show("wohnberatung-nrw.txt", "Hausbesuch", 150, 400)

# BFB: Definition-Abschnitt breiter
show("bfb-wohnberatung.txt", "Wohnberatung in Deutschland", 100, 700)
show("bfb-wohnberatung.txt", "Wohnberatungsstellen", 200, 600)
