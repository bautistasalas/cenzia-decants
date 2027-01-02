# -*- coding: utf-8 -*-
"""Foto del banner de verano: nuestro envase con sombrero de paja y tres perfumes apoyados en la arena.

    python3 banners/verano/grupo.py   -> banners/verano/referencia-gemini.jpg

arena.jpg y sombrero.jpg se generaron en el Canva de Bautista (MAHfcuBPJJ8 y MAHfcsmDfB4); los frascos son los
recortes de siempre (placas/src) y el envase, assets/envase-prive.png. Nada de los frascos pasa por la IA.
"""
import importlib.util, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
spec = importlib.util.spec_from_file_location('g', os.path.join(HERE, '..', 'prive-4x3', 'grupo.py'))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

# (archivo, fila de la base, primera fila, alto, centro x, piso) de atrás para adelante
FRASCOS = [('erba-pura', 1660, 40, 980, 1250, 1500), ('stronger-with-you-intensely', 1535, 41, 800, 1590, 1520),
           ('born-in-roma-intense', 1590, 40, 800, 1930, 1620)]
ENV = (620, 830, 1612)     # ancho, centro x, piso (esquina de abajo)
SOMBRERO = (520, -7, 828, 955)   # ancho, giro, centro x, fila del borde de abajo del ala


def sombra(c, cx, piso, ancho):
    m = Image.new('L', c.size, 0)
    ImageDraw.Draw(m).ellipse([cx - ancho * .5, piso - 34, cx + ancho * .72, piso + 30], fill=170)
    c.paste(Image.new('RGB', c.size, (96, 68, 40)), (0, 0), m.filter(ImageFilter.GaussianBlur(20)))
    m = Image.new('L', c.size, 0)      # contacto: una linea oscura y corta pegada a la base
    ImageDraw.Draw(m).ellipse([cx - ancho * .52, piso - 16, cx + ancho * .55, piso + 12], fill=190)
    c.paste(Image.new('RGB', c.size, (70, 48, 28)), (0, 0), m.filter(ImageFilter.GaussianBlur(7)))


def enterrar(im, filas):
    """La base se pierde en la arena con un borde irregular en vez de un corte recto."""
    a = np.asarray(im).copy(); H, W = a.shape[:2]
    rng = np.random.default_rng(7)
    suave = lambda n, sd: np.convolve(rng.normal(0, 1, W + 200), np.hanning(n) / np.sqrt((np.hanning(n) ** 2).sum()), 'same')[100:100 + W] * sd
    borde = suave(61, 3.2) + suave(13, 1.3)
    y = np.arange(H)[:, None]
    a[..., 3] = (a[..., 3] * np.clip((np.asarray(filas) + borde - y) / 7.0 + .5, 0, 1)).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')


def main():
    esc = Image.open(os.path.join(HERE, 'arena.jpg')).convert('RGB')
    c = esc.copy()
    for slug, base, top, alto, cx, piso in FRASCOS:
        im = g.recortar(Image.open(os.path.join(ROOT, 'placas', 'src', slug + '.webp')), base)
        k = alto / float(base - top)
        im = im.resize((round(im.size[0] * k), round(im.size[1] * k)), Image.LANCZOS)
        im = enterrar(im, np.full(im.size[0], base * k - 12))
        bb = im.getbbox(); sombra(c, cx, piso - 8, (bb[2] - bb[0]) * .86)
        c.paste(im, (round(cx - (bb[0] + bb[2]) / 2), round(piso - base * k)), im)
    # nuestro envase: la base va en ángulo (ver BASE en prive-4x3/grupo.py)
    e = Image.open(os.path.join(HERE, '..', 'assets', 'envase-prive.png')).convert('RGBA')
    a = np.asarray(e).copy(); a[..., 3][:, 596:][a[..., :3].min(axis=2)[:, 596:] < 120] = 0      # resto oscuro del frasco vecino
    e = Image.fromarray(a, 'RGBA')
    k = ENV[0] / float(e.size[0]); e = e.resize((ENV[0], round(e.size[1] * k)), Image.LANCZOS)
    xs = np.arange(e.size[0]) / k + g.X0
    filas = (np.interp(xs, [p[0] for p in g.BASE], [p[1] for p in g.BASE]) - g.Y0) * k - 9
    sombra(c, ENV[1] + 20, ENV[2] - 34, ENV[0] * .86)
    e = enterrar(e, filas)
    c.paste(e, (round(ENV[1] - e.size[0] / 2), round(ENV[2] - filas.max())), e)
    # la estrella y los caracoles quedan adelante del envase
    m = Image.new('L', c.size, 0); d = ImageDraw.Draw(m)
    for caja in ((822, 1512, 1030, 1664), (1040, 1516, 1246, 1676)):
        d.ellipse(caja, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3)); c.paste(esc, (0, 0), m)
    s = Image.open(os.path.join(HERE, 'sombrero.jpg')).convert('RGB')
    cuerpo = ~g._fondo(np.asarray(s).min(axis=2) >= 246)
    al = np.asarray(Image.fromarray((cuerpo * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(float) / 255
    s.putalpha(Image.fromarray((np.clip((al - .4) / .5, 0, 1) * 255).astype(np.uint8)))
    s = s.crop(s.getbbox()); s = s.resize((SOMBRERO[0], round(s.size[1] * SOMBRERO[0] / s.size[0])), Image.LANCZOS)
    s = s.rotate(-SOMBRERO[1], Image.BICUBIC, expand=True)
    c.paste(s, (round(SOMBRERO[2] - s.size[0] / 2), SOMBRERO[3] - s.size[1] + 130), s)
    # fondo blanco puro
    a = np.asarray(c).astype(np.float32); mn = a.min(axis=2, keepdims=True)
    a = np.where(mn > 246, a + (255 - a) * np.clip((mn - 246) / 6, 0, 1), a)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(os.path.join(HERE, 'referencia-gemini.jpg'), quality=95, subsampling=0)
    print('ok', c.size)


if __name__ == '__main__':
    main()
