import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

t = open('notfallknopf-ablauf.txt').read()
i = t.find('Bundesgerichtshof hat am 11.')
print('=== NOTFALLKNOPF BGH ===')
print(t[max(0, i - 250):i + 700] if i > 0 else 'NOT FOUND')

print('=== NOTFALLKNOPF FEHLALARM/PROBE/KOSTEN ===')
for kw in ['Fehlalarm', 'Probealarm', 'Probe', 'kosten', 'Kosten']:
    idx = t.find(kw)
    if idx >= 0:
        print('[' + kw + ']', t[max(0, idx - 130):idx + 200].replace('\n', ' ')[:330])

k = open('katholisch.txt').read()
j = k.find('zehnten bis zwanzigsten')
print('=== KATHOLISCH ZEHNTEN ===')
print(k[max(0, j - 200):j + 220] if j > 0 else 'NOT FOUND')
j2 = k.find('980.000')
print('=== KATHOLISCH 980K ===')
print(k[max(0, j2 - 120):j2 + 260] if j2 > 0 else 'NOT FOUND')

p = open('provita.txt').read()
print('=== PROVITA SITZUNGEN ===')
for kw in ['bewertet jede Situation', 'Nicht jeder Alarm']:
    idx = p.find(kw)
    if idx >= 0:
        print('[' + kw + ']', p[max(0, idx - 120):idx + 180].replace('\n', ' ')[:300])

g = open('gesund-bund.txt').read()
print('=== GESUND.BUND 50M ===')
idx = g.find('50 Metern')
print(g[max(0, idx - 160):idx + 200] if idx > 0 else 'NOT FOUND')
idx = g.find('schätzt dann ein')
print('=== GESUND.BUND ZENTRALE ===')
print(g[max(0, idx - 220):idx + 220] if idx > 0 else 'NOT FOUND')
