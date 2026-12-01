// Mobile 390px overflow + screenshot for the GSC-driven bad-umbau update (LAUNCH dist build).
// Assets: launch builds use absolute production URLs -> route /assets/** to local dist so
// the SVG figure actually renders (test the build artifact, never production).
import { chromium } from 'playwright';
const path = await import('path');

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';
const pages = [
  'bad-umbau-barrierefrei.html',
  'tuerbreiten-schwellen-schnellcheck.html',
  'wohnumfeldverbesserung-beantragen.html',
];

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const distAssets = path.resolve(ROOT, 'dist/assets');
  await ctx.route('https://zuhausebleiben-kompass.de/assets/**', async (route) => {
    const url = new URL(route.request().url());
    const fsPath = distAssets + decodeURIComponent(url.pathname).replace('/assets', '');
    const { readFileSync } = await import('fs');
    try {
      const body = readFileSync(fsPath);
      const type = url.pathname.endsWith('.svg') ? 'image/svg+xml' : url.pathname.endsWith('.png') ? 'image/png' : 'application/octet-stream';
      await route.fulfill({ status: 200, contentType: type, body });
    } catch (e) {
      await route.fulfill({ status: 404, body: 'missing' });
    }
  });
  let fail = 0;
  for (const p of pages) {
    const page = await ctx.newPage();
    const file = 'file://' + path.resolve(ROOT, 'dist', p);
    await page.goto(file);
    await page.waitForTimeout(600);
    const r = await page.evaluate(() => {
      const doc = document.documentElement;
      const overflowX = Math.max(doc.scrollWidth - window.innerWidth, 0);
      const widest = [...document.querySelectorAll('body *')].map(e => {
        const b = e.getBoundingClientRect();
        return { tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), right: Math.round(b.right) };
      }).filter(e => e.right > window.innerWidth + 1).slice(0, 5);
      const h2s = [...document.querySelectorAll('h2')].map(h => h.textContent.trim()).slice(0, 12);
      const fig = document.querySelector('.editorial-figure img');
      // inline links present?
      const anchors = [...document.querySelectorAll('article p a')].map(a => ({ t: a.textContent.trim().slice(0, 60), h: a.getAttribute('href') }));
      return { overflowX, widest, h2s, figOk: !fig ? 'none' : fig.naturalWidth === 0 ? 'not-loaded' : 'ok', anchors: anchors.slice(0, 8) };
    });
    console.log('===', p);
    console.log(JSON.stringify(r, null, 1));
    await page.screenshot({ path: `/Users/mac/.hermes/profiles/milo/cache/scratch/badumbau_gsc_390_${p.replace('.html', '')}.png`, fullPage: true, timeout: 20000 });
    if (r.overflowX > 0) fail = 1;
    await page.close();
  }
  await browser.close();
  process.exit(fail);
})();
