# -*- coding: utf-8 -*-
"""Foto de grupo del Combo Prestige: los 6 frascos de marca atrás y nuestro envase individual adelante.

    python3 combos-fotos/prestige/grupo.py   -> combos-fotos/prestige/grupo.png (transparente, 2000 x 2000)

Después foto.html pone los textos (mismo diseño que las fotos de combos de Bautista: COMBO / nombre /
pastilla CENZIA PRIVÉ / "Inspirados en") y se saca con
    node combos-fotos/render.js combos-fotos/prestige/foto.html combos-fotos/prestige/combo-prestige-cenzia-prive.jpg
Frascos: placas/src/ (recortes de las placas); Baccarat Rouge 540 y el envase salen de las fotos de producto
que mandó Bautista el 2026-12-13 (baccarat-rouge-540.png y envase.png en esta carpeta).
"""
import importlib.util
import json
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
spec = importlib.util.spec_from_file_location('g', os.path.join(ROOT, 'banners', 'prive-4x3', 'grupo.py'))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
recortar = g.recortar
M = json.load(open(os.path.join(HERE, 'medidas.json')))

PISO = 1440           # donde apoyan los frascos de atrás
# (nombre, archivo, alto visible del cuerpo en px, centro x). De atrás para adelante: los de las puntas primero.
FRASCOS = [
    ('erba-pura', 'placas/src/erba-pura.webp', 700, 1745),
    ('aventus', 'placas/src/aventus.webp', 720, 400),
    ('arabians-tonka', 'placas/src/arabians-tonka.webp', 800, 1475),
    ('naxos', 'placas/src/naxos.webp', 760, 650),
    ('born-in-roma-intense', 'placas/src/born-in-roma-intense.webp', 650, 1195),
    ('baccarat-rouge-540', 'combos-fotos/prestige/baccarat-rouge-540.png', 640, 920),
]
ENVASE = ('combos-fotos/prestige/envase.png', 912, 700, 590, 1800)   # archivo, base, alto, centro x, piso


def pegar(c, path, base, alto, cx, piso, top=None):
    im = recortar(Image.open(os.path.join(ROOT, path)), base)
    t = top if top is not None else 0
    k = alto / float(base - t)
    im = im.resize((round(im.size[0] * k), round(im.size[1] * k)), Image.LANCZOS)
    c.alpha_composite(im, (round(cx - im.size[0] / 2), round(piso - base * k)))


def main():
    c = Image.new('RGBA', (2000, 2000), (255, 255, 255, 0))
    for name, path, alto, cx in FRASCOS:
        m = M[name]
        pegar(c, path, m['base'], alto, cx, PISO, m['top'])
    path, base, alto, cx, piso = ENVASE
    pegar(c, path, base, alto, cx, piso, 25)
    c.save(os.path.join(HERE, 'grupo.png'), optimize=True)
    print('ok grupo.png')


if __name__ == '__main__':
    main()
