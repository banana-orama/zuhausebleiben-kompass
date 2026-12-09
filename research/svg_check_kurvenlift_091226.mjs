// SVG geometry + screenshot check for treppenlift-kurvige-treppe-schienenverlaeufe.svg
// getBBox-vs-viewBox (inside canvas) + pairwise text-on-text overlap + BOX-BOX overlap (Karten + Legendenzeilen) + screenshot.
import { chromium } from 'playwright';
import path from 'path';
const __dirname = '/Users/mac/agentic-business/barrierefrei-leads/research';

(async () => {
  const file = 'file://' + path.resolve(__dirname, '../assets/images/treppenlift-kurvige-treppe-schienenverlaeufe.svg');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
  await page.goto(file);
  await page.waitForTimeout(400);
  const result = await page.evaluate(() => {
    const svg = document.querySelector('svg');
    const vb = svg.viewBox.baseVal;
    const els = [...svg.querySelectorAll('text, rect, circle')];
    const boxes = els.map((e, i) => {
      let b;
      try { b = e.getBBox(); } catch { return null; }
      return { i, tag: e.tagName, text: (e.textContent || '').slice(0, 44), x: b.x, y: b.y, w: b.width, h: b.height };
    }).filter(Boolean);
    const overflows = boxes.filter(b => b.x < -1 || b.y < -1 || b.x + b.w > vb.width + 1 || b.y + b.h > vb.height + 1);
    const texts = boxes.filter(b => b.tag === 'text');
    const overlaps = [];
    for (let a = 0; a < texts.length; a++) {
      for (let c = a + 1; c < texts.length; c++) {
        const A = texts[a], B = texts[c];
        const ax2 = A.x + A.w, ay2 = A.y + A.h, bx2 = B.x + B.w, by2 = B.y + B.h;
        const ix = Math.min(ax2, bx2) - Math.max(A.x, B.x);
        const iy = Math.min(ay2, by2) - Math.max(A.y, B.y);
        if (ix > 2 && iy > 4) overlaps.push(`${A.text} <-> ${B.text} (${ix.toFixed(0)}x${iy.toFixed(0)})`);
      }
    }
    const flowRects = boxes.filter(b => b.tag === 'rect' && b.w < 1000);
    for (let a = 0; a < flowRects.length; a++) {
      for (let c = a + 1; c < flowRects.length; c++) {
        const A = flowRects[a], B = flowRects[c];
        const ix = Math.min(A.x + A.w, B.x + B.w) - Math.max(A.x, B.x);
        const iy = Math.min(A.y + A.h, B.y + B.h) - Math.max(A.y, B.y);
        const nested = (A.x <= B.x && A.y <= B.y && A.x + A.w >= B.x + B.w && A.y + A.h >= B.y + B.h) ||
                       (B.x <= A.x && B.y <= A.y && B.x + B.w >= A.x + A.w && B.y + B.h >= A.y + A.h);
        if (!nested && ix > 2 && iy > 2) overlaps.push(`BOX ${A.x},${A.y} <-> BOX ${B.x},${B.y} (${ix.toFixed(0)}x${iy.toFixed(0)})`);
      }
    }
    // Text muss im eigenen Karten-Panel bleiben (Karten = Rechtecke w>200), Marker-Text ausgenommen
    const panels = flowRects.filter(b => b.w > 200);
    const escapes = [];
    for (const t of texts) {
      if (t.w < 30) continue;
      for (const p of panels) {
        const touches = t.x < p.x + p.w + 2 && t.x + t.w > p.x - 2 && t.y < p.y + p.h + 2 && t.y + t.h > p.y - 2;
        const inside = t.x >= p.x - 2 && t.x + t.w <= p.x + p.w + 2 && t.y >= p.y - 2 && t.y + t.h <= p.y + p.h + 2;
        if (touches && !inside) escapes.push(`TEXT "${t.text}" ragt aus PANEL ${p.x},${p.y}`);
      }
    }
    return { vb: { w: vb.width, h: vb.height }, n: boxes.length, overflows, overlaps, escapes };
  });
  console.log(JSON.stringify(result, null, 1));
  await page.screenshot({ path: '/Users/mac/agentic-business/barrierefrei-leads/research/evidence/kurvenlift-091226/svg-vollansicht.png', fullPage: false });
  console.log('screenshot saved');
  await browser.close();
  if (result.overflows.length || result.overlaps.length || result.escapes.length) process.exit(1);
})();
