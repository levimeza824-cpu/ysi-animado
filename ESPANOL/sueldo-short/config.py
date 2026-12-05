# Short 22: sueldo vs. inflación  (voz: Fernando Martínez)
NAME = "sueldo"
TITLE = "¿Qué pasaría si te suben el sueldo cada año… y eres MÁS pobre? 📉😱"
OUTFILE = "Sueldo.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "TE SUBEN EL SUELDO Y ERES MÁS POBRE?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI NUNCA MÁS\nTUVIERAS QUE TRABAJAR?")
MARKS = (5, 11, 25)
SEED = 221
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["maletin", "tarjeta", "taza", "alcancia", "casa", ("billetes", "fajo.png", 10, 560, 260, 9), ("pila", "pila.png", 9, 420, 330, 5)]
BOARDS = {
    "b_sueldo": ("TU SUELDO HOY", "$15.000"),
    "b_sube": ("CADA AÑO TE SUBEN", "+5 %", GREEN),
    "b_10": ("EN 10 AÑOS GANAS", "$24.433", GREEN),
    "b_inf": ("INFLACIÓN", "6 %\nAL AÑO"),
    "b_cuesta": ("LO QUE HOY CUESTA $15.000", "$26.863"),
    "b_falta": ("TE FALTAN CADA MES", "$2.430"),
    "b_pierdes": ("LO QUE PUEDES COMPRAR", "−9 %"),
    "b_uno": ("1. AUMENTO", "MÁS QUE\nLA\nINFLACIÓN", BLUE),
    "b_dos": ("2. AHORROS", "QUE LE\nGANEN A LA\nINFLACIÓN", BLUE),
    "b_frase": ("GANAR MÁS", "≠ TENER\nMÁS"),
    "b_coment": ("COMENTA", "¿CUÁNTO\nTE\nSUBIERON?", BLUE),
}
CHARTS = {"chart_sueldo": ([24433, 26863], ["TU SUELDO", "VIVIR IGUAL"], (220, 60, 70, 255), "EN 10 AÑOS")}
WALL = [n + ".png" for n in BOARDS] + ["chart_sueldo.png"]
STICKERS_IMG = [("s5", "+5 % AL AÑO"), ("s9", "−9 % PODER DE COMPRA", (255, 140, 120, 255), "x")]
STICKERS = [("p2", "s5", 2.0), ("p15", "s9", 2.4)]
STATIONS = {
    "oficina": {"props": [("maletin_feliz.png", 0.9, 1.6, -0.4, False)], "face": "happy", "hx": 0.3,
                "extra": [("jefe", "x_official", -1.6, "happy")]},
    "compras": {"props": [("tarjeta_enojado.png", 0.9, 1.5, -0.4, "rosa"), ("taza.png", 0.6, -1.7, -0.6, False)], "face": "nervous"},
    "ahorro": {"props": [("alcancia_susto.png", 0.9, 1.2, -0.4, "azul")], "face": "confused"},
    "libre": {"props": [("casa.png", 1.8, 2.0, -1.0, False), ("pila.png", 1.0, -1.7, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "oficina", {"dist": 9.4, "dx": -0.7, "zoom": 4, "acts": [(0, "oficina", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12}), (0, "jefe", {"face": "happy", "pose": {"armR": -60}})]}),  # 0 hook
    ("wall", "b_sueldo", {}),                                                                                         # 1 15.000
    ("wall", "b_sube", {}),                                                                                           # 2 +5 %
    ("wall", "b_10", {"zoom": 3}),                                                                                    # 3 24.433
    ("face", "oficina", {"acts": [(0, "oficina", {"face": "happy", "hop": 0.1})]}),                                   # 4 suena a progreso
    ("st", "compras", {"dist": 7.6, "dx": 0.5, "acts": [(0, "compras", {"face": "nervous", "pose": {"armR": -60}})]}),  # 5 los precios suben
    ("wall", "b_inf", {}),                                                                                            # 6 6 %
    ("=",),                                                                                                           # 7 lo que hoy cuesta
    ("wall", "b_cuesta", {"zoom": 3}),                                                                                # 8 26.863
    ("wall", "chart_sueldo", {}),                                                                                     # 9 ganas más que nunca
    ("wall", "b_falta", {"zoom": 3}),                                                                                 # 10 te faltan
    ("st", "compras", {"dist": 7.0, "zoom": 2, "acts": [(0, "compras", {"face": "shocked", "shake": 0.4})]}),         # 11 y ojo
    ("face", "jefe", {"acts": [(0, "jefe", {"face": "happy"})]}),                                                     # 12 nadie te quitó nada
    ("face", "oficina", {"acts": [(0, "oficina", {"face": "happy"})]}),                                               # 13 tu sueldo sube
    ("face", "compras", {"acts": [(0, "compras", {"face": "confused", "pose": {"head": 12}})]}),                      # 14 compra menos
    ("wall", "b_pierdes", {"zoom": 3}),                                                                               # 15 −9 %
    ("st", "ahorro", {"dist": 7.6, "dx": 0.5, "acts": [(0, "ahorro", {"face": "confused", "pose": {"head": 12}})]}),   # 16 ¿qué hacer?
    ("wall", "b_uno", {}),                                                                                            # 17 primero
    ("=",),                                                                                                           # 18
    ("=",),                                                                                                           # 19
    ("=",),                                                                                                           # 20
    ("wall", "b_dos", {}),                                                                                            # 21 segundo
    ("=",),                                                                                                           # 22
    ("face", "ahorro", {"acts": [(0, "ahorro", {"face": "shocked", "shake": 0.3})]}),                                 # 23 si ganan menos
    ("=",),                                                                                                           # 24 se encogen
    ("wall", "b_frase", {"zoom": 3}),                                                                                 # 25 ganar más ≠ tener más
    ("wall", "b_coment", {}),                                                                                         # 26 comenta
    ("st", "libre", {"dist": 8.6, "dx": 0.3, "acts": [(0, "libre", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 27 próximo video
    ("=",),                                                                                                           # 28
    ("face", "libre", {"acts": [(0, "libre", {"face": "confused", "pose": {"head": 12}})]}),                          # 29 ¿cuánto dinero?
]
