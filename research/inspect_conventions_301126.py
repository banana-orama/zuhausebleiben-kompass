import json, re, pathlib

# 1) care-regex locations
ar = pathlib.Path('article-renderer.mjs').read_text()
for i, line in enumerate(ar.splitlines(), 1):
    if re.search(r'is_care|care|CARE', line):
        print(f"AR {i}: {line.strip()[:160]}")

tc = pathlib.Path('test_cross_links.py').read_text()
for i, line in enumerate(tc.splitlines(), 1):
    if re.search(r'is_care|care', line):
        print(f"TC {i}: {line.strip()[:160]}")

# 2) wohnumfeld article structure
d = json.loads(pathlib.Path('content-ready/wohnumfeldverbesserung-beantragen.json').read_text())
print("\nKEYS:", list(d.keys()))
print("slug:", d.get('slug'))
print("sections:", len(d.get('sections', [])))
s0 = d.get('sections', [])[0]
print("SECTION0 keys:", list(s0.keys()))
print("SECTION0 head:", json.dumps(s0, ensure_ascii=False)[:400])
print("\nTITLE:", d.get('title'))
print("DESC:", d.get('description'))
print("\nFAQ?", 'faqs' in d, len(d.get('faqs', [])))
print("SOURCES:", len(d.get('sources', [])))
print("SOURCE0:", json.dumps(d.get('sources', [])[0], ensure_ascii=False)[:300])
print("\nIMAGE:", json.dumps(d.get('image', {}), ensure_ascii=False)[:300])
print("\nRELATED hint?", json.dumps({k: v for k, v in d.items() if 'related' in k.lower() or 'cta' in k.lower()}, ensure_ascii=False)[:300])
