# Short 30: S/ 1.000 al mes por 30 años  (voz: Fernando Martínez)
NAME = "mil30"
TITLE = "¿Qué pasaría si inviertes S/ 1.000 al mes durante 30 AÑOS? 💰"
OUTFILE = "Mil_al_mes_30_anos.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "INVIERTES S/ 1.000 AL MES 30 AÑOS?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI ABRES EL\nNEGOCIO MÁS ABURRIDO?")
MARKS = (6, 15, 20)
SEED = 301
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "banco", "reloj", "maletin", ("billetes", "fajo.png", 10, 560, 260, 13), ("billetes", "fajo_s.png", 4, 360, 160, 5),
         ("pila", "pila.png", 12, 420, 360, 10), ("pila", "pila_s.png", 3, 260, 200, 4)]
BOARDS = {
    "b_360": ("DE TU BOLSILLO", "S/ 360.000"),
    "b_8": ("GANANDO", "8 %\nAL AÑO", BLUE),
    "b_10": ("A LOS 10 AÑOS", "S/ 183.000"),
    "b_20": ("A LOS 20 AÑOS", "S/ 589.000"),
    "b_30": ("A LOS 30 AÑOS", "S/ 1.490.000", GREEN),
    "b_truco": ("EL TRUCO", "EMPEZAR\nHOY", GREEN),
    "b_tu": ("Y TÚ, ¿CUÁNTO", "PODRÍAS\nINVERTIR\nAL MES?", GREEN),
    "b_coment": ("COMENTA", "TU\nNÚMERO", BLUE),
}
CHARTS = {
    "chart_curva": ([183, 589, 1490], ["10 AÑOS", "20", "30"], (40, 170, 90, 255), "MILES DE SOLES"),
    "chart_vs": ([360, 1130], ["PUSISTE TÚ", "PUSO EL INTERÉS"], (40, 170, 90, 255), "MILES DE SOLES"),
    "chart_tarde": ([1490, 589], ["EMPIEZAS HOY", "10 AÑOS TARDE"], (40, 170, 90, 255), "MILES DE SOLES"),
}
WALL = [n + ".png" for n in BOARDS] + ["chart_curva.png", "chart_vs.png", "chart_tarde.png"]
STICKERS_IMG = [("s360", "S/ 360.000"), ("s149", "S/ 1.490.000")]
STICKERS = [("p2", "s360", 1.8), ("p12", "s149", 2.2)]
STATIONS = {
    "invierte": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("fajo_s.png", 0.4, -1.6, -0.4, False)], "face": "happy"},
    "bolsillo": {"props": [("maletin.png", 0.9, 1.5, -0.5, "rosa"), ("pila_s.png", 0.5, -1.6, -0.4, False)], "face": "neutral"},
    "crece": {"props": [("banco_sobrado.png", 1.4, 1.7, -0.8, False), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
    "espera": {"props": [("reloj_susto.png", 0.9, 1.5, -0.6, "rosa"), ("alcancia_susto.png", 0.8, -1.7, -0.4, False)], "face": "nervous"},
}
SHOTS = [
    ("st", "invierte", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "invierte", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "confused", "pose": {"head": 12}})]}),                   # 1 ¿cuánto?
    ("wall", "b_360", {"zoom": 3}),                                                                                  # 2
    ("st", "bolsillo", {"dist": 7.6, "dx": 0.4, "acts": [(0, "bolsillo", {"face": "neutral", "pose": {"armR": -60}})]}),  # 3 ni un sol más
    ("wall", "b_8", {}),                                                                                             # 4 8 %
    ("=",),                                                                                                          # 5 en promedio
    ("wall", "b_10", {}),                                                                                            # 6 10 años
    ("face", "bolsillo", {"acts": [(0, "bolsillo", {"face": "neutral", "pose": {"head": -10}})]}),                   # 7 nada del otro mundo
    ("st", "crece", {"dist": 7.8, "dx": 0.3, "acts": [(0, "crece", {"face": "happy", "pose": {"armR": -150}})]}),     # 8 a los veinte
    ("wall", "b_20", {}),                                                                                            # 9
    ("face", "crece", {"acts": [(0, "crece", {"face": "happy", "hop": 0.1})]}),                                      # 10 se pone serio
    ("wall", "chart_curva", {}),                                                                                     # 11 a los treinta
    ("wall", "b_30", {"zoom": 3}),                                                                                   # 12
    ("wall", "chart_vs", {}),                                                                                        # 13 no los pusiste tú
    ("face", "crece", {"acts": [(0, "crece", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 14 interés compuesto
    ("st", "espera", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "espera", {"face": "shocked", "shake": 0.4})]}),  # 15 y ojo
    ("=",),                                                                                                          # 16
    ("face", "espera", {"acts": [(0, "espera", {"face": "nervous", "shake": 0.3})]}),                                # 17 esperar sale caro
    ("=",),                                                                                                          # 18
    ("wall", "chart_tarde", {}),                                                                                     # 19 menos de la mitad
    ("st", "invierte", {"dist": 7.8, "dx": 0.4, "acts": [(0, "invierte", {"face": "neutral", "pose": {"armR": -60}})]}),  # 20 el truco
    ("wall", "b_truco", {}),                                                                                         # 21
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "happy", "hop": 0.1})]}),                                # 22 no tocarlo
    ("wall", "b_tu", {"zoom": 3}),                                                                                 # 23 ¿y tú,
    ("=",),                                                                                                          # 24 cuánto
    ("wall", "b_coment", {}),                                                                                        # 24
    ("st", "invierte", {"dist": 8.0, "dx": 0.4, "acts": [(0, "invierte", {"face": "happy", "hop": 0.12})]}),          # 25 próximo
    ("=",),                                                                                                          # 26
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "confused", "pose": {"head": 12}})]}),                   # 27
]
