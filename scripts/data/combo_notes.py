# -*- coding: utf-8 -*-
import os

# "olfactory-notes.py" has a hyphen, so import it via exec instead of `import`.
_ns = {}
with open(os.path.join(os.path.dirname(__file__), "olfactory-notes.py"), "r", encoding="utf-8") as _f:
    exec(compile(_f.read(), "olfactory-notes.py", "exec"), _ns)
PRODUCTS = _ns["PRODUCTS"]

BY_ID = {p["id"]: p for p in PRODUCTS}

# display name/brand per fragrance id, matching store naming + combo collage text
DISPLAY = {
    378156477: ("Erba Pura", "Xerjoff"),
    378156482: ("Born In Roma Intense", "Valentino"),
    378156485: ("Le Male Elixir", "JPG"),
    378156488: ("Arabians Tonka", "Montale"),
    378156494: ("Sauvage", "Dior"),
    379371166: ("Stronger With You Intensely", "Emporio Armani"),
    379371172: ("Ombré Leather", "Tom Ford"),
    379371171: ("Good Girl", "Carolina Herrera"),
    379371165: ("Donna Born In Roma Intense", "Valentino"),
    387864146: ("Aventus", "Creed"),
    389053115: ("Le Male Elixir Absolu", "JPG"),
    387864229: ("Baccarat Rouge 540", "Maison Francis Kurkdjian"),
    387864220: ("Naxos", "Xerjoff"),
    387864201: ("212 VIP Black", "Carolina Herrera"),
    387865057: ("Armani Code Eau de Parfum", "Giorgio Armani"),
    387864156: ("Man In Black", "Bvlgari"),
    380476586: ("Althaïr", "Parfums de Marly"),
    380476591: ("Tobacco Vanille", "Tom Ford"),
    387864171: ("Liquid Brun", "French Avenue"),
    380474214: ("Bharara King", "Bharara"),
    387864208: ("9PM Night Out", "Afnan"),
    387865037: ("Asad Elixir", "Lattafa"),
    380478134: ("Sauvage Elixir", "Dior"),
    387864189: ("The Most Wanted Intense", "Azzaro"),
    380474223: ("Scandal Pour Homme", "Jean Paul Gaultier"),
}

# reseña breve en tono humano (mood/ocasión), no la "tag" técnica de olf_data
BLURB = {
    378156477: "Fresca y alegre, perfecta para el día a día y el buen clima.",
    378156482: "Amaderada con carácter, para quien quiere destacar sin esfuerzo.",
    378156485: "Intensa y seductora, ideal para la noche y salidas especiales.",
    378156488: "Oriental potente y magnética, para quien busca dejar huella.",
    378156494: "Fresca y versátil, el clásico infalible para cualquier ocasión.",
    379371166: "Cálida y seductora, especial para citas y noches de frío.",
    379371172: "Cuero floral elegante y distinto, para looks sofisticados.",
    379371171: "Dulce y gourmand, femenina y con muchísima proyección.",
    379371165: "Floral ambarado y sensual, ideal para la noche.",
    389053115: "La más intensa de la familia: dulce, especiada y magnética, para la noche.",
    387864146: "Frutal y ahumada, elegante y con mucha presencia: el clásico del nicho.",
    387864229: "Ambarada y luminosa, con una estela inconfundible: la más buscada del nicho.",
    387864220: "Miel, tabaco y vainilla: cálida, elegante y de larga duración.",
    387864201: "Aromática y con vainilla negra: el clásico de las salidas de noche.",
    387865057: "Elegante y versátil, con tonka y nuez moscada: va del día a la noche.",
    387864156: "Ron, especias y cuero: cálida, intensa y con mucha presencia.",
    380476586: "Cítrica y especiada sobre vainilla y praliné: refinada y muy envolvente.",
    380476591: "Tabaco dulce y especiado: densa, cálida y de lujo.",
    387864171: "Vainilla especiada con canela y praliné: golosa y muy duradera.",
    380474214: "Cítricos dulces sobre ámbar y vainilla: la árabe más buscada.",
    387864208: "Pitahaya, coñac y toffee: frutal, dulce y para la noche.",
    387865037: "Pimienta, tabaco y vainilla con incienso: potente y con mucha estela.",
    380478134: "Especiada e intensa, con fondo de regaliz y maderas: pura presencia.",
    387864189: "Cardamomo y toffee sobre madera de ámbar: dulce, intensa y seductora.",
    380474223: "Dulce y amaderada, con un giro gourmand: ideal para la noche.",
}

def notes_for(pid):
    p = BY_ID[pid]
    salida = [n.strip() for n in p["salida"].split("·")]
    corazon = [n.strip() for n in p["corazon"].split("·")]
    return (salida + corazon)[:3]


def pyramid_for(pid):
    """Top 3 notes per pyramid tier (salida/corazón/fondo)."""
    p = BY_ID[pid]
    def top3(field):
        return ", ".join(n.strip() for n in p[field].split("·")[:3])
    return {
        "salida": top3("salida"),
        "corazon": top3("corazon"),
        "fondo": top3("fondo"),
    }

# Precio = precio promocional cargado en la tienda (escalera 2026-11-16:
# 2→59.900, 3→84.900, 4→99.900, 5→114.900, 6→124.900). El tachado es
# cantidad × $35.000.
# Cada combo define sus tarjetas de una de dos formas:
#   "frags" → lista de IDs; la tarjeta se arma con DISPLAY + BLURB + pyramid_for.
#   "cards" → tarjetas escritas a mano (Ella, Icónico y Femme, que se crearon
#             con textos propios; se copiaron tal cual de la tienda).
COMBOS = [
    {
        "id": 379559574,
        "slug": "los-mas-buscados",
        "name": "Los Más Buscados",
        "price": 114900,
        "frags": [378156477, 379371166, 378156482, 378156488, 378156494],
    },
    {
        "id": 379559578,
        "slug": "caballero",
        "name": "Caballero",
        "price": 99900,
        "frags": [378156488, 379371166, 378156482, 389053115],
    },
    {
        "id": 379559585,
        "slug": "seductor",
        "name": "Seductor",
        "price": 99900,
        "frags": [389053115, 378156477, 378156482, 379371166],
    },
    {
        "id": 379559587,
        "slug": "nocturno",
        "name": "Nocturno",
        "price": 99900,
        "frags": [389053115, 378156488, 378156482, 379371172],
    },
    {
        "id": 379562938,
        "slug": "black",
        "name": "Black",
        "price": 124900,
        "frags": [378156485, 378156488, 379371172, 378156482, 379371166, 378156477],
    },
    {
        # 2026-12-17: reemplaza al Black (8 fragancias, $169.900 con 6 cuotas sin interés)
        "id": 389065783,
        "slug": "signature",
        "name": "Signature",
        "price": 169900,
        "frags": [389053115, 378156488, 379371172, 378156482, 379371166, 378156477, 387864146, 378156494],
        "resenas": False,
    },
    {
        "id": 379562943,
        "slug": "intenso",
        "name": "Intenso",
        "price": 59900,
        "frags": [378156488, 378156482],
    },
    {
        "id": 379562948,
        "slug": "bestia",
        "name": "Bestia",
        "price": 84900,
        "frags": [389053115, 378156488, 378156477],
    },
    {
        "id": 380863710,
        "slug": "ella",
        "name": "Ella",
        "price": 84900,
        "cards": [
            {"brand": "Giorgio Armani", "name": "My Way", "blurb": "Nardo y azahar sobre una base cálida de cedro y vainilla — fresco al principio, envolvente con el correr de las horas.", "salida": "Bergamota, Flor de azahar", "corazon": "Nardo, Jazmín", "fondo": "Cedro, Vainilla"},
            {"brand": "Kenzo", "name": "Flower", "blurb": "Un floral clásico de rosa y violeta, dulce pero no empalagoso, con un fondo suave de vainilla e incienso.", "salida": "Rosa búlgara, Espino, Grosella negra, Mandarina", "corazon": "Violeta de Parma, Rosa, Opopónax, Jazmín", "fondo": "Almizcle blanco, Vainilla, Incienso"},
            {"brand": "Carolina Herrera", "name": "Good Girl", "blurb": "Floral dulce con un fondo gourmand de cacao y café. Femenino, reconocible, con mucha proyección.", "salida": "Almendra, Bergamota, Limón", "corazon": "Jazmín sambac, Tuberosa", "fondo": "Haba tonka, Cacao, Café, Vainilla"},
        ],
    },
    {
        "id": 380863743,
        "slug": "iconico",
        "name": "Icónico",
        "price": 99900,
        "cards": [
            {"brand": "Carolina Herrera", "name": "La Bomba", "blurb": "Fresco y jugoso de entrada, con un corazón floral tropical que se asienta en una base cálida de vainilla.", "salida": "Pitahaya (fruta del dragón)", "corazon": "Peonía cereza, Frangipani rojo", "fondo": "Vainilla, Pachulí"},
            {"brand": "Lattafa", "name": "Eclaire", "blurb": "Un gourmand goloso de caramelo y leche que se vuelve floral y envolvente en el fondo.", "salida": "Caramelo, Leche, Azúcar", "corazon": "Miel, Flores blancas", "fondo": "Almizcle, Praliné, Vainilla"},
            {"brand": "Emporio Armani", "name": "Power Of You", "blurb": "Maracuyá y frangipani sobre un fondo de vainilla y benjuí — una fragancia alegre pensada para el buen clima.", "salida": "Maracuyá, Naranja amarga, Limón", "corazon": "Frangipani, Notas solares", "fondo": "Vainilla de Madagascar, Benjuí, Labdanum"},
            {"brand": "Carolina Herrera", "name": "Good Girl", "blurb": "Floral dulce con un fondo gourmand de cacao y café. Femenino, reconocible, con mucha proyección.", "salida": "Almendra, Bergamota, Limón", "corazon": "Jazmín sambac, Tuberosa", "fondo": "Haba tonka, Cacao, Café, Vainilla"},
        ],
    },
    {
        "id": 380863745,
        "slug": "femme",
        "name": "Femme",
        "price": 114900,
        "cards": [
            # Hasta el 2026-12-11 la primera era My Way (Giorgio Armani); el laboratorio no la tiene y Bautista
            # la cambió por Donna Born In Roma (la común, no la Intense: aclarado el mismo día).
            {"brand": "Valentino", "name": "Donna Born In Roma", "blurb": "Floral y dulce, con jazmín y vainilla sobre un fondo amaderado: femenino y fácil de usar todo el año.", "salida": "Grosella negra, Pimienta rosa, Bergamota", "corazon": "Jazmín sambac, Té de jazmín", "fondo": "Vainilla bourbon, Cashmeran, Guayaco"},
            {"brand": "Kenzo", "name": "Flower", "blurb": "Un floral clásico de rosa y violeta, dulce pero no empalagoso, con un fondo suave de vainilla e incienso.", "salida": "Rosa búlgara, Espino, Grosella negra, Mandarina", "corazon": "Violeta de Parma, Rosa, Opopónax, Jazmín", "fondo": "Almizcle blanco, Vainilla, Incienso"},
            {"brand": "Carolina Herrera", "name": "Good Girl", "blurb": "Floral dulce con un fondo gourmand de cacao y café. Femenino, reconocible, con mucha proyección.", "salida": "Almendra, Bergamota, Limón", "corazon": "Jazmín sambac, Tuberosa", "fondo": "Haba tonka, Cacao, Café, Vainilla"},
            {"brand": "Lancôme", "name": "La Vida Es Bella", "blurb": "Una nube dulce de praliné y vainilla, elevada por un iris floral brillante. Icónico y reconocible al instante.", "salida": "Grosella negra, Pera", "corazon": "Iris, Jazmín, Flor de azahar", "fondo": "Praliné, Vainilla, Pachulí, Haba tonka"},
            {"brand": "Carolina Herrera", "name": "La Bomba", "blurb": "Fresco y jugoso de entrada, con un corazón floral tropical que se asienta en una base cálida de vainilla.", "salida": "Pitahaya (fruta del dragón)", "corazon": "Peonía cereza, Frangipani rojo", "fondo": "Vainilla, Pachulí"},
        ],
    },
    {
        "id": 387582256,  # creado el 2026-12-11
        "slug": "verano",
        "name": "Verano",
        "price": 84900,
        # Aventus todavía no tiene Esencia Privé suelta en la tienda: por eso las tarjetas van escritas a mano.
        "cards": [
            {"brand": "Creed", "name": "Aventus", "blurb": "Frutal y ahumada, con la piña como sello: elegante y con mucha presencia, de día o de noche.", "salida": "Bergamota de Calabria, Limón de Sicilia, Hoja de grosella negra", "corazon": "Piña, Pimienta rosa, Jazmín", "fondo": "Abedul, Pachulí, Almizcle"},
            {"brand": "Dior", "name": "Sauvage Eau de Parfum", "blurb": "Fresca y versátil, el clásico infalible para cualquier ocasión.", "salida": "Bergamota de Calabria", "corazon": "Pimienta de Sichuan, Lavanda, Anís estrellado", "fondo": "Ambroxan, Vainilla"},
            {"brand": "Yves Saint Laurent", "name": "Y", "blurb": "Fresca y prolija, de manzana y salvia: para la oficina y el día a día, y también rinde de noche.", "salida": "Bergamota, Manzana, Jengibre", "corazon": "Salvia, Bayas de enebro, Geranio", "fondo": "Madera de ámbar, Haba tonka, Cedro"},
        ],
    },
    {
        # Creado el 2026-12-14 (pedido de Bautista: Aventus, Baccarat Rouge 540 y Naxos "van 100%", más
        # Born In Roma Intense, Arabians Tonka y Erba Pura). Mismo precio que el Black, para testear.
        "id": 387934045,
        "slug": "prestige",
        "name": "Prestige",
        "price": 124900,
        "frags": [387864146, 387864229, 387864220, 378156477, 378156488, 378156482],
        "resenas": False,
    },
    {
        # 2026-12-17: combos nuevos de hombre, con perfumes que no estaban en ningún combo
        "id": 389073846,
        "slug": "fiesta",
        "name": "Fiesta",
        "price": 84900,
        "frags": [387864201, 387865057, 387864156],
        "resenas": False,
    },
    {
        # 2026-12-17: combos nuevos de hombre, con perfumes que no estaban en ningún combo
        "id": 389073847,
        "slug": "premium",
        "name": "Premium",
        "price": 84900,
        "frags": [387864229, 380476586, 380476591],
        "resenas": False,
    },
    {
        # 2026-12-17: combos nuevos de hombre, con perfumes que no estaban en ningún combo
        "id": 389073850,
        "slug": "arabe",
        "name": "Árabe",
        "price": 99900,
        "frags": [387864171, 380474214, 387864208, 387865037],
        "resenas": False,
    },
    {
        # 2026-12-17: combos nuevos de hombre, con perfumes que no estaban en ningún combo
        "id": 389073856,
        "slug": "impacto",
        "name": "Impacto",
        "price": 99900,
        "frags": [380478134, 387864189, 380474223, 387864156],
        "resenas": False,
    },
    {
        # 2026-12-18: para los guiones 7 a 9 (el Premium es para los guiones 1 a 6)
        "id": 389114382,
        "slug": "ganador",
        "name": "Ganador",
        "price": 84900,
        "frags": [378156482, 378156488, 379371166],
        "resenas": False,
    },
    {
        # 2026-12-29: los cinco más vendidos y con más stock, para seguir cuando se corte el Black (Ombré Leather)
        "id": 390967116,
        "slug": "top-globales",
        "name": "Top Globales",
        "price": 114900,
        "frags": [378156482, 378156488, 378156477, 379371166, 378156485],
        "resenas": False,
    },
]
