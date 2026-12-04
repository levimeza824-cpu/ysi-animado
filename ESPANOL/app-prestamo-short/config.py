# Short 3: la app que te presta en 5 minutos  (voz: Fernando Martínez)
NAME = "app"
TITLE = "Pides $3,000 en una APP… y terminas debiendo $34,000 📱"
OUTFILE = "App_prestamo.mp4"
HOOK = ["¿PIDES PRESTADO", "EN UNA APP?"]
TEASER = ("MAÑANA:", "TU CAFÉ DE CADA DÍA\nTE CUESTA UNA CASA")
MARKS = (11, 24, 31)
SEED = 31
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["telefono", "taza", ("billetes", "deuda_s.png", 6, 420, 200, 3), ("billetes", "deuda_m.png", 24, 800, 360, 4),
         ("billetes", "deuda_xl.png", 90, 1400, 760, 5)]
BOARDS = {
    "b_interes": ("INTERÉS EN 1 MES", "$1.500"),
    "b_mitad": ("ES LA MITAD", "50%"),
    "b_30": ("EN SOLO", "30 DÍAS"),
    "b_mes2": ("MES 2: DEBES", "$6.750"),
    "b_mes3": ("MES 3: DEBES", "$10.000"),
    "b_triple": ("YA DEBES", "×3"),
    "b_mes4": ("MES 4: DEBES", "$15.000"),
    "b_total": ("TUS $3.000 YA SON", "$34.000"),
    "b_cat": ("ANTES DE PEDIR, BUSCA EL", "CAT", GREEN),
    "b_costo": ("CAT =", "COSTO ANUAL\nTOTAL", GREEN),
    "b_cifras": ("SI EL CAT TIENE", "3 CIFRAS"),
    "b_manda": ("MÁNDALE", "ESTE\nVIDEO", BLUE),
}
CHARTS = {"chart_deuda": ([4500, 6750, 10000, 15000, 22000, 34000], ["M1", "M2", "M3", "M4", "M5", "M6"], (220, 60, 70, 255), "LO QUE DEBES")}
WALL = ["b_interes.png", "b_mitad.png", "b_30.png", "b_mes2.png", "b_mes3.png", "b_triple.png", "b_mes4.png", "chart_deuda.png",
        "b_total.png", "b_cat.png", "b_costo.png", "b_cifras.png", "b_manda.png"]
STICKERS_IMG = [("s4500", "$4.500"), ("s6750", "$6.750", (255, 214, 64, 255), "up"), ("s15", "$15.000", (255, 214, 64, 255), "up"),
                ("s22", "$22.000", (255, 140, 120, 255), "up"), ("s34", "$34.000", (255, 214, 64, 255)), ("corre", "¡CORRE!", (255, 140, 120, 255), "x")]
STICKERS = [("p1", "s4500", 1.8), ("p11", "s6750", 1.8), ("p18", "s15", 1.4), ("p20", "s22", 1.4), ("p25", "s34", 2.8), ("p30", "corre", 1.2)]
STATIONS = {
    "pide": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "rosa")], "face": "happy"},
    "sin": {"props": [("sueno/cards/calendar.png", 1.0, 1.6, -0.8, False, 0.0)], "face": "nervous"},
    "otro": {"props": [("telefono_feliz.png", 1.0, 1.5, -0.6, "azul"), ("deuda_s.png", 0.5, -1.4, -0.3, False)], "face": "confused"},
    "sabe": {"props": [("telefono_sobrado.png", 2.4, 0.0, -1.2, False)], "who": None},
    "nada": {"props": [("deuda_s.png", 0.5, 1.4, -0.3, False)], "face": "confused"},
    "pila": {"props": [("deuda_m.png", 0.95, 1.6, -0.6, False)], "face": "shocked"},
    "appfeliz": {"props": [("telefono_feliz.png", 2.4, 0.0, -1.2, False)], "who": None},
    "total": {"props": [("deuda_xl.png", 2.2, 1.3, -1.2, False)], "face": "shocked", "hx": -1.2},
    "lupa": {"props": [("telefono.png", 1.0, 1.5, -0.6, "rosa")], "face": "neutral"},
    "corre": {"props": [("telefono_sobrado.png", 1.6, 1.8, -1.0, False)], "face": "shouting", "flip": True, "hx": -1.0},
    "amigo": {"props": [], "who": "x_town0", "face": "nervous"},
    "cafe": {"props": [("taza_sobrado.png", 0.8, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "pide", {"dist": 7.0, "acts": [(0, "pide", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12})]}),
    ("prop", "pide", {"dx": 1.5, "ay": 1.9, "dist": 2.8}),
    ("face", "pide", {"acts": [(0, "pide", {"face": "neutral"})]}),
    ("wall", "b_interes", {}),
    ("wall", "b_mitad", {}),
    ("wall", "b_30", {}),
    ("st", "sin", {"acts": [(0, "sin", {"face": "nervous", "pose": {"armL": 40, "armR": -40}}), (1.0, "sin", {"shake": 0.4})]}),
    ("st", "otro", {"dist": 7.6, "dx": 0.5, "acts": [(0, "otro", {"face": "confused", "pose": {"armR": -70}})]}),
    ("prop", "otro", {"dx": 1.5, "ay": 1.9, "dist": 2.8}),
    ("st", "sabe", {"dist": 6.4, "dx": 0.0, "ay": 1.3, "zoom": 5}),
    ("=",),
    ("wall", "b_mes2", {}),
    ("wall", "b_mes3", {}),
    ("=",),
    ("face", "sin", {"acts": [(0, "sin", {"face": "shocked", "shake": 0.4})]}),
    ("wall", "b_triple", {}),
    ("st", "nada", {"acts": [(0, "nada", {"face": "confused", "pose": {"armL": 110, "armR": -110}})]}),
    ("wall", "b_mes4", {}),
    ("=",),
    ("st", "pila", {"acts": [(0, "pila", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.5})]}),
    ("=",),
    ("wall", "chart_deuda", {}),
    ("st", "appfeliz", {"dist": 6.0, "ay": 1.3}),
    ("=",),
    ("st", "total", {"dist": 8.0, "ay": 1.3, "acts": [(0, "total", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.8})]}),
    ("wall", "b_total", {}),
    ("st", "lupa", {"acts": [(0, "lupa", {"face": "neutral", "pose": {"armR": -80, "head": 8}})]}),
    ("wall", "b_cat", {}),
    ("wall", "b_costo", {}),
    ("wall", "b_cifras", {}),
    ("st", "corre", {"dist": 8.0, "dx": 0.2, "acts": [(0, "corre", {"face": "shouting", "pose": {"armL": 70, "armR": -70, "body": -10}, "hop": 0.2}), (0.4, "corre", {"hop": 0.2})]}),
    ("st", "amigo", {"dx": 0.0, "dist": 5.6, "acts": [(0, "amigo", {"face": "nervous", "pose": {"armL": 40}})]}),
    ("wall", "b_manda", {}),
    ("st", "cafe", {"zoom": 2, "dist": 7.2, "dx": 0.6, "acts": [(0, "cafe", {"face": "confused", "pose": {"head": 10}}), (2.0, "cafe", {"face": "shocked", "hop": 0.1})]}),
]
EN = [
    "You borrow three thousand pesos on an app|and they tell you:",
    "pay me back four thousand five hundred in a month.",
    "Sounds small:",
    "fifteen hundred in interest, that's it.",
    "But that's half of what you borrowed,",
    "in just thirty days.",
    "Payday comes and you don't have it.",
    "The app offers you another loan|to cover the first one.",
    "How kind.",
    "The app knows it,",
    "that's why it lends so fast.",
    "So by the second month|you already owe 6,750.",
    "The third,",
    "ten thousand.",
    "And look:",
    "you already owe more than triple,",
    "and you didn't buy anything new.",
    "The fourth month,",
    "fifteen thousand.",
    "The fifth,",
    "twenty-two thousand.",
    "Every month the debt grows|by half of what it was.",
    "And the app,",
    "happy.",
    "In six months,",
    "your three thousand pesos|are a debt of thirty-four thousand.",
    "Before you borrow,",
    "look for the word CAT:",
    "it's the total yearly cost.",
    "If you see a CAT with three digits,",
    "run.",
    "Do you know someone who fell for this?",
    "Send them this video.",
    "And tomorrow I'll tell you how your daily coffee|is costing you a house.",
]
