# Extrahiert normalisierten Text aus den Fetches (Abruf 30.11.2026)
import re, html, pathlib, subprocess
D = pathlib.Path('research/evidence/rollator-versicherung-301126')
def norm(t):
    t = t.replace('\u00ad', '')            # soft hyphen
    t = t.replace('\u2013', '-').replace('\u2014', '-')
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r' +([,.;:!?])', r'\1', t)  # strip-artefakte vor Satzzeichen
    return re.sub(r'\s+', ' ', t).strip()
def from_html(p):
    raw = p.read_bytes()
    for enc in ('utf-8', 'cp1252', 'iso-8859-1'):
        try:
            s = raw.decode(enc)
            if enc != 'utf-8' and '<' not in s[:200]:
                continue
            break
        except UnicodeDecodeError:
            continue
    s = re.sub(r'(?is)<(script|style|nav|header|footer|noscript|svg)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?i)<(h[1-6]|p|li|tr|div|section|article|br|td|th)[^>]*>', '\n', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    return norm(html.unescape(s))
for f in sorted(D.glob('*.html')):
    txt = from_html(f)
    (D / (f.stem + '.txt')).write_text(txt, encoding='utf-8')
    print(f.stem, len(txt))
pdf = D / 'bdv_phv_infoblatt.pdf'
if pdf.exists():
    out = subprocess.run(['pdftotext', '-layout', str(pdf), str(D / 'bdv_phv_infoblatt.txt')], capture_output=True, text=True)
    if out.returncode != 0:
        out = subprocess.run(['pdftotext', str(pdf), str(D / 'bdv_phv_infoblatt.txt')], capture_output=True, text=True)
    print('bdv pdf rc', out.returncode, (D / 'bdv_phv_infoblatt.txt').stat().st_size if (D / 'bdv_phv_infoblatt.txt').exists() else 0)
