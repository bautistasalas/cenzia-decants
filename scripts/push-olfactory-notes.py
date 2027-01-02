# -*- coding: utf-8 -*-
"""Genera la descripción de cada Esencia Privé individual desde extractos.html y la sube.

Uso:
    python3 scripts/push-olfactory-notes.py --diff   # compara con la tienda, no sube nada
    python3 scripts/push-olfactory-notes.py          # sube
    python3 scripts/push-olfactory-notes.py 378156482   # solo ese producto (sirve también con --diff)

Correr SIEMPRE --diff antes de subir: las descripciones también se editan a
mano en la tienda (ej. un cartel o un plazo) y este script pisa todo el HTML.
Si el diff muestra un cambio que no viene de este repo, primero hay que traer
ese cambio a extractos.html.
"""
import difflib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

# "olfactory-notes.py" tiene guion, así que se carga con exec en vez de import.
_ns = {}
with open(os.path.join(HERE, "data", "olfactory-notes.py"), "r", encoding="utf-8") as _f:
    exec(compile(_f.read(), "olfactory-notes.py", "exec"), _ns)
PRODUCTS = _ns["PRODUCTS"]

BASE_FILE = os.path.join(HERE, "..", "product-descriptions", "extractos.html")
TMPDIR = "/tmp"

with open(BASE_FILE, "r", encoding="utf-8") as f:
    base = f.read()
with open(os.path.join(HERE, "..", "product-descriptions", "compra.html"), "r", encoding="utf-8") as f:
    base = base.replace("{{COMPRA}}", f.read().replace(
        "{{ACLARACION}}", "Es una inspiración propia de Cenzia, no el perfume original."))

UA = "CenziaDecants (contactoandiva@gmail.com)"
URL_TMPL = "https://api.tiendanube.com/v1/6474513/products/{}"

PLACEHOLDERS = {
    "{{INSP_NAME}}": "insp",
    "{{OLF_TAG}}": "tag",
    "{{OLF_SALIDA}}": "salida",
    "{{OLF_CORAZON}}": "corazon",
    "{{OLF_FONDO}}": "fondo",
    "{{OLF_DESC}}": "desc",
    "{{OLF_GENERO}}": "genero",
    "{{OLF_FAMILIA}}": "familia",
    "{{OLF_IDEAL}}": "ideal",
    "{{OLF_INTENSIDAD}}": "intensidad",
}


RV_INI = "<!-- ======= RESEÑAS GENERALES ======= -->"


def sin_resenas(html):
    """Saca las 47 reseñas y el formulario. Para los productos cargados
    después del 2026-11-16: el "4.8 (47 reseñas)" no se lleva a productos nuevos."""
    i = html.index(RV_INI)
    return html[:i] + html[html.index("<!-- ======= ", i + 5):]


def build(p):
    html = base if p.get("resenas", True) else sin_resenas(base)
    for ph, key in PLACEHOLDERS.items():
        html = html.replace(ph, p[key])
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
    return [ln.strip() for ln in html.replace("\r\n", "\n").split("\n") if ln.strip()]


DIFF_ONLY = "--diff" in sys.argv
ONLY = {int(a) for a in sys.argv[1:] if a.isdigit()}  # IDs sueltos: solo esos productos

for p in PRODUCTS:
    if ONLY and p["id"] not in ONLY:
        continue
    html = build(p)

    if DIFF_ONLY:
        live = fetch_live(p["id"])
        diff = list(difflib.unified_diff(norm(live), norm(html), "tienda", "repo", lineterm="", n=0))
        print(f"=== producto {p['id']} ({p['insp']}): {'sin cambios' if not diff else 'cambios'}")
        for ln in diff[2:]:
            print("   " + ln[:260])
        continue

    payload = {"description": {"es": html}}
    payload_path = f"{TMPDIR}/desc_payload_{p['id']}.json"
    with open(payload_path, "w", encoding="utf-8") as f:
        json.dump(payload, f)

    result = subprocess.run(
        [
            "curl", "-sS", "-X", "PUT", URL_TMPL.format(p["id"]),
            "-H", f"User-Agent: {UA}",
            "-H", "Content-Type: application/json",
            "-d", f"@{payload_path}",
            "-w", "\\nHTTP_STATUS:%{http_code}\\n",
            "-o", "/dev/null",
        ],
        capture_output=True, text=True,
    )
    print(f"producto {p['id']} ({p['insp']}): {result.stdout.strip()} {result.stderr.strip()}")
    time.sleep(1)  # la API corta con 429 si se le pega muy seguido
