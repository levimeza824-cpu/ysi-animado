# Short 6: el celular en pagos chiquitos  (voz: Fernando Martínez)
NAME = "celular"
TITLE = "Un celular de $12,000 por solo $400 a la semana… ¿trampa? 📲"
OUTFILE = "Celular_pagos.mp4"
HOOK = ["¿CELULAR A", "PAGOS CHIQUITOS?"]
TEASER = ("MAÑANA:", "GUARDAR BAJO EL COLCHÓN\nTE HACE MÁS POBRE")
MARKS = (10, 20, 22)
SEED = 61
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = [("telefono", "$400\nSEMANAL"), "alcancia", "cama", ("billetes", "deuda_s.png", 6, 420, 200, 3), ("billetes", "deuda_m.png", 24, 800, 360, 4)]
BOARDS = {
    "b_cine": ("$400 A LA SEMANA", "MENOS QUE\nEL CINE"),
    "b_52": ("EL PLAN DURA", "52\nSEMANAS"),
    "b_total": ("$400 × 52 =", "$20.800"),
    "b_extra": ("PAGAS DE MÁS", "$8.800"),
    "b_73": ("EXTRA", "73%"),
    "b_30sem": ("AHORRANDO, EN 30 SEMANAS", "$12.000", GREEN),
    "b_7m": ("SOLO ESPERAS", "7 MESES", GREEN),
    "b_ahorras": ("Y TE AHORRAS", "$8.800", GREEN),
    "b_guarda": ("GUARDA", "ESTE\nVIDEO", BLUE),
}
WALL = ["b_cine.png", "b_52.png", "b_total.png", "b_extra.png", "b_73.png", "b_30sem.png", "b_7m.png", "b_ahorras.png", "b_guarda.png"]
STICKERS_IMG = [("s400", "$400 / SEMANA"), ("s208", "$20.800", (255, 140, 120, 255), "up"), ("s88", "+$8.800", (255, 140, 120, 255), "x"),
                ("s88b", "$8.800", (140, 240, 160, 255), "up")]
STICKERS = [("p1", "s400", 2.0), ("p7", "s208", 2.2), ("p8", "s88", 1.8), ("p19", "s88b", 1.8)]
STATIONS = {
    "tienda": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "rosa")], "face": "happy"},
    "firma": {"props": [("telefono_feliz.png", 1.0, 1.5, -0.6, "azul")], "face": "happy"},
    "truco": {"props": [("telefono_sobrado.png", 2.4, 0.0, -1.2, False)], "who": None},
    "cerebro": {"props": [("deuda_s.png", 0.5, 1.4, -0.3, False)], "face": "confused"},
    "duele": {"props": [("deuda_m.png", 0.95, 1.6, -0.6, False)], "face": "shocked"},
    "ahorra": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "dos": {"props": [("telefono_sobrado.png", 1.0, 1.2, -0.6, "rosa"), ("telefono_sobrado.png", 1.0, -1.3, -0.6, "azul")], "face": "shocked"},
    "colchon": {"props": [("cama.png", 1.1, 0.4, -0.8, False)], "hx": -0.9, "face": "confused"},
}
SHOTS = [
    ("st", "tienda", {"dist": 7.8, "dx": 0.4, "zoom": 4, "acts": [(0, "tienda", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12})]}),
    ("prop", "tienda", {"dx": 1.5, "ay": 1.9, "dist": 2.8}),
    ("face", "tienda", {"acts": [(0, "tienda", {"face": "happy"})]}),
    ("wall", "b_cine", {}),
    ("st", "firma", {"dist": 7.6, "dx": 0.5, "acts": [(0, "firma", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.15}), (0.8, "firma", {"hop": 0.15})]}),
    ("wall", "b_52", {}),
    ("=",),
    ("wall", "b_total", {"zoom": 3}),
    ("wall", "b_extra", {}),
    ("wall", "b_73", {}),
    ("face", "firma", {"acts": [(0, "firma", {"face": "shocked", "shake": 0.4})]}),
    ("st", "truco", {"dist": 6.4, "ay": 1.3, "zoom": 5}),
    ("=",),
    ("st", "cerebro", {"acts": [(0, "cerebro", {"face": "confused", "pose": {"head": 12}})]}),
    ("face", "cerebro", {"acts": [(0, "cerebro", {"face": "happy"})]}),
    ("st", "duele", {"acts": [(0, "duele", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.6})]}),
    ("st", "ahorra", {"acts": [(0, "ahorra", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_30sem", {}),
    ("wall", "b_7m", {}),
    ("wall", "b_ahorras", {}),
    ("st", "dos", {"dist": 9.8, "dx": 0.0, "zoom": 4, "acts": [(0, "dos", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.5})]}),
    ("=",),
    ("wall", "b_guarda", {}),
    ("st", "colchon", {"dist": 7.4, "dx": 0.0, "zoom": 2, "acts": [(0, "colchon", {"face": "confused", "pose": {"head": 10}}), (2.5, "colchon", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "A twelve-thousand-peso phone,",
    "for just four hundred a week.",
    "Sounds easy.",
    "Four hundred pesos is less than a night at the movies.",
    "You sign and take it home today.",
    "But the plan lasts fifty-two weeks.",
    "A whole year.",
    "So four hundred times fifty-two|is twenty thousand eight hundred pesos.",
    "Eight thousand eight hundred more|than the cash price.",
    "Seventy-three percent extra.",
    "And look:",
    "the trick is they never tell you the total.",
    "Only the small payment,",
    "so your brain doesn't do the math.",
    "Four hundred pesos doesn't hurt.",
    "Twenty thousand does.",
    "If instead you save the same four hundred a week,",
    "in thirty weeks you already have the twelve thousand.",
    "Seven months of waiting,",
    "and you save eight thousand eight hundred.",
    "You paid twenty thousand eight hundred:",
    "the price of almost two phones.",
    "Save this video for the next time|they offer you small payments.",
    "And tomorrow:",
    "why keeping money under the mattress makes you poorer.",
]
