# Short 7: la inflación se come tu dinero  (voz: Fernando Martínez)
NAME = "inflacion"
TITLE = "Guardar dinero bajo el COLCHÓN te hace más POBRE 🛏️🔥"
OUTFILE = "Inflacion_colchon.mp4"
HOOK = ["¿GUARDAS DINERO", "BAJO EL COLCHÓN?"]
TEASER = ("MAÑANA:", "2 AMIGOS, MISMO AHORRO…\n4 MILLONES DE DIFERENCIA")
MARKS = (12, 20, 25)
SEED = 71
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["cama", "casa", "alcancia", ("billetes", "fajo.png", 12, 600, 280, 3), ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_inf": ("EL LADRÓN SE LLAMA", "INFLACIÓN"),
    "b_4": ("LOS PRECIOS SUBEN", "4% AL AÑO"),
    "b_hoy": ("HOY, LA DESPENSA", "$100"),
    "b_ano": ("EL AÑO QUE VIENE", "$104"),
    "b_10": ("EN 10 AÑOS, $100 COMPRAN", "$68"),
    "b_20": ("EN 20 AÑOS", "$45"),
    "b_crece": ("TU DINERO DEBE CRECER", "MÁS QUE\nLOS PRECIOS", GREEN),
    "b_coment": ("COMENTA", "¿CUÁNTO TIEMPO\nLLEVA AHÍ?", BLUE),
}
CHARTS = {"chart_poder": ([100, 82, 68, 56, 46], ["HOY", "5 AÑOS", "10", "15", "20"], (220, 60, 70, 255), "LO QUE COMPRAN $100")}
WALL = ["b_inf.png", "b_4.png", "b_hoy.png", "b_ano.png", "chart_poder.png", "b_10.png", "b_20.png", "b_crece.png", "b_coment.png"]
STICKERS_IMG = [("s100", "$100"), ("s104", "$104", (255, 140, 120, 255), "up"), ("s68", "$68", (255, 140, 120, 255), "x"), ("s45", "$45", (255, 140, 120, 255), "x")]
STICKERS = [("p5", "s100", 1.6), ("p7", "s104", 1.8), ("p17", "s68", 2.2), ("p19", "s45", 2.2)]
STATIONS = {
    "colchon": {"props": [("cama.png", 1.1, 0.6, -0.8, False), ("fajo_s.png", 0.3, 1.0, -0.5, False, 0.62)], "hx": -1.0, "face": "nervous"},
    "siguen": {"props": [("fajo.png", 0.5, 1.5, -0.6, "rosa")], "face": "confused"},
    "silencio": {"props": [("fajo.png", 0.5, 1.4, -0.3, False)], "face": "shocked"},
    "perdio": {"props": [("fajo_s.png", 0.3, 1.3, -0.3, False)], "face": "shocked"},
    "guardar": {"props": [("alcancia_susto.png", 0.8, 1.5, -0.6, "azul")], "face": "confused"},
    "pobre": {"props": [], "face": "ojeras"},
    "casa": {"props": [("casa.png", 2.6, 1.3, -1.4, False)], "face": "confused", "hx": -1.2},
    "amigos": {"props": [("alcancia_feliz.png", 0.8, 0.0, -0.9, "rosa")], "hx": -1.2, "face": "happy", "extra": [("amigos_b", "x_town0", 1.2, "happy", True)]},
}
SHOTS = [
    ("st", "colchon", {"dist": 7.4, "dx": 0.0, "zoom": 4, "acts": [(0, "colchon", {"face": "nervous", "pose": {"armR": -40}})]}),
    ("face", "colchon", {"acts": [(0, "colchon", {"face": "shocked", "shake": 0.4})]}),
    ("=",),
    ("wall", "b_inf", {}),
    ("wall", "b_4", {}),
    ("wall", "b_hoy", {}),
    ("=",),
    ("wall", "b_ano", {}),
    ("=",),
    ("st", "siguen", {"dist": 7.4, "dx": 0.4, "acts": [(0, "siguen", {"face": "confused", "pose": {"armR": -70}})]}),
    ("=",),
    ("face", "siguen", {"acts": [(0, "siguen", {"face": "nervous"})]}),
    ("st", "silencio", {"acts": [(0, "silencio", {"face": "shocked", "pose": {"armL": 40, "armR": -40}})]}),
    ("=",),
    ("prop", "siguen", {"dx": 1.5, "ay": 1.55, "dist": 2.4}),
    ("wall", "chart_poder", {}),
    ("wall", "b_10", {"zoom": 3}),
    ("=",),
    ("wall", "b_20", {}),
    ("=",),
    ("st", "perdio", {"acts": [(0, "perdio", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.6})]}),
    ("st", "guardar", {"acts": [(0, "guardar", {"face": "confused", "pose": {"head": 10}})]}),
    ("wall", "b_crece", {}),
    ("st", "pobre", {"dist": 5.6, "acts": [(0, "pobre", {"face": "ojeras", "pose": {"head": 12, "armL": 20, "armR": -20}})]}),
    ("=",),
    ("st", "casa", {"dist": 9.6, "ay": 1.4, "acts": [(0, "casa", {"face": "confused", "pose": {"armR": -60}})]}),
    ("wall", "b_coment", {}),
    ("st", "amigos", {"dist": 8.2, "dx": 0.0, "zoom": 2, "acts": [(0, "amigos", {"face": "happy", "hop": 0.1}), (0.4, "amigos_b", {"face": "happy", "hop": 0.1})]}),
]
EN = [
    "If you keep your money under the mattress,",
    "someone is stealing it.",
    "And it's not a thief.",
    "It's inflation.",
    "Say prices go up four percent a year.",
    "Today,",
    "a hundred pesos buys you a small bag of groceries.",
    "Next year,",
    "those same groceries cost a hundred and four.",
    "Your hundred pesos are still there,",
    "all of them.",
    "But they're not enough anymore.",
    "And look:",
    "this happens in silence.",
    "Nobody takes a single bill from you.",
    "What you can buy with it just shrinks.",
    "In ten years,",
    "your hundred pesos buy what costs sixty-eight today.",
    "In twenty years,",
    "what costs forty-five today.",
    "You lost more than half without spending anything.",
    "That's why saving isn't enough.",
    "Your money has to grow|at least as fast as prices.",
    "If not,",
    "every year you're a little poorer.",
    "Do you keep money at home?",
    "Comment how long it's been there.",
    "And tomorrow I'll tell you why two friends who save the same|end up four million apart.",
]
