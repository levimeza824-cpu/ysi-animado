# Short 24: ¿qué deuda pagar primero? (método avalancha)  (voz: Fernando Martínez)
NAME = "deudas2"
TITLE = "¿Qué pasaría si tienes DOS deudas y solo $3.000? Elegir mal te cuesta $9.000 ⚔️💸"
OUTFILE = "Dos_deudas.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "TIENES 2 DEUDAS Y SOLO $3.000?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI GUARDAS\n$100 CADA DÍA?")
MARKS = (5, 15, 25)
SEED = 241
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["tarjeta", "banco", "alcancia", ("billetes", "fajo.png", 10, 560, 260, 13), ("pila", "pila.png", 12, 420, 360, 10)]
BOARDS = {
    "b_nueve": ("ELEGIR MAL TE CUESTA", "CASI\n$9.000"),
    "b_tarjeta": ("DEUDA 1: TARJETA", "$25.000\n5 % AL MES"),
    "b_prestamo": ("DEUDA 2: PRÉSTAMO", "$15.000\n1,5 % AL MES"),
    "b_min": ("MÍNIMO A CADA UNA", "$500"),
    "b_sobra": ("TE SOBRAN $2.000", "¿A CUÁL?", BLUE),
    "b_mal": ("EXTRA A LA MÁS CHICA", "21 MESES\n$62.507"),
    "b_bien": ("EXTRA A LA MÁS CARA", "18 MESES\n$53.689", GREEN),
    "b_ahorro": ("MISMO DINERO", "−3 MESES\n−$8.818", GREEN),
    "b_regla": ("LA REGLA", "TODO LO\nEXTRA A LA\nMÁS CARA", BLUE),
    "b_coment": ("COMENTA", "¿CUÁNTAS\nDEUDAS\nTIENES?", BLUE),
}
CHARTS = {"chart_deudas": ([62507, 53689], ["A LA CHICA", "A LA CARA"], (220, 60, 70, 255), "TOTAL QUE PAGAS")}
WALL = [n + ".png" for n in BOARDS] + ["chart_deudas.png"]
STICKERS_IMG = [("s5", "5 % AL MES"), ("s88", "−$8.818", (120, 230, 150, 255), "x")]
STICKERS = [("p4", "s5", 2.0), ("p20", "s88", 2.4)]
STATIONS = {
    "deudas": {"props": [("tarjeta_enojado.png", 0.9, 1.5, -0.4, "rosa"), ("banco_sobrado.png", 1.6, -2.1, -1.0, False)], "face": "nervous"},
    "tarjeta": {"props": [("tarjeta_sobrado.png", 1.0, 1.3, -0.4, "rosa")], "face": "confused"},
    "prestamo": {"props": [("banco.png", 1.8, 2.1, -1.0, False)], "face": "neutral", "hx": 0.3,
                 "extra": [("banquero", "x_official", -1.5, "happy")]},
    "feliz": {"props": [("tarjeta_feliz.png", 0.9, 1.3, -0.4, "azul"), ("fajo.png", 0.8, -1.7, -0.4, False)], "face": "happy"},
    "ahorro": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila.png", 0.9, -1.7, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "deudas", {"dist": 8.4, "dx": 0.3, "zoom": 4, "acts": [(0, "deudas", {"face": "nervous", "pose": {"armL": 150, "armR": -150}, "shake": 0.3})]}),  # 0 hook
    ("wall", "b_nueve", {"zoom": 3}),                                                                                # 1 casi 9.000
    ("st", "tarjeta", {"dist": 7.4, "dx": 0.5, "acts": [(0, "tarjeta", {"face": "confused", "pose": {"armR": -60}})]}),  # 2 deuda uno
    ("wall", "b_tarjeta", {}),                                                                                       # 3
    ("=",),                                                                                                          # 4
    ("st", "prestamo", {"dist": 9.2, "dx": -0.6, "acts": [(0, "banquero", {"face": "happy", "pose": {"armR": -60}})]}),  # 5 deuda dos
    ("wall", "b_prestamo", {}),                                                                                      # 6
    ("=",),                                                                                                          # 7
    ("wall", "b_min", {}),                                                                                           # 8 mínimo 500
    ("wall", "b_sobra", {}),                                                                                         # 9 te sobran
    ("=",),                                                                                                          # 10 ¿a cuál?
    ("face", "deudas", {"acts": [(0, "deudas", {"face": "confused", "pose": {"head": 12}})]}),                       # 11 la más chica
    ("=",),                                                                                                          # 12
    ("wall", "b_mal", {}),                                                                                           # 13 21 meses
    ("=",),                                                                                                          # 14 62.500
    ("st", "feliz", {"dist": 7.8, "dx": 0.4, "acts": [(0, "feliz", {"face": "happy", "pose": {"armR": -60}})]}),      # 15 lo contrario
    ("face", "feliz", {"acts": [(0, "feliz", {"face": "happy", "hop": 0.1})]}),                                      # 16 a la tarjeta
    ("=",),                                                                                                          # 17
    ("wall", "b_bien", {}),                                                                                          # 18 18 meses
    ("=",),                                                                                                          # 19 53.700
    ("wall", "b_ahorro", {"zoom": 3}),                                                                               # 20 −3 meses −9.000
    ("wall", "chart_deudas", {}),                                                                                    # 21 mismo dinero
    ("st", "deudas", {"dist": 7.0, "zoom": 2, "acts": [(0, "deudas", {"face": "shocked", "shake": 0.4})]}),          # 22 y ojo
    ("face", "deudas", {"acts": [(0, "deudas", {"face": "confused", "pose": {"head": -12}})]}),                      # 23 no importa
    ("face", "tarjeta", {"acts": [(0, "tarjeta", {"face": "shocked"})]}),                                            # 24 cuál te cobra más
    ("wall", "b_regla", {"zoom": 3}),                                                                                # 25 la regla
    ("=",),                                                                                                          # 26
    ("=",),                                                                                                          # 27
    ("wall", "b_coment", {}),                                                                                        # 28 comenta
    ("st", "ahorro", {"dist": 8.0, "dx": 0.4, "acts": [(0, "ahorro", {"face": "happy", "hop": 0.12})]}),              # 29 próximo
    ("=",),                                                                                                          # 30
    ("face", "ahorro", {"acts": [(0, "ahorro", {"face": "confused", "pose": {"head": 12}})]}),                       # 31
]
