# -*- coding: utf-8 -*-
"""Campaña de las fiestas 2026 (tres mails para mandar por Perfit a todos los clientes), con el diseño de los
avisos de demora de esta carpeta (build.py): encabezado navy con el logo, Poppins y Manrope, tarjeta blanca.

    python3 fiestas.py   -> fiestas/1-novedades.html, fiestas/2-regalos.html, fiestas/3-vacaciones.html

Solo Cenzia Privé (los decants no se mezclan en la misma pieza). Fotos y links son los de la tienda al
2026-12-14; si cambia la foto principal de un producto, cambiar la URL acá.
Envíos: lunes 15/12, jueves 18/12 y sábado 27/12, a las 10 h. El link para darse de baja lo agrega Perfit.
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, 'fiestas')
LOGO = ('https://acdn-us.mitiendanube.com/stores/006/474/513/themes/common/'
        'logo-2569880582495896781-1776794253-83d91a75b7d635fe2e86f1fc593cc5901776794253.png')
WA = 'https://wa.me/5493402485423?text=Hola%21%20Tengo%20una%20consulta'
TIENDA = 'https://www.cenziadecants.com'
IMG = 'https://acdn-us.mitiendanube.com/stores/006/474/513/products/'
UTM = '?utm_source=perfit&utm_medium=email&utm_campaign=fiestas-2026-{n}'

# producto -> (nombre visible, url, foto, precio tachado, precio)
PROD = {
    'prestige': ('Combo Prestige', '/productos/combo-prestige-cenzia-prive/',
                 'nano-banana-2-create-a-new-square-_11_-perfume-combo-image-that-follows-exactly-the-same-design_-l-16-278a4986f3641733fd17971965402344-1024-1024.png',
                 '$210.000', '$124.900'),
    'black': ('Combo Black', '/productos/combo-black/',
              'combo-black-cenzia-prive-0bec7eff339d41963017948064640225-1024-1024.webp', '$210.000', '$124.900'),
    'femme': ('Combo Femme', '/productos/combo-femme-a6t3y/',
              'combo-femme-cenzia-prive-881d49a18ba17d1be317970255858330-1024-1024.jpg', '$175.000', '$114.900'),
    'iconico': ('Combo Icónico', '/productos/combo-iconico-vlk41/',
                'combo-iconico-cenzia-prive-62ab61d01c74a4106917948064678718-1024-1024.webp', '$140.000', '$99.900'),
    'verano': ('Combo Verano', '/productos/combo-verano-cenzia-prive/',
               'combo-verano-cenzia-prive-66e09348da5e77388717970248205408-1024-1024.jpg', '$105.000', '$84.900'),
    'aventus': ('Inspirada en Aventus', '/productos/aventus-de-creed-inspiracion-cenzia-prive-1wiq5/',
                'aventus-cenzia-prive-16f36d951a5e27c9d517971214848997-1024-1024.jpg', '', '$35.000'),
    'br540': ('Inspirada en Baccarat Rouge 540', '/productos/baccarat-rouge-540-de-maison-francis-kurkdjian-inspiracion-cenzia-prive-1hk67/',
              'baccarat-rouge-540-cenzia-prive-dcea216b697970ab9717971215313888-1024-1024.jpg', '', '$35.000'),
    'naxos': ('Inspirada en Naxos', '/productos/naxos-de-xerjoff-inspiracion-cenzia-prive-22w57/',
              'naxos-cenzia-prive-35f1a0d39c339710a217971215263435-1024-1024.jpg', '', '$35.000'),
    'eros': ('Inspirada en Eros EDP', '/productos/eros-eau-de-parfum-de-versace-inspiracion-cenzia-prive-sqgfm/',
             'eros-eau-de-parfum-cenzia-prive-1294fd773257c5e11817971214952152-1024-1024.jpg', '', '$35.000'),
    'libre': ('Inspirada en Libre', '/productos/libre-de-yves-saint-laurent-inspiracion-cenzia-prive-1k15f/',
              'libre-cenzia-prive-05744cc7c2c6b20d8617971215512856-1024-1024.jpg', '', '$35.000'),
    'rose': ('Inspirada en 212 VIP Rosé', '/productos/212-vip-rose-de-carolina-herrera-inspiracion-cenzia-prive-6fg1c/',
             '212-vip-rose-cenzia-prive-d531e63c1b0df080ad17971215414028-1024-1024.jpg', '', '$35.000'),
    'erba': ('Inspirada en Erba Pura', '/productos/erba-pura-xerjoff-i1jrg/',
             'erba-pura-e011bebe6fa4bb70af17934618341725-1024-1024.webp', '', '$35.000'),
    'mandarin': ('Inspirada en Odyssey Mandarin Sky', '/productos/odyssey-mandarin-sky-de-armaf-inspiracion-cenzia-prive-np6tp/',
                 'odyssey-mandarin-sky-cenzia-prive-9000093981095ee16617971215055488-1024-1024.jpg', '', '$35.000'),
}

MAILS = {
    '1-novedades': dict(
        n=1,
        asunto='Llegaron 17 fragancias nuevas a Cenzia Privé',
        preheader='Aventus, Baccarat Rouge 540, Naxos y 14 más. Pedí antes del martes 16 para tenerlo en las fiestas.',
        etiqueta='NOVEDADES CENZIA PRIVÉ',
        h1='Llegaron 17 fragancias nuevas',
        intro=['Sumamos 17 Esencias Privé nuevas, de 60 ml y $35.000 cada una, y un combo pensado para los que '
               'buscan algo distinto.'],
        destacado=('prestige', 'NUEVO', 'Tres de nicho y tres de las más pedidas: inspiradas en Aventus, Baccarat '
                   'Rouge 540, Naxos, Erba Pura, Arabians Tonka y Born In Roma Intense. Seis Esencias de 60 ml, '
                   'a $20.800 cada una.'),
        grilla_titulo='Algunas de las nuevas',
        grilla=['aventus', 'br540', 'naxos', 'eros'],
        lista=('También llegaron', 'Para él: inspiradas en The Most Wanted Intense, Man In Black, Liquid Brun, '
               'Odyssey Mandarin Sky, 212 VIP Black, 9PM Night Out, Asad Elixir y Armani Code.<br />'
               'Para ella: inspiradas en Libre, L\'Interdit, Fame, 212 VIP Rosé y Donna Born In Roma.'),
        caja=('¿Lo querés para las fiestas?', 'Pedí antes del martes 16',
              'Despachamos en 1 a 2 días hábiles, más 3 a 5 días del correo.'),
        boton=('Ver todas las fragancias', '/extracto/'),
    ),
    '2-regalos': dict(
        n=2,
        asunto='Tu regalo de Navidad: 10% OFF hasta el 24',
        preheader='Con el código NAVIDAD10 tenés 10% en toda la línea Cenzia Privé, combos incluidos. Válido hasta el 24/12.',
        etiqueta='REGALOS DE FIN DE AÑO',
        h1='Regalá 6 perfumes por lo que sale uno',
        cupon=('NAVIDAD10', '10% OFF en toda la línea Cenzia Privé, combos incluidos',
               'Válido hasta el miércoles 24/12. Ingresalo al finalizar la compra.'),
        intro=['Un perfume de diseñador sale entre $300.000 y $1.000.000. Con un combo de Cenzia Privé regalás seis '
               'Esencias de 60 ml, una para cada ocasión, por mucho menos.'],
        destacado=None,
        grilla_titulo='Para él',
        grilla=['prestige', 'black'],
        grilla2_titulo='Para ella',
        grilla2=['femme', 'iconico'],
        lista=('¿Preferís regalar una sola?', 'Cada Esencia Privé sale $35.000 y hay casi 40 fragancias para elegir. '
               'Todas tienen envío gratis desde $100.000 y hasta 3 cuotas sin interés.'),
        caja=('Para que llegue a tiempo', 'Pedí antes del lunes 22',
              'En general llega antes de Año Nuevo: despachamos en 1 a 2 días hábiles, más 3 a 5 días del correo.'),
        boton=('Ver todos los combos', '/extracto/combos-extracto/'),
    ),
    '3-vacaciones': dict(
        n=3,
        asunto='Tu perfume para las vacaciones',
        preheader='Fragancias frescas en frascos de 60 ml que entran en el equipaje de mano.',
        etiqueta='VACACIONES DE VERANO',
        h1='Tu perfume para las vacaciones',
        intro=['Llegó el calor y con él las vacaciones. Elegimos las Esencias Privé más frescas para el día, la '
               'playa y las noches de verano.',
               'El frasco de 60 ml entra en el equipaje de mano y te dura todo el viaje.'],
        destacado=('verano', 'COMBO DE VERANO', 'Tres frescas para todo el verano: inspiradas en Aventus, Sauvage y '
                   'Y. Tres Esencias de 60 ml, a $28.300 cada una.'),
        grilla_titulo='Frescas para el verano',
        grilla=['erba', 'mandarin', 'libre', 'rose'],
        lista=None,
        caja=('Antes de viajar', '3 cuotas sin interés',
              'Envío gratis desde $100.000. Despachamos en 1 a 2 días hábiles.'),
        boton=('Ver Cenzia Privé', '/extracto/'),
    ),
}

F_TXT = "font-family:'Manrope', Arial, Helvetica, sans-serif;"
F_TIT = "font-family:'Poppins', Arial, Helvetica, sans-serif;"
P = ('<p style="margin:0 0 14px; ' + F_TXT + ' font-size:15px; line-height:1.65; color:#4f5a66;">%s</p>')


def url(path, n):
    return TIENDA + path + UTM.format(n=n)


def boton(texto, href):
    return ('<table role="presentation" border="0" cellpadding="0" cellspacing="0" align="center"><tr>'
            '<td align="center" style="background-color:#0d161f; border-radius:999px;">'
            '<a href="%s" target="_blank" style="display:inline-block; padding:14px 30px; %s font-size:15px; '
            'font-weight:700; color:#ffffff; text-decoration:none;">%s</a></td></tr></table>') % (href, F_TXT, texto)


def precio(tachado, final):
    t = ('<span style="color:#a8b0b8; text-decoration:line-through; font-weight:600;">%s</span>&nbsp; ' % tachado
         if tachado else '')
    return t + '<span style="color:#0d161f; font-weight:700;">%s</span>' % final


def tarjeta(key, n):
    nombre, path, foto, tachado, final = PROD[key]
    href = url(path, n)
    return ('<td class="col" valign="top" width="50%%" style="padding:8px;">'
            '<a href="%s" target="_blank" style="text-decoration:none;">'
            '<img src="%s" width="244" alt="%s" style="display:block; width:100%%; max-width:244px; height:auto; '
            'border-radius:10px; margin:0 auto;" /></a>'
            '<div style="%s font-size:15px; font-weight:700; color:#0d161f; margin:10px 0 2px; text-align:center;">%s</div>'
            '<div style="%s font-size:14px; text-align:center; margin-bottom:8px;">%s</div>'
            '<div style="text-align:center;"><a href="%s" target="_blank" style="%s font-size:13px; font-weight:700; '
            'color:#0d161f; text-decoration:underline;">Ver producto</a></div></td>'
            ) % (href, IMG + foto, nombre, F_TIT, nombre, F_TXT, precio(tachado, final), href, F_TXT)


def grilla(titulo, keys, n):
    filas = []
    for i in range(0, len(keys), 2):
        filas.append('<tr>' + ''.join(tarjeta(k, n) for k in keys[i:i + 2]) + '</tr>')
    return ('<tr><td class="pad" style="background-color:#ffffff; padding:10px 32px 6px;">'
            '<div style="%s font-size:18px; font-weight:700; color:#0d161f; margin:0 8px 4px;">%s</div>'
            '<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%%">%s</table>'
            '</td></tr>') % (F_TIT, titulo, ''.join(filas))


def destacado(d, n):
    key, etiqueta, texto = d
    nombre, path, foto, tachado, final = PROD[key]
    href = url(path, n)
    return ('<tr><td class="pad" style="background-color:#ffffff; padding:6px 40px 18px;">'
            '<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%%" '
            'style="border:1px solid #ececec; border-radius:14px;"><tr><td style="padding:18px 18px 22px;">'
            '<a href="%s" target="_blank"><img src="%s" width="480" alt="%s" style="display:block; width:100%%; '
            'max-width:480px; height:auto; border-radius:10px; margin:0 auto 14px;" /></a>'
            '<div style="%s font-size:11px; font-weight:700; letter-spacing:2px; color:#7a8694;">%s</div>'
            '<div style="%s font-size:22px; font-weight:700; color:#0d161f; margin:4px 0 8px;">%s</div>'
            '<div style="%s font-size:14px; line-height:1.6; color:#4f5a66; margin-bottom:10px;">%s</div>'
            '<div style="%s font-size:18px; margin-bottom:16px;">%s</div>%s'
            '</td></tr></table></td></tr>'
            ) % (href, IMG + foto, nombre, F_TXT, etiqueta, F_TIT, nombre, F_TXT, texto, F_TXT,
                 precio(tachado, final), boton('Quiero el ' + nombre, href))


def cupon(c):
    codigo, arriba, abajo = c
    return ('<tr><td class="pad" style="background-color:#ffffff; padding:4px 40px 18px;">'
            '<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%%" '
            'style="border:2px dashed #0d161f; border-radius:14px;"><tr><td align="center" style="padding:20px 16px 22px;">'
            '<div style="%s font-size:14px; line-height:1.5; color:#4f5a66;">%s</div>'
            '<div style="%s font-size:34px; font-weight:700; letter-spacing:3px; color:#0d161f; margin:8px 0 6px;">%s</div>'
            '<div style="%s font-size:12px; line-height:1.5; color:#7a8694;">%s</div>'
            '</td></tr></table></td></tr>') % (F_TXT, arriba, F_TIT, codigo, F_TXT, abajo)


PLANTILLA = '''<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "https://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="https://www.w3.org/1999/xhtml" lang="es">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="x-apple-disable-message-reformatting" />
<title>{asunto}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&family=Manrope:wght@500;600;700&display=swap" rel="stylesheet" />
<style type="text/css">
  body, table, td, a {{ -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
  table, td {{ mso-table-lspace:0pt; mso-table-rspace:0pt; }}
  img {{ -ms-interpolation-mode:bicubic; border:0; outline:none; text-decoration:none; }}
  table {{ border-collapse:collapse !important; }}
  body {{ margin:0 !important; padding:0 !important; width:100% !important; }}
  a[x-apple-data-detectors] {{ color:inherit !important; text-decoration:none !important; }}
  @media only screen and (max-width: 480px) {{
    .contenedor {{ width:100% !important; }}
    .pad {{ padding-left:18px !important; padding-right:18px !important; }}
    .h1 {{ font-size:25px !important; }}
    .fecha {{ font-size:24px !important; }}
  }}
</style>
</head>
<body style="margin:0; padding:0; background-color:#f3f4f6;">
<div style="display:none; max-height:0; overflow:hidden; mso-hide:all; font-size:1px; line-height:1px; color:#f3f4f6;">{preheader}</div>
<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%" style="background-color:#f3f4f6;">
<tr><td align="center" style="padding:24px 12px;">
<!--[if (gte mso 9)|(IE)]><table role="presentation" align="center" border="0" cellspacing="0" cellpadding="0" width="600"><tr><td><![endif]-->
<table role="presentation" class="contenedor" border="0" cellpadding="0" cellspacing="0" width="600" style="width:600px; max-width:600px;">

  <tr>
    <td align="center" style="background-color:#0d161f; border-radius:14px 14px 0 0; padding:26px 20px 22px;">
      <img src="{logo}" width="64" height="64" alt="Cenzia" style="display:block; width:64px; height:64px; margin:0 auto 6px;" />
      <div style="{f_tit} font-size:13px; font-weight:700; letter-spacing:4px; color:#ffffff;">CENZIA PRIVÉ</div>
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; padding:34px 40px 6px;">
      <div style="{f_txt} font-size:12px; font-weight:700; letter-spacing:2px; color:#7a8694;">{etiqueta}</div>
      <h1 class="h1" style="margin:8px 0 18px; {f_tit} font-size:28px; line-height:1.2; font-weight:700; color:#0d161f;">{h1}</h1>
      {intro}
    </td>
  </tr>
{cupon}{destacado}{grilla}{grilla2}{lista}
  <tr>
    <td class="pad" style="background-color:#ffffff; padding:14px 40px 22px;">
      <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
          <td align="center" style="background-color:#0d161f; border-radius:12px; padding:22px 20px 24px; {f_txt}">
            <div style="font-size:14px; line-height:1.5; color:#c9d0d7;">{caja_arriba}</div>
            <div class="fecha" style="margin:6px 0 4px; {f_tit} font-size:26px; line-height:1.2; font-weight:700; color:#ffffff;">{caja_fecha}</div>
            <div style="font-size:13px; line-height:1.5; color:#c9d0d7;">{caja_abajo}</div>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; padding:6px 40px 30px;">
      {boton}
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; border-top:1px solid #ececec; padding:22px 40px 26px; border-radius:0 0 14px 14px; {f_txt} font-size:14px; line-height:1.6; color:#4f5a66;">
      ¿Dudas sobre qué fragancia elegir? Escribinos y te ayudamos:
      <br /><a href="{wa}" target="_blank" style="color:#0d161f; font-weight:700; text-decoration:underline;">WhatsApp +54 3402 48-5423</a>
      <p style="margin:16px 0 0;">Felices fiestas,<br /><strong style="color:#0d161f;">Cenzia</strong></p>
    </td>
  </tr>

  <tr>
    <td align="center" style="padding:18px 20px 8px; {f_txt} font-size:11px; line-height:1.6; color:#9aa3ad;">
      Las Esencias Cenzia Privé están inspiradas en perfumes de diseñador y nicho. No son los perfumes originales ni productos oficiales de esas marcas.
      <br /><br /><a href="https://www.cenziadecants.com" target="_blank" style="color:#7a8694; text-decoration:none; font-weight:700;">cenziadecants.com</a>
      &nbsp;&middot;&nbsp; <a href="https://instagram.com/cenziadecants" target="_blank" style="color:#7a8694; text-decoration:none; font-weight:700;">@cenziadecants</a>
      <br />Arroyo Seco, Santa Fe · Envíos a todo el país
      <br />Te escribimos porque compraste en cenziadecants.com.
    </td>
  </tr>

</table>
<!--[if (gte mso 9)|(IE)]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''


def armar(m):
    n = m['n']
    lista = ''
    if m.get('lista'):
        t, txt = m['lista']
        lista = ('<tr><td class="pad" style="background-color:#ffffff; padding:10px 40px 4px;">'
                 '<div style="%s font-size:16px; font-weight:700; color:#0d161f; margin-bottom:6px;">%s</div>'
                 '<div style="%s font-size:14px; line-height:1.65; color:#4f5a66;">%s</div></td></tr>'
                 ) % (F_TIT, t, F_TXT, txt)
    return PLANTILLA.format(
        asunto=m['asunto'], preheader=m['preheader'], logo=LOGO, wa=WA, f_txt=F_TXT, f_tit=F_TIT,
        etiqueta=m['etiqueta'], h1=m['h1'], intro='\n      '.join(P % t for t in m['intro']),
        cupon=cupon(m['cupon']) if m.get('cupon') else '',
        destacado=destacado(m['destacado'], n) if m.get('destacado') else '',
        grilla=grilla(m['grilla_titulo'], m['grilla'], n),
        grilla2=grilla(m['grilla2_titulo'], m['grilla2'], n) if m.get('grilla2') else '',
        lista=lista, caja_arriba=m['caja'][0], caja_fecha=m['caja'][1], caja_abajo=m['caja'][2],
        boton=boton(m['boton'][0], url(m['boton'][1], n)))


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    for nombre, m in MAILS.items():
        with open(os.path.join(SALIDA, nombre + '.html'), 'w', encoding='utf-8') as f:
            f.write(armar(m))
        print('ok', nombre, '|', m['asunto'], '|', m['preheader'])
