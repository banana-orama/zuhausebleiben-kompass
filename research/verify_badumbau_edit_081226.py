import json, subprocess
a = json.load(open('content-ready/bad-umbau-barrierefrei.json'))
print('sections:', len(a['sections']))
for i, s in enumerate(a['sections'], 1):
    print(' ', i, s['heading'][:62])
print('faqs:', len(a['faqs']), 'sources:', len(a['sources']))
# adjacent-section slimming check: every pre-existing section must still have its full key payload
counts = [(s['heading'][:40], len(s.get('paragraphs', [])), len(s.get('bullets', []) or []), len((s.get('table') or {}).get('rows', []) or []), len(s.get('paragraphs_after', []) or [])) for s in a['sections']]
for c in counts:
    print(' ', c)
r = subprocess.run(['git', 'diff', 'content-ready/bad-umbau-barrierefrei.json'], capture_output=True, text=True)
removed = [l for l in r.stdout.splitlines() if l.startswith('-') and not l.startswith('---')]
print('REMOVED LINES (should be 0):', len(removed))
for l in removed[:10]:
    print('  DEL:', l[:120])
