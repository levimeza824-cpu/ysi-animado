# Short 27: la regla 50/30/20 con $12.000  (voz: Fernando Martínez)
NAME = "regla503020"
TITLE = "¿Qué pasaría si ganas $12.000 y los repartes con UNA regla? 📊"
OUTFILE = "Regla_50_30_20.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "GANAS $12.000 Y USAS 1 REGLA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI GUARDAS $50,\nLUEGO $100… Y NO PARAS?")
MARKS = (5, 17, 26)
SEED = 271
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["maletin", "casa", "auto", "telefono", "taza", "alcancia", ("billetes", "fajo.png", 10, 560, 260, 13),
         ("billetes", "fajo_s.png", 4, 360, 160, 5), ("pila", "pila.png", 12, 420, 360, 10)]
BOARDS = {
    "b_regla": ("LA REGLA", "50 · 30 · 20", BLUE),
    "b_50": ("50 % · LO NECESARIO", "$6.000"),
    "b_30": ("30 % · TUS GUSTOS", "$3.600", BLUE),
    "b_20": ("20 % · PARA TI", "$2.400", GREEN),
    "b_dia": ("EL DÍA DE PAGO", "PRIMERO\nTÚ", GREEN),
    "b_anio": ("EN UN AÑO", "$28.800"),
    "b_10a": ("EN 10 AÑOS AL 8 %", "CASI\n$440.000", GREEN),
    "b_10": ("SI NO TE ALCANZA", "EMPIEZA\nCON 10 %", BLUE),
    "b_coment": ("COMENTA", "¿QUÉ SE TE\nVA MÁS\nRÁPIDO?", BLUE),
}
CHARTS = {"chart_reparto": ([6000, 3600, 2400], ["NECESARIO", "GUSTOS", "PARA TI"], (70, 150, 230, 255), "TUS $12.000")}
WALL = [n + ".png" for n in BOARDS] + ["chart_reparto.png"]
STICKERS_IMG = [("s12", "$12.000"), ("s440", "$440.000")]
STICKERS = [("p1", "s12", 1.8), ("p25", "s440", 2.2)]
STATIONS = {
    "sueldo": {"props": [("maletin_feliz.png", 0.9, 1.3, -0.4, "azul"), ("fajo.png", 0.8, -1.7, -0.4, False)], "face": "happy"},
    "necesario": {"props": [("casa.png", 2.4, 1.6, -1.4, False), ("auto_sobrado.png", 1.4, -2.2, -1.0, False)], "face": "neutral", "hx": -0.4},
    "gustos": {"props": [("telefono_feliz.png", 0.9, 1.3, -0.4, "rosa"), ("taza_feliz.png", 0.6, -1.6, -0.4, False)], "face": "happy"},
    "ti": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila.png", 0.9, -1.7, -0.5, False)], "face": "happy"},
    "finmes": {"props": [("alcancia_susto.png", 0.8, 1.3, -0.4, "rosa"), ("fajo_s.png", 0.4, -1.6, -0.4, False)], "face": "nervous"},
}
SHOTS = [
    ("st", "sueldo", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "sueldo", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "sueldo", {"acts": [(0, "sueldo", {"face": "confused", "pose": {"head": 12}})]}),                       # 1 ¿cuánto para ti?
    ("wall", "b_regla", {"zoom": 3}),                                                                                # 2 50
    ("wall", "chart_reparto", {}),                                                                                   # 3 30
    ("=",),                                                                                                          # 4 20
    ("wall", "b_50", {}),                                                                                            # 5
    ("=",),                                                                                                          # 6
    ("st", "necesario", {"dist": 8.6, "dx": 0.0, "acts": [(0, "necesario", {"face": "neutral", "pose": {"armR": -60}})]}),  # 7 lo necesario
    ("=",),                                                                                                          # 8 renta
    ("face", "necesario", {"acts": [(0, "necesario", {"face": "confused", "pose": {"head": 12}})]}),                 # 9 comida
    ("=",),                                                                                                          # 10 transporte
    ("wall", "b_30", {}),                                                                                            # 11
    ("=",),                                                                                                          # 12
    ("st", "gustos", {"dist": 7.8, "dx": 0.4, "acts": [(0, "gustos", {"face": "happy", "hop": 0.12})]}),              # 13 gustos
    ("=",),                                                                                                          # 14 salir
    ("face", "gustos", {"acts": [(0, "gustos", {"face": "happy", "pose": {"armR": -150}})]}),                        # 15 ropa
    ("=",),                                                                                                          # 16 series
    ("wall", "b_20", {"zoom": 3}),                                                                                   # 17
    ("=",),                                                                                                          # 18
    ("st", "ti", {"dist": 8.0, "dx": 0.3, "acts": [(0, "ti", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),  # 19 para ti
    ("st", "finmes", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "finmes", {"face": "shocked", "shake": 0.4})]}),  # 20 y ojo
    ("wall", "b_dia", {}),                                                                                           # 21 día de pago
    ("face", "finmes", {"acts": [(0, "finmes", {"face": "nervous", "shake": 0.3})]}),                                # 22 fin de mes
    ("=",),                                                                                                          # 23 nunca sobra
    ("wall", "b_anio", {}),                                                                                          # 24
    ("st", "ti", {"dist": 7.4, "dx": 0.5, "zoom": 2, "acts": [(0, "ti", {"face": "happy", "hop": 0.1})]}),            # 25 inviertes
    ("wall", "b_10a", {"zoom": 3}),                                                                                  # 26
    ("st", "necesario", {"dist": 7.6, "dx": 0.2, "acts": [(0, "necesario", {"face": "nervous", "shake": 0.3})]}),    # 27 renta
    ("face", "necesario", {"acts": [(0, "necesario", {"face": "neutral"})]}),                                        # 28 no te castigues
    ("wall", "b_10", {}),                                                                                            # 29
    ("st", "ti", {"dist": 8.0, "dx": 0.3, "acts": [(0, "ti", {"face": "neutral", "pose": {"armR": -60}})]}),          # 30 lo importante
    ("=",),                                                                                                          # 31 cada peso
    ("wall", "b_coment", {}),                                                                                        # 32 comenta
    ("st", "sueldo", {"dist": 8.0, "dx": 0.4, "acts": [(0, "sueldo", {"face": "happy", "hop": 0.12})]}),              # 33 próximo
    ("=",),                                                                                                          # 34
    ("=",),                                                                                                          # 35
    ("face", "sueldo", {"acts": [(0, "sueldo", {"face": "confused", "pose": {"head": 12}})]}),                       # 36
    ("=",),                                                                                                          # 37
]
