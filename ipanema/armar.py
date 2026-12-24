"""Arma estilo.min.css: lo que va en el campo de CSS del borrador Ipanema (tope: 15.000 caracteres).
Ficha de producto y listas de IDs salen de styles/theme-custom-css-full.css; las tarjetas, de tarjetas.css."""
import re, pathlib
aca = pathlib.Path(__file__).parent
limpiar = lambda s: re.sub(r"\s*([{};])\s*", r"\1", " ".join(re.sub(r"/\*.*?\*/", "", s, flags=re.S).split()))
r = limpiar((aca.parent / "styles/theme-custom-css-full.css").read_text("ascii")).replace('"', "'").replace(": ", ":").replace(" !important", "!important").replace(";}", "}")
ficha = r[:r.index(".js-item-product .item{")]
cola = r[r.index(".breadcrumbs{"):]
cola = cola[:cola.index(".js-item-product .js-offer-label{")]
cola += ".js-offer-label[style*='none']{display:none!important}"
def ids(marca):
    regla = next(m for m in re.findall(r"[^{}]+\{[^{}]*\}", r) if marca in m.split("{")[1] and "data-product-id='" in m and ".item-image::after" in m)
    return re.findall(r"data-product-id='(\d+)'", regla)
sel = lambda l: ":is(" + ",".join(f"[data-store$='image-{i}']" for i in l) + ").product-item-image-container::after"
prive = ids("60ML"); sin = ids("display:none")
css = ficha + limpiar((aca / "tarjetas.css").read_text("ascii")).replace(";}", "}") + cola
css += sel(prive) + r"{content:'60 ml Esencia Priv\0000E9'}" + sel(sin) + "{content:none}" + sel(sin).replace("::after", " .product-labels") + "{text-align:left}"
assert len(css) < 15000, len(css)
(aca / "estilo.min.css").write_text(css); print(len(css), len(prive), len(sin))
