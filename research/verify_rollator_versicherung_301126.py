# Quote-Gate: jedes Ledger-Verbatim gegen die Evidenz-Extrakte (Abruf 30.11.2026)
import json, pathlib, re, sys

D = pathlib.Path(__file__).resolve().parent
EVID = D / 'evidence' / 'rollator-versicherung-301126'
LEDGER = D / 'rollator-versicherung-301126-ledger.json'


def norm(t: str) -> str:
    t = t.replace('\u00ad', '')
    t = re.sub(r'-\s*\n\s*', '', t)          # Zeilenumbruch-Hyphen zusammenziehen
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' +([,.;:!?])', r'\1', t)     # Strip-Artefakte vor Satzzeichen
    return t.strip()


def main() -> int:
    ledger = json.loads(LEDGER.read_text(encoding='utf-8'))
    fails, passed = [], 0
    cache = {}
    for e in ledger['entries']:
        if e['kind'] == 'note':
            passed += 1
            continue
        f = e['file']
        if f not in cache:
            cache[f] = norm((EVID / f).read_text(encoding='utf-8'))
        hay = cache[f]
        if e['kind'] == 'verbatim':
            if norm(e['quote']) in hay:
                passed += 1
            else:
                fails.append(f"{e['id']}: quote NICHT in {f}")
        elif e['kind'] == 'absence':
            n = hay.count(e['needle'])
            if n == e['expect']:
                passed += 1
            else:
                fails.append(f"{e['id']}: needle '{e['needle']}' {n}x (erwartet {e['expect']}) in {f}")
    total = passed + len(fails)
    for f in fails:
        print('FAIL', f)
    print(f"Quote-Gate: {passed}/{total} PASS")
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
