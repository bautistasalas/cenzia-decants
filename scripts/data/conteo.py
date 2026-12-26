# -*- coding: utf-8 -*-
"""Conteo físico de Bautista (2026-12-26): lo que tenía en el depósito más el tercer pedido. Manda sobre la cuenta
teórica de pedido_laboratorio.py. SALIDOS = frascos de pedidos pagados ya empaquetados o despachados al momento del
conteo; libres = CONTEO - (vendidos hasta hoy - SALIDOS). Si hace otro conteo, reemplazar los dos."""
from pedido_laboratorio import TANDAS

DEPOSITO = {
    "Born In Roma Intense de Valentino": 44, "Fame de Rabanne": 10, "212 VIP Rosé de Carolina Herrera": 10,
    "L'Interdit de Givenchy": 9, "Libre de Yves Saint Laurent": 10, "The Most Wanted Intense de Azzaro": 23,
    "Liquid Brun de French Avenue": 16, "Eros Eau de Parfum de Versace": 13, "Man In Black de Bvlgari": 14,
    "Armani Code Eau de Parfum de Giorgio Armani": 14, "Erba Pura de Xerjoff": 48, "Arabians Tonka de Montale": 64,
    "Ombré Leather de Tom Ford": 6, "Sauvage Elixir de Dior": 9, "Aventus de Creed": 1, "Y de Yves Saint Laurent": 2,
    "Bleu de Chanel": 7, "Odyssey Mandarin Sky de Armaf": 15, "Asad Elixir de Lattafa": 5, "9PM Night Out de Afnan": 8,
    "212 VIP Black de Carolina Herrera": 10, "Baccarat Rouge 540 de Maison Francis Kurkdjian": 14,
    "Club de Nuit Intense Man de Armaf": 24, "Bharara King": 15, "Donna Born In Roma de Valentino": 9,
    "Power Of You de Emporio Armani": 6, "La Vida Es Bella de Lancôme": 10, "Good Girl de Carolina Herrera": 6,
    "Scandal Pour Homme de JPG": 8, "Flower de Kenzo": 3, "Naxos de Xerjoff": 8, "Eclaire de Lattafa": 11,
    "Tobacco Vanille de Tom Ford": 2, "Althaïr de Parfums de Marly": 6, "Sauvage Eau de Parfum de Dior": 1,
}
CONTEO = {k: DEPOSITO.get(k, 0) + TANDAS[-1][1].get(k, 0) for k in set(DEPOSITO) | set(TANDAS[-1][1])}
SALIDOS = {
    "Erba Pura de Xerjoff": 190,
    "Stronger With You Intensely de Emporio Armani": 183,
    "Born In Roma Intense de Valentino": 217,
    "Arabians Tonka de Montale": 224,
    "Sauvage Eau de Parfum de Dior": 58,
    "Le Male Elixir de JPG": 140,
    "Ombré Leather de Tom Ford": 112,
    "Tobacco Vanille de Tom Ford": 7,
    "Naxos de Xerjoff": 14,
    "Bleu de Chanel": 7,
    "Aventus de Creed": 14,
    "Donna Born In Roma de Valentino": 5,
    "Flower de Kenzo": 5,
    "Good Girl de Carolina Herrera": 18,
    "La Vida Es Bella de Lancôme": 5,
    "La Bomba de Carolina Herrera": 17,
    "Sauvage Elixir de Dior": 8,
    "Baccarat Rouge 540 de Maison Francis Kurkdjian": 11,
    "9PM Night Out de Afnan": 1,
    "Y de Yves Saint Laurent": 11,
    "Scandal Pour Homme de JPG": 7,
    "Bharara King": 5,
    "Althaïr de Parfums de Marly": 4,
    "The Most Wanted Intense de Azzaro": 2,
    "Man In Black de Bvlgari": 1,
    "Eclaire de Lattafa": 12,
    "Power Of You de Emporio Armani": 13,
    "Liquid Brun de French Avenue": 1,
    "Eros Eau de Parfum de Versace": 2,
    "Club de Nuit Intense Man de Armaf": 2,
}
