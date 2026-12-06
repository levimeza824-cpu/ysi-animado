# Short 25: $100 al día -> un millón  (voz: Fernando Martínez)
NAME = "cien"
TITLE = "¿Qué pasaría si guardas $100 CADA DÍA? ¿Cuándo llegas al MILLÓN? 💯"
OUTFILE = "Cien_al_dia.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "GUARDAS $100 CADA DÍA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI GUARDAS\n$1 EL DÍA 1, $2 EL DÍA 2…?")
MARKS = (5, 14, 21)
SEED = 251
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "banco", "cama", "taza", "auto", ("billetes", "fajo.png", 10, 560, 260, 13),
         ("billetes", "fajo_s.png", 4, 360, 160, 5), ("pila", "pila.png", 12, 420, 360, 10)]
BOARDS = {
    "b_dia": ("$100 AL DÍA", "$3.000\nAL MES"),
    "b_anio": ("AL AÑO", "$36.500"),
    "b_colchon": ("EN EL COLCHÓN", "MÁS DE\n27 AÑOS"),
    "b_ocho": ("SI LO INVIERTES", "8 %\nAL AÑO", GREEN),
    "b_5": ("EN 5 AÑOS TIENES", "$220.431"),
    "b_puse5": ("TÚ SOLO PUSISTE", "$180.000", BLUE),
    "b_10": ("EN 10 AÑOS", "$548.838"),
    "b_gano": ("TU DINERO GANÓ", "$188.838", GREEN),
    "b_millon": ("EN 14 AÑOS Y 8 MESES", "$1.000.000", GREEN),
    "b_puse": ("TÚ PUSISTE", "$528.285", BLUE),
    "b_interes": ("LOS INTERESES", "$471.715", GREEN),
    "b_coment": ("COMENTA", "¿CUÁNTO\nPODRÍAS\nGUARDAR?", BLUE),
}
CHARTS = {
    "chart_vs": ([27.4, 14.7], ["COLCHÓN", "INVERTIDO"], (220, 60, 70, 255), "AÑOS HASTA $1 MILLÓN"),
    "chart_curva": ([220, 549, 1038, 1767], ["5 AÑOS", "10", "15", "20"], (40, 170, 90, 255), "MILES DE PESOS"),
}
WALL = [n + ".png" for n in BOARDS] + ["chart_vs.png", "chart_curva.png"]
STICKERS_IMG = [("s100", "$100 DIARIOS"), ("s13", "−13 AÑOS")]
STICKERS = [("p0", "s100", 2.0), ("p18", "s13", 2.0)]
STATIONS = {
    "guarda": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("fajo.png", 0.8, -1.7, -0.4, False)], "face": "happy"},
    "colchon": {"props": [("cama.png", 1.1, 0.6, -0.8, False), ("fajo_s.png", 0.3, 1.0, -0.5, False, 0.62)], "hx": -1.0, "face": "nervous"},
    "invierte": {"props": [("banco_feliz.png", 1.6, 2.0, -1.0, False), ("pila.png", 0.9, -1.7, -0.5, False)], "face": "happy"},
    "millon": {"props": [("pila.png", 1.2, 1.6, -0.5, False), ("fajo.png", 0.9, -1.8, -0.4, False)], "face": "shocked"},
    "gastos": {"props": [("taza_sobrado.png", 0.6, 1.3, -0.4, "rosa"), ("auto_sobrado.png", 1.6, -2.2, -1.0, False)], "face": "confused"},
    "next": {"props": [("alcancia_susto.png", 0.9, 1.2, -0.4, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "guarda", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "guarda", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "guarda", {"acts": [(0, "guarda", {"face": "confused", "pose": {"head": 12}})]}),                       # 1 ¿cuántos años?
    ("wall", "b_dia", {}),                                                                                           # 2
    ("wall", "b_anio", {}),                                                                                          # 3
    ("st", "colchon", {"dist": 7.4, "dx": 0.0, "acts": [(0, "colchon", {"face": "nervous", "pose": {"armR": -40}})]}),  # 4 colchón
    ("wall", "b_colchon", {"zoom": 3}),                                                                              # 5 27 años
    ("wall", "b_ocho", {}),                                                                                          # 6 8 %
    ("st", "invierte", {"dist": 8.2, "dx": 0.3, "acts": [(0, "invierte", {"face": "confused", "pose": {"head": 12}})]}),  # 7 algo curioso
    ("wall", "b_5", {}),                                                                                             # 8
    ("wall", "b_puse5", {}),                                                                                         # 9
    ("st", "invierte", {"dist": 7.4, "dx": 0.5, "zoom": 2, "acts": [(0, "invierte", {"face": "happy", "pose": {"armR": -60}})]}),  # 10 en diez años
    ("wall", "b_10", {}),                                                                                            # 11
    ("wall", "b_gano", {"zoom": 3}),                                                                                 # 12
    ("st", "millon", {"dist": 8.0, "dx": 0.3, "acts": [(0, "millon", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 13 y en 14 años
    ("wall", "b_millon", {"zoom": 3}),                                                                               # 14 un millón
    ("wall", "b_puse", {}),                                                                                          # 15
    ("wall", "b_interes", {}),                                                                                       # 16
    ("wall", "chart_vs", {}),                                                                                        # 17 13 años antes
    ("=",),                                                                                                          # 18
    ("st", "millon", {"dist": 7.6, "dx": 0.4, "acts": [(0, "millon", {"face": "happy", "hop": 0.12})]}),              # 19 y lo mejor
    ("wall", "chart_curva", {}),                                                                                     # 20 cada año
    ("=",),                                                                                                          # 21 más rápido
    ("st", "gastos", {"dist": 8.4, "dx": 0.0, "acts": [(0, "gastos", {"face": "confused", "pose": {"head": 12}})]}),  # 22 ahora piensa
    ("face", "gastos", {"acts": [(0, "gastos", {"face": "nervous", "shake": 0.3})]}),                                # 23 ¿en qué se te van?
    ("face", "gastos", {"acts": [(0, "gastos", {"face": "shocked"})]}),                                              # 24 un taxi
    ("=",),                                                                                                          # 25 un antojo
    ("=",),                                                                                                          # 26 un café
    ("wall", "b_coment", {}),                                                                                        # 27 comenta
    ("st", "next", {"dist": 8.0, "dx": 0.4, "acts": [(0, "next", {"face": "happy", "hop": 0.12})]}),                  # 28 próximo
    ("=",),                                                                                                          # 29
    ("face", "next", {"acts": [(0, "next", {"face": "confused", "pose": {"head": 12}})]}),                           # 30
    ("=",),                                                                                                          # 31
]
