import html, re

raw = open('gii_sgb5_33.html', 'rb').read().decode('latin-1')
txt = re.sub(r'<[^>]+>', ' ', raw)
txt = html.unescape(txt)
txt = re.sub(r'\s+', ' ', txt)

i = txt.find('Absatz 8')
# gii marks (8) as "(8)"; find the numeral paragraph
m = re.search(r'\(8\)', txt)
if m:
    seg = txt[m.start():m.start() + 900]
    print("=== § 33 Abs. 8 SGB V (gii live, 22.12.2026) ===")
    print(seg)
    print()
print("=== 10 Euro in §33? ===", txt.count('10 Euro'), "| 15 Euro:", txt.count('15 Euro'))
# check header/stand line
j = txt.lower().find('zuletzt geändert')
print("=== header ===")
print(txt[max(0, j-200):j+260] if j != -1 else "no 'zuletzt geändert' in page")
