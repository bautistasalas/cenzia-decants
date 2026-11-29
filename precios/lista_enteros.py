# -*- coding: utf-8 -*-
"""Lista de precios de los perfumes enteros (frascos completos) contra tres páginas de referencia.

Costo puesto = US$ de la nota de compra x TC + envío por unidad (así lo pidió Bautista:
"multiplicados por 1.700 más 4.000 o 5.000 pesos" de envío; se toma el valor más alto).

Referencias relevadas el 2026-11-29 en las páginas que pasó Bautista (precios publicados ese día):
  rouge  perfumeriasrouge.com    precio con tarjeta; ese día tenía Black Friday en Sauvage EDP y Elixir
  esz    esenzzia.com.ar         precio con tarjeta; por transferencia descuenta 20% (25% efectivo en showroom)
  lpsf   laperfumeriasf.com.ar   cobra solo por transferencia: el publicado ya es el precio final

Regla del precio sugerido, cuando hay una referencia sellada, del mismo tamaño y con stock:
  cobrando por transferencia, quedar BAJO (4%) abajo de la referencia más barata, sin bajar de PISO (25%)
  de ganancia sobre el costo; precio de lista = ese valor / 0,90 (la tienda descuenta 10% por
  transferencia), redondeado a terminación 4.900 / 9.900.
Los que no tienen esa referencia llevan el precio puesto a mano ("fijo") con el motivo.

Uso:  python3 precios/lista_enteros.py
Es una propuesta: no se cargó ningún precio en la tienda.
"""
TC = 1700          # pesos por dólar
ENVIO = 5000       # envío de la compra, por unidad
DESC_TRANSF = 0.10  # descuento por transferencia de la tienda
DESC_ESZ = 0.20    # descuento por transferencia de Esenzzia
BAJO = 0.04
PISO = 0.25

# esz = (precio publicado, tiene stock). None = esa página no lo vende en frasco.
PERFUMES = [
    dict(nombre="Valentino Uomo Born In Roma Intense 100 ml", unid=7, usd=103.00,
         rouge=419000, esz=(419000, True), lpsf=292000),
    dict(nombre="Dior Sauvage EDP 100 ml", unid=3, usd=113.00,
         rouge=307445, esz=(343615, True), lpsf=248000,
         nota="Rouge de lista $361.700 y La Perfumería SF $282.000: los dos estaban en promoción."),
    dict(nombre="Jean Paul Gaultier Le Male Elixir 125 ml", unid=3, usd=93.00,
         rouge=375550, esz=(356772, True), lpsf=239000,
         nota="La Perfumería SF también lo tiene tester a $198.000."),
    dict(nombre="Jean Paul Gaultier Le Male Le Parfum 125 ml", unid=2, usd=75.00,
         rouge=344800, esz=(327560, True), lpsf=214000),
    dict(nombre="Armani Acqua di Giò Profondo EDP 100 ml", unid=2, usd=75.00,
         rouge=459000, esz=(436050, True), lpsf=246000),
    dict(nombre="Armani Stronger With You Intensely 100 ml", unid=4, usd=77.50,
         rouge=429000, esz=(407550, True), lpsf=228000,
         nota="La Perfumería SF también lo tiene tester a $200.000."),
    dict(nombre="Montale Arabians Tonka 100 ml", unid=6, usd=100.00,
         rouge=None, esz=(479203, False), lpsf=None, fijo=289900,
         nota="Única referencia con stock: un TESTER en La Perfumería SF a $237.000 (lista $255.000). "
              "Precio pensado para frasco sellado; si son testers, $254.900. Falta confirmar el tamaño."),
    dict(nombre="Dior Sauvage Elixir 100 ml", unid=1, usd=170.00,
         rouge=546975, esz=(618900, False), lpsf=None, fijo=459900,
         nota="Solo Rouge tiene stock (lista $643.500). Falta confirmar que sea el de 100 ml: "
              "el de 60 ml está $376.040 en Rouge."),
    dict(nombre="Creed Aventus 100 ml", unid=1, usd=315.00,
         rouge=1045000, esz=(1045000, False), lpsf=None, fijo=849900,
         nota="Solo Rouge tiene stock."),
    dict(nombre="Al Haramain Amber Oud Gold Edition 100 ml", unid=5, usd=36.90,
         rouge=None, esz=(164667, False), lpsf=None, fijo=119900,
         nota="Con stock solo hay 120 ml: La Perfumería SF $126.000, Esenzzia $169.682 ($135.746 por "
              "transferencia). Falta confirmar tamaño y nombre (la nota dice \"marrom\"); si es de 120 ml, $134.900."),
    dict(nombre="Afnan 9PM Night Out 100 ml", unid=2, usd=35.50,
         rouge=None, esz=(185390, True), lpsf=138000),
    dict(nombre="Armaf Club de Nuit Intense Man 105 ml", unid=2, usd=23.00,
         rouge=None, esz=(114162, True), lpsf=84900),
]


def pesos(n):
    return "${:,.0f}".format(n).replace(",", ".")


def redondear(v):
    """Al precio más cercano terminado en 4.900 o 9.900."""
    return round((v - 4900) / 5000) * 5000 + 4900


def calcular(p):
    costo = p["usd"] * TC + ENVIO
    refs = []
    if p.get("lpsf"):
        refs.append(("La Perfumería SF", p["lpsf"]))
    if p.get("esz") and p["esz"][1]:
        refs.append(("Esenzzia por transferencia", p["esz"][0] * (1 - DESC_ESZ)))
    if p.get("rouge"):
        refs.append(("Rouge", p["rouge"]))
    ancla = min(refs, key=lambda r: r[1]) if refs else None
    if "fijo" in p:
        lista = p["fijo"]
    else:
        objetivo = max(ancla[1] * (1 - BAJO), costo * (1 + PISO))
        lista = redondear(objetivo / (1 - DESC_TRANSF))
    transf = lista * (1 - DESC_TRANSF)
    return dict(costo=costo, ancla=ancla, lista=lista, transf=transf,
                gan_lista=lista - costo, gan_transf=transf - costo)


if __name__ == "__main__":
    tot = dict(unid=0, costo=0, lista=0, transf=0)
    print("REFERENCIAS (2026-11-29)")
    for p in PERFUMES:
        esz = "—"
        if p.get("esz"):
            esz = "{} (transf. {}){}".format(pesos(p["esz"][0]), pesos(p["esz"][0] * (1 - DESC_ESZ)),
                                             "" if p["esz"][1] else " SIN STOCK")
        print("  {:<46} Rouge {:<11} Esenzzia {:<40} La Perfumería SF {}".format(
            p["nombre"], pesos(p["rouge"]) if p.get("rouge") else "—", esz,
            pesos(p["lpsf"]) if p.get("lpsf") else "—"))
    print("\nPRECIO SUGERIDO")
    for p in PERFUMES:
        c = calcular(p)
        dif = ""
        if c["ancla"]:
            dif = "{:+.1f}% vs {} ({})".format((c["transf"] / c["ancla"][1] - 1) * 100, c["ancla"][0], pesos(c["ancla"][1]))
        print("  {:<46} costo {:<9} lista {:<9} transf. {:<9} gana {:<9} ({:.0f}%) / transf. {:<9} ({:.0f}%)  {}{}".format(
            p["nombre"], pesos(c["costo"]), pesos(c["lista"]), pesos(c["transf"]),
            pesos(c["gan_lista"]), c["gan_lista"] / c["costo"] * 100,
            pesos(c["gan_transf"]), c["gan_transf"] / c["costo"] * 100,
            dif, "  [fijo]" if "fijo" in p else ""))
        if p.get("nota"):
            print("      nota:", p["nota"])
        tot["unid"] += p["unid"]
        tot["costo"] += c["costo"] * p["unid"]
        tot["lista"] += c["lista"] * p["unid"]
        tot["transf"] += c["transf"] * p["unid"]
    print("\nTOTAL {} unidades | costo {} | todo a precio de lista {} (ganancia {}, {:.0f}%) | todo por transferencia {} (ganancia {}, {:.0f}%)".format(
        tot["unid"], pesos(tot["costo"]), pesos(tot["lista"]), pesos(tot["lista"] - tot["costo"]),
        (tot["lista"] / tot["costo"] - 1) * 100, pesos(tot["transf"]), pesos(tot["transf"] - tot["costo"]),
        (tot["transf"] / tot["costo"] - 1) * 100))
