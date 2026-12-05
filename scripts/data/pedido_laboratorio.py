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
        "My Way de Giorgio Armani": 8,
        "Power Of You de Emporio Armani": 10,
        "Althaïr de Parfums de Marly": 10,
        "Tobacco Vanille de Tom Ford": 10,
        "Sauvage Elixir de Dior": 20,
        "Bleu de Chanel": 20,
    }),
]


def encargado():
    total = {}
    for _, lista in TANDAS:
        for k, v in lista.items():
            total[k] = total.get(k, 0) + v
    return total
