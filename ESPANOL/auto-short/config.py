# Short 14: auto a crédito  (voz: Fernando Martínez)
NAME = "auto"
TITLE = "Compras un auto a crédito… y pagas OTRO auto en intereses 🚗💸"
OUTFILE = "Auto_credito.mp4"
HOOK = ["¿AUTO A", "CRÉDITO?"]
TEASER = ("MAÑANA:", "¿Y SI TODOS SACAN SU DINERO\nDEL BANCO EL MISMO DÍA?")
MARKS = (8, 13, 27)
SEED = 141
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["auto", "banco", ("billetes", "fajo.png", 12, 600, 280, 3)]
BOARDS = {
    "b_mens": ("SIN ENGANCHE", "$7.137\nAL MES"),
    "b_15": ("CRÉDITO AL 15%", "60\nMESES"),
    "b_total": ("$7.137 × 60 =", "$428.000"),
    "b_300": ("EL AUTO COSTABA", "$300.000"),
    "b_extra": ("PAGASTE DE MÁS", "$128.000"),
    "b_usado": ("CON $128.000", "UN AUTO\nUSADO", GREEN),
    "b_tip": ("PARA PAGAR MENOS", "MÁS ENGANCHE\nMENOS PLAZO", GREEN),
    "b_pide": ("ANTES DE FIRMAR", "PIDE EL\nTOTAL", BLUE),
    "b_comparte": ("COMPARTE", "CON QUIEN\nVA A COMPRAR\nAUTO", BLUE),
}
WALL = ["b_mens.png", "b_15.png", "b_total.png", "b_300.png", "b_extra.png", "b_usado.png", "b_tip.png", "b_pide.png", "b_comparte.png"]
STICKERS_IMG = [("s7137", "$7.137 / MES"), ("s428", "$428.000", (255, 140, 120, 255), "up"), ("s128", "+$128.000", (255, 140, 120, 255), "x")]
STICKERS = [("p4", "s7137", 2.0), ("p11", "s428", 2.2), ("p26", "s128", 2.2)]
STATIONS = {
    "agencia": {"props": [("auto_sobrado.png", 1.3, 1.9, -0.6, False)], "face": "happy"},
    "firma": {"props": [("auto_feliz.png", 1.3, 1.9, -0.6, False)], "face": "happy"},
    "pierde": {"props": [("auto_susto.png", 1.3, 1.9, -0.6, False)], "face": "shocked"},
    "usado": {"props": [("auto_feliz.png", 1.0, 1.7, -0.6, False), ("fajo.png", 0.5, -1.4, -0.6, "rosa")], "face": "happy"},
    "banco": {"props": [("banco_sobrado.png", 2.0, 2.2, -1.0, False)], "face": "confused"},
}
SHOTS = [
    ("st", "agencia", {"dist": 8.2, "dx": 0.6, "zoom": 4, "acts": [(0, "agencia", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12})]}),
    ("face", "agencia", {"acts": [(0, "agencia", {"face": "shocked", "shake": 0.4})]}),
    ("prop", "agencia", {"dx": 1.9, "ay": 0.65, "dist": 3.4}),
    ("wall", "b_mens", {}),
    ("=",),
    ("st", "firma", {"dist": 8.2, "dx": 0.6, "acts": [(0, "firma", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("face", "firma", {"acts": [(0, "firma", {"face": "happy"})]}),
    ("=",),
    ("wall", "b_15", {}),
    ("=",),
    ("wall", "b_total", {"zoom": 3}),
    ("=",),
    ("wall", "b_300", {}),
    ("wall", "b_extra", {}),
    ("st", "pierde", {"dist": 8.2, "dx": 0.6, "acts": [(0, "pierde", {"face": "shocked", "shake": 0.5})]}),
    ("prop", "pierde", {"dx": 1.9, "ay": 0.65, "dist": 3.4}),
    ("face", "pierde", {"acts": [(0, "pierde", {"face": "nervous"})]}),
    ("=",),
    ("face", "pierde", {"acts": [(0, "pierde", {"face": "shocked", "shake": 0.4})]}),
    ("st", "usado", {"dist": 8.2, "dx": 0.2, "acts": [(0, "usado", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_usado", {}),
    ("wall", "b_tip", {}),
    ("=",),
    ("wall", "b_pide", {}),
    ("=",),
    ("face", "firma", {"acts": [(0, "firma", {"face": "confused", "pose": {"head": 12}})]}),
    ("wall", "b_extra", {}),
    ("wall", "b_comparte", {}),
    ("st", "banco", {"dist": 8.4, "zoom": 2, "acts": [(0, "banco", {"face": "confused", "pose": {"head": 12}}), (1.5, "banco", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "You buy a three-hundred-thousand-peso car over five years,",
    "and you actually pay for another, smaller car.",
    "At the dealership they tell you:",
    "no down payment,",
    "just seven thousand one hundred thirty-seven pesos a month.",
    "Sounds good.",
    "It fits your salary.",
    "You sign.",
    "Say the loan charges fifteen percent a year.",
    "The plan is sixty months.",
    "Seven thousand one hundred thirty-seven times sixty:",
    "four hundred twenty-eight thousand pesos.",
    "The car cost three hundred thousand.",
    "You paid a hundred twenty-eight thousand more.",
    "And look:",
    "the car loses value the moment it leaves the lot.",
    "After five years,",
    "when it's finally yours,",
    "it's worth much less than you paid.",
    "With that hundred twenty-eight thousand|you could buy a used car.",
    "Outright.",
    "If you put more down or choose a shorter term,",
    "the interest drops a lot.",
    "Before signing,",
    "ask for the total you'll pay,",
    "not just the monthly payment.",
    "A hundred twenty-eight thousand pesos in interest alone.",
    "Share this video with someone about to buy a car.",
    "And tomorrow:",
    "what would happen if everyone went to the bank|to take out their money on the same day.",
]
