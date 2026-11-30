import subprocess, re, html, os

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
os.chdir(ROOT)

def strip(page: str) -> str:
    t = re.sub(r'<script[\s\S]*?</script>', ' ', page, flags=re.I)
    t = re.sub(r'<style[\s\S]*?</style>', ' ', t, flags=re.I)
    t = re.sub(r'//-->', '', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t\xa0]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t

r = subprocess.run(['curl', '-sL', '--max-time', '40', '-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36', '--compressed', 'https://impora-hausnotruf.de/kann-ich-den-hausnotruf-ohne-festnetzanschluss-nutzen'], capture_output=True, text=True, timeout=50)
txt = strip(r.stdout)
open('research/hausnotruf-alarm-ablauf/evidence/impora-fehlalarm.txt', 'w').write(txt)
print('impora-fehlalarm chars:', len(txt))

m = open('research/hausnotruf-alarm-ablauf/evidence/malteser.txt').read()
print('=== MALTESER PROBE/EINWEISUNG ===')
for kw in ['Probealarm', 'Einweisung', 'einweisen', 'Testalarm', 'Probe']:
    i = m.find(kw)
    if i >= 0:
        print('[' + kw + ']', m[max(0, i - 100):i + 200].replace('\n', ' ')[:300])

n = open('research/hausnotruf-alarm-ablauf/evidence/notfallknopf-ablauf.txt').read()
print('=== NOTFALLKNOPF STAT ===')
i = n.find('Prozent')
while i >= 0 and 'Prozent' in n[i:i+4]:
    print(n[max(0, i - 200):i + 120].replace('\n', ' ')[:320])
    break

f = txt
print('=== IMPORA FEHLALARM ===')
for kw in ['ohne Folgen', 'nimmt sofort Kontakt']:
    i = f.find(kw)
    if i >= 0:
        print('[' + kw + ']', f[max(0, i - 130):i + 160].replace('\n', ' ')[:300])
