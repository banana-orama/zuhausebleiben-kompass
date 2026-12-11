// SVG geometry gate for badumbau-mietwohnung-routen.svg:
// 1) every element's getBBox stays INSIDE the viewBox (980x660)
// 2) pairwise RECT-vs-RECT overlap check among the 5 boxes (element-on-element)
// 3) text-vs-BOX containment: each .leg/.cardhead text inside its intended box
import { chromium } from '@playwright/test';
import { join } from 'node:path';

const ROOT = process.cwd();
const svgPath = join(ROOT, 'assets/images/badumbau-mietwohnung-routen.svg');
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1100, height: 800 } });
await page.goto('file://' + svgPath);
await page.waitForTimeout(300);

const report = await page.evaluate(() => {
  const svg = document.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  const out = { viewBox: `${vb.width}x${vb.height}`, fails: [], boxes: [], texts: [] };
  const els = [...svg.querySelectorAll('rect,text,polygon,path,line')];
  for (const el of els) {
    let b;
    try { b = el.getBBox(); } catch (e) { continue; }
    if (b.width === 0 && b.height === 0) continue;
    if (el.tagName === 'rect') out.boxes.push({ x: b.x, y: b.y, w: b.width, h: b.height });
    if (el.tagName === 'text') {
      const cls = el.getAttribute('class') || '';
      out.texts.push({ cls, x: b.x, y: b.y, w: b.width, h: b.height, txt: el.textContent.slice(0, 40) });
    }
    const margin = 0.5;
    if (b.x < -margin || b.y < -margin || b.x + b.width > vb.width + margin || b.y + b.height > vb.height + margin) {
      out.fails.push(`OUTSIDE viewBox: ${el.tagName}.${el.getAttribute('class') || ''} "${(el.textContent || '').slice(0, 30)}" bbox=${b.x.toFixed(1)},${b.y.toFixed(1)},${b.width.toFixed(1)},${b.height.toFixed(1)}`);
    }
  }
  // pairwise rect overlap (skip the full-canvas background rect)
  const rects = out.boxes.filter(r => !(r.w === vb.width && r.h === vb.height));
  for (let i = 0; i < rects.length; i++) {
    for (let j = i + 1; j < rects.length; j++) {
      const a = rects[i], b = rects[j];
      const ox = Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x));
      const oy = Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));
      if (ox > 1 && oy > 1) out.fails.push(`RECT OVERLAP: [${a.x},${a.y},${a.w}x${a.h}] vs [${b.x},${b.y},${b.w}x${b.h}] overlap=${ox.toFixed(1)}x${oy.toFixed(1)}`);
    }
  }
  // text containment in its nearest box (same column range)
  for (const t of out.texts) {
    const cx = t.x + t.w / 2, cy = t.y + t.h / 2;
    const container = rects.find(r => cx >= r.x && cx <= r.x + r.w && cy >= r.y && cy <= r.y + r.h);
    if (!container && t.cls !== 'h' && t.cls !== 'sub' && t.cls !== 'fine') {
      out.fails.push(`TEXT OUT OF BOX: .${t.cls} "${t.txt}" center=(${cx.toFixed(0)},${cy.toFixed(0)})`);
    }
    if (t.x < 0 || t.x + t.w > vb.width) out.fails.push(`TEXT CLIPPED X: "${t.txt}" ${t.x},${t.w}`);
  }
  return out;
});
await browser.close();
console.log(`viewBox: ${report.viewBox}, rects: ${report.boxes.length}, texts: ${report.texts.length}`);
if (report.fails.length) {
  console.log(`SVG GATE: ${report.fails.length} FAILS`);
  for (const f of report.fails) console.log('FAIL', f);
  process.exit(1);
} else {
  console.log('SVG GATE: PASS (inside viewBox, no rect overlaps, texts contained)');
}
