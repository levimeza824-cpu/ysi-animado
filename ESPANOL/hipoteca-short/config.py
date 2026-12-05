# Short 20: crédito de casa (hipoteca)  (voz: Fernando Martínez)
NAME = "hipoteca"
TITLE = "¿Qué pasaría si compras una casa a crédito? Pagas DOS casas y media 🏡😱"
OUTFILE = "Hipoteca.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "COMPRAS CASA A CRÉDITO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI TE PAGAN\n$1 MILLÓN EN BILLETES DE $20?")
MARKS = (6, 11, 24)
SEED = 201
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["casa", "banco", "alcancia", "maletin", ("billetes", "fajo.png", 10, 560, 260, 4), ("pila", "pila.png", 9, 420, 330, 6)]
BOARDS = {
    "b_casa": ("LA CASA CUESTA", "$2.000.000"),
    "b_plazo": ("20 AÑOS", "11%\nAL AÑO"),
    "b_mens": ("TU MENSUALIDAD", "$20.644"),
    "b_int1": ("1.er PAGO: INTERESES", "$18.333"),
    "b_cap1": ("BAJA TU DEUDA", "$2.311"),
    "b_cuenta": ("$20.644 × 240", "MESES"),
    "b_total": ("PAGAS EN TOTAL", "$4.954.504"),
    "b_int": ("SOLO INTERESES", "$2.954.504"),
    "b_extra": ("+$2.000 AL MES", "5 AÑOS\nMENOS", GREEN),
    "b_ahorro": ("TE AHORRAS", "$838.005", GREEN),
    "b_tabla": ("ANTES DE FIRMAR", "PIDE LA\nTABLA DE\nPAGOS", BLUE),
    "b_coment": ("COMENTA", "¿QUIERES\nCRÉDITO\nDE CASA?", BLUE),
}
CHARTS = {"chart_casas": ([2000000, 4954504], ["LA CASA", "LO QUE PAGAS"], (220, 60, 70, 255), "PESOS")}
WALL = [n + ".png" for n in BOARDS] + ["chart_casas.png"]
STICKERS_IMG = [("s20644", "$20.644 / MES"), ("s295", "$2.954.504 INTERESES", (255, 140, 120, 255), "x")]
STICKERS = [("p4", "s20644", 2.0), ("p12", "s295", 2.4)]
STATIONS = {
    "casa": {"props": [("casa.png", 1.9, 2.0, -1.0, False)], "face": "happy"},
    "banco": {"props": [("banco_sobrado.png", 2.0, 2.2, -1.0, False)], "face": "confused", "hx": -0.4,
              "extra": [("banquero", "x_official", -1.6, "happy")]},
    "pago": {"props": [("fajo.png", 0.5, 1.5, -0.4, "rosa"), ("banco_feliz.png", 1.6, -2.0, -1.0, False)], "face": "nervous"},
    "monton": {"props": [("pila.png", 1.1, 1.8, -0.6, False), ("casa.png", 1.4, -2.0, -1.0, False)], "face": "shocked"},
    "ahorro": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "firma": {"props": [("maletin_sobrado.png", 0.9, 1.5, -0.4, False)], "face": "confused"},
}
SHOTS = [
    ("st", "casa", {"dist": 8.4, "dx": 0.6, "zoom": 4, "acts": [(0, "casa", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 ¿qué pasaría si…?
    ("st", "banco", {"dist": 8.8, "dx": 0.3, "acts": [(0, "banquero", {"face": "happy", "pose": {"armR": -60}})]}),               # 1 el banco te presta
    ("wall", "b_plazo", {}),                                                                                                     # 2 once por ciento
    ("wall", "b_mens", {}),                                                                                                      # 3 tu mensualidad
    ("=",),                                                                                                                      # 4
    ("face", "casa", {"acts": [(0, "casa", {"face": "happy"})]}),                                                                # 5 suena manejable
    ("st", "pago", {"dist": 7.4, "dx": 0.4, "acts": [(0, "pago", {"face": "nervous", "pose": {"armR": -60}})]}),                  # 6 primer pago
    ("wall", "b_int1", {"zoom": 3}),                                                                                             # 7
    ("wall", "b_cap1", {}),                                                                                                      # 8
    ("wall", "b_cuenta", {}),                                                                                                    # 9 haz la cuenta
    ("=",),                                                                                                                      # 10
    ("wall", "b_total", {"zoom": 3}),                                                                                            # 11 casi cinco millones
    ("wall", "b_int", {"zoom": 3}),                                                                                              # 12 tres millones intereses
    ("st", "monton", {"dist": 8.4, "dx": 0.2, "acts": [(0, "monton", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 13 y ojo
    ("face", "monton", {"acts": [(0, "monton", {"face": "confused", "pose": {"head": 12}})]}),                                   # 14 no es un engaño
    ("face", "banquero", {"acts": [(0, "banquero", {"face": "happy"})]}),                                                       # 15 así funciona
    ("st", "ahorro", {"dist": 7.6, "dx": 0.6, "acts": [(0, "ahorro", {"face": "happy", "hop": 0.12})]}),                         # 16 buena noticia
    ("wall", "b_extra", {}),                                                                                                     # 17
    ("wall", "b_ahorro", {"zoom": 3}),                                                                                           # 18
    ("st", "firma", {"dist": 7.4, "dx": 0.6, "acts": [(0, "firma", {"face": "confused", "pose": {"head": 12}})]}),                # 19 antes de firmar
    ("wall", "b_tabla", {}),                                                                                                     # 20
    ("=",),                                                                                                                      # 21
    ("wall", "chart_casas", {"zoom": 3}),                                                                                        # 22 una casa de dos millones
    ("=",),                                                                                                                      # 23
    ("wall", "b_coment", {}),                                                                                                    # 24
    ("st", "pago", {"dist": 7.4, "zoom": 2, "acts": [(0, "pago", {"face": "confused", "pose": {"head": 12}})]}),                   # 25 próximo video
    ("face", "pago", {"acts": [(0, "pago", {"face": "shocked", "shake": 0.4})]}),                                                # 26
]
