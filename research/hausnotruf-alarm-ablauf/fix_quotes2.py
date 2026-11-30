import subprocess, os

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
os.chdir(ROOT)
S = os.path.expanduser('~/.hermes/skills/research/grounded-citations/scripts/sources.py')
F = 'research/hausnotruf-alarm-ablauf/evidence/notfallknopf-ablauf.txt'
t = open(F).read()

def span_quote(n, start_idx, end_anchor):
    j = t.find(end_anchor, start_idx)
    q = t[start_idx:j + len(end_anchor)].replace('\n', ' ')
    r = subprocess.run(['python3', S, 'quote', str(n), '--text', q, '--from', F],
                       capture_output=True, text=True)
    print(f'[{n}] {"OK" if r.returncode == 0 else "FAIL: " + (r.stdout + r.stderr)[:120]} — {q[:100]}...')

i = t.find('wurde bei den Alarmen zwischen Heiligabend')
if i > 0:
    span_quote(3, i - len('Nach Angaben der Malteser ') - 10 if 'Nach Angaben der Malteser' in t[max(0, i - 40):i] else i, 'verständigt.')

j = t.find('der Rettungsdienst wird nur bei einem erkennbaren')
if j < 0:
    print('faq anchor miss — searching wider')
    print(t[t.find('Rettungswagen?', t.find('Häufige Fragen')):][:400])
else:
    span_quote(3, j, 'gerufen.')
