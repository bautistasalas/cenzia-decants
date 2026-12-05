// Prueba los mails con los motores de plantillas que puede usar Tienda Nube y con pedidos de ejemplo.
// La plantilla original de Tienda Nube está escrita en Twig, pero la vista previa del panel la arma con Nunjucks:
// el error que mostró ("(unknown path) [Line 6, Column 30] expected block end in set statement") es de Nunjucks,
// que no entiende "a ? b : c". Cada plantilla tiene que andar igual en Twig (twig.js), en Nunjucks tal cual y en
// Nunjucks con trimBlocks + lstripBlocks (no sabemos cómo lo tiene configurado Tienda Nube).
//
// Uso:  cd emails && npm install && node probar.js
// Por cada plantilla y cada pedido (ejemplos.json, más uno vacío y uno mínimo, como los que puede usar la vista
// previa): avisa si algún motor da error; en el .txt exige que los tres saquen exactamente el mismo texto y en el
// .html el mismo texto visible. Deja en out/ {ejemplo}.html, {ejemplo}.txt y las capturas
// {ejemplo}-{computadora|celular}.png, hechas con lo que sale de Nunjucks. Si algo no coincide, termina con error.
const Twig = require('twig');
const nunjucks = require('nunjucks');
const fs = require('fs');
const path = require('path');
const { chromium, devices } = require('playwright');

const MOTORES = {
  twig: src => { const t = Twig.twig({ data: src, rethrow: true }); return datos => t.render(datos); },
  nunjucks: src => { const t = nunjucks.compile(src, new nunjucks.Environment(null, { autoescape: false }), null, true); return datos => t.render(datos); },
  'nunjucks-trim': src => { const t = nunjucks.compile(src, new nunjucks.Environment(null, { autoescape: false, trimBlocks: true, lstripBlocks: true }), null, true); return datos => t.render(datos); },
};
// lo que puede mandar la vista previa del panel: sin datos, o un pedido con lo mínimo
const EXTRA = {
  _vacio: {},
  _minimo: { store_name: 'Tienda', order: { id: 1, items: [{ name: 'Producto', quantity: 1, priceFormat: '$1' }], totalFormat: '$1' } },
};
const visible = html => html.replace(/<style[\s\S]*?<\/style>/gi, ' ').replace(/<!--[\s\S]*?-->/g, ' ')
  .replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
const diferencia = (a, b) => {
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  return `desde el caracter ${i}: ${JSON.stringify(a.slice(Math.max(0, i - 50), i + 50))} / ${JSON.stringify(b.slice(Math.max(0, i - 50), i + 50))}`;
};

(async () => {
  const ejemplos = Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync(path.join(__dirname, 'ejemplos.json'), 'utf8')))
    .filter(([k]) => !k.startsWith('_')));
  const out = path.join(__dirname, 'out');
  fs.mkdirSync(out, { recursive: true });
  let problemas = 0;
  const salida = {};   // salida[archivo][pedido] = lo que sale de Nunjucks
  for (const archivo of ['confirmacion-compra.html', 'confirmacion-compra.txt']) {
    const src = fs.readFileSync(path.join(__dirname, archivo), 'utf8');
    const comparable = archivo.endsWith('.txt') ? (s => s) : visible;
    const render = {};
    for (const [motor, compilar] of Object.entries(MOTORES)) {
      try { render[motor] = compilar(src); } catch (e) { problemas++; console.log(`${archivo} [${motor}] ERROR: ${String(e.message).replace(/\s+/g, ' ')}`); }
    }
    salida[archivo] = {};
    for (const [pedido, datos] of Object.entries({ ...ejemplos, ...EXTRA })) {
      const r = {};
      for (const [motor, fn] of Object.entries(render)) {
        try { r[motor] = fn(datos); } catch (e) { problemas++; console.log(`${archivo} ${pedido} [${motor}] ERROR: ${String(e.message).replace(/\s+/g, ' ')}`); }
      }
      if (Object.keys(r).length < Object.keys(MOTORES).length) continue;
      let iguales = true;
      for (const motor of Object.keys(r)) {
        const a = comparable(r[motor]), b = comparable(r.nunjucks);
        if (a !== b) { iguales = false; problemas++; console.log(`${archivo} ${pedido}: [${motor}] distinto de [nunjucks] ${diferencia(a, b)}`); }
      }
      const marcas = (r.nunjucks.match(/\{\{|\{%|\{#/g) || []).length;
      if (marcas) { problemas++; console.log(`${archivo} ${pedido}: quedaron ${marcas} marcas de plantilla sin resolver`); }
      if (iguales) console.log(`${archivo} ${pedido}: sale igual en los tres motores`);
      salida[archivo][pedido] = r.nunjucks;
    }
  }
  const browser = await chromium.launch();
  for (const pedido of Object.keys(ejemplos)) {
    if (salida['confirmacion-compra.txt'][pedido] !== undefined) fs.writeFileSync(path.join(out, pedido + '.txt'), salida['confirmacion-compra.txt'][pedido]);
    const html = salida['confirmacion-compra.html'][pedido];
    if (html === undefined) continue;
    const f = path.join(out, pedido + '.html');
    fs.writeFileSync(f, html);
    for (const [fmt, ctxOpts] of [['computadora', { viewport: { width: 700, height: 900 }, deviceScaleFactor: 1 }], ['celular', { ...devices['iPhone 13'], deviceScaleFactor: 1 }]]) {
      const ctx = await browser.newContext(ctxOpts);
      const page = await ctx.newPage();
      await page.goto('file://' + f, { waitUntil: 'networkidle' }).catch(() => {});
      await page.waitForTimeout(500);
      const ancho = await page.evaluate(() => document.documentElement.scrollWidth);
      await page.screenshot({ path: path.join(out, `${pedido}-${fmt}.png`), fullPage: true });
      const limite = ctxOpts.viewport ? ctxOpts.viewport.width : 390;
      if (ancho > limite) { problemas++; console.log(`${pedido} ${fmt}: la página mide ${ancho} de ancho, SE SALE`); }
      await ctx.close();
    }
  }
  await browser.close();
  console.log(problemas ? `\n${problemas} problema(s)` : '\nTodo bien: las dos plantillas andan en Twig y en Nunjucks y salen iguales');
  process.exit(problemas ? 1 : 0);
})();
