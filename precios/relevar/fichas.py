# -*- coding: utf-8 -*-
"""Baja fichas de producto (Esenzzia / La Perfumería SF) y saca variantes, precios, stock y medios de pago que muestra la página."""
import sys, re, subprocess, html, json, os
if len(sys.argv) < 3 or not os.path.isdir(sys.argv[1]):
    sys.exit(__doc__ + '\nUso: python3 -I precios/relevar/fichas.py <carpeta de salida que ya exista> <url de ficha> ...')
OUT = sys.argv[1]
URLS = sys.argv[2:]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
for u in URLS:
    slug = u.rstrip('/').split('/')[-1]
    f = os.path.join(OUT, slug + '.html')
    if not os.path.exists(f) or os.path.getsize(f) < 5000:
        subprocess.run(['curl', '-sS', '-L', '--compressed', '--max-time', '60', '-A', UA, '-o', f, u])
    h = open(f, encoding='utf-8', errors='replace').read()
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S)
    print('==', slug, '|', html.unescape(t.group(1)).strip()[:90] if t else None, '|', len(h))
    # Tienda Nube: data-variants en el formulario
    m = re.search(r'data-variants="([^"]+)"', h)
    if m:
        try:
            for v in json.loads(html.unescape(m.group(1))):
                print('    TN var', v.get('option0'), '| precio', v.get('price_short'), '| antes', v.get('compare_at_price_short'), '| disponible', v.get('available'), '| stock', v.get('stock'), '| sku', v.get('sku'))
        except Exception as e:
            print('    var err', e)
    # WooCommerce: variaciones
    m = re.search(r'data-product_variations="([^"]+)"', h)
    if m:
        try:
            for v in json.loads(html.unescape(m.group(1))):
                print('    WC var', v.get('attributes'), '| precio', v.get('display_price'), '| regular', v.get('display_regular_price'), '| en stock', v.get('is_in_stock'), '| sku', v.get('sku'))
        except Exception as e:
            print('    var err', e)
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(m.group(1))
        except Exception:
            continue
        nodes = d.get('@graph', [d]) if isinstance(d, dict) else d
        for n in nodes:
            if isinstance(n, dict) and n.get('@type') == 'Product':
                offs = n.get('offers')
                offs = offs if isinstance(offs, list) else [offs]
                for o in offs:
                    if isinstance(o, dict):
                        print('    LD', (n.get('name') or '')[:60], '| sku', n.get('sku'), '|', o.get('price') or o.get('lowPrice'), o.get('highPrice') or '', '|', str(o.get('availability', '')).split('/')[-1])
    body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S)
    txt = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', body)))
    for kw in ['transferencia', 'efectivo', 'cuotas sin inter', 'Envío gratis', 'envío gratis', 'Stock', 'stock', 'Tester', 'tester', 'ml']:
        hits = []
        for mm in re.finditer(kw, txt):
            s = txt[max(0, mm.start() - 70):mm.end() + 80].strip()
            if not any(s[:50] in x for x in hits):
                hits.append(s)
            if len(hits) >= (3 if kw != 'ml' else 0):
                break
        for s in hits:
            print(f'    [{kw}]', s)
