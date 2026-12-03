#!/usr/bin/env python3
"""Vision-Nachschuss: Bausteine-/Konditionen-Tabellen (Section 4/3) als .table-scroll-Elemente."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'dist/region/hamburg.html'
OUT = ROOT / 'research/evidence/region-hamburg-031226'

with sync_playwright() as p:
    b = p.chromium.launch()
    d = b.new_page(viewport={'width': 900, 'height': 1100})
    d.goto(PAGE.as_uri())
    d.wait_for_load_state('load')
    d.wait_for_timeout(300)
    tables = d.locator('.table-scroll')
    n = tables.count()
    for i in range(n):
        tables.nth(i).screenshot(path=str(OUT / f'desktop-tabelle-{i+1}-voll.png'))
    b.close()
print(f'{n} Tabellen fotografiert')
