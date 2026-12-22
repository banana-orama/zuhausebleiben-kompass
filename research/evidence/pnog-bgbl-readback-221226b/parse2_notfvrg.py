import html, re

def clean(f):
    raw = open(f, 'rb').read().decode('utf-8', 'replace')
    txt = re.sub(r'<script.*?</script>', ' ', raw, flags=re.S)
    txt = re.sub(r'<style.*?</style>', ' ', txt, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = html.unescape(txt)
    txt = re.sub(r'[ \t]+', ' ', txt)
    return txt

for f in ['buzer_art3.html', 'buzer_art1a.html']:
    t = clean(f)
    t = re.sub(r'\n\s*\n+', '\n', t)
    print("=" * 30, f, "len:", len(t))
    for pat in ['Elftes Buch', 'wird wie folgt geändert', 'geändert wird', '§ 40', '§ 33', '15 Euro', '10 Euro', 'Satz 3']:
        n = t.count(pat)
        print(f"  {pat!r}: {n}")
    # print the region between 'wird wie folgt geändert' occurrences
    for m in re.finditer(r'wird wie folgt geändert', t):
        print('   …' + t[m.start()-260:m.start()+900] + '…')
        break
    print()
