# Short 29: mejorar 1 % cada día  (voz: Fernando Martínez)
NAME = "unoxciento"
TITLE = "¿Qué pasaría si mejoras solo 1 % CADA DÍA durante un año? 📈"
OUTFILE = "Uno_por_ciento.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "MEJORAS SOLO 1 % CADA DÍA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI INVIERTES\nS/ 1.000 AL MES POR 30 AÑOS?")
MARKS = (8, 15, 21)
SEED = 291
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "reloj", "taza", "hormigas", "curva", ("pila", "pila_s.png", 3, 260, 200, 4)]
BOARDS = {
    "b_casi": ("1 % AL DÍA", "¿CASI\nNADA?", BLUE),
    "b_mes": ("AL PRIMER MES", "+35 %"),
    "b_6": ("A LOS 6 MESES", "×6"),
    "b_37": ("EN UN AÑO", "×37", GREEN),
    "b_doble": ("NO EL DOBLE", "37\nVECES", GREEN),
    "b_cero": ("SI EMPEORAS 1 %", "CASI 0"),
    "b_salto": ("EL SECRETO", "NO FALLAR\nLOS DÍAS", BLUE),
    "b_coment": ("COMENTA", "¿CUÁL\nEMPIEZAS?", BLUE),
}
CHARTS = {"chart_vs": ([37.8, 0.03], ["MEJORAS 1 %", "EMPEORAS 1 %"], (40, 170, 90, 255), "DESPUÉS DE 1 AÑO")}
WALL = [n + ".png" for n in BOARDS] + ["chart_vs.png", "curva.png"]
STICKERS_IMG = [("s35", "+35 %"), ("s37", "×37")]
STICKERS = [("p8", "s35", 1.6), ("p12", "s37", 2.2)]
STATIONS = {
    "mejora": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila_s.png", 0.5, -1.6, -0.4, False)], "face": "happy"},
    "habitos": {"props": [("reloj_feliz.png", 0.9, 1.5, -0.6, "rosa"), ("taza_feliz.png", 0.6, -1.6, -0.4, False)], "face": "neutral"},
    "baja": {"props": [("alcancia_susto.png", 0.8, 1.3, -0.4, "rosa"), ("reloj_susto.png", 0.8, -1.7, -0.6, False)], "face": "nervous"},
    "dinero": {"props": [("hormigas.png", 0.6, 1.4, -0.3, False), ("alcancia_feliz.png", 0.8, -1.7, -0.4, "azul")], "face": "neutral"},
}
SHOTS = [
    ("st", "mejora", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "mejora", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "mejora", {"acts": [(0, "mejora", {"face": "confused", "pose": {"head": 12}})]}),                       # 1 ¿cuánto mejor?
    ("wall", "b_casi", {"zoom": 3}),                                                                                 # 2 casi nada
    ("st", "habitos", {"dist": 7.6, "dx": 0.4, "acts": [(0, "habitos", {"face": "neutral", "pose": {"armR": -60}})]}),  # 3 leer
    ("=",),                                                                                                          # 4 monedas
    ("face", "habitos", {"acts": [(0, "habitos", {"face": "happy", "hop": 0.1})]}),                                  # 5 caminar
    ("st", "mejora", {"dist": 7.8, "dx": 0.3, "acts": [(0, "mejora", {"face": "happy", "pose": {"armR": -150}})]}),   # 6 se acumula
    ("wall", "curva", {}),                                                                                           # 7
    ("wall", "b_mes", {}),                                                                                           # 8 +35 %
    ("face", "mejora", {"acts": [(0, "mejora", {"face": "happy", "hop": 0.1})]}),                                    # 9 seis meses
    ("wall", "b_6", {}),                                                                                             # 10
    ("st", "mejora", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "mejora", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 11 final del año
    ("wall", "b_37", {"zoom": 3}),                                                                                   # 12
    ("face", "mejora", {"acts": [(0, "mejora", {"face": "shocked", "shake": 0.3})]}),                                # 13 no el doble
    ("wall", "b_doble", {}),                                                                                         # 14
    ("st", "baja", {"dist": 7.6, "dx": 0.3, "acts": [(0, "baja", {"face": "nervous", "pose": {"head": -10}})]}),      # 15 al revés
    ("=",),                                                                                                          # 16
    ("wall", "b_cero", {"zoom": 3}),                                                                                 # 17 casi cero
    ("wall", "chart_vs", {}),                                                                                        # 18 dinero igual
    ("st", "dinero", {"dist": 7.6, "dx": 0.4, "acts": [(0, "dinero", {"face": "nervous", "shake": 0.3})]}),           # 19 gasto hormiga
    ("face", "dinero", {"acts": [(0, "dinero", {"face": "happy", "hop": 0.1})]}),                                    # 20 ahorro
    ("wall", "b_salto", {}),                                                                                         # 21 secreto
    ("=",),                                                                                                          # 22
    ("st", "habitos", {"dist": 7.8, "dx": 0.4, "acts": [(0, "habitos", {"face": "happy", "pose": {"armR": -150}})]}), # 23 elige
    ("=",),                                                                                                          # 24
    ("face", "habitos", {"acts": [(0, "habitos", {"face": "happy", "hop": 0.1})]}),                                  # 25
    ("=",),                                                                                                          # 26
    ("wall", "b_coment", {}),                                                                                        # 27
    ("st", "mejora", {"dist": 8.0, "dx": 0.4, "acts": [(0, "mejora", {"face": "happy", "hop": 0.12})]}),              # 28 próximo
    ("=",),                                                                                                          # 29
    ("face", "mejora", {"acts": [(0, "mejora", {"face": "confused", "pose": {"head": 12}})]}),                       # 30
]
