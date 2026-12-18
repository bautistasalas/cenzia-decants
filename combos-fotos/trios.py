# -*- coding: utf-8 -*-
"""Fotos principales de combos de 3 (2026-12-18): Premium y Ganador.

    python3 combos-fotos/trios.py   -> combos-fotos/{premium,ganador}/grupo.png
    node combos-fotos/render.js combos-fotos/premium/foto.html combos-fotos/premium/combo-premium-cenzia-prive.jpg

Mismo diseño que el Prestige: tres frascos de marca atrás, nuestro envase de combos adelante a la izquierda.
'base' = fila donde termina el frasco (y empieza el reflejo) en el recorte; 'top' = primera fila con frasco.
"""
import importlib.util, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
spec = importlib.util.spec_from_file_location('g', os.path.join(ROOT, 'banners', 'prive-4x3', 'grupo.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

PISO = 1345
COMBOS = {
    'premium': [  # (archivo, base, top, alto visible, centro x) — de atrás para adelante
        ('placas/src/althair.webp', 1612, 30, 760, 1610),
        ('placas/src/tobacco-vanille.webp', 1500, 40, 720, 800),
        ('combos-fotos/prestige/baccarat-rouge-540.png', None, None, 720, 1210),
    ],
    'ganador': [
        ('placas/src/stronger-with-you-intensely.webp', 1555, 41, 640, 1620),
        ('placas/src/arabians-tonka.webp', 1728, 39, 770, 800),
        ('placas/src/born-in-roma-intense.webp', 1658, 40, 680, 1215),
    ],
}
ENV = ('banners/assets/envase-prive.png', 700, 540, 1900)   # archivo, alto, centro x, piso


def main():
    import json
    M = json.load(open(os.path.join(HERE, 'prestige', 'medidas.json')))
    for slug, frascos in COMBOS.items():
        c = Image.new('RGBA', (2000, 2000), (255, 255, 255, 0))
        for path, base, top, alto, cx in frascos:
            if base is None:
                m = M['baccarat-rouge-540']; base, top = m['base'], m['top']
            im = g.recortar(Image.open(os.path.join(ROOT, path)), base)
            k = alto / float(base - top)
            im = im.resize((round(im.size[0] * k), round(im.size[1] * k)), Image.LANCZOS)
            c.alpha_composite(im, (round(cx - im.size[0] / 2), round(PISO - base * k)))
        path, alto, cx, piso = ENV
        e = Image.open(os.path.join(ROOT, path)).convert('RGBA'); e = e.crop(e.getbbox())
        k = alto / e.size[1]; e = e.resize((round(e.size[0] * k), alto), Image.LANCZOS)
        c.alpha_composite(e, (round(cx - e.size[0] / 2), piso - alto))
        c.save(os.path.join(HERE, slug, 'grupo.png'), optimize=True)
        print('ok', slug)


if __name__ == '__main__':
    main()
