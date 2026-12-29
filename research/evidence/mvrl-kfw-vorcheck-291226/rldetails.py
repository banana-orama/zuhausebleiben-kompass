# 29.12.2026: RL-PDF Detailzitate (Geltungssatz, Band-Linien, Treppenlift-Kontexte)
import re, pathlib, subprocess

D = pathlib.Path(__file__).parent
pdf = D / "lfi_rl_pdf_291226.pdf"
out = D / "lfi_rl_pdf_layout.txt"
subprocess.run(["pdftotext", "-layout", str(pdf), str(out)], capture_output=True, timeout=60)
txt = out.read_text("utf-8", errors="replace")

print("=== Geltungssatz (±300) ===")
i = txt.find("außer Kraft")
print(txt[max(0, i-340):i+120] if i >= 0 else "nicht gefunden")

print()
print("=== Nummer-Formen (Punkt vs. Leerzahl) ===")
flat = re.sub(r"\s+", " ", txt)
for pat in [r"4\.500", r"4 500", r"15\.000", r"15 000", r"30\s?%", r"30 Prozent", r"Nr\. 2\.1", r"Nr\. 2\.2"]:
    print(f"  '{pat}':", len(re.findall(pat, flat)))

print()
print("=== Treppenlift-Kontexte ===")
for m in re.finditer("Treppenlift", flat):
    print("  …", flat[max(0, m.start()-160):m.start()+160], "…")

print()
print("=== Nr. 2.1/2.2 Band-Blöcke ===")
for m in re.finditer(r"Nr\. 2\.[12][^.]{0,400}", flat):
    print("  ", m.group(0)[:420])
    print("  ---")
