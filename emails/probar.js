// Prueba la plantilla del mail con un motor Twig y pedidos de ejemplo, y saca capturas como se vería.
// Uso:  cd emails && npm install && node probar.js [plantilla.html]
// Deja en out/: {ejemplo}.html y {ejemplo}-{computadora|celular}.png. Si la plantilla tiene un error de sintaxis, avisa.
const Twig = require('twig');
const fs = require('fs');
const path = require('path');
const { chromium, devices } = require('playwright');

(async () => {
  const archivo = process.argv[2] || 'confirmacion-compra.html';
  const ejemplos = JSON.parse(fs.readFileSync(path.join(__dirname, 'ejemplos.json'), 'utf8'));
  const tpl = Twig.twig({ data: fs.readFileSync(path.join(__dirname, archivo), 'utf8'), rethrow: true });
  const out = path.join(__dirname, 'out');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  for (const [nombre, datos] of Object.entries(ejemplos)) {
    if (nombre.startsWith('_')) continue;
    const html = tpl.render(datos);
    const f = path.join(out, nombre + '.html');
    fs.writeFileSync(f, html);
    const quedo = (html.match(/\{\{|\{%/g) || []).length;
    console.log(nombre, '->', f, quedo ? `OJO: quedaron ${quedo} marcas de Twig sin resolver` : '');
    for (const [fmt, ctxOpts] of [['computadora', { viewport: { width: 700, height: 900 }, deviceScaleFactor: 1 }], ['celular', { ...devices['iPhone 13'], deviceScaleFactor: 1 }]]) {
      const ctx = await browser.newContext(ctxOpts);
      const page = await ctx.newPage();
      await page.goto('file://' + f, { waitUntil: 'networkidle' }).catch(() => {});
      await page.waitForTimeout(500);
      const ancho = await page.evaluate(() => document.documentElement.scrollWidth);
      await page.screenshot({ path: path.join(out, `${nombre}-${fmt}.png`), fullPage: true });
      console.log('   ', fmt, 'ancho de la página', ancho, ancho > (ctxOpts.viewport ? ctxOpts.viewport.width : 390) ? '-> SE SALE DE ANCHO' : '');
      await ctx.close();
    }
  }
  await browser.close();
})();
