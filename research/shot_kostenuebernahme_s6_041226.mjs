#!/usr/bin/env node
// Screenshot der Kostenuebernahme-Sektion (mobile 390px) fuer Vision-Kontrolle (04.12.).
import { chromium } from '@playwright/test';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

(async () => {
  const dist = path.resolve(__dirname, '..', 'dist');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await page.route('**/assets/**', (route) => {
    const u = new URL(route.request().url());
    route.fulfill({ path: path.join(dist, u.pathname.replace(/^\//, '')) });
  });
  await page.goto('file://' + path.join(dist, 'hausnotruf-kosten-anbieter-vergleich.html'));
  await page.waitForTimeout(300);
  // CMP-Transit-Lektion: Banner vor Screenshots abhandeln (Ablehnen = 0 optionale Requests)
  try {
    await page.getByRole('button', { name: 'Alle ablehnen' }).click({ timeout: 5000 });
    await page.waitForTimeout(600);
  } catch { /* Banner evtl. bereits weg (lokaler File-Kontext) */ }
  const h2 = page.locator('article h2', { hasText: 'Kostenübernahme' });
  await h2.scrollIntoViewIfNeeded();
  await page.waitForTimeout(200);
  const out = path.resolve(__dirname, 'evidence', 'kostenuebernahme-kalibrierung-041226', 'mobile-s6-top.png');
  await page.screenshot({ path: out });
  // Tabellen-Foto als .table-scroll-Element-Shot (Lektion aus Hamburg: h2-Shot fotografiert nur die h2)
  // Renderer-Nummerierung: Sektion-Index 6 (0-based) = id="abschnitt-7"
  const tbl = page.locator('#abschnitt-7 .table-scroll').first();
  await tbl.scrollIntoViewIfNeeded();
  await page.waitForTimeout(200);
  const outTbl = path.resolve(__dirname, 'evidence', 'kostenuebernahme-kalibrierung-041226', 'mobile-s6-tabelle.png');
  await tbl.screenshot({ path: outTbl, scale: 'css' });
  // Sektions-Kontextfoto (h2 + Lead-Satz + Tabellenkopf)
  const sec = page.locator('#abschnitt-7');
  const outSec = path.resolve(__dirname, 'evidence', 'kostenuebernahme-kalibrierung-041226', 'mobile-s6-sektion.png');
  await sec.scrollIntoViewIfNeeded();
  await page.waitForTimeout(200);
  await sec.screenshot({ path: outSec, scale: 'css' });
  console.log(out);
  console.log(outTbl);
  console.log(outSec);
  await browser.close();
})();
