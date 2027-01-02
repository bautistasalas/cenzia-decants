# Cenzia Decants — guía de marca

Decants y extractos de perfumes originales. Argentina. Tienda Nube, tema `recife`.
Dominio: cenziadecants.com

Esta guía está armada con datos reales extraídos de la tienda en vivo (CSS del
tema, descripciones existentes, catálogo, API) — no inventados. Las secciones
marcadas **[PENDIENTE]** no se pudieron inferir y las tiene que definir Bautista.

## Identidad

- **Nombre:** Cenzia Decants
- **Rubro:** decants (fraccionados) y extractos de perfumes originales de nicho, diseñador y árabes
- **País / moneda:** Argentina / ARS
- **Dominio:** cenziadecants.com
- **Email de contacto:** cenziadecants@gmail.com
- **WhatsApp:** +54 3402 48-5423
- **Instagram:** [@cenziadecants](https://instagram.com/cenziadecants)
- **Plataforma:** Tienda Nube, tema Recife (`recife`)

**Terminología de cara al cliente (desde 2026-11-16):** la línea de extractos
ya NO se nombra "Extracto" en ningún texto visible al cliente (descripciones,
badges, CTAs, nombres de producto). Se usan dos términos, cada uno en su rol:

- **Cenzia Privé** → nombre de la línea/colección (sustantivo propio, no se
  cuenta ni se pluraliza). Se usa para presentar la línea en general: eyebrows
  de sección, el nombre de los combos ("Combo Seductor - Cenzia Privé"), la
  comparativa ("Cenzia Privé vs. perfume original"), fotos de antes/después.
  Mismo patrón que usan Dior Privé o Armani Privé en la industria real.
- **Esencia Privé** → sustantivo común, contable, para cuando se habla de una
  o varias unidades del producto: el badge ("60ML Esencia Privé"), "una
  Esencia Privé", "4 Esencias Privé de 60ml", preguntas del FAQ.

Presentada como una línea propia de Cenzia de interpretaciones/inspiraciones
de alta concentración, dejando siempre claro que no son productos oficiales
de las marcas en las que se inspiran. "Extracto" se sigue usando solo como
término técnico interno (ID de categoría de Tienda Nube, nombres de
archivo/script, handles de URL) — no como palabra que vea el cliente.

**Qué se afirma de Cenzia Privé (desde 2026-11-16):** son inspiraciones. El
copy dice "inspirada en {perfume}" y "desarrollada para replicar lo más
fielmente posible el aroma"; nunca "original", "igual al original", "mismo
aroma", "mismas esencias" ni "mismos aromatizantes". La aclaración va siempre,
pero discreta (texto chico, no como titular): a Bautista un título grande tipo
"esto no es el original" le baja la venta.

**Despacho (desde 2026-11-20):** la línea ya no está en preventa: llegó el
stock y el despacho demora de 1 a 2 días hábiles, más los 3 a 5 del correo.
Bautista pidió sacar directamente el cartel de preventa de las 33
descripciones. No prometer "stock permanente" salvo que él lo pida.

**Una marca, dos líneas:** Decants Originales (perfume original fraccionado,
5/10 ml) y Cenzia Privé (inspiraciones, 60 ml) no se mezclan en la misma
categoría, anuncio ni pieza. Textos para Instagram y regla de anuncios en
`redes/instagram-y-anuncios.md`; memoria del chatbot en
`chatbot/memoria-ia.txt` (Bautista la pega a mano en el bot).
Notas de la llamada con su mentor de e-commerce (2026-12-16: renovar más
creativos con un banco de crudos, placas de oferta diarias, campañas Bid Cap,
pop-up de mails, ordenar lo fiscal) en `redes/mentoria-2026-12-16.md`.
Las placas de anuncios las hace Gemini (decisión del 2026-12-16), con el brief
"Brief de placas para Gemini — Cenzia" (Claude Docs:
https://claude.ai/artifact/D6xg4AvdVCKxHPSueapNF5; copia en su Google Drive como
Google Doc, id 1AE_SGDeL5a_M5NNzSY7GfN3h2gueVFtJ_sifDqAbKQQ, para dárselo a
Gemini): qué vendemos, nombres,
precios de combos al 16/12, reglas de Meta, cómo adaptar referencias de otros
rubros, 10 placas por día y una memoria de aprendizaje. Si cambian precios o
condiciones, actualizarlo ahí. Guiones, edición y placas van en otros chats;
acá, la lista de crudos (`redes/banco-de-crudos.md`) y las tareas.

## Colores (extraídos del tema en vivo)

| Uso | Color |
|---|---|
| Texto principal / marca (`--main-foreground`) | `#0d161f` (navy casi negro) |
| Fondo (`--main-background`) | `#ffffff` |
| Fondo de imagen de producto | `#f6f7f8` |
| Texto secundario / cuotas | `#7a8694` |
| Precio tachado / gris claro | `#a8b0b8` |
| Bordes / separadores | `#ececec` |

El navy `#0d161f` es el color de marca de facto: se usa en botones, badges,
precios y títulos en todo el sitio. Es el color a usar por defecto para
cualquier elemento nuevo (badges, botones, acentos) salvo que se pida otra cosa.

## Tipografía (extraída del tema en vivo)

- **Títulos (`--heading-font`):** Poppins
- **Texto / cuerpo (`--body-font`):** Manrope
- Tamaño base: 16px

## Tono y estilo de copy (observado en descripciones existentes)

- Directo e informativo, no es florido ni poético.
- Formato típico de descripción de producto: nombre de la fragancia y marca en
  **negrita**, 2–4 oraciones con la familia olfativa y el público (ej. "fragancia
  oriental ambarada intensa para hombre"), pirámide olfativa cuando se conoce
  (notas de salida / corazón / fondo).
- SEO title: `Decant [Nombre] [tamaño] - Perfume Original Intenso para [Hombre/Mujer]`
- SEO description: `Disfrutá Decant [Nombre] [tamaño], fragancia [tipo] con notas de [notas]. ¡Elegí [adjetivo] y [adjetivo] hoy mismo!`
- Español rioplatense ("vos", "elegí", "disfrutá").

**[PENDIENTE]** tagline/eslogan de marca, misión, valores o adjetivos de personalidad
de marca más allá de lo observable en el copy — no hay info suficiente en el
sitio para inferir esto, hay que definirlo con Bautista.

## Catálogo — estructura de categorías

| Categoría | Visibilidad | Uso |
|---|---|---|
| Decants Originales | visible | todo el catálogo activo de decants |
| Árabes / Diseñador / Nicho | visibles | familia olfativa / segmento |
| Masculino / Femenino | visibles | género |
| Unisex | oculta | género |
| Perfumes Enteros | oculta | frascos completos (no decant) |
| Ofertas | oculta | liquidación |
| Combos | visible | bundles de varios decants (hija de Decants Originales; los combos Privé NO van acá) |
| Cenzia Privé | visible | la línea Privé completa. URL `/extracto/` (el handle no se cambió para no romper links) |
| ↳ Combos Cenzia Privé | visible | los 12 combos Privé, con subcategorías Masculino / Femenino. URL `/extracto/combos-extracto/` |
| ↳ Esencias Privé | visible | las 40 individuales (23 + 17 cargadas el 2026-12-13), con subcategorías Masculino / Femenino. URL `/extracto/extractos-individuales/` |
| Extractos de Perfume | oculta, destacada en el home | productos de 60ML Esencia Privé — nombre de categoría interno, el cliente ve "Esencia Privé" (creada 2026-10-31) |

Patrón de nombre de producto:

- Decants: `{Nombre de la fragancia} - {Marca}` (ej. `Le Male Elixir - JPG`,
  `Arabians Tonka - Montale`).
- Esencias Privé: `{Perfume} de {Marca} - Inspiración Cenzia Privé` (ej.
  `Sauvage Elixir de Dior - Inspiración Cenzia Privé`). El nombre del perfume
  va siempre adelante. Sin repetir la marca cuando ya está en el nombre
  (`Bleu de Chanel - ...`, `Bharara King - ...`).
- Combos Privé: `Combo {Nombre} - Cenzia Privé`.
- **Combo Verano** (creado el 2026-12-11, id 387582256): Aventus, Sauvage EDP e
  Y, a $84.900. Aventus todavía no tiene Esencia Privé suelta en la tienda, así
  que sus tarjetas en `combo_notes.py` van escritas a mano y `ventas-prive.py`
  lo cuenta por el nombre. La foto que mandó Bautista decía "EXTRACTO" en la
  pastilla: se cambió por "CENZIA PRIVÉ" antes de subirla.
- **Combo Prestige** (creado el 2026-12-14, id 387934045): Aventus, Baccarat
  Rouge 540, Naxos, Erba Pura, Arabians Tonka y Born In Roma Intense, a
  $124.900 (mismo precio que el Black, para testear dos combos de 6 con Los Más
  Buscados de precio medio). Stock 15 (lo limita Aventus). La foto principal la
  armamos nosotros (`combos-fotos/prestige/`: `grupo.py` compone los frascos y
  el envase individual, `foto.html` los textos con el diseño de sus combos,
  `combos-fotos/render.js` la saca). Sin las 47 reseñas: `"resenas": False` en
  `combo_notes.py`, que `push-combo-descriptions.py` respeta.
- **Combo Femme** desde el 2026-12-11: Donna Born In Roma (la común, frasco
  rosa; **no** la Intense, Bautista lo aclaró) en lugar de My Way (el
  laboratorio no la tiene), en la descripción, el SEO y la galería. Su placa
  (`donna-born-in-roma`, sin producto suelto) usa la foto de la Intense con el
  frasco cambiado por el común (`placas/swap_donna.py`), y el ámbar de esa foto
  quedó aunque no es nota del común. La foto principal es la que mandó él, con
  la pastilla "EXTRACTO" cambiada por "CENZIA PRIVÉ".

- **Le Male Elixir Absolu en lugar de Le Male Elixir (2026-12-17):** la
  proveedora se quedó sin Le Male Elixir (tampoco tiene Y EDP, Naxos ni Flower;
  Born In Roma Intense lo resolvió Bautista por su lado) y tiene 150 Absolu.
  Se reemplazó en los cinco combos que lo llevaban (Black, Bestia, Caballero,
  Seductor, Nocturno): descripción, SEO, placa de galería en el mismo lugar y
  el texto de la foto principal ("LE MALE ELIXIR ABSOLU", en Montserrat 600
  como el resto; el frasco de la foto quedó el de siempre). Originales en
  `combos-fotos/absolu/originales/`. La Esencia nueva es el producto
  389053115, **sin publicar** hasta que Bautista mande la foto principal (su
  frasco al lado de nuestro envase); ya tiene descripción, placa y CSS.
  `ventas-prive.py` abre los pedidos de antes del cambio con Le Male Elixir
  (`ANTES_ABSOLU`) y `pedido_laboratorio.py` tiene una tercera tanda parcial
  con las 150.

- **Absolu cancelado (2026-12-19):** la proveedora consiguió Le Male Elixir
  (145) y Born In Roma Intense (130), y Bautista
  canceló las 150 Absolu. El **Black volvió a Le Male Elixir** (descripción,
  SEO, placa y la lista de la foto de IA; en la foto, `black/frasco_comun.py` cambió
  el frasco dorado por el de Le Male Elixir común → `black/base-comun.png`).
  Caballero, Seductor, Nocturno, Bestia y Signature siguen con el Absolu hasta
  que él rehaga sus fotos ("no cambies todavía"). La tercera tanda de
  `pedido_laboratorio.py` (150 Absolu) ya no corresponde.
  El resto del pedido de 865 (Ombré Leather 110, Arabians Tonka 125, Stronger 100,
  Erba Pura 90, Sauvage 40, Aventus 30, La Bomba 20, Good Girl 15, Donna 10)
  llega "el miércoles" (23/12: el 20/12/2026 es domingo; varias notas de
  diciembre tienen el día de la semana corrido, valen las fechas), todo junto
  con Le Male Elixir y Born In Roma Intense. Sin Y, Naxos ni Flower. Bautista pidió no frenar
  ventas mientras tanto (2026-12-20). Cargarlo como tanda cuando llegue.

- **Mismo día, más tarde:** Bautista decidió sacar Bestia y Nocturno (quedaron
  sin publicar) y dejar Caballero y Seductor con stock 0; el Black se va a
  reemplazar por el **Combo Signature** (id 389065783, creado y publicado el 2026-12-17,
  URL `/productos/combo-signature-cenzia-prive-yf02s/`): 8 fragancias (las 6 del Black + Aventus
  + Sauvage EDP), $169.900 con tachado $280.000, pensado para 6 cuotas sin
  interés de $28.317 (Bautista: "mi costo es muy alto"; pidió que ninguna
  fragancia quede debajo de $19.000). Referencia de la competencia: Aura
  Fragancias vende un combo de 8 a $160.000, pero pauta en TikTok, no en Meta.
  Ya tiene descripción (sin reseñas), SEO, las 8 placas y el CSS ("Ahorrás
  $110.100"). La foto la hizo Bautista con IA (Runway) y la lista "Inspirados en" se la puso
  `combos-fotos/signature/foto.html` sobre `base.webp`; ya es la foto principal.
  Referencia de frascos en
  `combos-fotos/signature/referencia-frascos.jpg`. Cuando se publique, ocultar
  el Black (antes, cambiar sus anuncios).

- **Combos nuevos de hombre (2026-12-17, sin publicar hasta tener foto
  principal, que hace Bautista con IA):** con perfumes que no estaban en ningún
  combo, para que no se parezcan a los de siempre (pedido de él). Fiesta
  389073846 (212 VIP Black, Armani Code EDP, Man In Black; $84.900, stock 7),
  Nicho 389073847 (Baccarat Rouge 540, Althaïr, Tobacco Vanille; $84.900,
  stock 5; el 2026-12-18 pasó a llamarse **Combo Premium** y se publicó), Árabe 389073850 (Liquid Brun, Bharara King, 9PM Night Out, Asad
  Elixir; $99.900, stock 5) e Impacto 389073856 (Sauvage Elixir, The Most
  Wanted Intense, Scandal Pour Homme, Man In Black; $99.900, stock 8; se llama
  así porque "Intenso" ya existe). Man In Black se repite en Fiesta e Impacto
  a propósito ("meté alguno repetido"). Stock del combo limitado por la Esencia
  con menos frascos. Descripción, SEO, CSS y placas listos; faltan las placas de
  212 VIP Black, Baccarat Rouge 540 y Asad Elixir (sin foto de escena). Un combo
  "Fresh" (Bleu de Chanel, Club de Nuit, Odyssey, Eros EDP) se propuso y él lo
  descartó.
  Fiesta y Árabe se publicaron el 2026-12-18 con fotos de IA que mandó él y la
  lista que pone `combos-fotos/{fiesta,arabe}/foto-ia.html` (a tamaño completo).
  En la del Fiesta la IA le grabó "CAROLINA HERRERA" a nuestro envase: se borró
  (`fiesta/base-limpia.png`). Revisar siempre que el envase no lleve marcas.
  Impacto se publicó el mismo día con su foto de IA (`impacto/foto-ia.html`;
  Scandal va como "JPG Scandal Pour Homme" para que entre en un renglón).
  El mismo día Bautista mandó una foto nueva del **Black** hecha con IA, con el
  frasco del Absolu (dorado) y el de Born In Roma Intense: es la principal, con la
  lista que pone `combos-fotos/black/foto-ia.html`; la anterior (con el texto
  corregido a mano) quedó en `combos-fotos/absolu/`.

- **Combo Ganador (2026-12-18, id 389114382, publicado):** Born In Roma
  Intense, Arabians Tonka y Stronger With You Intensely, $84.900. Bautista lo
  pidió junto con el Premium para sus guiones de anuncios (Premium: guiones 1 a
  6; Ganador: 7 a 9). Las fotos principales de los dos las arma
  `combos-fotos/trios.py` (frascos recortados + envase, como el Prestige) y
  `combos-fotos/{premium,ganador}/foto.html` los textos. El mismo día Bautista
  mandó fotos del Ganador y del Premium hechas con IA (`{ganador,premium}/base.webp`):
  son las principales, con la lista "Inspirados en" abajo a la derecha
  (`{ganador,premium}/foto-ia.html`). La del Ganador va achicada al 85% sobre
  blanco (él pidió "expandir la imagen" porque la lista quedaba muy abajo); la
  del Premium a tamaño completo (al 85% "me hizo los perfumes chicos").

- **Combo Top Globales (2026-12-29, id 390967116, publicado ese día):** Born In Roma Intense, Arabians Tonka, Erba Pura, Stronger
  With You Intensely y Le Male Elixir (el común), $114.900, stock 50. El nombre
  lo eligió Bautista. Son los cinco más vendidos y con más stock: es el Black
  sin Ombré Leather, para seguir vendiendo cuando ese se corte; no pautar los
  dos a la vez. Descripción (sin reseñas), SEO, envío gratis y placas ya están.
  La foto principal es la que hizo él (`combos-fotos/top-globales/base.webp`), con
  dos cambios en la lista que hace `foto-ia.html`: "Valentino Born In Roma" sin
  "Intense" (pedido suyo) y "Le Male Elixir" donde decía "Dior Sauvage". Bautista
  pegó el CSS ese mismo día. Falta pasar `ipanema/estilo.min.css` al borrador.

En los productos Privé el campo `brand` es "Cenzia Privé" (no la marca
original) y el título SEO sigue el formato
`Inspirado en {Perfume} de {Marca} | Cenzia Privé 60 ml`.

## Formatos de producto y precios de referencia

- **Decants:** 5ML y 10ML, variantes dentro del mismo producto. Precios
  observados ~$29.000–$66.000 ARS según tamaño y marca.
- **Esencia Privé (ex "Extractos"):** 60ML, una sola variante, el tamaño va
  implícito (no se agrega como variante). Precio fijo definido: **$35.000 ARS**.
- **Combos:** bundles de varios decants, categoría aparte.
- **Combos Cenzia Privé:** escalera por cantidad de fragancias, vigente desde
  2026-11-16: 2→$59.900 · 3→$84.900 · 4→$99.900 · 5→$114.900 · 6→$124.900.
  En la API el precio de venta va en `promotional_price` y el tachado en
  `price` (= cantidad × $35.000). Composición de cada combo en
  `scripts/data/combo_notes.py`. Bautista cambia precios él mismo desde el
  panel: después de un cambio hay que actualizar el "Desde $X c/u" de la
  descripción y el cartel "Ahorrás $X" del CSS, que no se recalculan solos.
- **Perfumes Enteros:** frascos completos de marca, categoría oculta aparte.

## Sistema de badges visuales (CSS, en `styles/original-badge.css`)

Pill oscura (`#0d161f`, texto blanco, mayúsculas, esquina superior derecha de
la imagen) sobre cada producto:

- **"Original"** → default para todo el catálogo salvo excepción explícita.
- **"60ML Esencia Privé"** → productos de la categoría Extractos de Perfume
  (por ID, ver el CSS — el tema no expone la categoría en el HTML de las
  tarjetas). El texto visible dice "Esencia Privé", nunca "Extracto".
- Exclusiones (ej. futuras esencias no originales) se agregan por ID de
  producto en el mismo archivo.
- Los 12 combos Privé no llevan pill (la foto ya dice "Cenzia Privé") y en su
  ficha el chip de descuento se reemplaza por "Ahorrás $X", con el monto
  escrito a mano por ID de producto (tachado − precio promocional).

Mecanismo de despliegue: el editor de temas de Tienda Nube solo tiene campo de
**CSS personalizado** (no JS), así que todo esto se resuelve con CSS puro y hay
que pegarlo manualmente ahí cada vez que cambia (no hay forma de automatizarlo
vía API con el scope actual del token — falta `write_scripts`).

- El archivo que Bautista pega entero es `styles/theme-custom-css-full.css`.
  **Va solo en ASCII** (desde el 2026-12-13): pegado en el panel, las tildes
  salieron como "PRIVÃ©" y el "−10%" como "â^'10%". Cada carácter no ASCII de
  un `content` va como escape de 6 dígitos (`Priv\0000E9`) y, si lo sigue un
  espacio, se agrega otro, porque el CSS se come el primero; los comentarios
  van sin tildes.
  Antes de pasarle una versión nueva, correr
  `python3 scripts/compare-theme-css.py`: baja una página pública, saca el CSS
  personalizado que está en vivo y lo compara regla por regla con el archivo.
  Así se ve si lo que hay en la tienda es otra versión (pasó: el parche del
  menú estaba en el repo y nunca estuvo en vivo) y, después de que él pegue,
  si quedó aplicado. La portada queda en caché un rato: pasarle una URL con `?v=` y
  un número cualquiera. Al 2026-12-29 está pegado todo menos la última regla (la
  que esconde el logo de Mercado Pago, con `:has`): el panel no la guarda. En las
  fichas Privé eso lo resuelve la descripción; en los decants hay que sacarlo de Wigy.
- **Medios de pago (2026-12-10):** Bautista dejó de cobrar con Mercado Pago y
  volvió a Pago Nube. El cuadro "Medios de pago" de las fichas (logos de
  Visa, Mastercard, Amex, Mercado Pago, transferencia, Naranja X, Pago Nube y
  Cabal, más "3 y 6 cuotas sin interés") lo pone la app Wigy en el lugar del
  Nube SDK `after_product_detail_shipping_options`: no está en el HTML ni en
  las descripciones, y se cambia desde la configuración de la app. Los costos
  de `precios/lista_enteros.py` son los de Mercado Pago y ya no corresponden.
  Cuotas sin interés con Pago Nube (Bautista, 2026-12-10): 3 cuotas sin
  mínimo y 6 cuotas desde $160.000 de compra.
  **Pendiente (lo hace Bautista desde su casa, pedido del 2026-12-10):** la
  barra de arriba de la tienda pasa a decir "3 cuotas sin interés · 6 desde
  $160.000"; en Wigy, sacar el logo de Mercado Pago y cambiar el "3 y 6
  cuotas sin interés" por lo mismo. Cuando pregunte, recordárselo.
  El 2026-12-10 le pidió a Tienda Nube por WhatsApp que bajen las tasas de
  Pago Nube, usando como referencia la propuesta de Mercado Pago por
  exclusividad (procesamiento 5,00% a 0 días; cuotas: 2 x 2,00%, 3 x 3,50%,
  6 x 7,20%, 9 x 10,60%, 12 x 13,70%; sin IVA, por 3 meses). Esa propuesta
  era de otra persona: con su propia cuenta de Mercado Pago pagaba 4,07% +
  7,50% en 3 cuotas, más que con Pago Nube. Oferta final de Tienda Nube (mismo
  día): 3 cuotas de 6,20% a 6,00%, el resto igual (2 x 4,40%, 6 x 10,30%,
  9 x 15,30%, 12 x 19,50%); no bonifican el plan ni dan tasas de Escala sin
  cambiar de plan. Plan actual: Impulso. Escala cuesta $250.000 por mes y baja
  0,30 puntos el procesamiento (0,20 a 30 días): no conviene por debajo de
  unos $70-80 millones por mes. Del 20/11 al 10/12, 3 cuotas fue la forma de
  pago más usada desde el mínimo de $160.000 para 6 cuotas (33% de lo
  cobrado); 2 cuotas, 2%.
- **Carteles de pago de la ficha (2026-11-29):** Bautista puso un widget de
  medios de pago con los logos (lo inyecta una app, no está en el HTML ni en
  las descripciones) y pidió sacar los dos carteles que hacía el CSS:
  "🔒 Trabajamos con Pago Nube — pago 100% seguro" y "💳 Visa · Mastercard ·
  American Express · Pago Nube". Ya no están en el archivo; no volver a
  agregarlos. Falta que él pegue el archivo en el panel: hasta entonces se
  siguen viendo en la tienda.

## Descripciones de producto Cenzia Privé

- Plantillas: `product-descriptions/extractos.html` (40 individuales) y
  `product-descriptions/combos.html` (10 combos). Datos por producto en
  `scripts/data/olfactory-notes.py` y `scripts/data/combo_notes.py`.
- **Orden de la ficha desde el 2026-12-26** (pedido de Bautista, con los datos de
  Clarity: solo el 19% llegaba al recorrido olfativo): foto más chica, título y
  estrellas, precio, botón, **recorrido olfativo compacto**, medios de pago y
  aclaración, preguntas, características, comparativa, los bloques de dolor y
  antes/después y, al final de todo, las reseñas (3 a la vista). **Las reseñas van
  siempre abajo**: se subieron ese día y Bautista las hizo bajar ("no pueden estar
  arriba"). El recorrido (`#cz-olf`)
  está arriba de la descripción y un script lo muda debajo del botón; el tamaño de
  la foto, las miniaturas y el título en el celular sale del `<style>` de la misma
  descripción. Anda en Recife y en Ipanema sin pegar nada en el panel. En los
  combos cada tarjeta lleva una nota por escalón y el "Ideal para" de la Esencia
  suelta (`tres_notas` y `ocasion`); los `blurb` ya no se usan.
- **Barra de compra fija (2027-01-02, pedido de Bautista a partir de un informe de
  Clarity):** `product-descriptions/compra.html` se mete en las dos plantillas
  (`{{COMPRA}}`). En celular muestra precio + "Agregar al carrito" mientras el
  botón no está a la vista (no sale sin stock), deja el cartel de cookies en un renglón, sube
  el WhatsApp y el aviso "Fulano compró…" de la app, y pone junto al precio "Son
  inspiraciones propias de Cenzia, no los perfumes originales" con link a la
  pregunta. También quedó escrito en las preguntas 3 cuotas sin interés y 6 desde
  $160.000. El informe proponía subir las reseñas: no, van abajo. Línea de base
  para comparar: del 26/12 al 1/1, 4,9% de las visitas agregó al carrito y 55
  pedidos pagados sobre 4.991 visitas (1,1%).
- Generadores: `scripts/push-olfactory-notes.py` y
  `scripts/push-combo-descriptions.py`. Pisan la descripción entera, así que
  **siempre correr primero con `--diff`**, que compara contra la tienda sin
  subir nada. Con uno o más IDs de producto al final procesan solo esos
  (sirve para subir un cambio puntual sin reescribir el resto). Al 2026-11-20
  las 33 descripciones publicadas salen idénticas del repo; si el diff muestra algo que no viene de un cambio propio, alguien
  editó en la tienda y hay que traer ese cambio a la plantilla antes de subir.
- Bautista u otra sesión a veces editan una descripción directamente en la
  tienda: la tienda manda. El 2026-11-16 una re-subida desde el repo le pisó
  en 7 combos el cartel de preventa que él había actualizado ahí (ese cartel
  ya no existe: se sacó el 2026-11-20, cuando llegó el stock).
- Las 47 reseñas del final se dejan como están (decisión de Bautista,
  2026-11-16). Vienen en la plantilla desde el 2026-10-31 y el formulario
  "Escribir una reseña" no guarda nada, así que no describirlas como reseñas
  verificadas ni llevar el "4.8 (47 reseñas)" a productos nuevos por
  iniciativa propia. Dos de esas reseñas mencionan la demora "por la
  preventa"; al sacar el cartel no se tocaron.

- **Esencias nuevas del 2026-12-13** (stock de las cajas, fotos que mandó
  Bautista: su frasco de marca al lado de nuestro envase individual): Aventus,
  Man In Black, Eros Eau de Parfum, Liquid Brun, Odyssey Mandarin Sky, The Most
  Wanted Intense, 212 VIP Black, 9PM Night Out, Naxos, Baccarat Rouge 540,
  Fame, 212 VIP Rosé, L'Interdit, Libre, Asad Elixir, Armani Code Eau de
  Parfum y Donna Born In Roma (la común), a $35.000 ("cargándolas con el
  precio regular en 35k"). En `olfactory-notes.py` llevan `"resenas": False`:
  `push-olfactory-notes.py` les saca el bloque de las 47 reseñas, y en el CSS
  tampoco tienen el "4.8 (47 reseñas)". Las notas son las de las placas de sus
  decants; las de 212 VIP Black, Baccarat Rouge 540 (la foto es el Extrait:
  notas del Extrait) y L'Interdit (EDP 2018), de la pirámide publicada.
  Las notas de Asad Elixir son las que publica Lattafa (Scento, Notino).
- **Donna Born In Roma:** a Bautista le llegó la común, no la Intense ("me
  llegó el donna no el intense", 2026-12-13). La caja 8 decía Intense y se
  corrigió en `etiquetas/cajas/build.py` (la etiqueta impresa sigue diciendo
  Intense). La Esencia "Donna Born In Roma Intense" (379371165) sigue
  publicada aunque no figura en ningún pedido al laboratorio.

## Stock y reposición de Cenzia Privé

- Lo que Bautista encargó de las Esencias Privé está en
  `scripts/data/pedido_laboratorio.py`: la lista que pasó el 2026-12-05
  ("todos estos son los que yo pedí"), 667 frascos de 21 fragancias. No
  incluye Donna Born In Roma Intense ni Club de Nuit Intense Man. Si encarga
  otra tanda, se suma ahí como una tanda nueva. El 2026-12-13 se sumó la
  segunda: la lista final de 1.145 frascos que se armó con él (la que llegó en
  las cajas del 10/12). Con las dos, al 13/12 no falta stock para ningún pedido
  pagado. My Way (8 del primer pedido) no llegó nunca: va en 0, y My Way y el
  Combo Ella están sin stock en la tienda. Club de Nuit Intense Man no estaba en
  el primer pedido: sus 25 llegaron en el segundo (los 2 vendidos antes salieron
  de otro lado).
- **Conteo físico del 2026-12-26** (`scripts/data/conteo.py`): lo que Bautista contó
  en el depósito (461) más el tercer pedido (1.240) = 1.701 frascos. Desde ahí
  salen los "Quedan" de `ventas-prive.py`; manda sobre la cuenta teórica. Ese día
  faltaba 1 Y para lo ya vendido (Y y Combo Verano sacados de stock a pedido de
  él). Limitan: Ombré Leather (41 libres, el Black), Baccarat Rouge 540 (8, el
  Prestige) y Le Male Elixir Absolu (1, el Signature). Stronger With You
  Intensely no estaba en el conteo del depósito, solo en el pedido nuevo.
- `python3 scripts/ventas-prive.py` compara lo encargado con lo vendido
  (pedidos pagados desde el 2026-11-04, combos abiertos en sus fragancias, con
  la composición vieja de Caballero e Intenso para los pedidos de antes del
  16/11) y sugiere cuánto pedir para un mes, en dos ritmos.
- Al 2026-12-05: 539 frascos vendidos. Preventa (4 al 19/11) 167; del 20 al
  24/11, 9; Black Friday y extensión (25/11 al 4/12) 363. Las 6 fragancias del
  Combo Black (Arabians Tonka, Born In Roma Intense, Stronger With You
  Intensely, Erba Pura, Le Male Elixir y Ombré Leather) son el 86% de lo
  vendido. Faltaban 56 frascos para empaquetar pedidos ya pagados (Ombré
  Leather 20, Erba Pura 19, Born In Roma Intense 7, Arabians Tonka 5, Le Male
  Elixir 5). Las femeninas casi no se venden (24 de 81 encargadas).
- Ombré Leather figura con 32 despachados y 30 encargados: tenía alguno más
  de otro lado (a confirmar con Bautista).

## Placas de galería (una por perfume)

- Carpeta `placas/`: `placas.json` (textos por perfume), `card.html` (diseño,
  2000 x 2000), `render.js` (genera `out/{slug}-final.png`), `scenes/` (foto
  de cada perfume rodeado de sus materias primas), `src/` (frasco de marca
  recortado, referencia para generar la foto), `add_scene.py` (suma una foto
  nueva) y `FUENTES.md` (origen de cada imagen y cómo se bajan del Canva de
  Bautista en tamaño completo).
- Hay placa con foto final para cada Esencia Privé salvo 212 VIP Black,
  Baccarat Rouge 540, L'Interdit y Asad Elixir (cargadas el 2026-12-13 sin
  foto de escena).
  Aprobó el diseño sobre la de Born In Roma Intense ("tenés que hacerlas
  así", 2026-11-20).
- **Formato que pide Bautista para toda foto de la tienda: 1:1 y fondo blanco
  puro** ("las fotos tienen que estar en 1:1 y fondo full white",
  2026-11-20). La placa es 2000 x 2000 con fondo `#fff` y la foto del perfume
  también va sobre blanco (`scene_bg: "white"`), sin recuadro gris. Las 14
  primeras se habían hecho con fondo gris claro y se rehicieron sobre blanco
  ese mismo día con su OK.
- La foto muestra solo el perfume de marca con sus materias primas: el frasco
  Cenzia Privé no aparece (pedido de Bautista, 2026-11-16). El encabezado va
  chico: lo que tiene que destacar es la información.
- El texto lo pone siempre `card.html`; nunca se le pide a un generador de
  imágenes (la prueba en Runway salió con errores de tipeo en casi todo).
- A Bautista no le sirven bocetos ni vistas previas borrosas: mostrarle la
  placa terminada.
- Las notas de cada placa son las de la descripción del producto. La de Born
  In Roma Intense era la única distinta: la descripción tenía notas que no
  son de ese perfume (jengibre, sales minerales, nuez moscada) y se corrigió
  el 2026-11-20, con el OK de Bautista, en el producto y en los 6 combos que
  lo incluyen (vainilla bourbon, lavandín, vetiver ahumado).
- Subida a la tienda: `scripts/upload-placas.py` (sin argumentos muestra el
  plan; con `--subir` sube lo que falte). El 2026-11-20 se subieron las 63:
  en cada combo, después de la foto principal, la placa de cada perfume que
  trae, en el orden de su descripción (40 fotos), y en cada Esencia Privé
  individual la suya como segunda foto (23). Si se rehace una placa hay que
  borrar la foto vieja de cada producto antes de volver a correrlo: el script
  reconoce las que ya están por el nombre `placa-{slug}` y no las reemplaza.
- La página pública tarda unos minutos en mostrar una foto recién subida (la
  API ya la devuelve, pero el HTML de la tienda sale de caché).

## Placas de los Decants Originales

- Bautista pidió la misma placa para los decants individuales ("seguí con los
  demás perfumes que tenemos en el catálogo individuales", 2026-11-20, y lo
  repitió el 2026-11-24 para los que faltaban). Son **105 decants
  publicados**: los 66 que tenían stock y los 39 sin stock. Datos en
  `placas/decants.json`, mismo `card.html` (variante `linea: "decant"`: dice
  "Decant de…", pill "Original" y "Decant original · 5 y 10 ml"). Se generan
  con `cd placas && node render.js [slug] final --datos decants.json` y salen
  como `out/decant-{slug}-final.png`.
- No se les hizo placa a los 6 decants duplicados que están sin publicar ni a
  los 11 "Perfumes Enteros" (categoría oculta): no se pidió.
- En cada decant la placa nueva **reemplaza a la vieja placa de "acordes
  principales"** y queda en su mismo lugar de la galería. Antes de borrar nada
  se guardó una copia de las 105: `placas/respaldo-acordes/{id}.{ext}` y
  `placas/acordes-respaldo.json` (qué foto era y en qué posición).
- `scripts/upload-placas-decants.py`: sin argumentos muestra el plan; con
  `--subir [ids]` sube la placa, borra solo la foto anotada en el respaldo y
  la deja en la misma posición; `--restaurar <id>` vuelve a subir la placa de
  acordes guardada. Saltea las que todavía no tienen foto (`scene`).
- Al 2026-11-25: las **66 con stock están subidas** y de las 39 sin stock van
  **26** (5 que reusan foto y 21 con foto nueva). Las otras 13 ya tienen la
  foto generada en el Canva de Bautista (identificadores en
  `placas/FUENTES.md`) y solo falta bajarlas: eso necesita sus dos permisos de
  Canva, que el 2026-11-25 rechazó porque estaba atendiendo a un cliente. No
  volver a pedirlos hasta que él avise. Canva deja generar más o menos una
  foto cada 8 minutos y de a una.
- **Spicebomb Extreme** es la única sin materias primas: el generador de Canva
  rechazó la foto (frasco con forma de granada) y no se insistió cambiando el
  texto. Su placa lleva la foto real del frasco sobre blanco.
- 18 decants reusan la foto de su Esencia Privé; para los otros se generó una
  foto nueva en su Canva (detalle, identificadores y cómo destrabar los
  permisos de Canva en `placas/FUENTES.md`).
- **Las notas de las placas nuevas salen de la pirámide publicada** (marca,
  Fragrantica, Parfumo), no de la descripción del producto, porque varias
  descripciones de decants tienen notas que no son de ese perfume: Chocolate
  Dubai, Aqua Dubai, His Confession, Le Male Elixir Absolu, Eros EDT, Sauvage
  EDP, Stronger With You Intensely, Y, The Most Wanted Parfum, Uomo Born In
  Roma Extradose, Divine Le Parfum, Acqua di Giò Profondo Parfum, Vulcan Feu y
  Yara. Las descripciones no se tocaron: se le avisó a Bautista y decide él.
- Fotos principales de la tienda que no coinciden con el nombre del producto
  (no se cambió nada; falta que Bautista diga cuál vende):
  - "Roses Musk – Montale" muestra el frasco de **Intense** Roses Musk
    (extrait), y por eso también la placa.
  - "Sauvage" Eau de Toilette muestra un frasco que dice "Eau de Parfum". En
    la placa se borró ese renglón de la etiqueta y las notas son las del EDT.
  - "Radio Vintage – Lattafa": el frasco dice "Vintage Radio". La placa usa el
    nombre de la tienda.
- Versiones que se eligieron cuando el perfume tiene más de una: The One for
  Men, la del frasco oscuro (EDP 2015); Dior Homme Parfum, la de 2025 (frasco
  con la parte de arriba negra), que es la de la foto de la tienda.

## Banners del carrusel de la portada

- Medidas de los que están cargados en la tienda (2026-11-24): computadora
  1920 x 736; celular en 4:3 (se entregan en 1920 x 1440). Son dos carruseles
  separados y Bautista los carga a mano desde el panel: la API no llega al
  diseño del tema.
- Carpeta `banners/`: `base.css` (lo común: pastilla de promoción, título,
  fila de ventajas con íconos, los dos formatos), un HTML por banner y
  `render.js`, que saca los PNG a `out/` (no se versiona). Uso:
  `cd banners && node render.js unico-4x3/banner.html prive-4x3/banner.html`.
  En el HTML, `?f=celular` arma la versión de celular y `?promo=0` saca el
  aviso del 4x3 (`node render.js ... --sin-promo`), para cuando termine la
  promoción. `?ext=<fechas>` (`node render.js ... --extension "Del lunes 30
  al jueves 3"`) cambia el renglón "Llevás 4, pagás 3" por dos: "Extendemos
  el Black Friday" y las fechas; salen como `{carpeta}-extension-{formato}.png`.
- **Extensión de Black Friday (pedido de Bautista, 2026-11-30):** los cuatro
  banners con "Extendemos el Black Friday · Del lunes 30 al jueves 3" al lado
  de la pastilla del 4x3 (en el de decants para celular va debajo). Ya no
  corresponden: el 2026-12-04 se reemplazaron por los banners sin promoción
  (ver abajo).
- `unico-4x3/` (pedido de Bautista, 2026-11-24): el banner "Único en el país"
  que ya estaba en la tienda, rehecho con la tipografía y el color de la marca
  y con el aviso "4x3 en toda la web". El frasco es el de ese mismo banner
  (`assets/decant-negro-inclinado.png`, recortado de la versión de celular).
  Dos cambios de texto propios, avisados: "Resistencia de caídas" pasó a
  "Resistente a caídas" y se sumó "Llevás 4, pagás 3" al lado del 4x3.
- `prive-4x3/` (mismo día: "uno para los extractos, mostrando nuestro envase
  y 2-3 perfumes de diseñador"): título "Cenzia Privé", bajada con la frase
  ya aprobada para redes ("Esencias de 60 ml inspiradas en tus perfumes
  favoritos"), cuatro ventajas tomadas de la descripción de producto (8 a 10
  horas, alta concentración, desarrolladas en laboratorio, más de 20
  fragancias) y la aclaración en chico. La foto la arma `prive-4x3/grupo.py`:
  nuestro envase adelante y, de `placas/src/`, Sauvage EDP, Stronger With You
  Intensely y Born In Roma Intense (los tres están en la línea).
- **Nuestro envase tiene dos versiones en las fotos de la tienda:** el de los
  combos (vidrio con el isotipo y líquido) y el de las Esencias individuales
  (transparente, con tapa blanca). En el banner va el de los combos:
  `assets/envase-prive.png`, con transparencia, recortado de la foto del
  Combo Intenso (sirve para otras piezas).
- Este banner reemplaza al viejo del carrusel de celular ("Extractos Cenzia ·
  La Fórmula Más Fiel del País"), que dice "Extractos", "Misma esencia que el
  original" y "no imitación": desde el 2026-11-16 no se usan. Falta que
  Bautista lo cambie en el panel.
- **Banners sin promoción (pedido de Bautista, 2026-12-04: "ya terminó la
  oferta de Black Friday... podés hacer lo que ya estaba y mejorarlo, o crear
  uno nuevo"):** `decants/banner.html` y `prive/banner.html`
  (`node render.js decants/banner.html prive/banner.html` → `out/decants-*.png`
  y `out/prive-*.png`). Sobre los anteriores suman una etiqueta arriba, una
  bajada y un botón dibujado ("Ver decants" / "Ver Cenzia Privé"); el link de
  cada slide lo pone Bautista en el panel (`/decants-originales/` y
  `/extracto/`). Sin precios a propósito: él los cambia desde el panel y el
  banner queda viejo (el de "Extractos Cenzia" siguió cargado semanas).
- La foto del de decants la arma `decants/grupo.py` → `assets/decants-grupo.png`:
  los dos decants Premium Black (5 y 10 ml, recortados de la segunda foto de
  cualquier decant de la tienda → `assets/decant-premium-5ml.png` y
  `decant-premium-10ml.png`) adelante de Erba Pura, Le Male Elixir y Good Girl
  (los tres tienen decant en la tienda).
- "Único en el país" habla del envase Premium Black: la etiqueta de arriba dice
  "Decant Premium Black" y no "Decants originales", porque juntas se leerían
  como "los únicos decants originales del país". Las atomizaciones salen de esa
  misma foto de la tienda (120 el de 5 ml, 240 el de 10 ml): "Hasta 240
  atomizaciones" reemplaza al "120 atomizaciones" del banner viejo.
- Carrusel en vivo al 2026-12-04, antes de cargar los nuevos: computadora =
  Privé con extensión, Único con extensión y la foto de la caja de cartón
  ("10%OFF transferencia · 3 cuotas sin interés · Envío gratis +$100.000");
  celular = los mismos más el viejo "Extractos Cenzia". El de la caja dice 3
  cuotas y la barra de arriba de la tienda dice 6.
- **Banner de verano (2027-01-02, en curso):** Bautista pidió uno de enero "más o
  menos como el que está" (Cenzia Privé, que él había puesto navideño). La foto
  la pasa por Gemini él (no hay conector): se le dio de referencia
  `verano/referencia-gemini.jpg`, que arma `verano/grupo.py` con los frascos
  reales. Después el texto lo pone el HTML, como en los otros. Ese día los
  banners del carrusel no tenían link y en celular seguía "Extractos Cenzia".

## Tema nuevo: Ipanema (borrador, sin publicar)

- Tema 14927958, "Copia de Recife en Ipanema". Bautista pidió pasar la web a
  Ipanema y dejarla en borrador (2026-12-23); **lo publica él**. Vista previa:
  `https://www.cenziadecants.com/?theme_installation_id=14927958`. Se edita con
  el conector de Tienda Nube de Cenzia (el otro conector es de otra tienda,
  Andiva: no tocarla).
- Rediseño del 2026-12-24, con twohip.store y ticaclub.com.ar de referencia
  ("hacé algo parecido... siguiendo nuestro branding"): header blanco flotante,
  barra de avisos navy, tarjetas con la foto 1:1 sobre gris (lo pidió el
  mismo día) y las etiquetas debajo de la foto (no pueden taparla: también lo
  pidió), accesos debajo del
  banner, fotos fijas al bajar en computadora y barra "Agregar al carrito" fija
  en el celular.
- **Banners: los que él tiene cargados en la tienda** (pedido suyo del mismo
  día), no los que se armaron en `ipanema/hero-*.jpg`, que quedaron sin usar.
  No se pasó el viejo de celular "Extractos Cenzia · La Fórmula Más Fiel".
- El estilo sale de `ipanema/`: `tarjetas.css` + `armar.py` →
  `estilo.min.css`, que va en el CSS del tema (tope: 15.000 caracteres).
  `barra.html` es la barra de compra (bloque de código de la ficha). Los IDs de
  productos salen de `styles/theme-custom-css-full.css`: al sumar un producto,
  agregarlo ahí, correr `armar.py` y volver a cargarlo; los "Ahorrás $X" y las
  reseñas están en otro bloque de código de la ficha. `probar.js` muestra el
  estilo sobre la vista previa sin subir nada.
- El header usa el isotipo negro desde el CSS: si cambia el logo en el panel,
  en este tema no se ve hasta cambiarlo ahí.
- El CSS de Recife mostraba "-0% OFF" en las fichas de decants (forzaba un chip
  que el tema oculta). Corregido en el archivo el 2026-12-24; falta que Bautista
  lo pegue en el panel.

## Mails automáticos de Tienda Nube

- Carpeta `emails/`: `confirmacion-compra.html` y `confirmacion-compra.txt`,
  el mail "Gracias por tu compra" rehecho con la marca (pedido de Bautista,
  2026-12-05: el que venía por defecto no explicaba qué le llega al cliente ni
  cómo seguir el pedido). Se pegan a mano en el panel: Configuración →
  Mensajes automatizados → ese mail → Configurar e-mail → Editar código (el
  HTML y también la versión en texto plano).
- Usa solo las variables que ya traía la plantilla original de Tienda Nube; no
  inventar otras (la lista de las disponibles está en ese mismo panel). El
  bloque "Qué te va a llegar" muestra solo lo que corresponde a cada pedido:
  decants por la variante (5ML/10ML), Cenzia Privé por el nombre ("Cenzia
  Privé").
- **"Qué sigue" es igual para todos los pedidos** (pedido de Bautista,
  2026-12-05: "uno general para los dos"): el mismo texto para decants y
  Cenzia Privé y para cualquier medio de pago. Despacho en 1 a 2 días hábiles
  desde que se confirma el pago, más 3 a 5 del correo. El pago va en dos
  renglones: con tarjeta o Pago Nube se confirma en el momento de la compra
  (decía "tarjeta, Mercado Pago o Pago Nube" hasta el 2026-12-10, cuando
  Bautista dejó de cobrar con Mercado Pago); con transferencia, "en general en pocas horas". El texto de
  Tienda Nube decía "hasta 72 hs hábiles" y Bautista lo pidió sacar: el
  cliente que ya pagó con tarjeta no tiene que leer que el pago está
  pendiente. Lo respaldan los pedidos del 1/11 al 5/12: las 153 compras
  pagadas con tarjeta, Mercado Pago o Pago Nube quedaron confirmadas en el
  momento, y de 42 transferencias confirmadas, 28 lo fueron en menos de una
  hora, 37 en menos de 6 y 2 tardaron más de un día.
- **La vista previa del panel usa Nunjucks, no Twig.** El 2026-12-05, al pegar
  el .txt, dio "Template Error: (unknown path) [Line 6, Column 30] expected
  block end in set statement", que es un error de Nunjucks: venía de un
  `a ? b : c`, que Nunjucks no entiende (el HTML tenía lo mismo). La
  plantilla original de Tienda Nube está escrita en Twig, así que las dos
  tienen que andar en los dos motores: nada de `? :`; antes de buscar con
  `in` adentro de un texto, fijarse que el texto exista (en Nunjucks, `in`
  sobre un valor vacío corta con error); y en el .txt ningún renglón termina
  con una etiqueta sin `-%}`, porque Twig se come el salto de línea que sigue
  a una etiqueta y Nunjucks no. Con `-%}` se van también los renglones en
  blanco que vienen después: el de cada bloque va al final del bloque.
- `cd emails && npm install && node probar.js` prueba las dos plantillas con
  twig.js, con Nunjucks tal cual y con Nunjucks con `trimBlocks` y
  `lstripBlocks` (no se sabe cómo lo tiene configurado Tienda Nube), con los
  tres pedidos inventados de `ejemplos.json` más uno vacío y uno mínimo, como
  los que puede usar la vista previa. Exige que el .txt salga idéntico en los
  tres motores y el .html con el mismo texto visible, y saca capturas a
  `out/`.
- El logo del encabezado es la URL del logo del tema: si cambia el logo, hay
  que cambiarla.
- `emails/perfit/` (2026-12-08): dos avisos de demora con el mismo diseño, para
  mandar por Perfit el martes 8 a las 10. A los pedidos pagados sin
  empaquetar: proveedor atrasado + dos feriados, despacho "del viernes 11 al
  martes 15". A los empaquetados sin despachar: "mañana, miércoles 9". Los arma
  `build.py`. La API pública de Perfit no crea ni programa campañas (solo
  listas y contactos): las listas salen de la API de la tienda (pedidos
  `status=open`, `payment_status=paid`, `shipping_status` `unpacked` o
  `unshipped`, email y primer nombre) y no se versionan.

- `emails/perfit/demora-fin-de-ano.html` (2026-12-26, también de `build.py`): aviso
  a los 102 pedidos pagados del 17 al 23/12 sin despachar (pedido mayorista
  atrasado, correos lentos y Andreani que no tomaba paquetes); promete despacho
  entre el lunes 28 y el martes 29/12. La lista de clientes no se versiona.

- `emails/perfit/fiestas.py` (2026-12-14): campaña de las fiestas para todos los
  clientes, solo Cenzia Privé. Tres mails: novedades + Combo Prestige (lunes
  15/12), regalos de fin de año con combos para él y para ella (jueves 18/12) y
  vacaciones con el Combo Verano (sábado 27/12), a las 10 h. Solo el 1 se subió
  a Perfit (el 2 y el 3 no están cargados ni programados: los sube Bautista). Asuntos, preheaders
  y horarios en `fiestas/PARA-PERFIT.md`. Fotos y links salen de la tienda al
  14/12 (algunas son .webp: no se ven en Outlook de escritorio). El mail 1 trajo
  un solo pedido por su link (sin pagar), así que el 2 se rehízo el 16/12 con el
  cupón **NAVIDAD10** (id 80710530, creado por API con el OK de Bautista): 10% en
  la categoría Cenzia Privé (combos incluidos), del 18/12 00:00 al 24/12 23:59,
  sin combinarse con otros cupones, sin mínimo. Se suma al 10% por
  transferencia (~19% en total).

## Lista de precios de perfumes enteros (propuesta, sin cargar)

- Bautista compró 38 frascos (12 perfumes, US$ 3.335,50) y pidió una lista de
  precios (2026-11-29): costo = US$ de la nota × 1.700 + $5.000 de envío por
  unidad, más un margen, teniendo en cuenta páginas de referencia.
- **Las referencias son dos: esenzzia.com.ar y laperfumeriasf.com.ar.** Había
  pasado también perfumeriasrouge.com y ese mismo día pidió sacarla ("Mejor
  sacá a rouge, utiliza los precios de las otras"): no usar Rouge.
- `precios/lista_enteros.py` tiene los costos, lo relevado en las dos páginas
  ese día y la regla; imprime la lista. `precios/relevar/` tiene los scripts
  con los que se leyeron las páginas (ver su `LEEME.md`).
- Cómo cobra cada referencia, porque cambia qué precio se compara: Esenzzia
  descuenta 20% por transferencia (25% efectivo en showroom); La Perfumería SF
  cobra solo por transferencia, así que su precio publicado ya es el final y
  es siempre la más barata. La tienda de Bautista descuenta 10% por
  transferencia.
- **Regla vigente (2026-12-01).** Bautista pidió primero "tirate más a los
  precios de Esenzzia y a que podemos venderlos a 6 cuotas" y, al ver esa
  lista, "las ganancias en general son muy bajas, necesito que sean mayores.
  Si no ofrezcamos mejor hasta 3 cuotas". Quedó así: la referencia es
  Esenzzia, tenga o no stock; por transferencia, el mismo precio que Esenzzia;
  precio de lista = eso / 0,90, terminado en 4.900 o 9.900 (~11% abajo de la
  lista de Esenzzia); hasta 3 cuotas sin interés, las mismas que da Esenzzia.
  La ganancia que se mira es la que queda después del costo de las 3 cuotas
  (11,57%). Es el techo: más arriba queda más caro que Esenzzia por
  transferencia, y se le dijo. La Perfumería SF queda solo como dato (por
  transferencia Bautista queda entre 6% y 43% arriba de ellos).
- A Bautista le importa la ganancia en pesos por frasco, no el porcentaje. El
  Sauvage EDP es el que menos deja porque lo compró caro (US$ 113): se le
  marcó que ese frasco rinde mucho más fraccionado en decants.
- Versiones anteriores, guardadas en el archivo como `antes` y `antes6`:
  2026-11-29, 4% abajo de la más barata con stock (casi siempre La Perfumería
  SF); 2026-12-01, 4% abajo de Esenzzia cobrando en 6 cuotas.
- **Costos de Mercado Pago de su cuenta** (capturas que mandó el 2026-11-29,
  Checkout, "tasas especiales"): cobro 4,07% con crédito, débito o dinero en
  cuenta, a 10 días; por ofrecer cuotas sin interés se suma 5,60% (2 cuotas),
  7,50% (3) u 11,80% (6); no hay cuotas sin interés con American Express. No
  incluyen IVA ni retenciones, y no se sabe si Bautista es monotributista (el
  IVA sería costo) o responsable inscripto. Están cargados en
  `precios/lista_enteros.py`. Sobre el precio de lista: 1 pago deja 6,6% más
  que la transferencia, 3 cuotas 1,7% menos y 6 cuotas 6,5% menos (10,2% menos
  con IVA). O sea: el 10% entre lista y transferencia no cubre las 6 cuotas;
  cubre justo hasta 2 (9,67%). El script también imprime el precio por forma
  de pago para que quede lo mismo que por transferencia (pedido del
  2026-12-01): 3 cuotas es la lista + ~$5.000 y 6 cuotas la lista + ~7%.
- Es una propuesta: no se cargó ningún precio en la tienda. Falta que Bautista
  confirme tamaños (Sauvage Elixir, Arabians Tonka, Amber Oud "marrom"), si
  los Arabians Tonka son sellados o testers, y que apruebe la lista.
- En la tienda hay 11 "Perfumes Enteros" sin publicar con precios de junio,
  que hoy quedan arriba de La Perfumería SF. La promoción 4x3 aplica a todo el
  catálogo: no publicar frascos enteros mientras esté activa sin avisarle.

## Fotografía de producto

Estilo de imagen principal establecido en este proyecto (ver
`scripts/original-badge.js` / conversación): fondo blanco de estudio puro,
el frasco original de marca y el decant/extracto flotando juntos, una sola
luz suave (superior izquierda), sombra de contacto realista, sin props
agregados. Flujo de trabajo: recorte en Canva → composición → Runway para
resolver luz/sombra/realismo final.

## Etiquetas térmicas (stickers para los paquetes)

- Impresora Xprinter XP-470B con rollo de etiquetas de 100 x 150 mm ("10 x 15
  cm"), 203 dpi, blanco y negro. Bautista había pedido "30 x 40 cm": la medida
  real salió de la foto del rollo que mandó.
- Carpeta `etiquetas/`: cada pieza es un HTML en milímetros que arma su
  `build.py`. `render.js` saca el PNG y otro a 203 dpi (para ver cómo lo recibe
  la impresora y avisar si un texto se sale), `print.js` el PDF de 100 x 150
  que se le manda. `out/` no se versiona.
- Para que imprima bien: solo negro pleno y blanco (sin grises ni degradés),
  líneas de 0,35 mm o más, texto de 8 pt o más y nada de letra chica en blanco
  sobre negro.
- En los stickers la marca firma **"Cenzia Fragancias"** (logo CENZIA /
  FRAGANCIAS y "— Bautista, Cenzia Fragancias"), pedido de Bautista del
  2026-11-22. El sitio, el dominio y el Instagram siguen como Cenzia Decants.
- Piezas hechas: `gracias-preventa/` (eligió el estilo A, dos stickers por
  etiqueta), `gracias-compra/` (el mismo diseño con mensaje general, para
  cualquier compra) y `logos/` (hoja de 4 logos para recortar).
- `cajas/` (2026-12-10): etiquetas para las cajas de stock de Cenzia Privé
  del depósito. Cada etiqueta de 10 x 15 se parte en tres (10 x 5 cm, pedido de
  Bautista: la de a dos era muy alta): un tercio por caja,
  con "CAJA n" y la lista de perfumes con su marca. Las cajas se cargan en
  `ETIQUETAS` de `cajas/build.py` (tres por etiqueta); salen `etiqueta-{n}.html`.
- Los dos stickers de gracias imprimen el cupón `5OFFVIRTUAL` (5% en la
  próxima compra). Al 2026-11-22 no existía; al 2026-12-10 ya está creado
  (lo creó Bautista): 5%, sin vencimiento, sin mínimo, sin límite por
  cliente, se combina con otros descuentos y no incluye el envío. Usado 1 vez.

## Integraciones técnicas

- **API Tienda Nube:** REST v1, autenticación vía Network secret del entorno
  (header `Authentication: bearer <token>`, host `api.tiendanube.com`, scopes
  actuales NO incluyen `write_scripts` — para instalar scripts hay que pegar
  código manualmente en el panel).
- Ver `README.md` para cómo probar la conexión.
- **Renombrar un producto por API le cambia la URL:** un `PUT` que manda solo
  `name` regenera el `handle`, y la URL anterior pasa a dar 404 (pasó el
  2026-11-16 con los 7 combos Cenzia Privé; hubo que restaurar los handles).
  Al renombrar, mandar siempre el `handle` actual en el mismo `PUT` y verificar
  después que la URL de antes sigue cargando. Tener el mismo cuidado con las
  categorías, que también arman las URLs del menú.
- **Renombrar una categoría por API le borra la categoría padre** si el `PUT`
  no la incluye (queda en la raíz y cambia el menú). Mandar siempre `name` +
  `handle` + `parent`.
- Un `PUT` de `categories` en un producto funciona, pero la respuesta devuelve
  las categorías viejas: verificar con un `GET` aparte.
- La API corta con 429 después de unas 25 escrituras seguidas: pausar ~1 s
  entre `PUT` o reintentar.
- **El menú de la tienda no es el árbol de categorías.** Se arma aparte en el
  panel (Tienda online → Menús) y la API solo deja leerlo:
  `GET /navigations` responde (no está documentado), pero `POST`, `PUT` y
  `PATCH` dan 404, así que cualquier cambio de pestañas lo hace Bautista a
  mano. Un link de tipo categoría con `data.id` "0" es "Todas": despliega
  todas las categorías raíz adentro de esa pestaña (así estaba "Decants" el
  2026-11-16, y por eso mostraba Cenzia Privé adentro aunque en el árbol las
  dos líneas son raíz). Bautista ya lo armó bien desde el panel: al
  2026-11-29 el menú es Inicio · Cenzia Privé · Decants Original · Nuestro
  WhatsApp. El parche de CSS que lo resolvía a la vista ("MENÚ: las dos líneas
  como pestañas principales") nunca estuvo pegado en la tienda y se sacó del
  archivo ese día; si hiciera falta de nuevo, está en el historial de git.
- **Ver la tienda en vivo desde el entorno cloud:** usar
  `https://www.cenziadecants.com` (con `www`). El dominio sin `www` falla en el
  handshake TLS desde el sandbox.
