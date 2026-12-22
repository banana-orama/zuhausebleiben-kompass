import html, re, sys

def clean(f):
    raw = open(f, 'rb').read().decode('utf-8', 'replace')
    txt = re.sub(r'<script.*?</script>', ' ', raw, flags=re.S)
    txt = re.sub(r'<style.*?</style>', ' ', txt, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    txt = html.unescape(txt)
    txt = re.sub(r'[ \t]+', ' ', txt)
    return txt

t3 = clean('buzer_art3.html')
i = t3.find('Artikel 3')
j = t3.find('Artikel 3a')
seg = t3[i:(j if j > i else i + 6000)]
print("=== ARTIKEL 3 (SGB XI) ===")
print(seg[:6000])
print()
t1 = clean('buzer_art1a.html')
k = t1.find('Artikel 1a')
l = t1.find('Artikel 1b')
seg1 = t1[k:(l if l > k else k + 6000)]
print("=== ARTIKEL 1a (SGB V §33 etc.) ===")
print(seg1[:6000])
