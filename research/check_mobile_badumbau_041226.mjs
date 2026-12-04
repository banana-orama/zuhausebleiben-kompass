#!/usr/bin/env node
// Mobile-Check badumbau-kosten (04.12.2026): 390 px, Assets auf lokale dist geroutet
// (LAUNCH-Absolut-URLs 404en bis zum Deploy — Test-Artefakt, kein Layout-Fehler).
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
  await page.goto('file://' + path.join(dist, 'badumbau-kosten.html'));
  await page.waitForTimeout(300);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const imgH = await page.evaluate(() => {
    const img = document.querySelector('article img');
    return img ? Math.round(img.getBoundingClientRect().height) : -1;
  });
  const tables = await page.evaluate(() => document.querySelectorAll('.table-scroll').length);
  const ctas = await page.evaluate(() => document.querySelectorAll('[data-partner-placement]').length);
  const h2s = await page.evaluate(() => document.querySelectorAll('article h2').length);
  console.log(JSON.stringify({ overflow, imgH, tables, ctas, h2s }));
  if (overflow > 0) { console.error('OVERFLOW ' + overflow + 'px'); process.exit(1); }
  await browser.close();
})();
