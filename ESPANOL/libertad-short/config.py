# Short 23: vivir de tus intereses (regla del 4 %)  (voz: Fernando Martínez)
NAME = "libertad"
TITLE = "¿Qué pasaría si nunca más tuvieras que trabajar? ¿Cuánto necesitas? 🏖️💸"
OUTFILE = "Libertad.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "NUNCA MÁS TUVIERAS QUE TRABAJAR?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI TIENES DOS\nDEUDAS Y SOLO $3.000?")
MARKS = (4, 10, 20)
SEED = 231
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["casa", "taza", "alcancia", "banco", "maletin", "tarjeta", ("billetes", "fajo.png", 10, 560, 260, 11), ("pila", "pila.png", 12, 420, 360, 8)]
BOARDS = {
    "b_mes": ("PARA VIVIR TRANQUILO", "$20.000\nAL MES"),
    "b_anio": ("AL AÑO", "$240.000"),
    "b_regla": ("LA REGLA DEL", "4 %", BLUE),
    "b_cuenta": ("HAZ LA CUENTA", "$240.000\n÷ 4 %"),
    "b_6m": ("NECESITAS", "$6.000.000"),
    "b_4000": ("INVIERTES AL MES", "$4.000", GREEN),
    "b_30": ("AL 8 % EN 30 AÑOS", "CASI\n$6 MILLONES", GREEN),
    "b_tarde": ("SI EMPIEZAS 10 AÑOS TARDE", "+$10.000\nAL MES"),
    "b_tiempo": ("EL QUE TRABAJA", "EL\nTIEMPO", BLUE),
    "b_riesgo": ("OJO", "SUBEN\nY BAJAN"),
    "b_coment": ("COMENTA", "¿CUÁNTO\nNECESITAS\nAL MES?", BLUE),
}
CHARTS = {"chart_tarde": ([4026, 10186], ["EMPIEZAS YA", "10 AÑOS TARDE"], (220, 60, 70, 255), "AL MES PARA $6 M")}
WALL = [n + ".png" for n in BOARDS] + ["chart_tarde.png"]
STICKERS_IMG = [("s6m", "$6.000.000"), ("s10k", "+$10.000 AL MES", (255, 140, 120, 255), "x")]
STICKERS = [("p10", "s6m", 2.2), ("p19", "s10k", 2.2)]
STATIONS = {
    "libre": {"props": [("casa.png", 1.8, 2.0, -1.0, False), ("taza.png", 0.6, -1.6, -0.5, False)], "face": "happy"},
    "oficina": {"props": [("maletin_susto.png", 0.9, 1.4, -0.4, False)], "face": "nervous"},
    "monton": {"props": [("pila.png", 1.2, 1.6, -0.5, False), ("fajo.png", 0.9, -1.8, -0.4, False)], "face": "shocked"},
    "invierte": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("banco_feliz.png", 1.6, -2.1, -1.0, False)], "face": "happy"},
}
SHOTS = [
    ("st", "libre", {"dist": 8.4, "dx": 0.4, "zoom": 4, "acts": [(0, "libre", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "libre", {"acts": [(0, "libre", {"face": "confused", "pose": {"head": 12}})]}),                         # 1 ¿cuánto?
    ("wall", "b_mes", {}),                                                                                           # 2 20.000
    ("wall", "b_anio", {}),                                                                                          # 3 240.000
    ("st", "oficina", {"dist": 7.6, "dx": 0.5, "acts": [(0, "oficina", {"face": "neutral", "pose": {"armR": -60}})]}),  # 4 una regla
    ("wall", "b_regla", {"zoom": 3}),                                                                                # 5 4 %
    ("st", "invierte", {"dist": 8.2, "dx": 0.3, "acts": [(0, "invierte", {"face": "happy", "pose": {"armR": -60}})]}),  # 6 sacar cada año
    ("=",),                                                                                                          # 7 sin que se acabe
    ("wall", "b_cuenta", {}),                                                                                        # 8 haz la cuenta
    ("=",),                                                                                                          # 9
    ("wall", "b_6m", {"zoom": 3}),                                                                                   # 10 6 millones
    ("st", "monton", {"dist": 8.0, "dx": 0.3, "acts": [(0, "monton", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 11 imposible
    ("face", "monton", {"acts": [(0, "monton", {"face": "confused", "pose": {"head": 12}})]}),                       # 12 cajón
    ("wall", "b_4000", {}),                                                                                          # 13 4.000
    ("st", "invierte", {"dist": 7.4, "dx": 0.5, "zoom": 2, "acts": [(0, "invierte", {"face": "happy", "hop": 0.1})]}),  # 14 8 %
    ("wall", "b_30", {"zoom": 3}),                                                                                   # 15 casi 6 M
    ("st", "oficina", {"dist": 7.0, "zoom": 2, "acts": [(0, "oficina", {"face": "nervous", "shake": 0.3})]}),        # 16 y ojo
    ("wall", "b_tarde", {}),                                                                                         # 17 diez años tarde
    ("wall", "chart_tarde", {}),                                                                                     # 18
    ("=",),                                                                                                          # 19 más de diez mil
    ("wall", "b_tiempo", {"zoom": 3}),                                                                               # 20 el tiempo
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "neutral"})]}),                                          # 21 no es magia
    ("wall", "b_riesgo", {}),                                                                                        # 22 no garantizado
    ("=",),                                                                                                          # 23 suben y bajan
    ("st", "libre", {"dist": 7.8, "dx": 0.5, "acts": [(0, "libre", {"face": "happy", "pose": {"armR": -150}})]}),     # 24 el número existe
    ("=",),                                                                                                          # 25
    ("wall", "b_coment", {}),                                                                                        # 26 comenta
    ("st", "monton", {"dist": 7.6, "dx": 0.4, "acts": [(0, "monton", {"face": "confused", "pose": {"head": 12}})]}),  # 27 próximo
    ("face", "monton", {"acts": [(0, "monton", {"face": "nervous", "shake": 0.3})]}),                                # 28
]
