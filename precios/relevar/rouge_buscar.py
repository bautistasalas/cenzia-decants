# -*- coding: utf-8 -*-
"""Busca en perfumeriasrouge.com (VTEX) leyendo la página pública de resultados y lista producto, presentación y precio."""
import sys, re, subprocess, html, json, urllib.parse, os
if len(sys.argv) < 3 or not os.path.isdir(sys.argv[1]):
    sys.exit(__doc__ + '\nUso: python3 -I precios/relevar/rouge_buscar.py <carpeta de salida que ya exista> <término> ...')
OUT = sys.argv[1]
TERMS = sys.argv[2:]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
res = {}
def deref(state, v):
    if isinstance(v, dict) and v.get('type') == 'id' and 'id' in v:
        return state.get(v['id'], {})
    return v
for t in TERMS:
    slug = re.sub(r'[^a-z0-9]+', '-', t.lower())
    f = os.path.join(OUT, 'busca-' + slug + '.html')
    url = 'https://www.perfumeriasrouge.com/' + urllib.parse.quote(t) + '?_q=' + urllib.parse.quote(t) + '&map=ft'
    subprocess.run(['curl', '-sS', '-L', '--compressed', '--max-time', '90', '-A', UA, '-o', f, url])
    h = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'data-varname="__STATE__">\s*<script>(.*?)</script>', h, re.S)
    items = []
    if m:
        try:
            st = json.loads(m.group(1))
        except Exception as e:
            print('  json error', e); st = {}
        for k, p in st.items():
            if not k.startswith('Product:') or '.' in k[len('Product:'):]:
                continue
            if 'productName' not in p:
                continue
            skus = []
            ikey = next((a for a in p if a.startswith('items')), 'items')
            for it in p.get(ikey, []) or []:
                it = deref(st, it)
                for s in it.get('sellers', []) or []:
                    s = deref(st, s)
                    co = deref(st, s.get('commertialOffer', {}))
                    skus.append({'sku': it.get('name') or it.get('nameComplete'), 'precio': co.get('Price'), 'lista': co.get('ListPrice'), 'stock': co.get('AvailableQuantity')})
            clusters = [deref(st, c).get('name') for c in p.get('productClusters', []) or []]
            items.append({'name': p.get('productName'), 'brand': p.get('brand'), 'link': p.get('linkText'), 'skus': skus, 'clusters': clusters})
    res[t] = items
    print(f'== {t}: {len(items)} productos ({len(h)} bytes)')
    for it in items[:30]:
        print('   ', ((it['brand'] or '') + ' · ' + (it['name'] or ''))[:70].ljust(70), '|', '; '.join(f"{s['sku']}: {s['precio']} (lista {s['lista']}{'' if s['stock'] else ', SIN STOCK'})" for s in it['skus'])[:260], '|', it['link'])
json.dump(res, open(os.path.join(OUT, 'busquedas.json'), 'w'), ensure_ascii=False, indent=1)
