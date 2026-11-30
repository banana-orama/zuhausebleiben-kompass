import pathlib
t = pathlib.Path("research/evidence/wohnberatung-301126/sgb11-7a.txt").read_text()
print(t[6900:7900])
