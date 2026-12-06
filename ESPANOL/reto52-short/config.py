# Short 28: reto de las 52 semanas  (voz: Fernando Martínez)
NAME = "reto52"
TITLE = "¿Qué pasaría si guardas $50, luego $100… 52 SEMANAS seguidas? 🎯"
OUTFILE = "Reto_52_semanas.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "GUARDAS $50, $100, $150… Y NO PARAS?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI MEJORAS\nSOLO 1 % CADA DÍA?")
MARKS = (8, 13, 21)
SEED = 281
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
CAL = "sueno/cards/calendar.png"
ICONS = ["alcancia", ("billetes", "fajo.png", 10, 560, 260, 13), ("billetes", "fajo_s.png", 4, 360, 160, 5),
         ("pila", "pila.png", 12, 420, 360, 10), ("pila", "pila_s.png", 3, 260, 200, 4)]
BOARDS = {
    "b_cuanto": ("$50, $100, $150…", "¿CUÁNTO\nJUNTAS?", BLUE),
    "b_mas50": ("CADA SEMANA", "+$50"),
    "b_mes1": ("EL PRIMER MES", "$500"),
    "b_mitad": ("A MITAD DE AÑO", "$17.550"),
    "b_ultima": ("SEMANA 52", "$2.600"),
    "b_total": ("AL FINAL DEL AÑO", "$68.900", GREEN),
    "b_52": ("SOLO", "52\nDEPÓSITOS", BLUE),
    "b_dic": ("EL ÚLTIMO MES", "$10.100"),
    "b_fijo": ("OTRA FORMA", "$1.325\nCADA SEMANA", GREEN),
    "b_coment": ("COMENTA", "¿EMPIEZAS\nEN ENERO?", BLUE),
}
CHARTS = {"chart_vs": ([66795, 68900], ["RETO 365 DÍAS", "RETO 52 SEM."], (40, 170, 90, 255), "LO QUE JUNTAS")}
WALL = [n + ".png" for n in BOARDS] + ["chart_vs.png"]
STICKERS_IMG = [("s50", "+$50"), ("s689", "$68.900")]
STICKERS = [("p5", "s50", 1.6), ("p13", "s689", 2.2)]
STATIONS = {
    "guarda": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila_s.png", 0.5, -1.6, -0.4, False)], "face": "happy"},
    "calendario": {"props": [(CAL, 1.0, 1.6, -0.8, False, 0.0), ("fajo_s.png", 0.4, -1.6, -0.4, False)], "face": "neutral"},
    "crece": {"props": [("pila.png", 1.2, 1.6, -0.5, False), ("fajo.png", 0.9, -1.8, -0.4, False)], "face": "happy"},
    "diciembre": {"props": [(CAL, 1.0, 1.6, -0.8, False, 0.0), ("alcancia_susto.png", 0.8, -1.7, -0.4, "rosa")], "face": "nervous"},
    "fijo": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "rosa"), ("fajo.png", 0.8, -1.7, -0.4, False)], "face": "happy"},
}
SHOTS = [
    ("st", "guarda", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "guarda", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("=",),                                                                                                          # 1
    ("face", "guarda", {"acts": [(0, "guarda", {"face": "confused", "pose": {"head": 12}})]}),                       # 2 no paras
    ("wall", "b_cuanto", {"zoom": 3}),                                                                               # 3 ¿cuánto?
    ("wall", "b_mas50", {}),                                                                                         # 4 cada semana
    ("st", "calendario", {"dist": 7.6, "dx": 0.4, "acts": [(0, "calendario", {"face": "neutral", "pose": {"armR": -60}})]}),  # 5 150
    ("=",),                                                                                                          # 6 200
    ("face", "calendario", {"acts": [(0, "calendario", {"face": "happy"})]}),                                        # 7 250
    ("wall", "b_mes1", {}),                                                                                          # 8 primer mes
    ("face", "calendario", {"acts": [(0, "calendario", {"face": "happy", "hop": 0.1})]}),                            # 9 cualquiera puede
    ("wall", "b_mitad", {}),                                                                                         # 10
    ("wall", "b_ultima", {}),                                                                                        # 11
    ("wall", "b_total", {"zoom": 3}),                                                                                # 12
    ("st", "crece", {"dist": 7.6, "dx": 0.3, "zoom": 2, "acts": [(0, "crece", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 13 52 depósitos
    ("wall", "b_52", {}),                                                                                            # 14 uno por semana
    ("wall", "chart_vs", {}),                                                                                        # 15 más que el reto 365
    ("st", "diciembre", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "diciembre", {"face": "shocked", "shake": 0.4})]}),  # 16 y ojo
    ("wall", "b_dic", {"zoom": 3}),                                                                                  # 17
    ("face", "diciembre", {"acts": [(0, "diciembre", {"face": "nervous", "shake": 0.3})]}),                          # 18 diciembre
    ("st", "fijo", {"dist": 8.0, "dx": 0.3, "acts": [(0, "fijo", {"face": "neutral", "pose": {"armR": -60}})]}),      # 19 si te da miedo
    ("=",),                                                                                                          # 20 otra forma
    ("wall", "b_fijo", {}),                                                                                          # 21
    ("=",),                                                                                                          # 22
    ("face", "fijo", {"acts": [(0, "fijo", {"face": "happy", "hop": 0.1})]}),                                        # 23 mismo número
    ("=",),                                                                                                          # 24
    ("st", "calendario", {"dist": 7.8, "dx": 0.4, "acts": [(0, "calendario", {"face": "happy", "pose": {"armR": -150}})]}),  # 25 imprime la tabla
    ("=",),                                                                                                          # 26
    ("wall", "b_coment", {}),                                                                                        # 27
    ("st", "guarda", {"dist": 8.0, "dx": 0.4, "acts": [(0, "guarda", {"face": "happy", "hop": 0.12})]}),              # 28 próximo
    ("=",),                                                                                                          # 29
    ("face", "guarda", {"acts": [(0, "guarda", {"face": "confused", "pose": {"head": 12}})]}),                       # 30
]
