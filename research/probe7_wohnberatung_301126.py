import pathlib

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
t = (OUT / "bfb-wohnberatung.txt").read_text()
print(t[6300:7000])
