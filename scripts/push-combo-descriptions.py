# -*- coding: utf-8 -*-
"""Genera la descripción de cada combo Cenzia Privé desde combos.html y la sube.

Uso:
    python3 scripts/push-combo-descriptions.py --diff   # compara con la tienda, no sube nada
    python3 scripts/push-combo-descriptions.py          # sube
    python3 scripts/push-combo-descriptions.py 379562943   # solo ese combo (sirve también con --diff)

Correr SIEMPRE --diff antes de subir: las descripciones también se editan a
mano en la tienda (ej. un cartel o un plazo) y este script pisa todo el HTML.
Si el diff muestra un cambio que no viene de este repo, primero hay que traer
ese cambio a combos.html.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "data"))
from combo_notes import COMBOS, DISPLAY, BY_ID, BLURB, pyramid_for  # noqa: E402

BASE_FILE = os.path.join(os.path.dirname(__file__), "..", "product-descriptions", "combos.html")
TMPDIR = "/tmp"

with open(BASE_FILE, "r", encoding="utf-8") as f:
    base = f.read()
with open(os.path.join(os.path.dirname(BASE_FILE), "compra.html"), "r", encoding="utf-8") as f:
    base = base.replace("{{COMPRA}}", f.read().replace(
        "{{ACLARACION}}", "Son inspiraciones propias de Cenzia, no los perfumes originales."))

UA = "CenziaDecants (contactoandiva@gmail.com)"
URL_TMPL = "https://api.tiendanube.com/v1/6474513/products/{}"

def fmt_price(n):
    return "${:,}".format(n).replace(",", ".")


def cards_data(combo):
    """Tarjetas del carrusel: escritas a mano ("cards") o armadas desde los IDs ("frags")."""
    if "cards" in combo:
        return combo["cards"]
    out = []
    for fid in combo["frags"]:
        name, brand = DISPLAY[fid]
        out.append({"brand": brand, "name": name, "blurb": BLURB[fid], **pyramid_for(fid)})
    return out


def tres_notas(c):
    """Una nota de cada escalón (salida, corazón y fondo), sin paréntesis ni procedencia, para que entre en la tarjeta."""
    sobra = r"\s*\(.*?\)| de (?:Madagascar|Calabria|Sichuan|Parma)| sicilian[oa]| esclarea"
    return " · ".join(re.sub(sobra, "", c[k]).split(",")[0].strip() for k in ("salida", "corazon", "fondo"))


def ocasion(nombre):
    """Para qué va: el "Ideal para" de la Esencia suelta del mismo perfume."""
    m = [p for p in BY_ID.values() if p["insp"] == nombre or p["insp"].startswith(nombre + " de ")
         or p["insp"].startswith(nombre + " Eau de Parfum de ")]
    assert len(m) == 1, (nombre, [p["insp"] for p in m])
    return m[0]["ideal"]


def build(combo):
    data = cards_data(combo)
    qty = len(data)
    cards = []
    for c in data:
        card = f'''    <div class="olf-mini">
      <p class="n">Inspirada en</p>
      <h4>{c['name']}</h4>
      <p class="m">{c['brand']}</p>
      <p class="k">{tres_notas(c)}</p>
      <p class="o">{ocasion(c['name'])}</p>
    </div>'''
        cards.append(card)
    track_html = "\n".join(cards)

    unit_price = round(combo["price"] / qty / 100) * 100
    unit_price_txt = f"Desde {fmt_price(unit_price)} c/u"

    html = base
    if not combo.get("resenas", True):
        # Combos cargados después del 2026-11-16: sin las 47 reseñas ni el formulario (no se llevan
        # a productos nuevos).
        i = html.index("<!-- ======= RESEÑAS GENERALES ======= -->")
        html = html[:i] + html[html.index("<!-- ======= ", i + 5):]
    html = html.replace("{{OLF_TRACK}}", track_html)
    html = html.replace("{{COMBO_QTY}}", str(qty))
    html = html.replace("{{COMBO_UNIT_PRICE}}", unit_price_txt)
    assert "{{" not in html, "quedó un placeholder sin completar"
    return html


def fetch_live(pid):
    for _ in range(6):
        out = subprocess.run(
            ["curl", "-sS", URL_TMPL.format(pid) + "?fields=id,description", "-H", f"User-Agent: {UA}"],
            capture_output=True, text=True,
        ).stdout
        d = json.loads(out)["description"]
        if isinstance(d, dict):
            return d["es"]
        time.sleep(2)  # 429: la API pide esperar
    raise SystemExit(f"{pid}: {d}")


def norm(html):
    # Tienda Nube devuelve el HTML con otros saltos de línea / espacios.
    return [ln.strip() for ln in html.replace("\r\n", "\n").split("\n") if ln.strip()]


DIFF_ONLY = "--diff" in sys.argv
ONLY = {int(a) for a in sys.argv[1:] if a.isdigit()}  # IDs sueltos: solo esos combos

for combo in COMBOS:
    if ONLY and combo["id"] not in ONLY:
        continue
    html = build(combo)

    if DIFF_ONLY:
        live = fetch_live(combo["id"])
        diff = list(difflib.unified_diff(norm(live), norm(html), "tienda", "repo", lineterm="", n=0))
        print(f"=== combo {combo['id']} ({combo['name']}): {'sin cambios' if not diff else 'cambios'}")
        for ln in diff[2:]:
            print("   " + ln[:260])
        continue

    payload = {"description": {"es": html}}
    payload_path = f"{TMPDIR}/desc_payload_combo_{combo['id']}.json"
    with open(payload_path, "w", encoding="utf-8") as f:
        json.dump(payload, f)

    result = subprocess.run(
        [
            "curl", "-sS", "-X", "PUT", URL_TMPL.format(combo["id"]),
            "-H", f"User-Agent: {UA}",
            "-H", "Content-Type: application/json",
            "-d", f"@{payload_path}",
            "-w", "\\nHTTP_STATUS:%{http_code}\\n",
            "-o", "/dev/null",
        ],
        capture_output=True, text=True,
    )
    print(f"combo {combo['id']} ({combo['name']}): {result.stdout.strip()} {result.stderr.strip()}")
    time.sleep(1)  # la API corta con 429 si se le pega muy seguido
