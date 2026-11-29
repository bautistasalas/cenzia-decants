# -*- coding: utf-8 -*-
"""Busca en esenzzia.com.ar (Tienda Nube) y lista nombre, precio mostrado y URL de cada resultado."""
import sys, re, subprocess, html, json, urllib.parse, os
if len(sys.argv) < 3 or not os.path.isdir(sys.argv[1]):
    sys.exit(__doc__ + '\nUso: python3 -I precios/relevar/esenzzia_buscar.py <carpeta de salida que ya exista> <término> ...')
OUT = sys.argv[1]
TERMS = sys.argv[2:]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
res = {}
for t in TERMS:
    f = os.path.join(OUT, 'busca-' + re.sub(r'[^a-z0-9]+', '-', t.lower()) + '.html')
    url = 'https://www.esenzzia.com.ar/search/?q=' + urllib.parse.quote(t)
    subprocess.run(['curl', '-sS', '-L', '--max-time', '60', '-A', UA, '-o', f, url])
    h = open(f, encoding='utf-8', errors='replace').read()
    items = []
    for m in re.finditer(r'<div[^>]*class="[^"]*js-item-product[^"]*"[^>]*data-product-id="(\d+)"(.*?)(?=<div[^>]*class="[^"]*js-item-product[^"]*"[^>]*data-product-id=|</section>|\Z)', h, re.S):
        blk = m.group(2)
        name = re.search(r'js-item-name[^>]*>\s*([^<]+)', blk)
        href = re.search(r'href="(https://www\.esenzzia\.com\.ar/productos/[^"]+)"', blk)
        price = re.search(r'js-price-display[^>]*>\s*([^<]+)', blk)
        var = re.search(r'data-variants="([^"]+)"', blk)
        vs = []
        if var:
            try:
                for v in json.loads(html.unescape(var.group(1))):
                    vs.append((v.get('option0'), v.get('option1'), v.get('price_short'), v.get('available')))
            except Exception as e:
                vs = [('?', str(e)[:40])]
        items.append({'id': m.group(1), 'name': html.unescape(name.group(1)).strip() if name else None, 'price': html.unescape(price.group(1)).strip() if price else None, 'url': href.group(1) if href else None, 'variants': vs})
    res[t] = items
    print(f'== {t}: {len(items)} resultados ({len(h)} bytes)')
    for it in items[:14]:
        print('   ', (it['name'] or '')[:62].ljust(62), '|', it['price'], '|', it['variants'][:6] if it['variants'] else '', '|', (it['url'] or '')[-50:])
json.dump(res, open(os.path.join(OUT, 'busquedas.json'), 'w'), ensure_ascii=False, indent=1)
