"""Coverage-Gate fuer den Kalibrier-Edit bad-umbau-barrierefrei (08.12.2026).
Prueft die neue Sektion im LAUNCH-Built-HTML (Tags+Zitat-Reste gestrippt,
Entities unescaped, URLs absolut) und im llms-full-Korpus."""
from html import unescape
import re, pathlib, subprocess

D = pathlib.Path('dist/bad-umbau-barrierefrei.html')
raw = D.read_text(encoding='utf-8')
html_txt = unescape(raw)

def clean(h):
    h = re.sub(r'<sup[^>]*>.*?</sup>', ' ', h, flags=re.S)   # Zitat-Sups weg
    h = re.sub(r'<script[^>]*>.*?</script>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'\s+', ' ', h)
    h = re.sub(r'\s+([.,;:!?])', r'\1', h)  # Renderer-Leerzeichen vor Satzzeichen
    return h

body = clean(html_txt)
needs = [
    'Badumbau barrierefrei: Häufige Planungsfehler vermeiden',
    'Die häufigsten Planungsfehler beim barrierefreien Badumbau entstehen vor dem Auftrag',
    '120 × 120 Zentimeter',
    'rollstuhlgerecht 150 × 150 Zentimeter',
    'bis zu 4.180 Euro je Maßnahme zuschießen',
    '§ 554 BGB gibt einen Anspruch auf Erlaubnis',
    'Rückbau, Entsorgung, Leitungsanschlüsse und Abdichtung müssen in jedem Angebot aufgeführt sein',
    'KfW 455-B war zuletzt ausgesetzt — geprüft am 2. Dezember 2026',
    'Eigenleistungen sind nicht förderfähig',
    'sie muss sich im Notfall von außen entriegeln lassen',
]
fails = [n for n in needs if n not in body]

# TOC-Eintrag der neuen Sektion (H2 taucht im nav-Inhaltsverzeichnis auf)
toc = re.search(r'<nav class="article-toc".*?</nav>', raw, flags=re.S)
toc_ok = toc and 'Badumbau barrierefrei: Häufige Planungsfehler vermeiden' in toc.group(0)

# Interne Links absolut (LAUNCH-Build): Ziel-Slug als Trailing-Slug
link_ok = 'href="https://zuhausebleiben-kompass.de/badumbau-kosten.html"' in raw
sec3 = re.search(r'id="abschnitt-3"><h2>([^<]+)</h2>', raw)
sec3_ok = bool(sec3) and sec3.group(1) == 'Badumbau barrierefrei: Häufige Planungsfehler vermeiden'

# Early-CTA unveraendert: 'Entscheidungshilfe lesen' -> #abschnitt-1 (checklistIndex-Regex nicht getriggert)
cta_ok = ('href="#abschnitt-1"' in raw and 'Entscheidungshilfe lesen' in raw)

# sup-Zitate der neuen Sektion existieren (test_articles prueft generell; hier explizit 2/3/7/11/12)
sup_ids = set(re.findall(r'<sup class="cite"><a href="#source-(\d+)"', raw))
sup_ok = {'2', '3', '7', '11', '12'}.issubset(sup_ids)

# llms-full-Korpus: neue Sektion drin?
corpus = pathlib.Path('dist/llms-full.txt').read_text(encoding='utf-8')
corp_head = 'Badumbau barrierefrei: Häufige Planungsfehler vermeiden' in corpus
corp_frag = 'fünf Punkte unten sind so formuliert' in corpus.replace('\n', ' ')
# Bullets im Korpus (trailing-paragraph-Ebene)
corp_bullet = 'Bewegungsflächen erst nach dem Auftrag geprüft' in corpus
# FAQ unangetastet (starke Pos-5.3-Query)
faq_ok = 'Wie plane ich ein barrierefreies Badezimmer?' in body

print('section needles:', 'PASS' if not fails else 'FAIL ' + repr(fails))
print('toc entry:', 'PASS' if toc_ok else 'FAIL')
print('sec3 h2 exact:', 'PASS' if sec3_ok else 'FAIL')
print('internal link abs:', 'PASS' if link_ok else 'FAIL')
print('early-cta #abschnitt-1:', 'PASS' if cta_ok else 'FAIL')
print('sup sources 2/3/7/11/12:', 'PASS' if sup_ok else 'FAIL')
print('corpus heading:', 'PASS' if corp_head else 'FAIL')
print('corpus lead fragment:', 'PASS' if corp_frag else 'FAIL')
print('corpus bullet:', 'PASS' if corp_bullet else 'FAIL')
print('faq untouched:', 'PASS' if faq_ok else 'FAIL')
ok = not fails and toc_ok and sec3_ok and link_ok and cta_ok and sup_ok and corp_head and corp_frag and corp_bullet and faq_ok
print('COVERAGE GATE:', 'PASS' if ok else 'FAIL')
# git status zur Sicherheit (keine var/../../ Verunreinigung durch test:partner-DIST_DIR)
r = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True)
print('git dirty:', r.stdout.strip()[:400])
