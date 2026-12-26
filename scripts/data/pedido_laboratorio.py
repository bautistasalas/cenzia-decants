# -*- coding: utf-8 -*-
"""Esencias Privé que Bautista encargó (lista que pasó el 2026-12-05, "todos estos son los que yo pedí").
Con el nombre que tienen en la tienda (sin " - Inspiración Cenzia Privé"). Donna Born In Roma Intense y
Club de Nuit Intense Man no estaban en la lista. Si hace un pedido nuevo, sumarlo como otra tanda."""

TANDAS = [
    ("2026-12-05 (lista de Bautista: todo lo encargado hasta esa fecha)", {
        "Sauvage Eau de Parfum de Dior": 60,
        "Arabians Tonka de Montale": 90,
        "Le Male Elixir de JPG": 60,
        "Erba Pura de Xerjoff": 60,
        "Born In Roma Intense de Valentino": 85,
        "Good Girl de Carolina Herrera": 15,
        "Stronger With You Intensely de Emporio Armani": 90,
        "Bharara King": 20,
        "Ombré Leather de Tom Ford": 30,
        "Scandal Pour Homme de JPG": 15,
        "La Vida Es Bella de Lancôme": 16,
        "La Bomba de Carolina Herrera": 16,
        "Y de Yves Saint Laurent": 16,
        "Eclaire de Lattafa": 8,
        "Flower de Kenzo": 8,
        "My Way de Giorgio Armani": 0,  # encargó 8 y no llegó nunca (Bautista, 2026-12-13)
        "Power Of You de Emporio Armani": 10,
        "Althaïr de Parfums de Marly": 10,
        "Tobacco Vanille de Tom Ford": 10,
        "Sauvage Elixir de Dior": 20,
        "Bleu de Chanel": 20,
    }),
    ("Segundo pedido (lista final que armamos con Bautista, 1.145 frascos; llegó en las cajas del 2026-12-10)", {
        "212 VIP Rosé de Carolina Herrera": 10,
        "Fame de Rabanne": 10,
        "L'Interdit de Givenchy": 10,
        "Libre de Yves Saint Laurent": 10,
        "Donna Born In Roma de Valentino": 15,  # en la lista decía Intense; le llegó la común (2026-12-13)
        "Power Of You de Emporio Armani": 10,
        "Eclaire de Lattafa": 15,
        "Good Girl de Carolina Herrera": 10,
        "Erba Pura de Xerjoff": 180,
        "Arabians Tonka de Montale": 180,
        "Born In Roma Intense de Valentino": 170,
        "Stronger With You Intensely de Emporio Armani": 145,
        "Le Male Elixir de JPG": 80,
        "Ombré Leather de Tom Ford": 80,
        "The Most Wanted Intense de Azzaro": 25,
        "Baccarat Rouge 540 de Maison Francis Kurkdjian": 25,
        "Club de Nuit Intense Man de Armaf": 25,
        "Naxos de Xerjoff": 25,
        "Aventus de Creed": 20,
        "Armani Code Eau de Parfum de Giorgio Armani": 15,
        "Man In Black de Bvlgari": 15,
        "Eros Eau de Parfum de Versace": 15,
        "Liquid Brun de French Avenue": 15,
        "Odyssey Mandarin Sky de Armaf": 15,
        "212 VIP Black de Carolina Herrera": 10,
        "9PM Night Out de Afnan": 10,
        "Asad Elixir de Lattafa": 5,
    }),
    # Las 150 Le Male Elixir Absolu del 17/12 se cancelaron el 19/12.
    # Notas del teléfono de Bautista, 2026-12-26 (dos listas; cada fragancia aparece en varios renglones).
    ("Tercer pedido (1.240 frascos, notas de Bautista del 2026-12-26)", {
        "Ombré Leather de Tom Ford": 40 + 70,
        "Le Male Elixir de JPG": 40 + 80 + 20 + 40,
        "Born In Roma Intense de Valentino": 40 + 80 + 40,
        "La Bomba de Carolina Herrera": 25 + 25 + 20,
        "Erba Pura de Xerjoff": 10 + 50 + 10 + 40 + 80,
        "Power Of You de Emporio Armani": 5 + 6,
        "Good Girl de Carolina Herrera": 25,
        "Le Male Elixir Absolu de JPG": 10,
        "Flower de Kenzo": 10,
        "Scandal Pour Homme de JPG": 10,
        "Althaïr de Parfums de Marly": 20,
        "Naxos de Xerjoff": 10,
        "Stronger With You Intensely de Emporio Armani": 184 + 5,
        "Tobacco Vanille de Tom Ford": 25,
        "Arabians Tonka de Montale": 60 + 80,
        "Sauvage Eau de Parfum de Dior": 40,
        "Aventus de Creed": 30,
        "Donna Born In Roma de Valentino": 10,
    }),
]


def encargado():
    total = {}
    for _, lista in TANDAS:
        for k, v in lista.items():
            total[k] = total.get(k, 0) + v
    return total
