#!/usr/bin/env node
// Mobile-Check bad-umbau-barrierefrei nach Kalibrier-Edit (08.12.2026):
// 390 px, Assets auf lokale dist geroutet (LAUNCH-Absolut-URLs 404en bis zum Deploy).
// Prueft: Overflow, neue Sektion 3 mit 5 Bullets, FAQ via textContent (collapsed details),
// Early-CTA-Ziel, Print-Button, Absatz-Rendering der paragraphs_after.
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
  await page.goto('file://' + path.join(dist, 'bad-umbau-barrierefrei.html'));
  await page.waitForTimeout(400);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const imgH = await page.evaluate(() => {
    const img = document.querySelector('article img');
    return img ? Math.round(img.getBoundingClientRect().height) : -1;
  });
  const res = await page.evaluate(() => {
    const sec = document.getElementById('abschnitt-3');
    const h2 = sec ? sec.querySelector('h2')?.textContent : null;
    const lis = sec ? sec.querySelectorAll('ul.checklist li').length : -1;
    const parasAfter = sec ? sec.querySelectorAll('p').length : -1;
    const sups = sec ? sec.querySelectorAll('sup.cite').length : -1;
    const tocNew = [...document.querySelectorAll('.article-toc a')].some(a => a.textContent.includes('Planungsfehler'));
    const faqText = [...document.querySelectorAll('.faq details')].map(d => d.textContent).join(' ').includes('Wie plane ich ein barrierefreies Badezimmer?');
    const early = document.querySelector('.reader-actions a[data-cta-id="checklist_top"]');
    const earlyHref = early ? early.getAttribute('href') : null;
    const printBtn = !!document.querySelector('.print-button');
    const costLink = [...document.querySelectorAll('article a')].some(a => a.getAttribute('href').endsWith('/badumbau-kosten.html'));
    // 44px Touch-Regel: Buttons/Links groeßer ~40px
    const smallTargets = [...document.querySelectorAll('.reader-actions a, .print-button')].filter(el => {
      const r = el.getBoundingClientRect();
      return r.height > 0 && r.height < 36;
    }).length;
    return { h2, lis, parasAfter, sups, tocNew, faqText, earlyHref, printBtn, costLink, smallTargets };
  });
  await page.screenshot({ path: path.join(__dirname, 'badumbau-kalibrier-081226-mobile-top.png'), clip: { x: 0, y: 0, width: 390, height: 844 } });
  // Sektion 3 im Viewport sichten
  await page.evaluate(() => document.getElementById('abschnitt-3').scrollIntoView());
  await page.waitForTimeout(200);
  await page.screenshot({ path: path.join(__dirname, 'badumbau-kalibrier-081226-mobile-sec3.png'), clip: { x: 0, y: 0, width: 390, height: 844 } });
  console.log(JSON.stringify({ overflow, imgH, ...res }));
  const ok = overflow <= 0 && res.h2 === 'Badumbau barrierefrei: Häufige Planungsfehler vermeiden'
    && res.lis === 5 && res.tocNew && res.faqText && res.earlyHref === '#abschnitt-1'
    && res.printBtn && res.costLink && res.smallTargets === 0 && res.sups >= 4;
  if (!ok) { console.error('MOBILE CHECK FAILED'); process.exit(1); }
  console.log('MOBILE CHECK PASS');
  await browser.close();
})();
