// SVG-Gate für ueberbrueckungsbetrag-topf-struktur.svg:
// 1) Text-BBox-Overflow gegen viewBox, 2) pairwise Text-Text-Overlap,
// 3) Screenshot für Sichtkontrolle. (Muster: wohnumfeld-SVG-Gate, node-Port.)
import {chromium} from '@playwright/test';
import {writeFileSync} from 'fs';
import {fileURLToPath} from 'url';
import path from 'path';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SVG = path.join(ROOT, 'assets/images/ueberbrueckungsbetrag-topf-struktur.svg');

const b = await chromium.launch();
const page = await b.newPage({viewport: {width: 980, height: 620}});
await page.goto('file://' + SVG);
await page.waitForTimeout(400);
const res = await page.evaluate(() => {
  const svg = document.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  const issues = [];
  const boxes = [];
  for (const t of svg.querySelectorAll('text')) {
    const b = t.getBBox();
    if (b.x < 0 || b.y < 0 || b.x + b.width > vb.width || b.y + b.height > vb.height) {
      issues.push({type: 'viewbox-overflow', text: t.textContent.slice(0, 50), x: b.x, y: b.y, r: b.x + b.width, bot: b.y + b.height});
    }
    boxes.push({text: t.textContent.slice(0, 40), x: b.x, y: b.y, w: b.width, h: b.height});
  }
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i], c = boxes[j];
      const ox = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x);
      const oy = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
      if (ox > 1 && oy > 1) issues.push({type: 'text-text-overlap', a: a.text, b: c.text, ox, oy});
    }
  }
  return {issues, n: boxes.length, vb: {w: vb.width, h: vb.height}};
});
for (const it of res.issues) console.log('ISSUE', JSON.stringify(it));
console.log(`SVG: ${res.n} Texte, viewBox ${res.vb.w}x${res.vb.h}, ${res.issues.length} Issues`);
try {
  await page.locator('svg').screenshot({path: path.join(ROOT, 'research/evidence/pnog-ueberbrueckungsbetrag-221226/svg-screenshot.png'), timeout: 10000});
} catch (e) {
  console.log('screenshot fallback fehlgeschlagen (Gate bleibt BBox-basiert):', e.message.slice(0, 80));
}
process.exit(res.issues.length ? 1 : 0);
