// Saca la foto de un combo: node combos-fotos/render.js <html> <salida.jpg>  (2000 x 2000)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, dst] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2000, height: 2000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: dst, type: 'jpeg', quality: 92 });
  await b.close(); console.log('ok', dst);
})();
