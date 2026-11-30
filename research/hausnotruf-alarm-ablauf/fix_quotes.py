import subprocess, os, re

ROOT = '/Users/mac/agentic-business/barrierefrei-leads'
os.chdir(ROOT)
S = os.path.expanduser('~/.hermes/skills/research/grounded-citations/scripts/sources.py')
F = 'research/hausnotruf-alarm-ablauf/evidence/notfallknopf-ablauf.txt'
t = open(F).read()

def span_quote(n, start_anchor, end_anchor, fname=F):
    i = t.find(start_anchor)
    j = t.find(end_anchor, i if i >= 0 else 0)
    if i < 0 or j < 0:
        print(f'[{n}] ANCHOR MISS', start_anchor[:40])
        return
    q = t[i:j + len(end_anchor)].replace('\n', ' ')
    r = subprocess.run(['python3', S, 'quote', str(n), '--text', q, '--from', fname],
                       capture_output=True, text=True)
    print(f'[{n}] {"OK" if r.returncode == 0 else "FAIL: " + (r.stdout + r.stderr)[:120]} — {q[:90]}...')

span_quote(3, 'Nach dem Knopfdruck verbindet', 'die passende Hilfe organisiert.')
span_quote(3, 'Ist ein medizinischer Notfall erkennbar', 'unabhängig vom Alarmplan.')
span_quote(3, 'Nein, der Rettungsdienst wird nur', 'medizinischen Notfall gerufen.')
span_quote(3, 'Der Bundesgerichtshof hat am 11.', 'hätte gerufen werden müssen')
span_quote(3, 'Die meisten Alarme brauchen', 'ohne Scheu gedrückt werden.')

# Stat sentence: print full window for the alarm-outcome percentages
i = t.find('fuhr der Hintergrunddienst')
print('\n=== STAT WINDOW ===')
print(t[max(0, i - 420):i + 130])
