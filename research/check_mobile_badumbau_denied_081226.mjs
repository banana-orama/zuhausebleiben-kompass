#!/usr/bin/env node
// Consent declined -> Sektion 3 sichtbar machen und denied-state Netzverifikation.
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
  const external = [];
  page.on('request', (r) => { if (!r.url().startsWith('file:')) external.push(r.url()); });
  await page.goto('file://' + path.join(dist, 'bad-umbau-barrierefrei.html'));
  await page.waitForTimeout(600);
  await page.getByRole('button', { name: 'Alle ablehnen' }).click();
  await page.waitForTimeout(400);
  const bannerGone = await page.evaluate(() => !document.querySelector('.cc--banner') || getComputedStyle(document.querySelector('.cc--banner') || document.body).visibility !== 'visible');
  await page.evaluate(() => document.getElementById('abschnitt-3').scrollIntoView());
  await page.waitForTimeout(300);
  await page.screenshot({ path: path.join(__dirname, 'badumbau-kalibrier-081226-mobile-sec3-denied.png'), clip: { x: 0, y: 0, width: 390, height: 844 } });
  const externalAfterDecline = external.filter(u => !/googleapis|gstatic/.test(u));
  console.log(JSON.stringify({ bannerGone, externalCount: external.length, externalSample: external.slice(0, 5), externalAfterDecline: externalAfterDecline.length }));
  await browser.close();
})();
