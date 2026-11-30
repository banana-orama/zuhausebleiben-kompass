import pathlib
t = pathlib.Path("research/evidence/wohnberatung-301126/sgb11-7a.txt").read_text()
for n in ["Vergütung", "übernimmt", "zusammen"]:
    i = t.find(n)
    print(f"-- {n}: @{i}")
    if i >= 0:
        print("   ", t[max(0, i - 150):i + 260])
