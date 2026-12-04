# Short 4: tu café de cada mañana te cuesta una casa  (voz: Fernando Martínez)
NAME = "cafe"
TITLE = "Tu CAFÉ de cada mañana te está costando una CASA ☕🏠"
OUTFILE = "Cafe_casa.mp4"
HOOK = ["TU CAFÉ DIARIO", "TE CUESTA UNA CASA"]
TEASER = ("MAÑANA:", "¿CUÁNTO TE PAGA EL BANCO\nPOR UN MILLÓN?")
MARKS = (9, 13, 22)
SEED = 41
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["taza", "casa", "hormigas", "alcancia", "maletin", "curva", ("billetes", "juntos.png", 24, 800, 360, 4)]
BOARDS = {
    "b_mes": ("$50 AL DÍA =", "$1.520\nAL MES"),
    "b_ano": ("AL AÑO", "$18.250"),
    "b_inv": ("CADA MES $1.520 A", "8% AL AÑO", GREEN),
    "b_10": ("EN 10 AÑOS", "$278.000", GREEN),
    "b_20": ("EN 20 AÑOS", "$895.000", GREEN),
    "b_casa": ("20 AÑOS DE CAFÉ ERAN", "CASI\n$900.000", GREEN),
    "b_coment": ("COMENTA", "¿TU GASTO\nHORMIGA?", BLUE),
}
CHARTS = {"chart_cafe": ([365, 530], ["TÚ", "EL TIEMPO"], GREEN, "MILES DE PESOS")}
WALL = ["b_mes.png", "b_ano.png", "b_inv.png", "b_10.png", "curva.png", "b_20.png", "chart_cafe.png", "b_casa.png", "b_coment.png"]
STICKERS_IMG = [("s1520", "$1.520"), ("s18", "$18.250", (255, 140, 120, 255)), ("s278", "$278.000", (140, 240, 160, 255), "up"),
                ("s895", "$895.000", (140, 240, 160, 255), "up"), ("s365", "$365.000")]
STICKERS = [("p2", "s1520", 1.8), ("p4", "s18", 1.8), ("p10", "s278", 2.2), ("p14", "s895", 2.4), ("p15", "s365", 1.8)]
STATIONS = {
    "taza": {"props": [("taza_sobrado.png", 0.8, 1.5, -0.6, "rosa"), ("casa.png", 2.4, -1.9, -1.6, False)], "face": "happy", "hx": 0.2},
    "poco": {"props": [("taza_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "confused"},
    "juntos": {"props": [("juntos.png", 0.95, 1.6, -0.6, False)], "face": "shocked"},
    "hormigas": {"props": [("hormigas.png", 0.6, 1.4, -0.3, False)], "face": "nervous"},
    "alcancia": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "confused"},
    "toma": {"props": [("taza_feliz.png", 0.8, 1.5, -0.6, "rosa")], "face": "happy"},
    "casa": {"props": [("casa.png", 2.6, 1.3, -1.4, False)], "face": "happy", "hx": -1.2},
    "millon": {"props": [("maletin_sobrado.png", 0.8, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "taza", {"dist": 9.2, "dx": -0.1, "zoom": 3, "acts": [(0, "taza", {"face": "happy", "pose": {"armR": -60}}), (2.4, "taza", {"face": "shocked", "shake": 0.5})]}),
    ("face", "taza", {"acts": [(0, "taza", {"face": "shocked"})]}),
    ("wall", "b_mes", {}),
    ("wall", "b_ano", {}),
    ("=",),
    ("st", "poco", {"acts": [(0, "poco", {"face": "confused", "pose": {"armL": 40, "armR": -40}})]}),
    ("st", "juntos", {"acts": [(0, "juntos", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),
    ("st", "hormigas", {"acts": [(0, "hormigas", {"face": "nervous", "pose": {"head": -10}})]}),
    ("prop", "hormigas", {"dx": 1.4, "ay": 0.35, "az": -0.3, "dist": 2.4}),
    ("wall", "b_inv", {"dist": 5.2, "zoom": 2}),
    ("wall", "b_10", {"zoom": 3}),
    ("face", "poco", {"acts": [(0, "poco", {"face": "nervous"})]}),
    ("wall", "curva", {}),
    ("st", "alcancia", {"acts": [(0, "alcancia", {"face": "confused", "pose": {"head": 10}})]}),
    ("wall", "b_20", {}),
    ("wall", "chart_cafe", {}),
    ("=",),
    ("st", "toma", {"acts": [(0, "toma", {"face": "happy", "pose": {"armR": -150}, "hop": 0.12})]}),
    ("prop", "taza", {"dx": 1.5, "ay": 1.7, "dist": 2.6}),
    ("st", "casa", {"dist": 9.8, "ay": 1.4, "acts": [(0, "casa", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.15})]}),
    ("=",),
    ("wall", "b_casa", {}),
    ("wall", "b_coment", {}),
    ("st", "millon", {"zoom": 2, "dist": 7.2, "dx": 0.6, "acts": [(0, "millon", {"face": "confused", "pose": {"head": 10}}), (2.5, "millon", {"face": "shocked", "hop": 0.1})]}),
]
EN = [
    "The fifty-peso coffee you buy every morning|is costing you a house.",
    "And it's no exaggeration.",
    "Fifty pesos a day|is 1,520 a month.",
    "In a year,",
    "eighteen thousand two hundred fifty.",
    "Sounds small,",
    "because you never see it all together.",
    "It leaves your pocket little by little,",
    "like ants.",
    "Now say those 1,520 go every month|into an investment paying eight percent a year.",
    "In ten years you'd have|two hundred seventy-eight thousand pesos.",
    "And look:",
    "here the interest starts|earning its own interest.",
    "In twenty years you wouldn't have double.",
    "You'd have eight hundred ninety-five thousand.",
    "You put in three hundred sixty-five thousand.",
    "Time put in the rest.",
    "It's not about giving up coffee.",
    "It's about knowing what it really costs.",
    "Twenty years of coffee,",
    "invested,",
    "were almost nine hundred thousand pesos.",
    "Comment: what's your money leak?",
    "And tomorrow I'll tell you how much the bank|would pay you a day if you had a million saved.",
]
