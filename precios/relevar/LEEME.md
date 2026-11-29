# Relevar precios de referencia

Scripts que leen las páginas públicas de las tres tiendas de referencia de la lista de perfumes
enteros. Cada uno recibe una carpeta de salida (usar una fuera del repo, vacía y una por tienda:
ahí quedan los HTML bajados) y los términos a buscar. Correr con `python3 -I`.

```
python3 -I precios/relevar/esenzzia_buscar.py <carpeta> "sauvage" "le male" ...
python3 -I precios/relevar/lpsf_buscar.py     <carpeta> "sauvage" "le male" ...
python3 -I precios/relevar/rouge_buscar.py    <carpeta> "sauvage" "le male" ...
python3 -I precios/relevar/fichas.py          <carpeta> <url de ficha> ...   # variantes, stock y medios de pago
```

- **Esenzzia** (Tienda Nube): `/search/?q=`; las variantes y su stock vienen en `data-variants`.
  Descuenta 20% por transferencia y 25% en efectivo en showroom.
- **La Perfumería SF** (WooCommerce con catálogo propio): `/catalogo/?q=`; el SKU dice el formato
  (`LP-P-…-100` frasco de 100 ml, `LP-D-…-005` decant de 5 ml, `-T` tester). Cobra solo por transferencia.
- **Rouge** (VTEX): la página de búsqueda trae los productos en `__STATE__`; hay que bajarla con
  `curl --compressed`. Solo lista las presentaciones con stock.

Lo relevado se carga a mano en `precios/lista_enteros.py`.
