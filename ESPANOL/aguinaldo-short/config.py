# Short 10: el aguinaldo  (voz: Fernando Martínez)
NAME = "aguinaldo"
TITLE = "¿En qué se te va el AGUINALDO? Invertido, serían casi $700,000 🎁"
OUTFILE = "Aguinaldo.mp4"
HOOK = ["¿EN QUÉ SE VA", "TU AGUINALDO?"]
TEASER = ("MAÑANA:", "CUÁNTO VALE DE VERDAD\nUNA HORA DE TU TRABAJO")
MARKS = (8, 13, 23)
SEED = 101
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "maletin", "curva", ("billetes", "fajo.png", 12, 600, 280, 3), ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_regalos": ("REGALOS · CENA · PANTALLA", "Y LISTO"),
    "b_6000": ("TU AGUINALDO", "$6.000"),
    "b_8": ("CADA DICIEMBRE, AL", "8% AL AÑO", GREEN),
    "b_10": ("EN 10 AÑOS", "$86.000", GREEN),
    "b_20": ("EN 20 AÑOS", "$274.000", GREEN),
    "b_30": ("EN 30 AÑOS", "CASI\n$700.000", GREEN),
    "b_mitad": ("CON LA MITAD", "$340.000", GREEN),
    "b_coment": ("COMENTA", "¿QUÉ HARÁS\nCON TU\nAGUINALDO?", BLUE),
}
CHARTS = {"chart_ag": ([180, 500], ["TÚ", "EL TIEMPO"], GREEN, "MILES DE PESOS")}
WALL = ["b_regalos.png", "b_6000.png", "b_8.png", "b_10.png", "b_20.png", "b_30.png", "chart_ag.png", "b_mitad.png", "curva.png", "b_coment.png"]
STICKERS_IMG = [("s6000", "$6.000"), ("s700", "$700.000", (140, 240, 160, 255), "up"), ("s180", "TÚ PUSISTE $180.000"), ("s340", "$340.000", (140, 240, 160, 255), "up")]
STICKERS = [("p6", "s6000", 1.8), ("p14", "s700", 2.2), ("p15", "s180", 2.0), ("p20", "s340", 2.0)]
STATIONS = {
    "llega": {"props": [("fajo.png", 0.5, 1.5, -0.6, "rosa")], "face": "happy"},
    "enero": {"props": [("fajo_s.png", 0.3, 1.3, -0.3, False)], "face": "confused"},
    "invierte": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "mitad": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "rosa"), ("fajo_s.png", 0.3, -1.3, -0.3, False)], "face": "happy"},
    "tiempo": {"props": [("maletin_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "hora": {"props": [("sueno/cards/calendar.png", 1.0, 1.6, -0.8, False, 0.0)], "face": "ojeras"},
}
SHOTS = [
    ("st", "llega", {"dist": 7.4, "dx": 0.4, "zoom": 4, "acts": [(0, "llega", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.15})]}),
    ("st", "enero", {"acts": [(0, "enero", {"face": "confused", "pose": {"armL": 110, "armR": -110}})]}),
    ("wall", "b_regalos", {"dist": 4.8, "zoom": 3}),
    ("=",),
    ("=",),
    ("=",),
    ("wall", "b_6000", {}),
    ("face", "enero", {"acts": [(0, "enero", {"face": "nervous"})]}),
    ("st", "invierte", {"acts": [(0, "invierte", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_8", {}),
    ("wall", "b_10", {}),
    ("wall", "b_20", {}),
    ("=",),
    ("wall", "b_30", {}),
    ("=",),
    ("wall", "chart_ag", {}),
    ("=",),
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "shocked"})]}),
    ("st", "mitad", {"dist": 8.0, "dx": 0.3, "acts": [(0, "mitad", {"face": "happy", "pose": {"armR": -60}})]}),
    ("wall", "b_mitad", {}),
    ("=",),
    ("st", "tiempo", {"acts": [(0, "tiempo", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("wall", "curva", {"dist": 4.8, "zoom": 3}),
    ("wall", "b_coment", {}),
    ("st", "hora", {"dist": 7.2, "zoom": 2, "acts": [(0, "hora", {"face": "ojeras", "pose": {"head": 12}}), (3.0, "hora", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
    ("=",),
]
EN = [
    "This month your Christmas bonus arrives.",
    "And by January you won't know where it went.",
    "Gifts,",
    "dinner,",
    "a TV on sale,",
    "and that's it.",
    "Say your bonus is six thousand pesos.",
    "Doesn't seem like enough to change your life.",
    "But imagine that every December you invest those six thousand,",
    "at eight percent a year.",
    "In ten years you'd have eighty-six thousand.",
    "In twenty,",
    "two hundred seventy-four thousand.",
    "And in thirty years,",
    "almost seven hundred thousand pesos.",
    "You only put in a hundred eighty thousand.",
    "Time did the rest.",
    "And look:",
    "you don't have to invest all of it.",
    "With half,",
    "it would already be almost three hundred forty thousand.",
    "December is the only month you get extra money without asking.",
    "The question is whether it's gone in a week|or works thirty years for you.",
    "Comment what you'll do with your bonus this year.",
    "And tomorrow I'll show you what an hour of your work|is really worth.",
    "Spoiler:",
    "less than you think.",
]
