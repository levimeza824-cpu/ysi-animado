# Short 13: la regla del 72  (voz: Fernando Martínez)
NAME = "regla72"
TITLE = "El truco de UNA división para saber cuándo se DUPLICA tu dinero 🧮"
OUTFILE = "Regla_72.mp4"
HOOK = ["¿CUÁNDO SE DUPLICA", "TU DINERO?"]
TEASER = ("MAÑANA:", "POR QUÉ UN AUTO A CRÉDITO\nTE HACE PAGAR OTRO AUTO")
MARKS = (4, 22, 27)
SEED = 131
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "maletin", "tarjeta", "auto", ("billetes", "fajo_s.png", 4, 360, 160, 5), ("billetes", "deuda_m.png", 24, 800, 360, 4)]
BOARDS = {
    "b_regla": ("LA REGLA DEL", "72"),
    "b_formula": ("72 ÷ INTERÉS =", "AÑOS PARA\nDUPLICAR"),
    "b_6": ("SI TE PAGAN 6%", "72 ÷ 6 = 12\nAÑOS", GREEN),
    "b_12": ("SI TE PAGAN 12%", "72 ÷ 12 = 6\nAÑOS", GREEN),
    "b_36": ("TARJETA AL 36%", "72 ÷ 36 = 2\nAÑOS"),
    "b_9": ("$100.000 AL 8%", "9 AÑOS\n$200.000", GREEN),
    "b_18": ("A LOS 18 AÑOS", "$400.000", GREEN),
    "b_27": ("A LOS 27 AÑOS", "$800.000", GREEN),
    "b_8": ("AL 8%", "×2 CADA\n9 AÑOS", GREEN),
    "b_guarda": ("GUARDA", "ESTE\nVIDEO", BLUE),
}
CHARTS = {"chart_72": ([100, 200, 400, 800], ["HOY", "9", "18", "27"], GREEN, "MILES DE PESOS")}
WALL = ["b_regla.png", "b_formula.png", "b_6.png", "b_12.png", "b_36.png", "b_9.png", "b_18.png", "b_27.png", "chart_72.png", "b_8.png", "b_guarda.png"]
STICKERS_IMG = [("s72", "72 ÷ INTERÉS"), ("s2", "× 2", (140, 240, 160, 255), "up"), ("sdeuda", "DEUDA × 2", (255, 140, 120, 255), "x"),
                ("s800", "$800.000", (140, 240, 160, 255), "up")]
STICKERS = [("p2", "s72", 2.0), ("p7", "s2", 1.6), ("p16", "sdeuda", 2.0), ("p22", "s800", 2.2)]
STATIONS = {
    "truco": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "rosa")], "face": "happy"},
    "crece": {"props": [("maletin_feliz.png", 0.8, 1.5, -0.6, "azul"), ("fajo_s.png", 0.3, -1.3, -0.3, False)], "face": "happy"},
    "deuda": {"props": [("tarjeta_enojado.png", 0.7, 1.5, -0.6, "rosa"), ("deuda_m.png", 0.95, -1.6, -0.6, False)], "face": "shocked"},
    "piensa": {"props": [("maletin_sobrado.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "auto": {"props": [("auto_sobrado.png", 1.3, 1.9, -0.6, False)], "face": "confused"},
}
SHOTS = [
    ("st", "truco", {"dist": 7.6, "dx": 0.4, "zoom": 4, "acts": [(0, "truco", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12})]}),
    ("wall", "b_regla", {"zoom": 3}),
    ("wall", "b_formula", {}),
    ("=",),
    ("wall", "b_6", {}),
    ("=",),
    ("st", "crece", {"dist": 8.0, "dx": 0.2, "acts": [(0, "crece", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),
    ("face", "crece", {"acts": [(0, "crece", {"face": "happy", "hop": 0.12})]}),
    ("wall", "b_12", {}),
    ("=",),
    ("face", "truco", {"acts": [(0, "truco", {"face": "happy"})]}),
    ("st", "deuda", {"dist": 8.0, "dx": 0.2, "acts": [(0, "deuda", {"face": "shocked", "shake": 0.5})]}),
    ("prop", "deuda", {"dx": 1.5, "ay": 1.75, "dist": 2.4}),
    ("wall", "b_36", {}),
    ("=",),
    ("face", "deuda", {"acts": [(0, "deuda", {"face": "shocked", "shake": 0.4})]}),
    ("=",),
    ("wall", "b_9", {}),
    ("=",),
    ("wall", "b_18", {}),
    ("=",),
    ("wall", "b_27", {}),
    ("wall", "chart_72", {}),
    ("st", "piensa", {"acts": [(0, "piensa", {"face": "happy", "pose": {"head": 10}})]}),
    ("face", "piensa", {"acts": [(0, "piensa", {"face": "happy"})]}),
    ("wall", "b_8", {}),
    ("=",),
    ("wall", "b_guarda", {}),
    ("st", "auto", {"dist": 7.6, "zoom": 2, "acts": [(0, "auto", {"face": "confused", "pose": {"head": 12}}), (1.2, "auto", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "There's a one-division trick to know when your money doubles.",
    "It's called the rule of seventy-two.",
    "You take seventy-two and divide it|by the interest you earn per year.",
    "The result is the years it takes your money to double.",
    "If you earn six percent,",
    "seventy-two divided by six is twelve.",
    "In twelve years,",
    "your money doubles.",
    "If you earn twelve percent,",
    "seventy-two divided by twelve is six.",
    "Six years.",
    "And look:",
    "it works the other way with debt.",
    "If a card charges you thirty-six percent a year,",
    "seventy-two divided by thirty-six is two.",
    "In just two years,",
    "your debt doubles.",
    "With a hundred thousand pesos at eight percent:",
    "at nine years you have two hundred thousand.",
    "At eighteen,",
    "four hundred thousand.",
    "At twenty-seven,",
    "eight hundred thousand.",
    "You don't need a calculator.",
    "Just divide.",
    "At eight percent,",
    "your money doubles every nine years.",
    "Save this video to do the math before investing.",
    "And tomorrow:",
    "why a car on credit makes you pay for another car.",
]
