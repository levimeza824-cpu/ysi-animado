# Short 5: ¿cuánto te paga el banco por un millón?  (voz: Fernando Martínez)
NAME = "millon"
TITLE = "Si tuvieras UN MILLÓN guardado, ¿cuánto te paga el banco al día? 💰"
OUTFILE = "Millon_banco.mp4"
HOOK = ["¿Y SI TUVIERAS", "UN MILLÓN?"]
TEASER = ("MAÑANA:", "EL TRUCO QUE TE HACE PAGAR\n2 CELULARES POR 1")
MARKS = (13, 17, 22)
SEED = 51
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["maletin", "banco", "alcancia", "cama", ("telefono", "12\nPAGOS"), ("billetes", "fajo.png", 24, 800, 360, 4)]
BOARDS = {
    "b_10": ("INVERSIÓN QUE PAGA", "10% AL AÑO", GREEN),
    "b_cien": ("10% DE UN MILLÓN", "$100.000\nAL AÑO", GREEN),
    "b_mes": ("CADA MES TE LLEGAN", "$8.333", GREEN),
    "b_imp": ("Y ESO, ANTES DE", "IMPUESTOS"),
    "b_dif": ("LA DIFERENCIA", "EL DINERO\nTRABAJA\nPARA TI", GREEN),
    "b_dia": ("CADA DÍA", "$274", GREEN),
    "b_coment": ("COMENTA", "¿QUÉ HARÍAS\nCON $274?", BLUE),
}
WALL = ["b_10.png", "b_cien.png", "b_mes.png", "b_imp.png", "b_dif.png", "b_dia.png", "b_coment.png"]
STICKERS_IMG = [("s100", "$100.000", (140, 240, 160, 255), "up"), ("s8333", "$8.333 AL MES", (140, 240, 160, 255), "up"),
                ("s1m", "$1.000.000"), ("s274", "$274 AL DÍA", (255, 214, 64, 255), "up")]
STICKERS = [("p3", "s100", 1.8), ("p4", "s8333", 2.2), ("p9", "s1m", 2.0), ("p20", "s274", 2.6)]
STATIONS = {
    "millon": {"props": [("maletin_sobrado.png", 0.75, 1.5, -0.6, "rosa")], "face": "happy"},
    "banco": {"props": [("banco_sobrado.png", 2.6, 0.6, -1.2, False)], "hx": -1.6, "face": "confused"},
    "relax": {"props": [("maletin_feliz.png", 0.75, 1.5, -0.6, "azul")], "face": "happy"},
    "oficina": {"props": [("sueno/cards/calendar.png", 1.0, 1.6, -0.8, False, 0.0)], "face": "ojeras"},
    "trab": {"props": [("maletin_feliz.png", 0.75, 1.5, -0.6, "rosa")], "face": "happy"},
    "cama": {"props": [("cama.png", 1.1, 0.4, -0.8, False), ("maletin_feliz.png", 0.6, 1.4, -0.3, False)], "hx": -0.9, "face": "happy"},
    "junta": {"props": [("fajo.png", 0.95, 1.6, -0.6, False)], "face": "nervous"},
    "alcancia": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "celular": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "millon", {"dist": 7.0, "acts": [(0, "millon", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("st", "banco", {"dist": 8.4, "dx": -0.4, "ay": 1.5, "acts": [(0, "banco", {"face": "confused", "pose": {"head": 10}})]}),
    ("wall", "b_10", {}),
    ("wall", "b_cien", {"zoom": 3}),
    ("wall", "b_mes", {"zoom": 3}),
    ("st", "relax", {"acts": [(0, "relax", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12}), (1.0, "relax", {"hop": 0.12})]}),
    ("=",),
    ("=",),
    ("face", "relax", {"acts": [(0, "relax", {"face": "shocked"})]}),
    ("prop", "millon", {"dx": 1.5, "ay": 1.65, "dist": 2.6}),
    ("=",),
    ("wall", "b_imp", {}),
    ("=",),
    ("st", "oficina", {"acts": [(0, "oficina", {"face": "ojeras", "pose": {"head": 12, "armL": 20}})]}),
    ("st", "trab", {"acts": [(0, "trab", {"face": "happy", "pose": {"armR": -80}})]}),
    ("prop", "trab", {"dx": 1.5, "ay": 1.65, "dist": 2.6}),
    ("st", "cama", {"dist": 8.4, "dx": 0.1, "zoom": 4, "acts": [(0, "cama", {"face": "happy", "pose": {"armR": -60}})]}),
    ("wall", "b_dif", {"dist": 4.8, "zoom": 2}),
    ("st", "junta", {"acts": [(0, "junta", {"face": "nervous", "pose": {"armL": 60, "armR": -60}})]}),
    ("st", "alcancia", {"acts": [(0, "alcancia", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_dia", {}),
    ("=",),
    ("face", "alcancia", {"acts": [(0, "alcancia", {"face": "confused"})]}),
    ("wall", "b_coment", {}),
    ("st", "celular", {"zoom": 2, "dist": 7.2, "dx": 0.6, "acts": [(0, "celular", {"face": "confused", "pose": {"head": 10}}), (2.8, "celular", {"face": "shocked", "hop": 0.1})]}),
]
EN = [
    "If you had a million pesos saved,",
    "how much would the bank pay you|every day for doing nothing?",
    "Say an investment pays|ten percent a year.",
    "Ten percent of a million|is a hundred thousand pesos a year.",
    "So every month you get|eight thousand three hundred thirty-three pesos.",
    "No boss,",
    "no schedule,",
    "no alarm clock.",
    "And look:",
    "you didn't spend a single peso of the million.",
    "It's all still there.",
    "And that's",
    "before taxes.",
    "Lots of people work all month|to earn about that much.",
    "The million works the same hours you do,",
    "but also on Sundays,",
    "on vacation and while you sleep.",
    "That's the difference between working for money|and money working for you.",
    "The hard part is saving the first million.",
    "But it starts with the first peso you save.",
    "Two hundred seventy-four pesos a day,",
    "while you sleep.",
    "What would you do with them?",
    "Comment.",
    "And tomorrow I'll show you the small-payments trick|that makes you pay for two phones.",
]
