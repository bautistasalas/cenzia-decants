# Campaña de las fiestas 2026 — instrucciones para armar los envíos en Perfit

Tres campañas (al 16/12 solo la 1 está enviada; la 2 y la 3 están para cargar), a la lista de **todos los clientes** de la tienda (la que se sincroniza desde Tienda Nube).
Cada una lleva el HTML de esta carpeta tal cual (editor de código / "pegar HTML"). No cambiar textos ni precios.
Perfit agrega solo el link para darse de baja: dejarlo.

| # | Archivo | Envío | Asunto | Preheader (texto de vista previa) |
|---|---|---|---|---|
| 1 | 1-novedades.html | Lunes 15/12, 10:00 (hora Argentina) | Llegaron 17 fragancias nuevas a Cenzia Privé | Aventus, Baccarat Rouge 540, Naxos y 14 más. Pedí antes del martes 16 para tenerlo en las fiestas. |
| 2 | 2-regalos.html | Jueves 18/12, 10:00 | Tu regalo de Navidad: 10% OFF hasta el 24 | Con el código NAVIDAD10 tenés 10% en toda la línea Cenzia Privé, combos incluidos. Válido hasta el 24/12. |
| 3 | 3-vacaciones.html | Sábado 27/12, 10:00 | Tu perfume para las vacaciones | Fragancias frescas en frascos de 60 ml que entran en el equipaje de mano. |

- Remitente: Cenzia (cenziadecants@gmail.com, o el remitente verificado que ya use la cuenta).
- Los links ya llevan `utm_campaign=fiestas-2026-1`, `-2` y `-3` para medir cada envío.
- Antes de programar, mandar una prueba a la casilla de Bautista y revisar que se vean las fotos.

## Segunda tanda: un mail cada 1 o 2 días (armada el 20/12)

Sale de `fin-de-ano.py`. Cupón solo en el 4 y el 5 (NAVIDAD10, que ya existe y vence el 24/12 a las 23:59).
El resto promociona el 10% OFF por transferencia y las 3 cuotas sin interés. El 3 (vacaciones) se rehízo con
ese recuadro y sale el 27/12.

| Envío (10:00) | Archivo | Asunto | Preheader |
|---|---|---|---|
| Domingo 20/12, 19:00 | 10-mas-vendidos.html | Los 3 combos más vendidos de la semana | El Black, Los Más Buscados y el Prestige. 10% OFF por transferencia y 3 cuotas sin interés. |
| Martes 22/12 | 4-quedan-3-dias.html | Quedan 3 días de tu 10% OFF | Tu código NAVIDAD10 vence el jueves 24. Combos de 3 a 8 Esencias Privé con envío gratis. |
| Jueves 24/12 | 5-ultimo-dia.html | Último día: tu 10% OFF vence hoy | NAVIDAD10 vale hasta hoy a las 23:59 en toda la línea Cenzia Privé. |
| Sábado 26/12 | 6-combos-nuevos.html | ¿No te regalaron perfume? Regalátelo vos | Cinco combos nuevos de Cenzia Privé, desde $84.900 con envío gratis. |
| Domingo 27/12 | 3-vacaciones.html | Tu perfume para las vacaciones | Fragancias frescas en frascos de 60 ml que entran en el equipaje de mano. 10% OFF por transferencia. |
| Martes 29/12 | 7-descuento-por-cantidad.html | Cuantas más llevás, menos pagás cada una | Hasta 38% OFF eligiendo tus Esencias Privé una por una. Sin código: se aplica solo en el carrito. |
| Jueves 31/12 | 8-ano-nuevo.html | Arrancá el año con tu fragancia nueva | Combos de Cenzia Privé para salir esta noche y todo el verano. 10% OFF por transferencia. |
| Sábado 2/1 | 9-para-descubrir.html | Las fragancias que todavía no probaste | Joyas de Cenzia Privé que vale la pena conocer. 10% OFF por transferencia y 3 cuotas sin interés. |

- **El 7 necesita el descuento progresivo cargado en el panel** (Descuentos → Promociones → descuento
  progresivo por cantidad: 2 = 10%, 3 = 15%, 4 = 22%, 5 = 31%, 6 o más = 38%, solo Esencias sueltas). Si no
  está activo el 29, no mandarlo.
- Excluir a los clientes con pedido pagado sin despachar (la lista se arma desde la tienda el día del envío).
- Links con `utm_campaign=fiestas-2026-4` a `-9`.

Ojo con los días de la semana: el 20/12/2026 es domingo (en la primera tabla de este archivo los días están corridos; valen las fechas).
