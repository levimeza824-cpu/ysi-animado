# Short 11: cuánto vale tu hora  (voz: Fernando Martínez)
NAME = "hora"
TITLE = "¿Cuánto vale DE VERDAD una hora de tu trabajo? ⏰"
OUTFILE = "Hora_trabajo.mp4"
HOOK = ["¿CUÁNTO VALE", "TU HORA?"]
TEASER = ("MAÑANA:", "LAS SUSCRIPCIONES QUE\nOLVIDASTE")
MARKS = (6, 19, 28)
SEED = 111
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["reloj", "maletin", "tarjeta", ("telefono", "OFERTA", "$500"), ("billetes", "fajo.png", 12, 600, 280, 3)]
BOARDS = {
    "b_12000": ("TU SUELDO", "$12.000"),
    "b_208": ("48 H A LA SEMANA", "208 HORAS\nAL MES"),
    "b_57": ("$12.000 ÷ 208 =", "$57"),
    "b_10h": ("IDA Y VUELTA", "+10 HORAS\nCADA SEMANA"),
    "b_251": ("CON EL TRANSPORTE", "251 HORAS"),
    "b_48": ("$12.000 ÷ 251 =", "$48"),
    "b_500": ("ALGO DE $500", "10 HORAS\nDE TU VIDA"),
    "b_coment": ("COMENTA", "¿CUÁNTO\nTARDAS EN\nLLEGAR?", BLUE),
}
CHARTS = {"chart_hora": ([57, 48], ["SIN CAMINO", "REAL"], (230, 60, 70, 255), "PESOS POR HORA")}
WALL = ["b_12000.png", "b_208.png", "b_57.png", "b_10h.png", "b_251.png", "b_48.png", "chart_hora.png", "b_500.png", "b_coment.png"]
STICKERS_IMG = [("s57", "$57 / HORA"), ("s10h", "+10 HORAS", (255, 140, 120, 255), "x"), ("s48", "$48 / HORA", (255, 140, 120, 255), "x")]
STICKERS = [("p7", "s57", 2.0), ("p13", "s10h", 1.8), ("p20", "s48", 2.0)]
STATIONS = {
    "sueldo": {"props": [("fajo.png", 0.5, 1.5, -0.6, "rosa")], "face": "happy"},
    "trabajo": {"props": [("maletin_susto.png", 0.8, 1.5, -0.6, "azul")], "face": "ojeras"},
    "camino": {"props": [("reloj_susto.png", 1.3, 1.7, -0.6, False)], "face": "nervous"},
    "vida": {"props": [("reloj_dormido.png", 0.9, 1.5, -0.6, "rosa")], "face": "ojeras"},
    "compra": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "azul")], "face": "happy"},
    "suscrip": {"props": [("tarjeta_sobrado.png", 0.7, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "sueldo", {"dist": 7.6, "dx": 0.4, "zoom": 4, "acts": [(0, "sueldo", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("face", "sueldo", {"acts": [(0, "sueldo", {"face": "happy"})]}),
    ("face", "sueldo", {"acts": [(0, "sueldo", {"face": "shocked", "shake": 0.4})]}),
    ("wall", "b_12000", {}),
    ("st", "trabajo", {"acts": [(0, "trabajo", {"face": "ojeras", "pose": {"head": 12}})]}),
    ("wall", "b_208", {}),
    ("wall", "b_57", {"zoom": 3}),
    ("=",),
    ("face", "trabajo", {"acts": [(0, "trabajo", {"face": "happy"})]}),
    ("=",),
    ("st", "camino", {"dist": 7.6, "acts": [(0, "camino", {"face": "nervous", "shake": 0.4})]}),
    ("prop", "camino", {"dx": 1.7, "ay": 0.65, "dist": 3.0}),
    ("wall", "b_10h", {}),
    ("=",),
    ("st", "vida", {"acts": [(0, "vida", {"face": "ojeras", "pose": {"head": 10}})]}),
    ("face", "vida", {"acts": [(0, "vida", {"face": "shocked"})]}),
    ("wall", "b_251", {}),
    ("=",),
    ("=",),
    ("wall", "b_48", {"zoom": 3}),
    ("=",),
    ("face", "trabajo", {"acts": [(0, "trabajo", {"face": "shocked", "shake": 0.4})]}),
    ("wall", "chart_hora", {}),
    ("st", "compra", {"acts": [(0, "compra", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("face", "compra", {"acts": [(0, "compra", {"face": "confused", "pose": {"head": 12}})]}),
    ("wall", "b_500", {}),
    ("face", "camino", {"acts": [(0, "camino", {"face": "shocked"})]}),
    ("wall", "b_48", {}),
    ("wall", "b_coment", {}),
    ("st", "suscrip", {"dist": 7.2, "zoom": 2, "acts": [(0, "suscrip", {"face": "confused", "pose": {"head": 12}}), (1.5, "suscrip", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "If you earn twelve thousand pesos a month,",
    "you think your hour is worth fifty-seven pesos.",
    "It's worth less.",
    "Let's do the math.",
    "You work forty-eight hours a week.",
    "That's about two hundred eight hours a month.",
    "Twelve thousand divided by two hundred eight:",
    "fifty-seven pesos an hour.",
    "So far,",
    "so good.",
    "But look:",
    "your boss doesn't pay for the commute.",
    "If it takes an hour there and an hour back,",
    "that's ten more hours every week.",
    "Those hours are your life too.",
    "And you don't get paid for them.",
    "With the commute,",
    "it's no longer two hundred eight hours a month.",
    "It's two hundred fifty-one.",
    "Twelve thousand divided by two hundred fifty-one:",
    "forty-eight pesos.",
    "And look:",
    "that's before paying the fare.",
    "So next time something costs five hundred pesos,",
    "think:",
    "that's more than ten hours of my life.",
    "Counting the commute,",
    "your real hour is worth forty-eight pesos.",
    "Comment how long it takes you to get to work.",
    "And tomorrow:",
    "the subscriptions you forgot|that are costing you a fortune.",
]
