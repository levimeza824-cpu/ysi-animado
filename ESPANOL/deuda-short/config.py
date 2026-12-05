# Short 19: deuda sin pagar 5 años (interés compuesto en contra)  (voz: Fernando Martínez)
NAME = "deuda"
TITLE = "¿Qué pasaría si NO pagas una deuda en 5 años? 💀💸"
OUTFILE = "Deuda_sin_pagar.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "NO PAGAS TU DEUDA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI COMPRAS\nUNA CASA A CRÉDITO?")
MARKS = (5, 12, 25)
SEED = 191
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["tarjeta", "banco", "alcancia", "casa", ("billetes", "fajo.png", 10, 560, 260, 4), ("pila", "pila.png", 9, 420, 330, 6)]
BOARDS = {
    "b_deuda": ("TU DEUDA", "$10.000"),
    "b_4": ("LA TARJETA COBRA", "4%\nAL MES"),
    "b_mes1": ("MES 1", "$10.400"),
    "b_ano1": ("AÑO 1", "$16.010"),
    "b_ano2": ("AÑO 2", "$25.633"),
    "b_ano3": ("AÑO 3", "$41.039"),
    "b_ano5": ("AÑO 5", "$105.196"),
    "b_10x": ("LO QUE PEDISTE", "×10"),
    "b_paga": ("TIENES DEUDA", "PÁGALA\nPRIMERO", GREEN),
    "b_llama": ("NO PUEDES PAGAR", "LLAMA AL\nBANCO", BLUE),
    "b_coment": ("COMENTA", "¿DEJASTE\nCRECER UNA\nDEUDA?", BLUE),
}
CHARTS = {"chart_deuda": ([10400, 16010, 25633, 41039, 105196], ["MES 1", "AÑO 1", "AÑO 2", "AÑO 3", "AÑO 5"], (220, 60, 70, 255), "LO QUE DEBES")}
WALL = [n + ".png" for n in BOARDS] + ["chart_deuda.png"]
STICKERS_IMG = [("s4", "4% AL MES", (255, 140, 120, 255), "x"), ("s105", "$105.196", (255, 140, 120, 255), "x")]
STICKERS = [("p1", "s4", 2.0), ("p13", "s105", 2.4)]
STATIONS = {
    "deuda": {"props": [("tarjeta_sobrado.png", 0.8, 1.6, -0.5, "rosa")], "face": "nervous"},
    "crece": {"props": [("fajo.png", 0.5, 1.5, -0.4, "rosa"), ("tarjeta_enojado.png", 0.6, -1.5, -0.5, False)], "face": "shocked"},
    "monton": {"props": [("pila.png", 1.1, 1.8, -0.6, False), ("tarjeta_sobrado.png", 0.6, -1.6, -0.5, False)], "face": "shocked", "hx": -0.2,
               "extra": [("cobra", "x_collector", -1.4, "neutral")]},
    "ahorro": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "banco": {"props": [("banco_feliz.png", 2.0, 2.2, -1.0, False)], "face": "happy", "hx": -0.4},
    "casa": {"props": [("casa.png", 1.8, 2.0, -1.0, False)], "face": "confused"},
}
SHOTS = [
    ("st", "deuda", {"dist": 7.4, "dx": 0.6, "zoom": 4, "acts": [(0, "deuda", {"face": "nervous", "pose": {"armR": -60}})]}),        # 0 ¿qué pasaría si…?
    ("wall", "b_4", {}),                                                                                                           # 1
    ("face", "deuda", {"acts": [(0, "deuda", {"face": "confused", "pose": {"head": 12}})]}),                                       # 2 suena poco
    ("prop", "deuda", {"dx": 1.6, "ay": 1.95, "az": -0.5, "dist": 2.8}),                                                          # 3 se suma
    ("st", "crece", {"dist": 7.2, "dx": 0.3, "acts": [(0, "crece", {"face": "shocked", "shake": 0.3})]}),                          # 4 intereses sobre intereses
    ("wall", "b_mes1", {}),                                                                                                        # 5
    ("wall", "b_ano1", {}),                                                                                                        # 6 al primer año
    ("=",),                                                                                                                        # 7
    ("wall", "b_ano2", {}),                                                                                                        # 8
    ("=",),                                                                                                                        # 9
    ("wall", "b_ano3", {}),                                                                                                        # 10
    ("=",),                                                                                                                        # 11
    ("wall", "chart_deuda", {"zoom": 3}),                                                                                          # 12 a los cinco años
    ("wall", "b_ano5", {"zoom": 3}),                                                                                               # 13 105 mil
    ("st", "monton", {"dist": 8.4, "dx": 0.2, "acts": [(0, "monton", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 14 diez veces
    ("face", "cobra", {"acts": [(0, "cobra", {"face": "neutral"})]}),                                                              # 15 cobranza
    ("st", "ahorro", {"dist": 7.6, "dx": 0.6, "acts": [(0, "ahorro", {"face": "happy", "hop": 0.12})]}),                           # 16 y ojo
    ("prop", "ahorro", {"dx": 1.5, "ay": 1.9, "az": -0.6, "dist": 2.8}),                                                          # 17 interés compuesto
    ("face", "monton", {"acts": [(0, "monton", {"face": "nervous"})]}),                                                            # 18 juega en tu contra
    ("wall", "b_paga", {}),                                                                                                        # 19 por eso
    ("=",),                                                                                                                        # 20
    ("=",),                                                                                                                        # 21
    ("st", "banco", {"dist": 8.6, "dx": 0.6, "acts": [(0, "banco", {"face": "happy", "pose": {"armR": -70}})]}),                   # 22 si no puedes
    ("wall", "b_llama", {}),                                                                                                       # 23
    ("wall", "b_10x", {"zoom": 3}),                                                                                                # 24 10 mil → 105 mil
    ("wall", "b_coment", {}),                                                                                                      # 25
    ("st", "casa", {"dist": 8.4, "dx": 0.6, "zoom": 2, "acts": [(0, "casa", {"face": "confused", "pose": {"head": 12}})]}),         # 26 próximo video
    ("face", "casa", {"acts": [(0, "casa", {"face": "shocked", "shake": 0.4})]}),                                                  # 27
]
