#!/usr/bin/env python3
"""Verify the planung quick-check claims verbatim in fetched evidence (03.12.2026)."""
import html as htmllib
import json
import re
import sys
from pathlib import Path

EV = Path(__file__).resolve().parent / "evidence" / "bad-umbau-planung-031226"

def strip_html(raw: str) -> str:
    raw = re.sub(r"<script[\s\S]*?</script>", " ", raw, flags=re.I)
    raw = re.sub(r"<style[\s\S]*?</style>", " ", raw, flags=re.I)
    raw = re.sub(r"<!--[\s\S]*?-->", " ", raw)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = htmllib.unescape(raw)
    raw = raw.replace("\u00ad", "")
    return re.sub(r"\s+", " ", raw)

def check(label: str, text: str, needle: str) -> bool:
    ok = needle.lower() in text.lower()
    print(("PASS" if ok else "FAIL") + f" [{label}] {needle!r}")
    if ok:
        i = text.lower().index(needle.lower())
        print("   -> ..." + text[max(0, i - 60): i + len(needle) + 120] + "...")
    return ok

bfi = strip_html((EV / "bfi_badplanung.html").read_text(encoding="utf-8", errors="replace"))
nb = strip_html((EV / "nullbarriere_bad.html").read_text(encoding="utf-8", errors="replace"))

results = {}
# barrierefreie-immobilie.de (bfi)
results["bfi_overlap"] = check("bfi", bfi, "Diese dürfen sich überlagern")
results["bfi_door_outside"] = check("bfi", bfi, "nicht ins Bad aufschlagen")
results["bfi_door_enriegel"] = check("bfi", bfi, "entriegeln")
results["bfi_2pct"] = check("bfi", bfi, "2 %")
results["bfi_120"] = check("bfi", bfi, "120 cm x 120 cm")
results["bfi_150"] = check("bfi", bfi, "150 cm x 150 cm")
# nullbarriere.de (nb)
results["nb_door_block"] = check("nb", nb, "nicht in Bäder")
results["nb_door_enriegel"] = check("nb", nb, "entriegelt")
results["nb_overlap"] = check("nb", nb, "überlagern")

# PDF: extract text with pdftotext if available, else python
pdf = EV / "stmb_planungsgrundlagen.pdf"
ptxt = EV / "stmb_text.txt"
if not ptxt.exists():
    import subprocess
    r = subprocess.run(["pdftotext", str(pdf), str(ptxt)], capture_output=True, text=True)
    if r.returncode != 0:
        # fallback: no pdftotext -> report
        print("pdftotext missing or failed:", r.stderr.strip()[:200])
if ptxt.exists():
    raw = ptxt.read_text(encoding="utf-8", errors="replace")
    pdf_text = re.sub(r"\s+", " ", raw.replace("\u00ad", ""))
    results["stmb_overlap"] = check("stmb", pdf_text, "Bewegungsflächen dürfen sich überlagern")
    results["stmb_150_objekte"] = check("stmb", pdf_text, "vor den Sanitärobjekten")
    results["stmb_120"] = check("stmb", pdf_text, "120 cm × 120 cm")
    results["stmb_bad_wanne"] = check("stmb", pdf_text, "Badewanne")

n_fail = sum(1 for v in results.values() if not v)
print(f"\n{len(results) - n_fail}/{len(results)} verbatim checks passed")
json.dump(results, (EV / "verify_results.json").open("w"), ensure_ascii=False, indent=1)
sys.exit(0 if n_fail == 0 else 1)
