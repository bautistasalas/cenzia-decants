# -*- coding: utf-8 -*-
"""Compara el CSS personalizado que está EN VIVO en la tienda con styles/theme-custom-css-full.css.

El CSS personalizado del tema no se puede leer ni escribir por API: Bautista lo pega a mano en el
panel. Tienda Nube lo sirve minificado dentro de un <style> en cada página, así que este script
baja una página pública, saca ese bloque y lo compara regla por regla con el archivo del repo.

Uso:
    python3 scripts/compare-theme-css.py            # compara contra la portada
    python3 scripts/compare-theme-css.py <url>      # contra otra página (usar siempre www.)

Qué muestra:
    SOLO EN VIVO        reglas que están en la tienda y no en el archivo (alguien pegó otra versión
                        o editó en el panel: traer ese cambio al archivo antes de pasarle uno nuevo)
    SOLO EN EL ARCHIVO  reglas del repo que todavía no están pegadas en la tienda
No sube ni cambia nada.
"""
import os
import re
import subprocess
import sys

CSS_FILE = os.path.join(os.path.dirname(__file__), "..", "styles", "theme-custom-css-full.css")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
MARCA = '[data-store^="product-price-"]'  # selector que solo aparece en el CSS personalizado


def norm(v):
    v = re.sub(r"\s+", " ", v.strip())
    v = re.sub(r"\s*([,>+~])\s*", r"\1", v)
    v = re.sub(r"\s*!important", "!important", v)
    # La tienda sirve los escapes de 6 digitos ya convertidos ("Priv\\0000E9" -> "Privé")
    v = re.sub(r"\\([0-9a-fA-F]{6})", lambda m: chr(int(m.group(1), 16)), v)
    v = v.replace("'", '"').replace("\\A", "\\a")
    v = re.sub(r"#([0-9a-fA-F]{3,8})\b", lambda m: "#" + m.group(1).lower(), v)
    v = re.sub(r"(?<![\d.])0\.(\d)", r".\1", v)
    return v


def split_fuera_de_comillas(texto, sep):
    partes, actual, comilla = [], "", None
    for c in texto:
        if comilla:
            actual += c
            if c == comilla:
                comilla = None
        elif c in "\"'":
            comilla = c
            actual += c
        elif c == sep:
            partes.append(actual)
            actual = ""
        else:
            actual += c
    partes.append(actual)
    return partes


def reglas(css):
    """Lista ordenada de (contexto @media, selectores, declaraciones), todo normalizado."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []

    def recorrer(s, ctx):
        i = 0
        while i < len(s):
            j = s.find("{", i)
            if j < 0:
                break
            sel = s[i:j].strip()
            prof, k, comilla = 1, j + 1, None
            while k < len(s) and prof:
                c = s[k]
                if comilla:
                    if c == "\\":
                        k += 1
                    elif c == comilla:
                        comilla = None
                elif c in "\"'":
                    comilla = c
                elif c == "{":
                    prof += 1
                elif c == "}":
                    prof -= 1
                k += 1
            cuerpo = s[j + 1:k - 1]
            if sel.startswith(("@media", "@supports")):
                recorrer(cuerpo, ctx + [re.sub(r"\s+", "", sel)])
            elif sel.startswith("@"):
                out.append((tuple(ctx), norm(sel), norm(cuerpo)))
            else:
                decls = []
                for d in split_fuera_de_comillas(cuerpo, ";"):
                    if ":" in d:
                        prop, val = d.split(":", 1)
                        decls.append(prop.strip().lower() + ":" + norm(val))
                sels = ",".join(sorted(norm(x) for x in re.split(r",(?![^(\[]*[)\]])", sel)))
                out.append((tuple(ctx), sels, ";".join(decls)))
            i = k

    recorrer(css, [])
    return out


def css_en_vivo(url):
    html = subprocess.run(
        ["curl", "-sS", "-L", "--compressed", "--max-time", "60", "-A", UA, url],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", errors="replace")
    bloques = [b for b in re.findall(r"<style[^>]*>(.*?)</style>", html, re.S) if MARCA in b]
    if not bloques:
        sys.exit("No encontré el CSS personalizado en " + url + " (¿la página cargó? ¿tiene www?)")
    return max(bloques, key=len)


def mostrar(titulo, lista):
    print(f"{titulo}: {len(lista)}")
    for ctx, sel, decl in lista:
        donde = (" ".join(ctx) + " ") if ctx else ""
        print(f"   {donde}{sel[:140]} {{ {decl[:220]} }}")


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://www.cenziadecants.com/"
    vivo = reglas(css_en_vivo(url))
    with open(CSS_FILE, encoding="utf-8") as f:
        repo = reglas(f.read())
    print(f"{url}\nreglas en vivo: {len(vivo)} | reglas en el archivo: {len(repo)}")
    set_vivo, set_repo = set(vivo), set(repo)
    solo_vivo = [r for r in vivo if r not in set_repo]
    solo_repo = [r for r in repo if r not in set_vivo]
    mostrar("SOLO EN VIVO", solo_vivo)
    mostrar("SOLO EN EL ARCHIVO", solo_repo)
    if not solo_vivo and not solo_repo:
        print("Mismo orden:", "sí" if vivo == repo else "NO (las reglas son las mismas pero cambió el orden)")
        print("La tienda tiene pegado exactamente este archivo.")
