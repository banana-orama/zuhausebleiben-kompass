// Element screenshot of the new DIN section (#abschnitt-2) on the launch build.
import { chromium } from 'playwright';
const path = await import('path');

const ROOT = '/Users/mac/agentic-business/barrierefrei-leads';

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
      const type = url.pathname.endsWith('.svg') ? 'image/svg+xml' : 'application/octet-stream';
      await route.fulfill({ status: 200, contentType: type, body });
    } catch { await route.fulfill({ status: 404, body: 'missing' }); }
  });
  const page = await ctx.newPage();
  await page.goto('file://' + path.resolve(ROOT, 'dist/bad-umbau-barrierefrei.html'));
  await page.waitForTimeout(500);
  const sec = page.locator('#abschnitt-2');
  const box = await sec.boundingBox();
  console.log('section box:', JSON.stringify(box));
  await sec.screenshot({ path: '/Users/mac/.hermes/profiles/milo/cache/scratch/badumbau_gsc_abschnitt2_390.png', timeout: 20000 });
  // also the desktop view of the same section for the table layout
  const page2 = await ctx.newPage();
  await page2.setViewportSize({ width: 1280, height: 900 });
  await page2.goto('file://' + path.resolve(ROOT, 'dist/bad-umbau-barrierefrei.html'));
  await page2.waitForTimeout(400);
  await page2.locator('#abschnitt-2').screenshot({ path: '/Users/mac/.hermes/profiles/milo/cache/scratch/badumbau_gsc_abschnitt2_1280.png', timeout: 20000 });
  await browser.close();
  console.log('screenshots saved');
})();
