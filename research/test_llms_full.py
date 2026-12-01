#!/usr/bin/env python3
"""Dauer-Gate: dist/llms-full.txt ist vollstaendig und frisch.

Hintergrund (Fund 01.12.2026): der Generator las 'h2'/'p'/'table.head', das
Artikel-Schema traegt aber 'heading'/'paragraphs'/'table.headers' — der Korpus
enthielt fuer ALLE Artikel nur H1+Intro+FAQ+Quellen, keine Sektionstexte und
keine Tabellen. Dieses Gate erzwingt fuer JEDE content-ready-Datei:
  1) dist/llms-full.txt == frisch generierter Korpus (Byte-Gleichheit)
  2) erste Section-Heading im Korpus
  3) erstes Section-Paragraph-Fragment (vor Zitat-Marker) im Korpus
  4) erste Tabellen-Header-Zelle im Korpus (falls Tabelle)
  5) table.note im Korpus (falls vorhanden)
Laeuft in npm test gegen die LAUNCH-dist (Reihenfolge: nach test_titles_meta).
"""
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CRD = ROOT / "content-ready"
DIST = ROOT / "dist" / "llms-full.txt"
GEN = ROOT / "research" / "llms-full-txt.py"

passed, fails = 0, []


def check(name, ok, extra=""):
    global passed
    if ok:
        passed += 1
    else:
        fails.append(f"{name}: {extra}")


if not DIST.exists():
    print("test_llms_full: dist/llms-full.txt fehlt (erst build laufen lassen)")
    sys.exit(1)
dist_text = DIST.read_text(encoding="utf-8")

# 1) Frische: Generator nach temp, Byte-Vergleich mit dist
with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as tf:
    tmp_out = tf.name
r = subprocess.run(
    [sys.executable, str(GEN), "--out", tmp_out],
    capture_output=True, text=True, cwd=str(ROOT),
)
if r.returncode != 0:
    print("test_llms_full: Generator-Fehler:\n" + r.stderr)
    sys.exit(1)
fresh = pathlib.Path(tmp_out).read_text(encoding="utf-8")
check("dist == frisch generiert", fresh == dist_text,
      f"dist {len(dist_text)} vs gen {len(fresh)} chars")

# 2-5) Vollstaendigkeit je Artikel
n_articles = 0
for f in sorted(CRD.glob("*.json")):
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        fails.append(f"JSON-Parse {f.name}: {e}")
        continue
    if d.get("_draft") or d.get("draft") is True:
        continue
    n_articles += 1
    slug = d.get("slug") or f.stem
    marker = "### https://zuhausebleiben-kompass.de/" + slug + ".html"
    if marker not in dist_text:
        fails.append(f"{slug}: Korpus-Eintrag fehlt")
        continue
    secs = d.get("sections") or []
    if secs:
        h = str(secs[0].get("heading") or secs[0].get("h2") or "")
        check(f"{slug}: erste Section-Heading", (h and ("## " + h) in dist_text), h[:50])
        paras = secs[0].get("paragraphs") or secs[0].get("p") or []
        if paras:
            frag = str(paras[0]).split("[")[0].strip()
            frag = frag[:80] if len(frag) > 80 else frag
            if frag:
                check(f"{slug}: erstes Section-Paragraph", frag in dist_text, frag[:50])
        t = secs[0].get("table")
        if isinstance(t, dict):
            head = t.get("headers") or t.get("head") or []
            if head:
                check(f"{slug}: Tabellen-Header", str(head[0]) in dist_text, str(head[0])[:50])
            note = t.get("note")
            if note:
                check(f"{slug}: table.note", str(note) in dist_text, str(note)[:50])
    faqs = d.get("faqs") or []
    if faqs:
        q = str(faqs[0].get("question") or faqs[0].get("q") or "")
        check(f"{slug}: erste FAQ-Frage", (q and ("### FAQ: " + q) in dist_text), q[:50])
        a = str(faqs[0].get("answer") or faqs[0].get("a") or "")
        afrag = a.split("[")[0].strip()
        afrag = afrag[:80] if len(afrag) > 80 else afrag
        if afrag:
            check(f"{slug}: erste FAQ-Antwort", afrag in dist_text, afrag[:50])

print(f"test_llms_full: {passed} PASS, {len(fails)} FAIL, {n_articles} Artikel geprueft, "
      f"Korpus {len(dist_text)} chars")
if fails:
    print("\n".join("  FAIL " + x for x in fails))
    sys.exit(1)
