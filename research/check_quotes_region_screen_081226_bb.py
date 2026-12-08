#!/usr/bin/env python3
"""Maschineller Verbatim-Check Region-Screen 08.12.2026 Brandenburg.

Prueft je Quelle im Ledger:
  1. QUOTES: jedes Verbatim-Zitat kommt (nach Normalisierung) im Join aller
     gelisteten Evidence-Dateien vor.
  2. NEEDLES: case-insensitive Occurrence-Counts ueber denselben Join,
     expected counts aus needles_absent/needles (0 = Absenz).
Normalisierung: U+00AD strippen, NBSP/U+202F -> Leerzeichen, De-Hyphenation am
Zeilenumbruch (Kleinbuchstaben-Heuristik), Whitespace-Collapse ueber Zeilengrenzen.
"""
import json, re, sys, unicodedata

LEDGER = "/Users/mac/agentic-business/barrierefrei-leads/research/region-screen-081226-brandenburg-ledger.json"
BASE = "/Users/mac/agentic-business/barrierefrei-leads/research/evidence/region-screen-081226/brandenburg"


def normalize(txt: str) -> str:
    txt = txt.replace("\u00ad", "")           # Soft-Hyphen
    txt = txt.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2007", " ")
    txt = re.sub(r"([a-zäöüß])-\s*\n\s*([a-zäöüß])", r"\1\2", txt)   # De-Hyphenation
    txt = re.sub(r"\s+", " ", txt)            # Whitespace-Collapse ueber Zeilen
    return txt.strip()


def read(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read()
    except FileNotFoundError:
        return ""


def count_needle(norm: str, needle: str) -> int:
    return len(re.findall(re.escape(needle), norm, flags=re.IGNORECASE))


def main():
    ledger = json.load(open(LEDGER, encoding="utf-8"))
    total_pass = total_fail = 0
    src_fail = []
    for src in ledger["sources"]:
        ev_files = src["evidence"]
        if isinstance(ev_files, str):
            ev_files = [ev_files]
        joined = normalize(" ".join(read(f"{BASE}/{f}") for f in ev_files))
        quotes = src["quotes"]
        q_fail = []
        for q in quotes:
            if normalize(q) in joined:
                pass
            else:
                q_fail.append(q)
        needle_res = []
        for nd in [src.get("needles_absent", {}), src.get("needles", {})]:
            for key, expected in nd.items():
                actual = count_needle(joined, key)
                needle_res.append((key, expected, actual, expected == actual))
        n_fail = [r for r in needle_res if not r[3]]
        status = "PASS" if not q_fail and not n_fail else "FAIL"
        total_pass += len(quotes) - len(q_fail)
        total_fail += len(q_fail) + len(n_fail)
        print(f"Q{src['id']:>2} [{status}] {len(quotes)-len(q_fail)}/{len(quotes)} Zitate", end="")
        if needle_res:
            print(f" | Needles: " + ", ".join(f"{k}={a}(exp {e}){'✓' if ok else '✗'}" for k, e, a, ok in needle_res), end="")
        print()
        for q in q_fail:
            print(f"   ✗ ZITAT NICHT GEFUNDEN: {q[:110]}...")
        for k, e, a, _ in n_fail:
            print(f"   ✗ NEEDLE {k}: gefunden {a}, erwartet {e}")
        if status == "FAIL":
            src_fail.append(src["id"])
    print(f"\nGESAMT: {total_pass} PASS / {total_fail} FAIL über {len(ledger['sources'])} Quellen")
    if src_fail:
        print(f"FAIL-Quellen: {src_fail}")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
