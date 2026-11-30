import pathlib

OUT = pathlib.Path("research/evidence/wohnberatung-301126")
t = (OUT / "bfb-wohnberatung.txt").read_text()
print(t[6900:8200])
print("\n\n===== VZ full block =====")
v = (OUT / "vz-beratung-angehoerige.txt").read_text()
print(v[5560:6900])
