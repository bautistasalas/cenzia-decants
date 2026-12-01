# -*- coding: utf-8 -*-
"""Lista de precios de los perfumes enteros (frascos completos) contra dos páginas de referencia.

Costo puesto = US$ de la nota de compra x TC + envío por unidad (así lo pidió Bautista:
"multiplicados por 1.700 más 4.000 o 5.000 pesos" de envío; se toma el valor más alto).

Referencias relevadas el 2026-11-29 (precios publicados ese día):
  esz    esenzzia.com.ar         precio con tarjeta; por transferencia descuenta 20% (25% efectivo en showroom)
  lpsf   laperfumeriasf.com.ar   cobra solo por transferencia: el publicado ya es el precio final
Rouge (perfumeriasrouge.com) estaba en la primera versión y Bautista pidió sacarla ese mismo día
("Mejor sacá a rouge, utiliza los precios de las otras"): no se usa.

Regla del precio sugerido:
  1) Si hay una referencia sellada, del mismo tamaño y con stock: cobrando por transferencia, quedar
     BAJO (4%) abajo de la más barata, sin bajar de PISO (25%) de ganancia sobre el costo.
  2) Si solo lo publica Esenzzia (hoy sin stock): quedar, por transferencia, a la misma distancia de
     Esenzzia que queda en promedio en los perfumes del punto 1 que tienen las dos páginas; mismo piso.
  Precio de lista = ese valor / 0,90 (la tienda descuenta 10% por transferencia), terminado en 4.900 / 9.900.
  3) Los que no entran en ninguno de los dos llevan el precio puesto a mano ("fijo") con el motivo.

Uso:  python3 precios/lista_enteros.py
Es una propuesta: no se cargó ningún precio en la tienda.
"""
import math

TC = 1700           # pesos por dólar
ENVIO = 5000        # envío de la compra, por unidad
DESC_TRANSF = 0.10  # descuento por transferencia de la tienda
DESC_ESZ = 0.20     # descuento por transferencia de Esenzzia
BAJO = 0.04
PISO = 0.25

# Costos de Mercado Pago (Checkout) de la cuenta de Bautista, según sus capturas del 2026-11-29
# ("tasas especiales", acreditación a 10 días). Se cobran sobre lo que paga el cliente.
MP_COBRO = 0.0407                               # crédito, débito y dinero en cuenta
MP_CUOTAS = {2: 0.0560, 3: 0.0750, 6: 0.1180}   # cuotas sin interés: se suma al cobro
IVA = 0.21                                      # esos porcentajes no incluyen IVA ni retenciones

# esz = (precio publicado, tiene stock). lpsf = precio publicado del frasco sellado, o None si no lo vende.
PERFUMES = [
    dict(nombre="Valentino Uomo Born In Roma Intense 100 ml", unid=7, usd=103.00,
         esz=(419000, True), lpsf=292000),
    dict(nombre="Dior Sauvage EDP 100 ml", unid=3, usd=113.00,
         esz=(343615, True), lpsf=248000,
         nota="La Perfumería SF lo tenía en promoción (lista $282.000). Acá manda el piso de ganancia."),
    dict(nombre="Jean Paul Gaultier Le Male Elixir 125 ml", unid=3, usd=93.00,
         esz=(356772, True), lpsf=239000,
         nota="La Perfumería SF también lo tiene tester a $198.000."),
    dict(nombre="Jean Paul Gaultier Le Male Le Parfum 125 ml", unid=2, usd=75.00,
         esz=(327560, True), lpsf=214000),
    dict(nombre="Armani Acqua di Giò Profondo EDP 100 ml", unid=2, usd=75.00,
         esz=(436050, True), lpsf=246000),
    dict(nombre="Armani Stronger With You Intensely 100 ml", unid=4, usd=77.50,
         esz=(407550, True), lpsf=228000,
         nota="La Perfumería SF también lo tiene tester a $200.000."),
    dict(nombre="Montale Arabians Tonka 100 ml", unid=6, usd=100.00,
         esz=(479203, False), lpsf=None, fijo=289900,
         nota="Única referencia con stock: un TESTER en La Perfumería SF a $237.000 (lista $255.000). "
              "Precio pensado para frasco sellado, 10% arriba del tester; si son testers, $254.900. "
              "Falta confirmar el tamaño."),
    dict(nombre="Dior Sauvage Elixir 100 ml", unid=1, usd=170.00,
         esz=(618900, False), lpsf=None,
         nota="La Perfumería SF solo tiene decant. Falta confirmar que sea el de 100 ml: "
              "el de 60 ml está $442.400 en Esenzzia ($353.920 por transferencia), sin stock."),
    dict(nombre="Creed Aventus 100 ml", unid=1, usd=315.00,
         esz=(1045000, False), lpsf=None,
         nota="La Perfumería SF solo tiene decant. Acá manda el piso de ganancia."),
    dict(nombre="Al Haramain Amber Oud Gold Edition 100 ml", unid=5, usd=36.90,
         esz=(164667, False), lpsf=None, fijo=119900,
         nota="Con stock solo hay 120 ml: La Perfumería SF $126.000, Esenzzia $169.682 ($135.746 por "
              "transferencia). Falta confirmar tamaño y nombre (la nota dice \"marrom\"); si es de 120 ml, $134.900."),
    dict(nombre="Afnan 9PM Night Out 100 ml", unid=2, usd=35.50,
         esz=(185390, True), lpsf=138000),
    dict(nombre="Armaf Club de Nuit Intense Man 105 ml", unid=2, usd=23.00,
         esz=(114162, True), lpsf=84900),
]


def pesos(n):
    return "${:,.0f}".format(n).replace(",", ".")


def redondear(v):
    """Al precio más cercano terminado en 4.900 o 9.900."""
    return round((v - 4900) / 5000) * 5000 + 4900


def redondear_arriba(v):
    """Al primer precio terminado en 4.900 o 9.900 que no quede por debajo (para no romper el piso)."""
    return math.ceil((v - 4900) / 5000) * 5000 + 4900


def esz_transf(p):
    return p["esz"][0] * (1 - DESC_ESZ)


def precio_lista(objetivo_transf, costo):
    """Precio de lista para cobrar `objetivo_transf` por transferencia, respetando el piso de ganancia."""
    piso = costo * (1 + PISO)
    if objetivo_transf <= piso:
        return redondear_arriba(piso / (1 - DESC_TRANSF)), True
    return redondear(objetivo_transf / (1 - DESC_TRANSF)), False


def costo_mp(cuotas=1, con_iva=False):
    """Parte de la venta que se queda Mercado Pago según las cuotas sin interés que elija el cliente."""
    c = MP_COBRO + (MP_CUOTAS[cuotas] if cuotas > 1 else 0)
    return c * (1 + IVA) if con_iva else c


def calcular_todos():
    res = {}
    # 1) con referencia sellada y con stock
    for p in PERFUMES:
        costo = p["usd"] * TC + ENVIO
        if "fijo" in p or not p.get("lpsf"):
            continue
        refs = [("La Perfumería SF", p["lpsf"])]
        if p["esz"][1]:
            refs.append(("Esenzzia por transferencia", esz_transf(p)))
        ancla = min(refs, key=lambda r: r[1])
        lista, piso = precio_lista(ancla[1] * (1 - BAJO), costo)
        res[p["nombre"]] = dict(costo=costo, lista=lista, ancla=ancla, piso=piso, regla="la más barata con stock")
    # distancia media a Esenzzia (por transferencia) en los que tienen las dos páginas
    dist = [res[p["nombre"]]["lista"] * (1 - DESC_TRANSF) / esz_transf(p) for p in PERFUMES if p["nombre"] in res]
    media = sum(dist) / len(dist)
    # 2) solo Esenzzia, y 3) fijos
    for p in PERFUMES:
        if p["nombre"] in res:
            continue
        costo = p["usd"] * TC + ENVIO
        if "fijo" in p:
            res[p["nombre"]] = dict(costo=costo, lista=p["fijo"], ancla=None, piso=False, regla="fijo")
        else:
            lista, piso = precio_lista(esz_transf(p) * media, costo)
            res[p["nombre"]] = dict(costo=costo, lista=lista, ancla=("Esenzzia por transferencia", esz_transf(p)),
                                    piso=piso, regla="distancia media a Esenzzia")
    for r in res.values():
        r["transf"] = r["lista"] * (1 - DESC_TRANSF)
        r["gan_lista"] = r["lista"] - r["costo"]
        r["gan_transf"] = r["transf"] - r["costo"]
    return res, media


if __name__ == "__main__":
    res, media = calcular_todos()
    print("REFERENCIAS (2026-11-29)")
    for p in PERFUMES:
        print("  {:<46} Esenzzia {:<40} La Perfumería SF {}".format(
            p["nombre"],
            "{} (transf. {}){}".format(pesos(p["esz"][0]), pesos(esz_transf(p)), "" if p["esz"][1] else " SIN STOCK"),
            pesos(p["lpsf"]) if p.get("lpsf") else "—"))
    print("\nEn los que tienen las dos páginas, por transferencia se queda en promedio {:.1f}% abajo de Esenzzia.".format((1 - media) * 100))
    print("\nPRECIO SUGERIDO")
    tot = dict(unid=0, costo=0, lista=0, transf=0)
    for p in PERFUMES:
        c = res[p["nombre"]]
        dif = ""
        if c["ancla"]:
            dif = "{:+.1f}% vs {} ({})".format((c["transf"] / c["ancla"][1] - 1) * 100, c["ancla"][0], pesos(c["ancla"][1]))
        print("  {:<46} costo {:<9} lista {:<9} transf. {:<9} gana {:<9} ({:.0f}%) / transf. {:<9} ({:.0f}%)  {}  [{}{}]".format(
            p["nombre"], pesos(c["costo"]), pesos(c["lista"]), pesos(c["transf"]),
            pesos(c["gan_lista"]), c["gan_lista"] / c["costo"] * 100,
            pesos(c["gan_transf"]), c["gan_transf"] / c["costo"] * 100,
            dif, c["regla"], ", manda el piso" if c["piso"] else ""))
        if p.get("nota"):
            print("      nota:", p["nota"])
        tot["unid"] += p["unid"]
        tot["costo"] += c["costo"] * p["unid"]
        tot["lista"] += c["lista"] * p["unid"]
        tot["transf"] += c["transf"] * p["unid"]
    print("\nSI PAGA CON TARJETA POR MERCADO PAGO (sobre el precio de lista)")
    for cuotas in (1, 3, 6):
        print("  {} -> costo {:.2f}% (con IVA {:.2f}%): queda {:.1f}% del precio de lista, {:+.1f}% contra transferencia (con IVA {:+.1f}%)".format(
            "1 pago  " if cuotas == 1 else "{} cuotas".format(cuotas), costo_mp(cuotas) * 100, costo_mp(cuotas, True) * 100,
            (1 - costo_mp(cuotas)) * 100, ((1 - costo_mp(cuotas)) / (1 - DESC_TRANSF) - 1) * 100,
            ((1 - costo_mp(cuotas, True)) / (1 - DESC_TRANSF) - 1) * 100))
    print("  En 6 cuotas, perfume por perfume:")
    t6 = dict(neto=0, neto_iva=0)
    for p in PERFUMES:
        c = res[p["nombre"]]
        neto = c["lista"] * (1 - costo_mp(6))
        neto_iva = c["lista"] * (1 - costo_mp(6, True))
        igual = redondear(c["transf"] / (1 - costo_mp(6)))
        igual_iva = redondear(c["transf"] / (1 - costo_mp(6, True)))
        print("  {:<46} lista {:<9} queda {:<9} gana {:<8} | con IVA queda {:<9} gana {:<8} | lista para que rinda como transferencia {} (con IVA {})".format(
            p["nombre"], pesos(c["lista"]), pesos(neto), pesos(neto - c["costo"]), pesos(neto_iva), pesos(neto_iva - c["costo"]),
            pesos(igual), pesos(igual_iva)))
        t6["neto"] += neto * p["unid"]
        t6["neto_iva"] += neto_iva * p["unid"]
    print("  Todo en 6 cuotas: quedan {} (ganancia {}); con IVA {} (ganancia {})".format(
        pesos(t6["neto"]), pesos(t6["neto"] - tot["costo"]), pesos(t6["neto_iva"]), pesos(t6["neto_iva"] - tot["costo"])))
    print("\nPRECIO POR FORMA DE PAGO para que quede lo mismo que por transferencia (entre paréntesis, si el IVA es costo)")
    print("  {:<46} {:<12} {:<22} {:<22} {:<22} {:<22}".format("", "transf.", "1 pago", "2 cuotas", "3 cuotas", "6 cuotas"))
    for p in PERFUMES:
        c = res[p["nombre"]]
        cols = ["{} ({})".format(pesos(redondear(c["transf"] / (1 - costo_mp(n)))), pesos(redondear(c["transf"] / (1 - costo_mp(n, True)))))
                for n in (1, 2, 3, 6)]
        print("  {:<46} {:<12} {:<22} {:<22} {:<22} {:<22}".format(p["nombre"], pesos(c["transf"]), *cols))
    print("  Con el precio de lista de hoy, ganancia según cómo paguen (entre paréntesis, si el IVA es costo):")
    for p in PERFUMES:
        c = res[p["nombre"]]
        cols = ["{} ({})".format(pesos(c["lista"] * (1 - costo_mp(n)) - c["costo"]), pesos(c["lista"] * (1 - costo_mp(n, True)) - c["costo"]))
                for n in (1, 2, 3, 6)]
        print("  {:<46} {:<12} {:<22} {:<22} {:<22} {:<22}".format(p["nombre"], pesos(c["gan_transf"]), *cols))
    print("\nTOTAL {} unidades | costo {} | todo a precio de lista {} (ganancia {}, {:.0f}%) | todo por transferencia {} (ganancia {}, {:.0f}%)".format(
        tot["unid"], pesos(tot["costo"]), pesos(tot["lista"]), pesos(tot["lista"] - tot["costo"]),
        (tot["lista"] / tot["costo"] - 1) * 100, pesos(tot["transf"]), pesos(tot["transf"] - tot["costo"]),
        (tot["transf"] / tot["costo"] - 1) * 100))
