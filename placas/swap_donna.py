# Uso: python3 placas/swap_donna.py placas/scenes/donna-born-in-roma-intense.jpg placas/src/donna-born-in-roma.jpg salida.jpg
# Cambia el frasco Intense de la escena por el Donna Born In Roma común, dejando flores y vainilla.
import sys
from PIL import Image, ImageFilter
import numpy as np
scene, frasco, out = sys.argv[1:4]
S = np.asarray(Image.open(scene).convert('RGB')).astype(float)
H, W = S.shape[:2]
k, ox, oy = 1.436, 102, 180
R0 = Image.open(frasco).convert('RGB')
R0 = R0.resize((round(R0.width*k), round(R0.height*k)), Image.LANCZOS)
R = np.full_like(S, 255.0)
r = np.asarray(R0).astype(float)
R[oy:oy+r.shape[0], ox:ox+r.shape[1]] = r[:H-oy, :W-ox]
# zona del frasco Intense
K = np.zeros((H, W))
K[228:432, 478:730] = 1
K[428:592, 434:776] = 1
K[565:1102, 318:892] = 1
# flores que tapan el frasco a la izquierda: se conservan
yy, xx = np.mgrid[0:H, 0:W]
zona = (xx < 440) & (yy > 1000)
g = S[..., 1]; rr = S[..., 0]; b = S[..., 2]
flor = ((rr - b > 8) & (S.min(2) > 150)) | (S.min(2) > 238) | ((g > rr + 8) & (g > b + 8))
flor = Image.fromarray((flor & zona).astype(np.uint8)*255).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3))
flor = np.asarray(flor) > 0
K[zona & flor] = 0
# a la derecha, la flor y sus hojas
zona_d = (xx > 845) & (yy > 900)
flor_d = (((g > rr + 8) & (g > b + 8)) | (S.min(2) > 200)) & zona_d
K[flor_d] = 0
Km = np.asarray(Image.fromarray((K*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))).astype(float)/255
O = Km[..., None]*R + (1-Km[..., None])*S
Image.fromarray(O.clip(0, 255).astype(np.uint8)).save(out, quality=95)
