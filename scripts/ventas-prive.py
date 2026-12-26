# -*- coding: utf-8 -*-
"""Frascos de Cenzia Privé vendidos por fragancia (combos abiertos) contra lo que Bautista encargó, y cuánto pedir.

Uso:  python3 scripts/ventas-prive.py [--desde 2026-11-04] [--mes-tranquilo 300] [--mes-promo 520]

- Cuenta los pedidos pagados y no cancelados desde --desde (lanzamiento de la línea: 2026-11-04). Pide a la API solo
  número, fechas, estados y productos: nada de datos del cliente.
- Los combos se abren con la composición de scripts/data/combo_notes.py. Caballero e Intenso cambiaron el 2026-11-16
  (commit eb171dd): los pedidos de antes se cuentan con la composición vieja.
- Lo encargado sale de scripts/data/pedido_laboratorio.py.
- "Quedan" = libres: el conteo físico de Bautista (scripts/data/conteo.py) menos lo vendido que faltaba empaquetar ese
  día y lo vendido después. "Faltan" = lo que no alcanza para empaquetar los pedidos ya pagados.
- "Pedir": para un mes al ritmo indicado, repartido según lo que vendió cada fragancia, menos lo que queda.
  Redondeado a 5. Es una sugerencia: el ritmo de ventas dependió mucho de las promociones.
"""
import argparse
import datetime
import json
import math
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "data"))
from combo_notes import COMBOS  # noqa: E402
from conteo import CONTEO, SALIDOS  # noqa: E402
from pedido_laboratorio import encargado  # noqa: E402

API = "https://api.tiendanube.com/v1/6474513"
UA = "CenziaDecants (contactoandiva@gmail.com)"
CAMBIO_COMBOS = datetime.datetime(2026, 11, 16, 11, 35, 9, tzinfo=datetime.timezone.utc)
ANTES = {379559578: [378156488, 379371166, 378156482],    # Caballero: tenía 3, sin Le Male Elixir
         379562943: [378156485, 378156488, 378156482]}    # Intenso: tenía 3
# 2026-12-17: la proveedora se quedó sin Le Male Elixir y se reemplazó por Le Male
# Elixir Absolu (389053115) en los cinco combos que lo llevaban. Los pedidos de antes
# del cambio se abren con la composición vieja.
CAMBIO_ABSOLU = datetime.datetime(2026, 12, 17, 21, 46, tzinfo=datetime.timezone.utc)
ANTES_ABSOLU = {379559578: [378156488, 379371166, 378156482, 378156485],                       # Caballero
                379559585: [378156485, 378156477, 378156482, 379371166],                       # Seductor
                379559587: [378156485, 378156488, 378156482, 379371172],                       # Nocturno
                379562938: [378156485, 378156488, 379371172, 378156482, 379371166, 378156477],  # Black
                379562948: [378156485, 378156488, 378156477]}                                  # Bestia
# La Esencia de Sauvage EDP se llama "Sauvage Dior" en la tienda y "Sauvage Eau de Parfum" en la tarjeta del Verano.
ALIAS = {"Sauvage Dior": "Sauvage Eau de Parfum de Dior", "Sauvage Eau de Parfum": "Sauvage Eau de Parfum de Dior"}
DESPACHADO = ("shipped", "delivered", "fulfilled")


def get(path):
    out = subprocess.run(["curl", "-sS", "--max-time", "120", "-H", "User-Agent: " + UA, API + path],
                         capture_output=True, check=True).stdout
    return json.loads(out)


def paginas(path):
    todo, p = [], 1
    while True:
        d = get(path + "&page=%d" % p)
        if not isinstance(d, list):
            break
        todo += d
        if len(d) < 200:
            break
        p += 1
    return todo


def r5(x):
    return int(math.ceil(x / 5.0) * 5) if x > 0 else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", default="2026-11-04")
    ap.add_argument("--mes-tranquilo", type=int, default=300)
    ap.add_argument("--mes-promo", type=int, default=520)
    a = ap.parse_args()

    prods = paginas("/products?per_page=200&fields=id,name")
    indiv = {p["id"]: p["name"]["es"].replace(" - Inspiración Cenzia Privé", "")
             for p in prods if "Inspiración Cenzia Privé" in (p["name"].get("es") or "")}
    combos = {p["id"]: p["name"]["es"] for p in prods
              if (p["name"].get("es") or "").startswith("Combo") and "Cenzia Privé" in p["name"]["es"]}

    def por_nombre(n):
        m = [pid for pid, x in indiv.items() if x.lower().startswith(n.lower() + " de") or x.lower() == n.lower()]
        assert len(m) <= 1, (n, m)
        # Sin Esencia Privé suelta en la tienda (Aventus, en el Combo Verano): se cuenta por el nombre.
        return m[0] if m else n
    contenido = {c["id"]: (list(c["frags"]) if "frags" in c else [por_nombre(k["name"]) for k in c["cards"]]) for c in COMBOS}

    ords = paginas("/orders?status=any&per_page=200&created_at_min=%sT00:00:00-03:00"
                   "&fields=id,number,created_at,status,payment_status,shipping_status,products" % a.desde)
    vend, desp, sinemp, impagos, dias = {}, {}, {}, {}, set()
    for o in ords:
        if o.get("status") == "cancelled" or o.get("payment_status") in ("voided", "refunded", "abandoned"):
            continue
        creado = datetime.datetime.fromisoformat(o["created_at"].replace("Z", "+00:00"))
        for it in o.get("products") or []:
            try:
                pid = int(it.get("product_id"))
            except (TypeError, ValueError):
                continue
            q = int(it.get("quantity") or 0)
            if pid in indiv:
                frags = [pid]
            elif pid in combos:
                if pid in ANTES and creado < CAMBIO_COMBOS:
                    frags = ANTES[pid]
                elif pid in ANTES_ABSOLU and creado < CAMBIO_ABSOLU:
                    frags = ANTES_ABSOLU[pid]
                else:
                    frags = contenido[pid]
            else:
                continue
            for fid in frags:
                n = indiv.get(fid, fid)
                n = ALIAS.get(n, n)
                if o.get("payment_status") == "paid":
                    vend[n] = vend.get(n, 0) + q
                    dias.add(creado.date())
                    if o.get("shipping_status") in DESPACHADO:
                        desp[n] = desp.get(n, 0) + q
                    else:
                        sinemp[n] = sinemp.get(n, 0) + q
                else:
                    impagos[n] = impagos.get(n, 0) + q

    enc = encargado()
    total = sum(vend.values())
    print("Desde %s: %d frascos vendidos (pedidos pagados), %d más en pedidos sin pagar." % (a.desde, total, sum(impagos.values())))
    print("%-44s %6s %6s %5s %6s %6s %7s | %6s %8s %6s" % ("Fragancia", "Encarg", "Vend", "%", "Desp", "xEmp", "Quedan",
                                                          "Faltan", "Tranq", "Promo"))
    T = [0, 0, 0]
    for f in sorted(set(enc) | set(vend), key=lambda k: (-vend.get(k, 0), k)):
        e, v, de, se = enc.get(f, 0), vend.get(f, 0), desp.get(f, 0), sinemp.get(f, 0)
        disp = CONTEO.get(f, 0) - (v - SALIDOS.get(f, 0))
        falta = max(0, -disp)
        sh = v / float(total) if total else 0
        tq, pr = r5(sh * a.mes_tranquilo - disp), r5(sh * a.mes_promo - disp)
        T[0] += falta; T[1] += tq; T[2] += pr
        print("%-44s %6d %6d %5s %6d %6d %7d | %6d %8d %6d" % (f, e, v, ("%d%%" % round(100.0 * v / e)) if e else "-",
                                                             de, se, disp, falta, tq, pr))
    print("Faltan para lo ya pagado: %d | pedir para un mes tranquilo (%d): %d | para un mes con promos (%d): %d"
          % (T[0], a.mes_tranquilo, T[1], a.mes_promo, T[2]))


if __name__ == "__main__":
    main()
