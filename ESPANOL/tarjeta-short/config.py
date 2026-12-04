# Short 2: ¿Y si solo pagas el mínimo de tu tarjeta?  (voz: Fernando Martínez, 925 créditos)
NAME = "tarjeta"
TITLE = "¿Y si SOLO pagas el MÍNIMO de tu tarjeta? 💳"
OUTFILE = "Pago_minimo_tarjeta.mp4"
HOOK = ["¿SOLO PAGAS", "EL MÍNIMO?"]
TEASER = ("MAÑANA:", "LA APP QUE TE PRESTA\nEN 5 MINUTOS")
MARKS = (10, 17, 21)          # frases donde la música crece, el clímax y el llamado a la acción
SEED = 21
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["tarjeta", "banco", "telefono", "maletin",
         ("billetes", "deuda_s.png", 6, 420, 200, 3), ("billetes", "deuda_m.png", 24, 800, 360, 4), ("billetes", "deuda_xl.png", 90, 1400, 760, 5)]
BOARDS = {
    "b_interes": ("INTERÉS AL MES\nPAGO MÍNIMO", "4%\n5%"),
    "b_mes1": ("MES 1: DEBES", "$10.400"),
    "b_bajo": ("TU DEUDA BAJÓ", "$120"),
    "b_ano1": ("AÑO 1: DEBES", "$8.651"),
    "b_ano5": ("AÑO 5: PAGASTE", "$22.332"),
    "b_debes5": ("Y TODAVÍA DEBES", "$4.846"),
    "b_fin": ("TERMINAS EN", "9 AÑOS\n9 MESES"),
    "b_truco": ("EL TRUCO", "PAGA MÁS\nDEL MÍNIMO", GREEN),
    "b_coment": ("COMENTA", "¿CUÁNTO\nPAGAS TÚ?", BLUE),
}
CHARTS = {"chart_minimo": ([520, 499, 479, 460, 441, 424], ["M1", "M2", "M3", "M4", "M5", "M6"], BLUE, "TU PAGO MÍNIMO")}
WALL = ["b_interes.png", "b_mes1.png", "b_bajo.png", "b_ano1.png", "chart_minimo.png", "b_ano5.png", "b_debes5.png", "b_fin.png",
        "b_truco.png", "b_coment.png"]
STICKERS_IMG = [("s520", "−$520"), ("s9", "9 AÑOS"), ("s34", "$34.145", (255, 214, 64, 255)), ("s100", "+$100", (140, 240, 160, 255), "up")]
STICKERS = [("p4", "s520", 1.6), ("p16", "s9", 2.0), ("p17", "s34", 2.8), ("p20", "s100", 1.6)]
# estaciones: props = (imagen, alto, dx, dz, pedestal|False[, y])
STATIONS = {
    "t0": {"props": [("tarjeta_sobrado.png", 0.75, 1.5, -0.6, "rosa"), ("deuda_s.png", 0.5, -1.4, -0.3, False)], "face": "nervous"},
    "banco": {"props": [("banco_sobrado.png", 2.6, 0.6, -1.2, False)], "who": "x_town0", "hx": -1.6, "face": "happy"},
    "paga": {"props": [("deuda_s.png", 0.5, 1.3, -0.3, False)], "face": "neutral"},
    "cansado": {"props": [("sueno/cards/calendar.png", 1.0, 1.6, -0.8, False, 0.0)], "face": "ojeras"},
    "feliz": {"props": [("tarjeta_feliz.png", 0.75, 1.5, -0.6, "rosa")], "face": "happy"},
    "arrastra": {"props": [("deuda_m.png", 0.95, -1.7, -0.5, False)], "face": "nervous", "flip": True},
    "fin": {"props": [("deuda_m.png", 0.95, 1.6, -0.6, False)], "face": "ojeras"},
    "total": {"props": [("deuda_xl.png", 2.2, 1.3, -1.2, False)], "face": "shocked", "hx": -1.2},
    "paga2": {"props": [("tarjeta_enojado.png", 0.75, 1.5, -0.6, "azul")], "face": "happy"},
    "app": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "rosa")], "face": "nervous"},
}
SHOTS = [
    ("st", "t0", {"dist": 7.6, "dx": 0.1, "acts": [(0, "t0", {"face": "nervous", "pose": {"armL": 40, "armR": -40}}), (1.6, "t0", {"shake": 0.5})]}),
    ("st", "banco", {"dist": 8.4, "dx": -0.4, "ay": 1.5, "acts": [(0, "banco", {"face": "happy", "pose": {"armR": -150}, "hop": 0.15}), (0.9, "banco", {"hop": 0.15})]}),
    ("wall", "b_interes", {}),
    ("wall", "b_mes1", {}),
    ("st", "paga", {"acts": [(0, "paga", {"pose": {"armR": -80}})]}),
    ("wall", "b_bajo", {}),
    ("prop", "banco", {"dx": 0.6, "ay": 1.5, "az": -1.2, "dist": 4.4}),
    ("st", "cansado", {"acts": [(0, "cansado", {"face": "ojeras", "pose": {"head": 12}})]}),
    ("wall", "b_ano1", {}),
    ("face", "cansado", {"acts": [(0, "cansado", {"face": "shocked", "pose": {"head": 0}})]}),
    ("wall", "chart_minimo", {}),
    ("st", "feliz", {"acts": [(0, "feliz", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("st", "arrastra", {"dx": -0.6, "acts": [(0, "arrastra", {"face": "nervous", "pose": {"armL": 60, "body": 10}}), (0.7, "arrastra", {"pose": {"body": -6}})]}),
    ("wall", "b_ano5", {}),
    ("wall", "b_debes5", {}),
    ("st", "fin", {"acts": [(0, "fin", {"face": "ojeras", "pose": {"armL": 120, "armR": -120}})]}),
    ("wall", "b_fin", {}),
    ("st", "total", {"dist": 8.0, "ay": 1.3, "acts": [(0, "total", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.8})]}),
    ("wall", "b_truco", {}),
    ("st", "paga2", {"acts": [(0, "paga2", {"face": "happy", "pose": {"armR": -150}, "hop": 0.12})]}),
    ("prop", "paga2", {"dx": 1.5, "ay": 1.75}),
    ("wall", "b_coment", {}),
    ("st", "app", {"acts": [(0, "app", {"face": "nervous", "pose": {"armL": 30, "armR": -30}})]}),
    ("prop", "app", {"dx": 1.5, "ay": 1.9, "dist": 2.8}),
]
EN = [
    "If you owe ten thousand pesos on your card|and only pay the minimum,",
    "the bank just won the lottery with you.",
    "Say the interest is four percent a month|and the minimum payment is five percent.",
    "The first month your debt grows to 10,400.",
    "You pay 520.",
    "And it only dropped 120 pesos.",
    "The bank kept the rest as interest.",
    "After a whole year of paying,",
    "you still owe 8,600.",
    "And look:",
    "the minimum drops every month,",
    "so you feel like you're doing fine,",
    "but the debt drags on.",
    "After five years you've paid 22,000,",
    "and you still owe almost 5,000.",
    "When you finally finish,",
    "nine years and nine months have passed.",
    "Ten thousand pesos|turned into thirty-four thousand.",
    "The trick to get out is simple:",
    "pay more than the minimum,",
    "even if it's just a hundred pesos.",
    "Tell me in the comments|how much your minimum is.",
    "And tomorrow I'll show you an even worse trap:",
    "the app that lends you money in five minutes.",
]
