# -*- coding: utf-8 -*-
"""Busca en laperfumeriasf.com.ar (WooCommerce, catálogo propio) y lista nombre, SKU, precio y URL."""
import sys, re, subprocess, html, json, urllib.parse, os
if len(sys.argv) < 3 or not os.path.isdir(sys.argv[1]):
    sys.exit(__doc__ + '\nUso: python3 -I precios/relevar/lpsf_buscar.py <carpeta de salida que ya exista> <término> ...')
OUT = sys.argv[1]
TERMS = sys.argv[2:]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
res = {}
for t in TERMS:
    f = os.path.join(OUT, 'busca-' + re.sub(r'[^a-z0-9]+', '-', t.lower()) + '.html')
    url = 'https://laperfumeriasf.com.ar/catalogo/?q=' + urllib.parse.quote(t)
    subprocess.run(['curl', '-sS', '-L', '--max-time', '60', '-A', UA, '-o', f, url])
    h = open(f, encoding='utf-8', errors='replace').read()
    items = []
    for m in re.finditer(r'<article class="offer-card.*?</article>', h, re.S):
        blk = m.group(0)
        href = re.search(r'href="(https://laperfumeriasf\.com\.ar/product/[^"]+)"', blk)
        name = re.search(r'offer-card__title-link"[^>]*title="([^"]*)"', blk)
        sku = re.search(r'data-product_sku="([^"]*)"', blk)
        val = re.search(r'data-loq-meta-value="([^"]*)"', blk)
        old = re.search(r'offer-card__price-old">.*?</span>([\d\.]+)</span>', blk, re.S)
        now = re.search(r'offer-card__price-now[^"]*">.*?</span>([\d\.]+)</span>', blk, re.S)
        agot = bool(re.search(r'agotado|sin stock|out-of-stock', blk, re.I))
        items.append({'name': html.unescape(name.group(1)) if name else None, 'sku': sku.group(1) if sku else None,
                      'valor': val.group(1) if val else None, 'antes': old.group(1) if old else None, 'ahora': now.group(1) if now else None,
                      'agotado': agot, 'url': href.group(1) if href else None})
    res[t] = items
    tot = re.search(r'"arch_results":"(\d+)"', h)
    print(f'== {t}: {len(items)} tarjetas (arch_results {tot.group(1) if tot else "?"}, {len(h)} bytes)')
    for it in items[:40]:
        print('   ', (it['name'] or '')[:44].ljust(44), '|', (it['sku'] or '').ljust(16), '| ahora', it['ahora'], '| antes', it['antes'], '| meta', it['valor'], '| AGOT' if it['agotado'] else '', '|', (it['url'] or '')[38:])
json.dump(res, open(os.path.join(OUT, 'busquedas.json'), 'w'), ensure_ascii=False, indent=1)
