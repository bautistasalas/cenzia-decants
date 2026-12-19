"""Cambia el frasco dorado de base.webp (parecido al Absolu) por el de Le Male
Elixir comun (placas/src/le-male-elixir.webp), con su reflejo. -> base-comun.png"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, "..", "..")
base = Image.open(os.path.join(D, "base.webp")).convert("RGB")
src = Image.open(os.path.join(R, "placas/src/le-male-elixir.webp")).convert("RGB")
src = src.crop((0, 0, src.width, 1662))  # sin el piso/reflejo de la foto de origen
# recorte: fondo blanco conectado al borde
g = src.convert("L")
m = Image.new("L", src.size, 0)
w, h = src.size
px, mp = g.load(), m.load()
stack = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
seen = set()
while stack:
    x, y = stack.pop()
    if (x, y) in seen or not (0 <= x < w and 0 <= y < h) or px[x, y] < 236:
        continue
    seen.add((x, y)); mp[x, y] = 255
    stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
mask = ImageOps.invert(m).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
bb = mask.getbbox(); src, mask = src.crop(bb), mask.crop(bb)
H = 785; W = round(src.width * H / src.height)
src, mask = src.resize((W, H), Image.LANCZOS), mask.resize((W, H), Image.LANCZOS)
# borrar el frasco viejo y su reflejo
x0, x1, top, piso = 1607, 1925, 595, 1395
bg = base.getpixel((1960, 1000))
dr = ImageDraw.Draw(base)
dr.rectangle([1652, top, x1, 800], fill=(255, 255, 255))  # arriba respeta el colgante de Montale
dr.rectangle([x0, 800, x1, 1600], fill=(255, 255, 255))
cx = 1768; left = cx - W // 2
# reflejo
ref = ImageOps.flip(src).crop((0, 0, W, 200))
fade = Image.linear_gradient("L").resize((W, 200)); fade = ImageOps.invert(fade).point(lambda v: v * 0.28)
rm = Image.composite(ImageOps.flip(mask).crop((0, 0, W, 200)), Image.new("L", (W, 200), 0), fade)
rm = Image.fromarray(__import__("numpy").minimum(__import__("numpy").array(ImageOps.flip(mask).crop((0, 0, W, 200))), __import__("numpy").array(fade)))
base.paste(ref, (left, piso), rm)
base.paste(src, (left, piso - H), mask)
base.save(os.path.join(D, "base-comun.png"))
