# Short 26: reto de los 365 días  (voz: Fernando Martínez)
NAME = "reto365"
TITLE = "¿Qué pasaría si guardas $1 el día 1, $2 el día 2… todo el AÑO? 🐷"
OUTFILE = "Reto_365.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "GUARDAS $1, $2, $3… TODO EL AÑO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI GANAS $12.000\nY LOS REPARTES CON 1 REGLA?")
MARKS = (9, 14, 22)
SEED = 261
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
CAL = "sueno/cards/calendar.png"
ICONS = ["alcancia", ("billetes", "fajo.png", 10, 560, 260, 13), ("billetes", "fajo_s.png", 4, 360, 160, 5),
         ("pila", "pila.png", 12, 420, 360, 10), ("pila", "pila_s.png", 3, 260, 200, 4)]
BOARDS = {
    "b_cuanto": ("$1, $2, $3…", "¿CUÁNTO\nJUNTAS?", BLUE),
    "b_d1": ("DÍA 1", "$1"),
    "b_d2": ("DÍA 2", "$2"),
    "b_d100": ("DÍA 100", "$100"),
    "b_enero": ("TODO ENERO", "$496"),
    "b_junio": ("SOLO EN JUNIO", "$4.995"),
    "b_ultimo": ("ÚLTIMO DÍA", "$365"),
    "b_total": ("AL FINAL DEL AÑO", "$66.795", GREEN),
    "b_prom": ("EN PROMEDIO", "$183\nAL DÍA", BLUE),
    "b_mes": ("COMO GUARDAR", "$5.566\nAL MES", BLUE),
    "b_dic": ("SOLO EN DICIEMBRE", "$10.850"),
    "b_reves": ("EL TRUCO", "AL REVÉS:\n$365, $364…", GREEN),
    "b_coment": ("COMENTA", "¿TE\nANIMAS?", BLUE),
}
CHARTS = {
    "chart_meses": ([496, 1274, 2325, 3165, 4216, 4995, 6107, 7068, 7755, 8959, 9585, 10850],
                    ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], (220, 60, 70, 255), "LO QUE GUARDAS CADA MES"),
    "chart_reves": ([10850, 9585, 8959, 7755, 7068, 6107, 4995, 4216, 3165, 2325, 1274, 496],
                    ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"], (40, 170, 90, 255), "AL REVÉS"),
}
WALL = [n + ".png" for n in BOARDS] + ["chart_meses.png", "chart_reves.png"]
STICKERS_IMG = [("s1", "$1"), ("s66", "$66.795")]
STICKERS = [("p4", "s1", 1.6), ("p15", "s66", 2.2)]
STATIONS = {
    "guarda": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila_s.png", 0.5, -1.6, -0.4, False)], "face": "happy"},
    "calendario": {"props": [(CAL, 1.0, 1.6, -0.8, False, 0.0), ("pila_s.png", 0.5, -1.6, -0.4, False)], "face": "confused"},
    "crece": {"props": [("pila.png", 1.2, 1.6, -0.5, False), ("fajo.png", 0.9, -1.8, -0.4, False)], "face": "happy"},
    "diciembre": {"props": [(CAL, 1.0, 1.6, -0.8, False, 0.0), ("alcancia_susto.png", 0.8, -1.7, -0.4, "rosa")], "face": "nervous"},
    "reves": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "rosa"), ("pila.png", 0.9, -1.7, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "guarda", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "guarda", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("=",),                                                                                                          # 1
    ("face", "guarda", {"acts": [(0, "guarda", {"face": "confused", "pose": {"head": 12}})]}),                       # 2 todo el año
    ("wall", "b_cuanto", {"zoom": 3}),                                                                               # 3 ¿cuánto?
    ("st", "calendario", {"dist": 7.6, "dx": 0.4, "acts": [(0, "calendario", {"face": "neutral", "pose": {"armR": -60}})]}),  # 4 día uno
    ("wall", "b_d2", {}),                                                                                            # 5 día dos
    ("=",),                                                                                                          # 6
    ("wall", "b_d100", {}),                                                                                          # 7 día cien
    ("=",),                                                                                                          # 8
    ("face", "calendario", {"acts": [(0, "calendario", {"face": "confused", "pose": {"head": -12}})]}),              # 9 parece nada
    ("wall", "b_enero", {}),                                                                                         # 10 enero
    ("st", "crece", {"dist": 8.2, "dx": 0.3, "acts": [(0, "crece", {"face": "happy", "pose": {"armR": -60}})]}),      # 11 sube
    ("wall", "chart_meses", {}),                                                                                     # 12 junio
    ("wall", "b_ultimo", {}),                                                                                        # 13 último día
    ("wall", "b_total", {"zoom": 3}),                                                                                # 14 66.795
    ("st", "crece", {"dist": 7.4, "dx": 0.4, "zoom": 2, "acts": [(0, "crece", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 15 un solo peso
    ("wall", "b_prom", {}),                                                                                          # 16
    ("wall", "b_mes", {}),                                                                                           # 17
    ("st", "diciembre", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "diciembre", {"face": "shocked", "shake": 0.4})]}),  # 18 y ojo
    ("=",),                                                                                                          # 19 diciembre
    ("face", "diciembre", {"acts": [(0, "diciembre", {"face": "nervous", "shake": 0.3})]}),                          # 20 regalos
    ("wall", "b_dic", {"zoom": 3}),                                                                                  # 21 casi once mil
    ("st", "reves", {"dist": 8.0, "dx": 0.3, "acts": [(0, "reves", {"face": "happy", "pose": {"armR": -150}})]}),     # 22 el truco
    ("wall", "b_reves", {}),                                                                                         # 23 al revés
    ("=",),                                                                                                          # 24
    ("wall", "chart_reves", {}),                                                                                     # 25 baja un peso
    ("face", "reves", {"acts": [(0, "reves", {"face": "happy", "hop": 0.1})]}),                                      # 26 juntas lo mismo
    ("=",),                                                                                                          # 27 unas monedas
    ("wall", "b_coment", {}),                                                                                        # 28 comenta
    ("st", "guarda", {"dist": 8.0, "dx": 0.4, "acts": [(0, "guarda", {"face": "happy", "hop": 0.12})]}),              # 29 próximo
    ("=",),                                                                                                          # 30
    ("face", "guarda", {"acts": [(0, "guarda", {"face": "confused", "pose": {"head": 12}})]}),                       # 31
]
