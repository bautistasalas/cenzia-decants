# -*- coding: utf-8 -*-
"""Etiquetas para las cajas de stock del depósito: una etiqueta térmica de 100 x 150 mm partida en tres,
cada tercio (100 x 50 mm) para una caja distinta, con la lista de perfumes que hay adentro.
Al principio era de a dos (100 x 75); Bautista la pidió más angosta el 2026-12-10.

Mismas reglas de impresión que los stickers (ver ../gracias-compra/build.py): solo negro y blanco,
líneas de 0,35 mm o más, texto de 8 pt o más, nada chico en blanco sobre negro.

Uso:  python3 build.py   -> etiqueta-{n}.html por cada etiqueta de ETIQUETAS
      cd .. && node render.js cajas/etiqueta-1.html && node print.js cajas/etiqueta-1.html
Cada etiqueta lleva tres cajas; los perfumes se cargan con el nombre y la marca.
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# (número de caja, [(perfume, marca), ...]) — tres cajas por etiqueta. Pedido de Bautista del 2026-12-10.
ETIQUETAS = [
    [
        (1, [("Good Girl", "Carolina Herrera"), ("Bharara King", "Bharara"), ("La Bomba", "Carolina Herrera"),
             ("La Vida Es Bella", "Lancôme"), ("Flower", "Kenzo")]),
        (2, [("Good Girl", "Carolina Herrera"), ("La Vida Es Bella", "Lancôme"), ("Sauvage Elixir", "Dior"),
             ("Scandal Pour Homme", "Jean Paul Gaultier")]),
        (3, [("Aventus", "Creed"), ("Armani Code", "Giorgio Armani"), ("Man In Black", "Bvlgari")]),
    ],
    [
        (4, [("Man In Black", "Bvlgari"), ("Eros", "Versace"), ("Liquid Brun", "French Avenue"), ("Mandarin Sky", "Armaf")]),
        (5, [("Arabians Tonka", "Montale")]),
        (6, [("Arabians Tonka", "Montale")]),
    ],
    [
        (7, [("Arabians Tonka", "Montale")]),
        (8, [("Arabians Tonka", "Montale"), ("Power Of You", "Emporio Armani"), ("Donna Born In Roma Intense", "Valentino")]),
        (9, [("Eclaire", "Lattafa"), ("Arabians Tonka", "Montale"), ("Erba Pura", "Xerjoff")]),
    ],
    [
        (10, [("Erba Pura", "Xerjoff")]),
        (11, [("Born In Roma Intense", "Valentino")]),
        (12, [("Born In Roma Intense", "Valentino")]),
    ],
    [
        (13, [("Born In Roma Intense", "Valentino")]),
        (14, [("Erba Pura", "Xerjoff")]),
        (15, [("Erba Pura", "Xerjoff")]),
    ],
    [
        (16, [("Stronger With You Intensely", "Emporio Armani")]),
        (17, [("The Most Wanted Intense", "Azzaro"), ("Stronger With You Intensely", "Emporio Armani")]),
        (18, [("Stronger With You Intensely", "Emporio Armani"), ("Born In Roma Intense", "Valentino")]),
    ],
    [
        (19, [("Stronger With You Intensely", "Emporio Armani")]),
        (20, [("Fame", "Rabanne"), ("212 VIP Rosé", "Carolina Herrera"), ("L'Interdit", "Givenchy"), ("Libre", "Yves Saint Laurent")]),
        (21, [("Mandarin Sky", "Armaf"), ("212 VIP Black", "Carolina Herrera"), ("9PM Night Out", "Afnan"), ("Asad Elixir", "Lattafa"),
              ("Erba Pura", "Xerjoff")]),
    ],
    [
        (22, [("Club de Nuit Intense Man", "Armaf"), ("Baccarat Rouge 540", "Maison Francis Kurkdjian")]),
        (23, [("Club de Nuit Intense Man", "Armaf"), ("Naxos", "Xerjoff"), ("Aventus", "Creed")]),
        (24, [("Le Male Elixir", "Jean Paul Gaultier")]),
    ],
]

CUT = ('<div class="cut"><svg viewBox="0 0 24 24"><circle cx="6.5" cy="6.5" r="3.2" fill="none" stroke="#000" stroke-width="2.2"/>'
       '<circle cx="6.5" cy="17.5" r="3.2" fill="none" stroke="#000" stroke-width="2.2"/>'
       '<path d="M9.2 8.4 21.5 18M9.2 15.6 21.5 6" fill="none" stroke="#000" stroke-width="2.2" stroke-linecap="round"/></svg></div>\n')


def caja(num, perfumes, clase):
    filas = "\n".join(
        f'    <li{" class=\"largo\"" if len(p) >= 22 else ""}><span class="n">{html.escape(p)}</span><span class="m">{html.escape(m)}</span></li>' for p, m in perfumes)
    return f"""<div class="st {clase} filas-{len(perfumes)}">
  <div class="head">
    <div class="brand"><img src="../assets/isotipo-negro.png" alt=""><div class="w">CENZIA<small>PRIVÉ · STOCK</small></div></div>
    <div class="num"><span>CAJA</span><b>{num}</b></div>
  </div>
  <div class="rule"></div>
  <ul>
{filas}
  </ul>
</div>
"""


def pagina(cajas):
    titulo = " y ".join(str(n) for n, _ in cajas)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Etiqueta cajas {titulo}</title>
<!-- Etiqueta térmica de 100 x 150 mm (Xprinter XP-470B, 203 dpi, blanco y negro), partida en tres:
     cada tercio de 100 x 50 mm va en una caja. Archivo generado por build.py: los cambios se hacen ahí. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:100mm 150mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100mm;height:150mm;background:#fff}}
body{{font-family:"Poppins",system-ui,sans-serif;color:#000}}
.label{{position:relative;width:100mm;height:150mm;overflow:hidden;background:#fff}}
.st{{position:absolute;left:0;width:100mm;height:50mm;overflow:hidden}}
.s1{{top:0}}
.s2{{top:50mm}}
.s3{{top:100mm}}
.cut{{position:absolute;left:0;right:0;height:0;border-top:.38mm dashed #000}}
.c1{{top:50mm}}
.c2{{top:100mm}}
.cut svg{{position:absolute;left:3.2mm;top:-2.5mm;width:5mm;height:5mm;background:#fff}}
.head{{position:absolute;left:5.5mm;right:5.5mm;top:3.2mm;height:8.6mm;display:flex;align-items:center;justify-content:space-between}}
.brand{{display:flex;align-items:center;gap:1.6mm}}
.brand img{{height:6.8mm;width:auto;display:block}}
.brand .w{{font-weight:700;font-size:11pt;letter-spacing:.2em;line-height:1}}
.brand .w small{{display:block;font-size:8pt;letter-spacing:.16em;font-weight:600;margin-top:.8mm;white-space:nowrap}}
.num{{display:flex;align-items:center;gap:1.8mm;background:#000;color:#fff;border-radius:2mm;height:8.6mm;padding:0 3mm}}
.num span{{font-weight:700;font-size:9.5pt;letter-spacing:.14em}}
.num b{{font-weight:800;font-size:19pt;line-height:1}}
.rule{{position:absolute;left:5.5mm;right:5.5mm;top:13.4mm;height:.6mm;background:#000}}
ul{{position:absolute;left:5.5mm;right:5.5mm;top:14.6mm;list-style:none}}
li{{display:flex;align-items:baseline;justify-content:space-between;gap:3mm;border-bottom:.38mm solid #000;white-space:nowrap}}
li:last-child{{border-bottom:0}}
li .n{{font-weight:700;line-height:1}}
li .m{{font-weight:500;font-size:8.5pt;line-height:1}}
.filas-5 li{{height:6.2mm;padding-top:1.5mm}} .filas-5 li .n{{font-size:11.5pt}}
.filas-4 li{{height:8.2mm;padding-top:2.4mm}} .filas-4 li .n{{font-size:12.5pt}}
.filas-3 li{{height:10.6mm;padding-top:3.3mm}} .filas-3 li .n{{font-size:13.5pt}}
.filas-2 li{{display:block;height:16mm;padding-top:3mm}} .filas-2 li .n{{display:block;font-size:14pt}} .filas-2 li .m{{display:block;margin-top:1.6mm}}
.filas-1 li{{display:block;height:30mm;padding-top:7.5mm;text-align:center}} .filas-1 li .n{{display:block;font-size:21pt}} .filas-1 li .m{{display:block;font-size:11pt;margin-top:2.2mm}}
.filas-1 li.largo .n{{font-size:16pt}}
</style>
</head>
<body>
<div class="label">
{"".join(caja(*c, "s%d" % k) for k, c in enumerate(cajas, 1))}{CUT.replace('class="cut"', 'class="cut c1"')}{CUT.replace('class="cut"', 'class="cut c2"')}</div>
</body>
</html>
"""


if __name__ == "__main__":
    for i, cajas in enumerate(ETIQUETAS, 1):
        with open(os.path.join(HERE, "etiqueta-%d.html" % i), "w", encoding="utf-8") as f:
            f.write(pagina(cajas))
        print("ok etiqueta-%d.html" % i)
