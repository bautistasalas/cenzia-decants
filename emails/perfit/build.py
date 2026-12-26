# -*- coding: utf-8 -*-
"""Arma los mails de aviso de demora (diciembre 2026) para mandar por Perfit, con el diseño del mail de
confirmación de compra (../confirmacion-compra.html): encabezado navy con el logo, Poppins y Manrope, tarjeta blanca.

    python3 build.py   -> demora-por-empaquetar.html, demora-empaquetados.html y demora-fin-de-ano.html

Los dos primeros se mandaron el martes 8 de diciembre; el de fin de año es para el 27/12.
No usan variables de Perfit (el saludo es "Hola," para todos)."""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
LOGO = ('https://acdn-us.mitiendanube.com/stores/006/474/513/themes/common/'
        'logo-2569880582495896781-1776794253-83d91a75b7d635fe2e86f1fc593cc5901776794253.png')
WA = 'https://wa.me/5493402485423?text=Hola%21%20Tengo%20una%20consulta%20sobre%20mi%20pedido'

MAILS = {
    'demora-por-empaquetar': dict(
        titulo='Tu pedido viene demorado',
        preheader='Te pedimos disculpas: del viernes 11 al martes 15 despachamos todos los pedidos pendientes.',
        etiqueta='AVISO SOBRE TU PEDIDO',
        h1='Perdón por la demora',
        antes=['Te escribimos para pedirte disculpas: tu pedido está tardando más de lo que esperábamos.',
               'Teníamos un pedido pendiente con nuestro proveedor que se atrasó la semana pasada, y con los dos '
               'feriados de esta semana la demora se hizo más larga.'],
        caja_arriba='Ya lo estamos resolviendo. Despachamos todos los pedidos pendientes',
        caja_fecha='Del viernes 11 al martes 15',
        caja_abajo='de diciembre, el tuyo incluido',
        despues=['Cuando salga, te llega un email con el número de seguimiento para que lo sigas en la web del correo.',
                 'Gracias por la paciencia y por confiar en nosotros.'],
    ),
    'demora-empaquetados': dict(
        titulo='Tu pedido sale mañana',
        preheader='Perdón por la demora: tu pedido ya está empaquetado y mañana miércoles lo despachamos.',
        etiqueta='AVISO SOBRE TU PEDIDO',
        h1='Tu pedido sale mañana',
        antes=['Te pedimos disculpas por la demora con tu pedido: con los feriados de esta semana se nos atrasaron '
               'los envíos.',
               'La buena noticia es que ya está empaquetado y listo para salir.'],
        caja_arriba='Lo despachamos',
        caja_fecha='Mañana, miércoles 9',
        caja_abajo='de diciembre',
        despues=['Cuando salga, te llega un email con el número de seguimiento para que lo sigas en la web del correo.',
                 'Gracias por la paciencia y por elegirnos.'],
    ),
    # Domingo 27/12: pedidos pagados del 17 al 23/12 sin despachar (sin empaquetar + empaquetados que Andreani no tomó).
    'demora-fin-de-ano': dict(
        titulo='Perdón por la demora con tu pedido',
        preheader='Entre el lunes 28 y el martes 29 despachamos todos los pedidos pendientes, el tuyo incluido.',
        etiqueta='AVISO SOBRE TU PEDIDO',
        h1='Perdón por la demora',
        antes=['Te escribimos para pedirte disculpas: tu pedido está tardando más de lo que esperabas y queremos '
               'contarte por qué.',
               'Primero, se nos atrasó un pedido mayorista por las fiestas, y eso nos frenó el armado de los envíos. '
               'A eso se sumó que en estos días los correos están trabajando muy lento, y que Andreani no nos estuvo '
               'tomando algunos de los paquetes que ya teníamos listos.'],
        caja_arriba='Despachamos todos los pedidos pendientes',
        caja_fecha='Entre el lunes 28 y el martes 29',
        caja_abajo='de diciembre, el tuyo incluido',
        despues=['Cuando salga, te llega un email con el número de seguimiento para que lo sigas en la web del correo. '
                 'Por las fiestas, la entrega puede demorar unos días más de lo habitual.',
                 'Sabemos que esperabas recibirlo antes y lamentamos no haber llegado a tiempo. Gracias por la '
                 'paciencia y por confiar en nosotros.'],
    ),
}

P = ('<p style="margin:0 0 14px; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:15px; '
     'line-height:1.65; color:#4f5a66;">%s</p>')

PLANTILLA = '''<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "https://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="https://www.w3.org/1999/xhtml" lang="es">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="x-apple-disable-message-reformatting" />
<title>{titulo}</title>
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
    .pad {{ padding-left:22px !important; padding-right:22px !important; }}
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
      <img src="{logo}" width="64" height="64" alt="Cenzia Decants" style="display:block; width:64px; height:64px; margin:0 auto 6px;" />
      <div style="font-family:'Poppins', Arial, Helvetica, sans-serif; font-size:13px; font-weight:700; letter-spacing:4px; color:#ffffff;">CENZIA DECANTS</div>
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; padding:34px 40px 6px;">
      <div style="font-family:'Manrope', Arial, Helvetica, sans-serif; font-size:12px; font-weight:700; letter-spacing:2px; color:#7a8694;">{etiqueta}</div>
      <h1 class="h1" style="margin:8px 0 18px; font-family:'Poppins', Arial, Helvetica, sans-serif; font-size:28px; line-height:1.2; font-weight:700; color:#0d161f;">{h1}</h1>
      <p style="margin:0 0 14px; font-family:'Manrope', Arial, Helvetica, sans-serif; font-size:15px; line-height:1.65; color:#4f5a66;">Hola,</p>
      {antes}
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; padding:8px 40px 22px;">
      <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
        <tr>
          <td align="center" style="background-color:#0d161f; border-radius:12px; padding:22px 20px 24px; font-family:'Manrope', Arial, Helvetica, sans-serif;">
            <div style="font-size:14px; line-height:1.5; color:#c9d0d7;">{caja_arriba}</div>
            <div class="fecha" style="margin:6px 0 4px; font-family:'Poppins', Arial, Helvetica, sans-serif; font-size:28px; line-height:1.2; font-weight:700; color:#ffffff;">{caja_fecha}</div>
            <div style="font-size:14px; line-height:1.5; color:#c9d0d7;">{caja_abajo}</div>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; padding:4px 40px 14px;">
      {despues}
    </td>
  </tr>

  <tr>
    <td class="pad" style="background-color:#ffffff; border-top:1px solid #ececec; padding:24px 40px 30px; border-radius:0 0 14px 14px; font-family:'Manrope', Arial, Helvetica, sans-serif; font-size:14px; line-height:1.6; color:#4f5a66;">
      <div style="font-family:'Poppins', Arial, Helvetica, sans-serif; font-size:16px; font-weight:700; color:#0d161f; margin-bottom:6px;">¿Tenés alguna consulta?</div>
      Respondé este mail o escribinos con tu número de pedido:
      <br /><a href="{wa}" target="_blank" style="color:#0d161f; font-weight:700; text-decoration:underline;">WhatsApp +54 3402 48-5423</a>
      &nbsp;&middot;&nbsp; <a href="mailto:cenziadecants@gmail.com" style="color:#0d161f; font-weight:700; text-decoration:underline;">cenziadecants@gmail.com</a>
      <p style="margin:18px 0 0;">Saludos,<br /><strong style="color:#0d161f;">Cenzia Decants</strong></p>
    </td>
  </tr>

  <tr>
    <td align="center" style="padding:20px 20px 8px; font-family:'Manrope', Arial, Helvetica, sans-serif; font-size:12px; line-height:1.6; color:#9aa3ad;">
      <a href="https://www.cenziadecants.com" target="_blank" style="color:#7a8694; text-decoration:none; font-weight:700;">cenziadecants.com</a>
      &nbsp;&middot;&nbsp; <a href="https://instagram.com/cenziadecants" target="_blank" style="color:#7a8694; text-decoration:none; font-weight:700;">@cenziadecants</a>
      <br />Arroyo Seco, Santa Fe · Envíos a todo el país
      <br />Te escribimos porque tenés un pedido en curso en cenziadecants.com.
    </td>
  </tr>

</table>
<!--[if (gte mso 9)|(IE)]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''

for nombre, m in MAILS.items():
    html = PLANTILLA.format(logo=LOGO, wa=WA, antes='\n      '.join(P % t for t in m['antes']),
                            despues='\n      '.join(P % t for t in m['despues']),
                            **{k: v for k, v in m.items() if k not in ('antes', 'despues')})
    with open(os.path.join(AQUI, nombre + '.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('ok', nombre + '.html')
