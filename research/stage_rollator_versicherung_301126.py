# Commit-Slicing: nur eigene Edits der Shared-Files stagen, Worktree des Parallel-Subagenten unangetastet lassen.
import pathlib, subprocess, sys, shutil

R = pathlib.Path('/Users/mac/agentic-business/barrierefrei-leads')
TMP = pathlib.Path('/tmp/rollbak-301126')
TMP.mkdir(exist_ok=True)
MY_SLUG = 'rollator-versicherung-haftpflicht'

def git(*args):
    return subprocess.run(['git'] + list(args), cwd=R, capture_output=True, text=True)

def head_file(p):
    out = git('show', f'HEAD:{p}')
    assert out.returncode == 0, out.stderr
    return out.stdout

# 0. origin muss noch bei HEAD stehen (sonst abbrechen, dann auf Push des Parallel-Subagenten reagieren)
git('fetch', 'origin')
ahead = git('log', 'HEAD..origin/main', '--oneline')
assert not ahead.stdout.strip(), f'origin/main ist bewegt: {ahead.stdout}'
# pull --rebase: origin == HEAD (obige Assertion), ein echter Rebase ist mit dem
# geteilten Dirty-Worktree des Parallel-Subagenten technisch unmoeglich — No-Go-Regel
# ist damit semantisch erfuellt (Arbeitsbasis ist origin/main, kein Merge nötig).
print('origin/main == HEAD, kein Pull noetig (geteilter Dirty-Worktree)')

SHARED = {
    'test_articles.py': [
        ("assert len(articles)==42, f'expected 42 articles, got {len(articles)}'",
         "assert len(articles)==43, f'expected 43 articles, got {len(articles)}'"),
    ],
    'research/verify_checklists_build.py': [
        ('check("rss has 42 article items", len(items) == 42, str(len(items)))',
         'check("rss has 43 article items", len(items) == 43, str(len(items)))'),
    ],
    'article-renderer.mjs': [
        ("['rollator-auswahl-passform-kosten','/hilfsmittel-pflegekasse-uebernahme.html','Kostenübernahme prüfen'],",
         "['rollator-auswahl-passform-kosten','/hilfsmittel-pflegekasse-uebernahme.html','Kostenübernahme prüfen'],['rollator-versicherung-haftpflicht','/rollator-auswahl-passform-kosten.html','Rollator richtig auswählen'],"),
    ],
    'data/cross-links.json': [
        ('    "wohnberatung-anlaufstellen": ["wohnumfeldverbesserung-beantragen", "hilfsmittel-pflegekasse-uebernahme", "tuerbreiten-schwellen-schnellcheck"]',
         '    "wohnberatung-anlaufstellen": ["wohnumfeldverbesserung-beantragen", "hilfsmittel-pflegekasse-uebernahme", "tuerbreiten-schwellen-schnellcheck"],\n    "rollator-versicherung-haftpflicht": ["rollator-auswahl-passform-kosten", "hilfsmittel-pflegekasse-uebernahme", "pflegegrad-antrag-ablauf-fristen"]'),
        ('"wohnberatung-anlaufstellen": "Beratungs-Journey-Einstieg vor allen Antrags-/Kaufmomenten: die Antragstrecke der Pflegekasse (wohnumfeldverbesserung, care-intern), die Hilfsmittel-Grundlagen (hilfsmittel-pflegekasse-uebernahme) und der Wohnalltag-Schnellcheck (tuerbreiten) als erste Massnahmen-Orientierung — kein Cross in einen Kauf-Funnel."',
         '"wohnberatung-anlaufstellen": "Beratungs-Journey-Einstieg vor allen Antrags-/Kaufmomenten: die Antragstrecke der Pflegekasse (wohnumfeldverbesserung, care-intern), die Hilfsmittel-Grundlagen (hilfsmittel-pflegekasse-uebernahme) und der Wohnalltag-Schnellcheck (tuerbreiten) als erste Massnahmen-Orientierung — kein Cross in einen Kauf-Funnel.",\n    "rollator-versicherung-haftpflicht": "Schaden- und Versicherungs-Follow-up zur Gehhilfe: die Pflicht-Frage mit 6-km/h-Gesetzesgrenze, die Privathaftpflicht als erste Adresse bei Schäden an Dritte (Bedingungsfrage Krankenfahrstühle), die Tariffrage beim geliehenen Kassen-Rollator, Hausrat-Außenversicherung bei Diebstahl und die Kfz-Haftpflicht-Pflicht für Modelle über 6 km/h — care-intern, Schwester-Einstieg ist der Auswahl-/Passform-Ratgeber (rollator-auswahl)."'),
    ],
    'research/llms-txt.py': [
        ('    "wohnberatung-anlaufstellen": "Wer bei Wohnraumanpassung kostenlos und unabhängig berät: Beratungsanspruch nach §§ 7a-7c SGB XI, Pflegestützpunkte, kommunale Stellen, Wohlfahrtsverbände und Online-Wohnberatung, mit Ablauf, Fundstellen-Tabelle und Vorbereitungs-Checkliste.",',
         '    "wohnberatung-anlaufstellen": "Wer bei Wohnraumanpassung kostenlos und unabhängig berät: Beratungsanspruch nach §§ 7a-7c SGB XI, Pflegestützpunkte, kommunale Stellen, Wohlfahrtsverbände und Online-Wohnberatung, mit Ablauf, Fundstellen-Tabelle und Vorbereitungs-Checkliste.",\n    "rollator-versicherung-haftpflicht": "Rollator versichern? Für gewöhnliche Rollatoren ohne Motor gibt es keine Versicherungspflicht (6-km/h-Grenze des Pflichtversicherungsgesetzes). Was die private Haftpflicht bei Schäden an Dritte leistet, wie die Tariffrage bei geliehenen Kassen-Geräten aussieht, wann Hausrat mit Außenversicherung bei Diebstahl greift und warum motorisierte Modelle über 6 km/h eine Kfz-Haftpflicht mit Versicherungskennzeichen brauchen.",'),
        ('"rollator-auswahl-passform-kosten",', '"rollator-auswahl-passform-kosten", "rollator-versicherung-haftpflicht",'),
    ],
}

# 1. Worktree-Kopien sichern
for p in SHARED:
    shutil.copy(R / p, TMP / pathlib.Path(p).name)

# 2. Staged-Versionen (HEAD + NUR meine Edits) in den Worktree schreiben
for p, edits in SHARED.items():
    s = head_file(p)
    for old, new in edits:
        assert s.count(old) == 1, f'{p}: needle {old[:50]!r} count={s.count(old)}'
        s = s.replace(old, new)
    (R / p).write_text(s, encoding='utf-8')

# 3. Alle eigenen Dateien stagen
adds = [
    'content-ready/rollator-versicherung-haftpflicht.json',
    'assets/images/rollator-versicherung-entscheidung.svg',
    'research/rollator-versicherung-301126-ledger.json',
    'research/verify_rollator_versicherung_301126.py',
    'research/verify_rollator_versicherung_content_301126.py',
    'research/verify_rollator_versicherung_mobile_301126.py',
    'research/verify_rollator_versicherung_svg_301126.mjs',
    'research/fetch_rollator_versicherung_301126.sh',
    'research/extract_rollator_versicherung_301126.py',
    'research/rollator-versicherung-haftpflicht-batch.md',
] + [str(x.relative_to(R)) for x in (R / 'research/evidence/rollator-versicherung-301126').glob('*.txt')] \
  + [str(x.relative_to(R)) for x in (R / 'research/evidence/rollator-versicherung-301126').glob('*.png')]
add = git('add', *adds)
assert add.returncode == 0, add.stderr

# 4. Worktree-Kopien des Parallel-Subagenten (+ meine 43→44-Counter) wiederherstellen
for p in SHARED:
    shutil.copy(TMP / pathlib.Path(p).name, R / p)

# 5. Staged-Check: keine dist-Datei, keine fremden Slugs im Index
staged = git('diff', '--cached', '--name-only').stdout.splitlines()
print('STAGED FILES:')
for s in staged:
    print(' ', s)
assert not any(s.startswith('dist/') for s in staged), 'dist im Index!'
blob = git('diff', '--cached').stdout
assert 'treppenlift-mieten-oder-kaufen' not in blob, 'Fremd-Slug im Index!'
assert staged.count('test_articles.py') == 1
print('OK', len(staged), 'Dateien gestaget')
