# -*- coding: utf-8 -*-
"""Lista de precios de los perfumes enteros (frascos completos).

Costo puesto = US$ de la nota de compra x TC + envío por unidad (así lo pidió Bautista:
"multiplicados por 1.700 más 4.000 o 5.000 pesos" de envío; se toma el valor más alto).

Referencias relevadas el 2026-11-29 (precios publicados ese día):
  esz    esenzzia.com.ar         precio con tarjeta (3 cuotas sin interés); por transferencia descuenta 20%
  lpsf   laperfumeriasf.com.ar   cobra solo por transferencia: el publicado ya es el precio final
Rouge (perfumeriasrouge.com) estaba en la primera versión y Bautista pidió sacarla: no se usa.

REGLA VIGENTE (2026-12-01). Bautista pidió primero "tirate más a los precios de Esenzzia y a que podemos
venderlos a 6 cuotas" y, al ver esa lista, "las ganancias en general son muy bajas, necesito que sean
mayores. Si no ofrezcamos mejor hasta 3 cuotas":
  - La referencia es Esenzzia, tenga o no stock. Por transferencia se queda al mismo precio que Esenzzia
    (BAJO = 0); precio de lista = eso / 0,90 (la tienda descuenta 10% por transferencia), terminado en
    4.900 / 9.900. Con tarjeta eso da ~11% abajo de la lista de Esenzzia. Es el techo: más arriba se queda
    más caro que Esenzzia por transferencia.
  - Se ofrecen hasta CUOTAS (3) cuotas sin interés por Mercado Pago, las mismas que da Esenzzia. La ganancia
    que importa es la que queda después de ese costo (11,57%, sin IVA). Piso: PISO (25%) de ganancia así.
  - La Perfumería SF queda solo como dato: es más barata y se muestra cuánto más arriba se queda.

VERSIONES ANTERIORES: 2026-11-29, por transferencia 4% abajo de la más barata con stock (casi siempre La
Perfumería SF), se imprime como "antes"; 2026-12-01, 4% abajo de Esenzzia y cobrando en 6 cuotas ("antes6").

Uso:  python3 precios/lista_enteros.py
Es una propuesta: no se cargó ningún precio en la tienda.
"""
import math

TC = 1700           # pesos por dólar
ENVIO = 5000        # envío de la compra, por unidad
DESC_TRANSF = 0.10  # descuento por transferencia de la tienda
DESC_ESZ = 0.20     # descuento por transferencia de Esenzzia
BAJO = 0.0          # cuánto por debajo del precio por transferencia de Esenzzia
PISO = 0.25
CUOTAS = 3          # hasta cuántas cuotas sin interés se ofrecen

# Costos de Mercado Pago (Checkout) de la cuenta de Bautista, según sus capturas del 2026-11-29
# ("tasas especiales", acreditación a 10 días). Se cobran sobre lo que paga el cliente.
MP_COBRO = 0.0407                               # crédito, débito y dinero en cuenta
MP_CUOTAS = {2: 0.0560, 3: 0.0750, 6: 0.1180}   # cuotas sin interés: se suma al cobro
IVA = 0.21                                      # esos porcentajes no incluyen IVA ni retenciones

# esz = (precio publicado del mismo tamaño, tiene stock). lpsf = frasco sellado, o None si no lo vende.
# antes = precio de lista con la primera regla; antes6 = con la versión de 6 cuotas.
PERFUMES = [
    dict(nombre="Valentino Uomo Born In Roma Intense 100 ml", unid=7, usd=103.00,
         esz=(419000, True), lpsf=292000, antes=309900, antes6=359900),
    dict(nombre="Dior Sauvage EDP 100 ml", unid=3, usd=113.00,
         esz=(343615, True), lpsf=248000, antes=274900, antes6=294900,
         nota="La Perfumería SF lo tenía en promoción (lista $282.000)."),
    dict(nombre="Jean Paul Gaultier Le Male Elixir 125 ml", unid=3, usd=93.00,
         esz=(356772, True), lpsf=239000, antes=254900, antes6=304900,
         nota="La Perfumería SF también lo tiene tester a $198.000."),
    dict(nombre="Jean Paul Gaultier Le Male Le Parfum 125 ml", unid=2, usd=75.00,
         esz=(327560, True), lpsf=214000, antes=229900, antes6=279900),
    dict(nombre="Armani Acqua di Giò Profondo EDP 100 ml", unid=2, usd=75.00,
         esz=(436050, True), lpsf=246000, antes=264900, antes6=369900),
    dict(nombre="Armani Stronger With You Intensely 100 ml", unid=4, usd=77.50,
         esz=(407550, True), lpsf=228000, antes=244900, antes6=349900,
         nota="La Perfumería SF también lo tiene tester a $200.000."),
    dict(nombre="Montale Arabians Tonka 100 ml", unid=6, usd=100.00,
         esz=(479203, False), lpsf=None, antes=289900, antes6=409900,
         nota="Esenzzia sin stock. La única con stock es un TESTER en La Perfumería SF a $237.000 "
              "(lista $255.000). Falta confirmar el tamaño y si los de Bautista son sellados."),
    dict(nombre="Dior Sauvage Elixir 100 ml", unid=1, usd=170.00,
         esz=(618900, False), lpsf=None, antes=444900, antes6=529900,
         nota="Esenzzia sin stock; La Perfumería SF solo tiene decant. Falta confirmar que sea el de 100 ml: "
              "el de 60 ml está $442.400 en Esenzzia ($353.920 por transferencia)."),
    dict(nombre="Creed Aventus 100 ml", unid=1, usd=315.00,
         esz=(1045000, False), lpsf=None, antes=754900, antes6=889900,
         nota="Esenzzia sin stock; La Perfumería SF solo tiene decant."),
    dict(nombre="Al Haramain Amber Oud Gold Edition 100 ml", unid=5, usd=36.90,
         esz=(164667, False), lpsf=None, antes=119900, antes6=139900,
         nota="Esenzzia sin stock del de 100 ml. Con stock hay 120 ml: La Perfumería SF $126.000, Esenzzia "
              "$169.682 ($135.746 por transferencia). Falta confirmar tamaño y nombre (la nota dice \"marrom\")."),
    dict(nombre="Afnan 9PM Night Out 100 ml", unid=2, usd=35.50,
         esz=(185390, True), lpsf=138000, antes=144900, antes6=159900),
    dict(nombre="Armaf Club de Nuit Intense Man 105 ml", unid=2, usd=23.00,
         esz=(114162, True), lpsf=84900, antes=89900, antes6=99900),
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


def costo_mp(cuotas=1, con_iva=False):
    """Parte de la venta que se queda Mercado Pago según las cuotas sin interés que elija el cliente."""
    c = MP_COBRO + (MP_CUOTAS[cuotas] if cuotas > 1 else 0)
    return c * (1 + IVA) if con_iva else c


def calcular(p):
    costo = p["usd"] * TC + ENVIO
    lista = redondear(esz_transf(p) * (1 - BAJO) / (1 - DESC_TRANSF))
    piso = redondear_arriba(costo * (1 + PISO) / (1 - costo_mp(CUOTAS)))
    manda_piso = lista < piso
    lista = max(lista, piso)
    transf = lista * (1 - DESC_TRANSF)
    r = dict(costo=costo, lista=lista, transf=transf, manda_piso=manda_piso, cuota=lista / CUOTAS)
    for n in (1, 3, 6):
        r["neto%d" % n] = lista * (1 - costo_mp(n))
        r["neto%d_iva" % n] = lista * (1 - costo_mp(n, True))
    return r


if __name__ == "__main__":
    N = CUOTAS
    print("REGLA: por transferencia {:.0f}% abajo de Esenzzia; lista = eso / {:.2f}; hasta {} cuotas sin interés (Mercado Pago {:.2f}%, con IVA {:.2f}%)\n".format(
        BAJO * 100, 1 - DESC_TRANSF, N, costo_mp(N) * 100, costo_mp(N, True) * 100))
    tot = dict(unid=0, costo=0, lista=0, transf=0, neto=0, neto_iva=0, antes=0, antes6=0)
    for p in PERFUMES:
        c = calcular(p)
        neto, neto_iva = c["neto%d" % N], c["neto%d_iva" % N]
        print("{}  ({} u., costo {})".format(p["nombre"], p["unid"], pesos(c["costo"])))
        print("   Esenzzia: lista {} / transf. {}{}   La Perfumería SF: {}".format(
            pesos(p["esz"][0]), pesos(esz_transf(p)), "" if p["esz"][1] else " SIN STOCK",
            pesos(p["lpsf"]) if p.get("lpsf") else "—"))
        print("   PRECIO {} (antes {}, y {} en la versión de 6 cuotas){}  = {} cuotas de {}  | {:+.1f}% vs lista de Esenzzia".format(
            pesos(c["lista"]), pesos(p["antes"]), pesos(p["antes6"]), "  [manda el piso]" if c["manda_piso"] else "",
            N, pesos(c["cuota"]), (c["lista"] / p["esz"][0] - 1) * 100))
        print("   en {} cuotas queda {} -> gana {} ({:.0f}%)   | con IVA queda {} -> gana {} ({:.0f}%)   | versión de 6 cuotas ganaba {}".format(
            N, pesos(neto), pesos(neto - c["costo"]), (neto / c["costo"] - 1) * 100,
            pesos(neto_iva), pesos(neto_iva - c["costo"]), (neto_iva / c["costo"] - 1) * 100,
            pesos(p["antes6"] * (1 - costo_mp(6)) - c["costo"])))
        print("   por transferencia {} -> gana {} ({:.0f}%)  | {:+.1f}% vs Esenzzia{}".format(
            pesos(c["transf"]), pesos(c["transf"] - c["costo"]), (c["transf"] / c["costo"] - 1) * 100,
            (c["transf"] / esz_transf(p) - 1) * 100,
            ", {:+.1f}% vs La Perfumería SF".format((c["transf"] / p["lpsf"] - 1) * 100) if p.get("lpsf") else ""))
        print("   en 1 pago gana {}; si igual se ofrecieran 6 cuotas, {}".format(
            pesos(c["neto1"] - c["costo"]), pesos(c["neto6"] - c["costo"])))
        if p.get("nota"):
            print("   nota:", p["nota"])
        tot["unid"] += p["unid"]
        for k, v in (("costo", c["costo"]), ("lista", c["lista"]), ("transf", c["transf"]), ("neto", neto), ("neto_iva", neto_iva),
                     ("antes", p["antes"]), ("antes6", p["antes6"])):
            tot[k] += v * p["unid"]
    print("\nTOTAL {} unidades | costo {}".format(tot["unid"], pesos(tot["costo"])))
    print("  todo en {} cuotas:         entran {} y quedan {} -> ganancia {} ({:.0f}%)   | con IVA: ganancia {}".format(
        N, pesos(tot["lista"]), pesos(tot["neto"]), pesos(tot["neto"] - tot["costo"]), (tot["neto"] / tot["costo"] - 1) * 100,
        pesos(tot["neto_iva"] - tot["costo"])))
    print("  todo por transferencia:  entran {} -> ganancia {} ({:.0f}%)".format(
        pesos(tot["transf"]), pesos(tot["transf"] - tot["costo"]), (tot["transf"] / tot["costo"] - 1) * 100))
    print("  versión de 6 cuotas:     todo en 6 cuotas ganaba {}; todo por transferencia, {}".format(
        pesos(tot["antes6"] * (1 - costo_mp(6)) - tot["costo"]), pesos(tot["antes6"] * (1 - DESC_TRANSF) - tot["costo"])))
    print("  primera lista:           todo por transferencia ganaba {}; todo en 6 cuotas, {}".format(
        pesos(tot["antes"] * (1 - DESC_TRANSF) - tot["costo"]), pesos(tot["antes"] * (1 - costo_mp(6)) - tot["costo"])))
