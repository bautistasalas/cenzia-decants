# -*- coding: utf-8 -*-
"""Mails de fin de año (pedido de Bautista, 2026-12-20: "hagamos más para mandar cada 1-2 días"), con el mismo
diseño que la campaña de las fiestas (usa las funciones de fiestas.py).

    python3 fin-de-ano.py   -> fiestas/4-...html a fiestas/9-...html y fiestas/3-vacaciones.html

Envíos a las 10 h: dom 20/12 (el 10, a la tarde), mar 22/12, jue 24/12, sáb 26/12, dom 27/12 (el 3), mar 29/12, jue 31/12, sáb 2/1.
Cupón solo en el 4 y el 5 (NAVIDAD10, que ya existe); el resto promociona el 10% OFF por
transferencia y las 3 cuotas sin interés (pedido de Bautista: "que no tengan todos el descuento").
Solo Cenzia Privé. Fotos, links y precios de la tienda al 2026-12-20: si cambian, cambiarlos acá.
"""
import os
import re

import importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('fiestas', os.path.join(AQUI, 'fiestas.py'))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)

F.PROD.update({
    'black': ('Combo Black', '/productos/combo-black/',
              'combo-black-cenzia-prive-83af442d26d24cec3c17976577637532-1024-1024.jpg', '$210.000', '$124.900'),
    'iconico': ('Combo Icónico', '/productos/combo-iconico-prive/',
                'combo-iconico-cenzia-prive-62ab61d01c74a4106917948064678718-1024-1024.webp', '$140.000', '$99.900'),
    'signature': ('Combo Signature', '/productos/combo-signature/',
                  'combo-signature-cenzia-prive-2227bb610a0100555a17975482462992-1024-1024.jpg', '$280.000', '$169.900'),
    'buscados': ('Combo Los Más Buscados', '/productos/combo-los-mas-buscados-extracto/',
                 'combo-los-mas-buscados-cenzia-prive-34c5692be6fb7c921317948064626356-1024-1024.webp', '$175.000', '$114.900'),
    'ganador': ('Combo Ganador', '/productos/combo-ganador-cenzia-prive/',
                'combo-ganador-cenzia-prive-2494a7af579c13e96317975657057809-1024-1024.jpg', '$105.000', '$84.900'),
    'impacto': ('Combo Impacto', '/productos/combo-impacto-prive/',
                'combo-impacto-cenzia-prive-346c986020c0d2f89217975673968684-1024-1024.jpg', '$140.000', '$99.900'),
    'premium': ('Combo Premium', '/productos/combo-premium-cenzia-prive/',
                'combo-premium-cenzia-prive-9d879a5acd961ed66c17975658079125-1024-1024.jpg', '$105.000', '$84.900'),
    'fiesta': ('Combo Fiesta', '/productos/combo-fiesta-cenzia-prive-1mb31/',
               'combo-fiesta-cenzia-prive-3fabc8ec024372f27b17975669545358-1024-1024.jpg', '$105.000', '$84.900'),
    'arabe': ('Combo Árabe', '/productos/combo-arabe-cenzia-prive-108fu/',
              'combo-arabe-cenzia-prive-0e549e546b2b2dbbb117975669591408-1024-1024.jpg', '$140.000', '$99.900'),
    'tonka': ('Inspirada en Arabians Tonka', '/productos/arabians-tonka-montale-vzst1/',
              'arabians-tonka-a04b68c61afa64aa3c17934618488137-1024-1024.webp', '', '$35.000'),
    'bir': ('Inspirada en Born In Roma Intense', '/productos/born-in-roma-intense-valentino-187k6/',
            'nano-banana-2-using-_scene-as-the-base-keep-the-white-seamless-background_-the-decant-bottle_-its-e049cc505d97aed33b17934625297718-1024-1024.png',
            '', '$35.000'),
    'swy': ('Inspirada en Stronger With You Intensely', '/productos/stronger-with-you-intensely-emporio-armani-1q0bg/',
            'stronger-with-you-intensely-ea70eaebc9cf0df77417939336567599-1024-1024.webp', '', '$35.000'),
    'selixir': ('Inspirada en Sauvage Elixir', '/productos/sauvage-elixir-dior-148bn/',
                'sauvage-elixir-f1018c014da588774a17944277657690-1024-1024.webp', '', '$35.000'),
    'bleu': ('Inspirada en Bleu de Chanel', '/productos/bleu-de-chanel-chanel-17ctb/',
             'bleu-de-chanel-ed8aac6324500ab87517944277666455-1024-1024.webp', '', '$35.000'),
    'scandal': ('Inspirada en Scandal Pour Homme', '/productos/scandal-pour-homme-jpg-1porr/',
                'scandal-ceb63a8d86d857c84b17944271254225-1024-1024.webp', '', '$35.000'),
    'vidabella': ('Inspirada en La Vida Es Bella', '/productos/la-vida-es-bella-lancome-upouz/',
                  'la-vida-es-bella-62420ffa9093e47e1d17944271262810-1024-1024.webp', '', '$35.000'),
    'bharara': ('Inspirada en Bharara King', '/productos/bharara-king-bharara-amdwl/',
                'bharara-king-a012574e969bc51ce717944271245276-1024-1024.webp', '', '$35.000'),
    'cdn': ('Inspirada en Club de Nuit Intense', '/productos/club-de-nuit-intense-man-armaf-11vht/',
            'club-de-nuit-intense-man-b4b9da6902db4c004a17939336592370-1024-1024.webp', '', '$35.000'),
})

NAVIDAD = ('NAVIDAD10', '10% OFF en toda la línea Cenzia Privé, combos incluidos',
           'Válido hasta el jueves 24/12 a las 23:59. Ingresalo al finalizar la compra.')
PAGO = ('10% OFF', 'Pagando por transferencia',
        'O en hasta 3 cuotas sin interés con tarjeta (6 desde $160.000). Envío gratis en todos los combos.')
ENVIO = ('Pagá como prefieras', '10% OFF por transferencia',
         'O hasta 3 cuotas sin interés con tarjeta. Envío gratis en todos los combos.')

MAILS = {
    '10-mas-vendidos': dict(
        n=10, fecha='Domingo 20/12, 19:00',
        asunto='Los 3 combos más vendidos de la semana',
        preheader='El Black, Los Más Buscados y el Prestige. 10% OFF por transferencia y 3 cuotas sin interés.',
        etiqueta='LO MÁS ELEGIDO',
        h1='Los 3 combos más vendidos de la semana',
        cupon=PAGO,
        intro=['Esta semana tres combos de Cenzia Privé se llevaron más de la mitad de los pedidos. Si todavía no '
               'elegiste el tuyo, empezá por los que más se están llevando.'],
        destacado=('black', 'EL N.º 1', 'Seis Esencias de 60 ml inspiradas en Born In Roma Intense, Erba Pura, '
                   'Stronger With You Intensely, Ombré Leather, Arabians Tonka y Le Male Elixir. Cada una te queda '
                   '$20.800 en lugar de $35.000: te ahorrás $85.100 frente a comprarlas sueltas.'),
        grilla_titulo='El 2.º y el 3.º', grilla=['buscados', 'prestige'],
        grilla2_titulo='Y los nuevos que más se llevaron', grilla2=['ganador', 'impacto'],
        caja=ENVIO, boton=('Ver todos los combos', '/extracto/combos-extracto/'),
    ),
    '4-quedan-3-dias': dict(
        n=4, fecha='Martes 22/12, 10:00',
        asunto='Quedan 3 días de tu 10% OFF',
        preheader='Tu código NAVIDAD10 vence el jueves 24. Combos de 3 a 8 Esencias Privé con envío gratis.',
        etiqueta='QUEDAN 3 DÍAS',
        h1='Tu 10% OFF vence el jueves',
        cupon=NAVIDAD,
        intro=['Con un combo pagás mucho menos que comprando cada Esencia suelta: en el Combo Black te llevás 6 por $124.900, $20.800 cada una, y te ahorrás $85.100.',
               'Todavía estás a tiempo de usar tu código de Navidad en cualquier Esencia o combo de Cenzia Privé. '
               'Estos son los que más se están llevando estos días.'],
        grilla_titulo='Para él', grilla=['black', 'prestige'],
        grilla2_titulo='Para ella', grilla2=['femme', 'iconico'],
        caja=ENVIO, boton=('Ver todos los combos', '/extracto/combos-extracto/'),
    ),
    '5-ultimo-dia': dict(
        n=5, fecha='Jueves 24/12, 10:00',
        asunto='Último día: tu 10% OFF vence hoy',
        preheader='NAVIDAD10 vale hasta hoy a las 23:59 en toda la línea Cenzia Privé.',
        etiqueta='ÚLTIMO DÍA',
        h1='Tu código vence hoy a las 23:59',
        cupon=NAVIDAD,
        intro=['Es la última oportunidad de usar NAVIDAD10. Mañana los combos vuelven a su precio de siempre.'],
        grilla_titulo='Los más elegidos', grilla=['black', 'signature', 'buscados', 'prestige'],
        caja=('NAVIDAD10', 'Vence hoy a las 23:59', 'Se suma al 10% OFF por transferencia.'),
        boton=('Usar mi 10% OFF', '/extracto/combos-extracto/'),
    ),
    '6-combos-nuevos': dict(
        n=6, fecha='Sábado 26/12, 10:00',
        asunto='¿No te regalaron perfume? Regalátelo vos',
        preheader='Cinco combos nuevos de Cenzia Privé, desde $84.900 con envío gratis.',
        etiqueta='NUEVOS COMBOS',
        h1='¿No te regalaron perfume? Regalátelo vos',
        intro=['Sumamos cinco combos nuevos de Cenzia Privé, con fragancias que no estaban en ningún otro. '
               'Tres o cuatro Esencias de 60 ml, una para cada ocasión.'],
        destacado=('ganador', 'EL MÁS ELEGIDO DE LOS NUEVOS', 'Tres de las fragancias que más se venden: inspiradas '
                   'en Born In Roma Intense, Arabians Tonka y Stronger With You Intensely. Tres Esencias de 60 ml, '
                   'a $28.300 cada una.'),
        grilla_titulo='Los otros nuevos', grilla=['impacto', 'premium', 'fiesta', 'arabe'],
        caja=ENVIO, boton=('Ver todos los combos', '/extracto/combos-extracto/'),
    ),
    '7-descuento-por-cantidad': dict(
        n=7, fecha='Martes 29/12, 10:00',
        asunto='Cuantas más llevás, menos pagás cada una',
        preheader='Hasta 38% OFF eligiendo tus Esencias Privé una por una. Sin código: se aplica solo en el carrito.',
        etiqueta='DESCUENTO POR CANTIDAD',
        h1='Cuantas más llevás, menos pagás',
        cupon=PAGO,
        intro=['¿Ninguno de los combos es justo lo que buscás? Elegí tus Esencias Privé una por una, entre casi 40 '
               'fragancias para él y para ella. Desde la segunda, el descuento se aplica solo en el carrito.'],
        lista=('Así queda cada Esencia de 60 ml', '<table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%" style="margin:6px 0 4px;"><tr><td style="padding:8px 10px; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:12px; font-weight:700; letter-spacing:1px; color:#7a8694; border-bottom:2px solid #0d161f;">LLEVÁS</td><td style="padding:8px 10px; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:12px; font-weight:700; letter-spacing:1px; color:#7a8694; border-bottom:2px solid #0d161f;">DESCUENTO</td><td style="padding:8px 10px; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:12px; font-weight:700; letter-spacing:1px; color:#7a8694; border-bottom:2px solid #0d161f; text-align:right;">CADA UNA</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">1</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">—</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$35.000</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">2</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">10% OFF</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$31.500</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">3</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">15% OFF</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$29.750</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">4</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">22% OFF</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$27.300</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">5</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">31% OFF</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$24.150</td></tr><tr><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f;">6 o más</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; font-weight:700;">38% OFF</td><td style="padding:9px 10px; border-bottom:1px solid #ececec; font-family:\'Manrope\', Arial, Helvetica, sans-serif; font-size:14px; color:#0d161f; text-align:right;">$21.700</td></tr></table>'
               + '<div style="font-size:12px; color:#7a8694; margin-top:6px;">Y pagando por transferencia, 10% OFF más.</div>'),
        lista_arriba=True,
        grilla_titulo='Las más elegidas', grilla=['tonka', 'bir', 'erba', 'swy'],
        caja=('Llevando dos o más', 'Envío gratis desde $100.000', '10% OFF por transferencia o hasta 3 cuotas sin interés.'),
        boton=('Elegir mis fragancias', '/extracto/extractos-individuales/'),
    ),
    '8-ano-nuevo': dict(
        n=8, fecha='Jueves 31/12, 10:00',
        asunto='Arrancá el año con tu fragancia nueva',
        preheader='Combos de Cenzia Privé para salir esta noche y todo el verano. 10% OFF por transferencia.',
        etiqueta='AÑO NUEVO',
        h1='Arrancá el año con tu fragancia nueva',
        cupon=PAGO,
        intro=['Para las noches de verano que vienen, armamos combos con fragancias intensas y de salida, '
               'inspiradas en los perfumes que más se usan en las fiestas.',
               'En combo cada Esencia te sale mucho menos que suelta: en el Black, $20.800 en lugar de $35.000.'],
        destacado=('fiesta', 'PARA SALIR', 'Inspiradas en 212 VIP Black, Armani Code y Man In Black. Tres Esencias '
                   'de 60 ml, a $28.300 cada una.'),
        grilla_titulo='Más combos para la noche', grilla=['arabe', 'impacto', 'black', 'signature'],
        caja=ENVIO, boton=('Ver todos los combos', '/extracto/combos-extracto/'),
        firma='¡Feliz año nuevo!',
    ),
    '9-para-descubrir': dict(
        n=9, fecha='Sábado 2/1, 10:00',
        asunto='Las fragancias que todavía no probaste',
        preheader='Joyas de Cenzia Privé que vale la pena conocer. 10% OFF por transferencia y 3 cuotas sin interés.',
        etiqueta='PARA DESCUBRIR',
        h1='Las que todavía no probaste',
        cupon=PAGO,
        intro=['Más allá de las que todos conocen, en Cenzia Privé hay fragancias que vale la pena descubrir. '
               'Estas son algunas de nuestras favoritas.'],
        grilla_titulo='Para él', grilla=['selixir', 'bleu', 'scandal', 'bharara'],
        grilla2_titulo='Para ella', grilla2=['vidabella', 'cdn'],
        caja=ENVIO,
        boton=('Ver todas las Esencias', '/extracto/extractos-individuales/'),
        firma='¡Feliz 2027!',
    ),
}
# Club de Nuit es masculino: no va en "Para ella"
MAILS['9-para-descubrir']['grilla'] = ['selixir', 'bleu', 'scandal', 'bharara', 'cdn', 'mandarin']
MAILS['9-para-descubrir']['grilla2'] = ['vidabella', 'libre']

# el 3 (vacaciones) ya estaba hecho: se le suma el recuadro de pago y sale el 27/12
V = dict(F.MAILS['3-vacaciones'])
V.update(fecha='Domingo 27/12, 10:00', cupon=PAGO,
         preheader='Fragancias frescas en frascos de 60 ml que entran en el equipaje de mano. 10% OFF por transferencia.')
MAILS['3-vacaciones'] = V


def armar(m):
    orig = F.PLANTILLA
    if m.get('lista_arriba'):
        F.PLANTILLA = orig.replace('{grilla}{grilla2}{lista}', '{lista}{grilla}{grilla2}')
    html = F.armar(m)
    F.PLANTILLA = orig
    if m.get('firma'):
        html = html.replace('Felices fiestas,<br />', m['firma'] + '<br />')
    return html


if __name__ == '__main__':
    for nombre, m in sorted(MAILS.items(), key=lambda kv: {3: 6.5, 10: 0}.get(kv[1]['n'], kv[1]['n'])):
        with open(os.path.join(F.SALIDA, nombre + '.html'), 'w', encoding='utf-8') as f:
            f.write(armar(m))
        print('|', m['fecha'], '|', nombre + '.html', '|', m['asunto'], '|', m['preheader'], '|')
