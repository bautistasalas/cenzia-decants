# -*- coding: utf-8 -*-
"""Arma la foto del banner de Decants Originales: nuestros dos decants Premium Black (5 y 10 ml) adelante y tres
perfumes de marca atrás, con el mismo lenguaje que la foto de Cenzia Privé (nuestro envase adelante, frascos atrás).

    python3 grupo.py decants <foto>   -> ../assets/decant-premium-5ml.png y decant-premium-10ml.png (recortes)
    python3 grupo.py                  -> ../assets/decants-grupo.png (lo que usa banner.html)
    python3 grupo.py --prueba         -> además ../out/decants-grupo-prueba.png con los pisos dibujados

Los decants salen de la segunda foto de cualquier decant de la tienda (los dos frascos negros, "120 / 240
Atomizaciones"), 1024 x 1024:
  https://acdn-us.mitiendanube.com/stores/006/474/513/products/decant-negro-591f9b7a00ea49911d17767188080455-1024-1024.png
Se recortan sin el piso de mármol; el reflejo y la sombra de apoyo se dibujan acá, iguales a los de los frascos.
Los frascos de marca salen de placas/src/ y se recortan con la función de la foto de Cenzia Privé
(prive-4x3/grupo.py). Los tres tienen decant en la tienda: Le Male Elixir, Good Girl y Erba Pura.
"""
import importlib.util
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')
SRC = os.path.join(HERE, '..', '..', 'placas', 'src')

_spec = importlib.util.spec_from_file_location('prive_grupo', os.path.join(HERE, '..', 'prive-4x3', 'grupo.py'))
_prive = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_prive)
recortar = _prive.recortar
_fondo = _prive._fondo

# ---- recorte de los decants (coordenadas de la foto de 1024 x 1024) ----
# caja de cada frasco, sin las líneas ni los textos de "Atomizaciones" que tiene la foto alrededor
CAJAS = {'5ml': (343, 340, 489, 862), '10ml': (530, 135, 675, 862)}   # la base de los dos es la fila 862


def recorte_decant(a):
    """Frasco negro sobre blanco/mármol -> RGBA. El cuerpo opaco (con sus brillos) y el borde suave."""
    lum = a.mean(axis=2)
    duro = lum < 170
    agujeros = ~_fondo(~duro) & ~duro           # brillos encerrados por el vidrio negro: son frasco, no fondo
    suave = np.clip((236.0 - lum) / (236.0 - 150.0), 0, 1)
    alfa = np.maximum(suave, (duro | agujeros).astype(np.float32))
    alfa = np.asarray(Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255.0
    alfa = np.clip((alfa - 0.08) / 0.92, 0, 1)
    color = np.where(agujeros[..., None], a, np.clip((a - 250.0 * (1 - alfa[..., None])) / np.maximum(alfa[..., None], 0.05), 0, 255))
    out = np.zeros(a.shape[:2] + (4,), np.float32)
    out[..., :3] = color
    out[..., 3] = alfa * 255
    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def decants(src):
    a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    for k, (x0, y0, x1, y1) in CAJAS.items():
        im = recorte_decant(a[y0:y1, x0:x1])
        im = im.crop(im.split()[-1].getbbox())
        dst = os.path.join(ASSETS, 'decant-premium-%s.png' % k)
        im.save(dst, optimize=True)
        print('ok', dst, im.size)


def con_piso(im, alto_reflejo=0.16, fuerza=0.22):
    """Le agrega al recorte su reflejo en el piso y una sombra de apoyo, como tienen los frascos de placas/src."""
    w, h = im.size
    rh = int(h * alto_reflejo)
    lienzo = Image.new('RGBA', (w + 80, h + rh + 30), (255, 255, 255, 0))
    # sombra de apoyo: una elipse muy suave justo en la base
    sombra = Image.new('L', lienzo.size, 0)
    ImageDraw.Draw(sombra).ellipse([30, h - 10, w + 50, h + 18], fill=150)
    sombra = sombra.filter(ImageFilter.GaussianBlur(9))
    negro = Image.new('RGBA', lienzo.size, (0, 0, 0, 255))
    negro.putalpha(sombra)
    lienzo.alpha_composite(negro)
    # reflejo: el frasco dado vuelta, desvaneciéndose
    ref = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, w, rh))
    r = np.asarray(ref).astype(np.float32)
    rampa = (np.linspace(1, 0, rh) ** 1.6 * fuerza)[:, None]
    r[..., 3] *= rampa
    lienzo.alpha_composite(Image.fromarray(r.astype(np.uint8), 'RGBA'), (40, h))
    lienzo.alpha_composite(im, (40, 0))
    return lienzo, 40, h                         # el recorte arranca en x=40 y apoya en la fila h


# ---- la foto de grupo ----
W, H = 1700, 1400            # lienzo de trabajo; al final se recorta a lo que ocupan los frascos
MARGEN = 24
# frascos de marca: (archivo en placas/src, fila donde termina el frasco y empieza el reflejo, escala, centro x, piso)
FRASCOS = [
    ('erba-pura', 1636, 0.46, 700, 1000),
    ('le-male-elixir', 1640, 0.49, 1035, 1000),
    ('good-girl', 1630, 0.46, 1375, 1000),
]
# decants: (cuál, altura final en píxeles, centro x, piso). De atrás para adelante.
DECANTS = [
    ('10ml', 820, 385, 1185),
    ('5ml', 583, 565, 1215),
]


def grupo(dst, prueba=False):
    c = Image.new('RGBA', (W, H), (255, 255, 255, 0))
    for name, base_y, scale, cx, piso in FRASCOS:
        im = recortar(Image.open(os.path.join(SRC, name + '.webp')), base_y)
        bbox = im.split()[-1].point(lambda v: 255 if v > 200 else 0).getbbox()
        im = im.resize((round(im.size[0] * scale), round(im.size[1] * scale)), Image.LANCZOS)
        c.alpha_composite(im, (round(cx - (bbox[0] + bbox[2]) / 2.0 * scale), round(piso - base_y * scale)))
    for k, alto, cx, piso in DECANTS:
        d = Image.open(os.path.join(ASSETS, 'decant-premium-%s.png' % k))
        esc = alto / float(d.size[1])
        d = d.resize((round(d.size[0] * esc), alto), Image.LANCZOS)
        d, dx, dy = con_piso(d)
        c.alpha_composite(d, (round(cx - dx - (d.size[0] - 80) / 2.0), piso - dy))
    fondo = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    fondo.alpha_composite(c)
    out = fondo.convert('RGB')
    # recorte a lo que ocupa el grupo (lo que no es blanco puro, reflejos incluidos) más un margen
    m = np.asarray(out).min(axis=2) < 250
    ys, xs = np.where(m)
    caja = (max(0, xs.min() - MARGEN), max(0, ys.min() - MARGEN), min(W, xs.max() + MARGEN), min(H, ys.max() + MARGEN))
    out = out.crop(caja)
    out.save(dst, optimize=True)
    print('ok', dst, out.size, '| recorte', caja)
    if prueba:
        g = out.copy()
        dr = ImageDraw.Draw(g)
        for _, _, _, _, piso in FRASCOS:
            dr.line([(0, piso - caja[1]), (g.size[0], piso - caja[1])], fill=(255, 0, 0), width=1)
        for _, _, _, piso in DECANTS:
            dr.line([(0, piso - caja[1]), (g.size[0], piso - caja[1])], fill=(0, 0, 255), width=1)
        dr.rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], outline=(0, 160, 0), width=3)
        p = os.path.join(HERE, '..', 'out', 'decants-grupo-prueba.png')
        os.makedirs(os.path.dirname(p), exist_ok=True)
        g.save(p)
        print('prueba', p)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'decants':
        decants(sys.argv[2])
    else:
        grupo(os.path.join(ASSETS, 'decants-grupo.png'), prueba='--prueba' in sys.argv)
