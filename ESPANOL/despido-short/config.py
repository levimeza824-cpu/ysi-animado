# Short 18: mañana te despiden (fondo de emergencia)  (voz: Fernando Martínez)
NAME = "despido"
TITLE = "Si mañana te DESPIDEN, ¿cuántos días aguantas? 😰💸"
OUTFILE = "Manana_te_despiden.mp4"
HOOK = ["SI TE DESPIDEN", "MAÑANA…"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "UNA DEUDA DE $10.000\nSIN PAGAR 5 AÑOS")
MARKS = (11, 19, 29)
SEED = 181
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["maletin", "casa", "tarjeta", "alcancia", ("billetes", "fajo.png", 10, 560, 260, 4), ("pila", "pila.png", 9, 420, 330, 6)]
BOARDS = {
    "b_sueldo": ("GANAS $12.000", "GASTAS\n$10.000", ),
    "b_dia": ("CADA DÍA CUESTA", "$330"),
    "b_cero": ("SIN AHORRO", "0\nDÍAS"),
    "b_10": ("APARTA EL 10%", "$1.200\nAL MES", GREEN),
    "b_ano": ("EN 1 AÑO", "$14.400", GREEN),
    "b_30": ("EN 2 AÑOS", "$30.000", GREEN),
    "b_90": ("3 MESES DE GASTOS", "90\nDÍAS", GREEN),
    "b_fondo": ("FONDO DE", "EMERGENCIA\n3 A 6 MESES", BLUE),
    "b_vs": ("0 DÍAS O 90 DÍAS", "EL 10%", GREEN),
    "b_coment": ("COMENTA", "¿CUÁNTOS DÍAS\nAGUANTAS?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s330", "$330 AL DÍA", (255, 140, 120, 255), "x"), ("s1200", "$1.200 / MES", (140, 240, 160, 255), "up"),
                ("s90", "90 DÍAS", (140, 240, 160, 255), "up")]
STICKERS = [("p6", "s330", 2.2), ("p14", "s1200", 2.0), ("p20", "s90", 2.2)]
STATIONS = {
    "jefe": {"props": [("maletin_susto.png", 0.9, 1.5, -0.4, False)], "face": "shocked", "hx": -0.3,
             "extra": [("jefe2", "x_official", -1.6, "neutral")]},
    "casa": {"props": [("casa.png", 1.8, 2.0, -1.0, False)], "face": "confused"},
    "gasto": {"props": [("fajo.png", 0.5, 1.5, -0.4, "rosa")], "face": "neutral"},
    "tarjeta": {"props": [("tarjeta_sobrado.png", 0.8, 1.5, -0.5, "rosa")], "face": "shocked"},
    "ahorra": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "pila": {"props": [("pila.png", 1.0, 1.6, -0.6, False), ("alcancia_feliz.png", 0.6, -1.5, -0.6, "azul")], "face": "happy"},
    "calma": {"props": [("maletin_feliz.png", 0.9, 1.5, -0.4, False), ("casa.png", 1.6, -2.0, -1.0, False)], "face": "happy"},
    "deuda": {"props": [("tarjeta_enojado.png", 0.8, 1.5, -0.5, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "jefe", {"dist": 8.0, "dx": 0.2, "zoom": 4, "acts": [(0, "jefe", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),  # 0 Si mañana te despiden
    ("st", "casa", {"dist": 8.4, "dx": 0.6, "acts": [(0, "casa", {"face": "confused", "pose": {"head": 12}})]}),                                       # 1 ¿cuántos días… renta?
    ("wall", "b_sueldo", {}),                                                                                                                         # 2
    ("st", "casa", {"dist": 7.4, "dx": 1.0, "acts": [(0, "casa", {"face": "neutral"})]}),                                                             # 3 renta
    ("st", "gasto", {"dist": 6.8, "acts": [(0, "gasto", {"face": "neutral", "pose": {"armR": -60}})]}),                                               # 4 comida
    ("=",),                                                                                                                                           # 5 luz y transporte
    ("wall", "b_dia", {}),                                                                                                                            # 6
    ("face", "jefe", {"acts": [(0, "jefe", {"face": "nervous"})]}),                                                                                   # 7 si no tienes nada guardado
    ("wall", "b_cero", {"zoom": 3}),                                                                                                                  # 8 cero días
    ("st", "tarjeta", {"dist": 7.0, "dx": 0.6, "acts": [(0, "tarjeta", {"face": "shocked", "shake": 0.4})]}),                                         # 9 pides prestado
    ("prop", "tarjeta", {"dx": 1.5, "ay": 1.9, "az": -0.5, "dist": 2.8}),                                                                            # 10 tarjeta intereses
    ("st", "ahorra", {"dist": 8.0, "dx": 0.6, "acts": [(0, "ahorra", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),        # 11 imagina lo contrario
    ("face", "ahorra", {"acts": [(0, "ahorra", {"face": "happy"})]}),                                                                                 # 12 cada vez que te pagan
    ("prop", "ahorra", {"dx": 1.5, "ay": 1.9, "az": -0.6, "dist": 2.8}),                                                                             # 13 apartas el 10 %
    ("wall", "b_10", {}),                                                                                                                             # 14
    ("face", "ahorra", {"acts": [(0, "ahorra", {"face": "confused", "pose": {"head": 12}})]}),                                                        # 15 parece poco
    ("wall", "b_ano", {}),                                                                                                                            # 16
    ("st", "pila", {"dist": 7.6, "dx": 0.4, "acts": [(0, "pila", {"face": "happy", "hop": 0.12})]}),                                                  # 17 y en dos años
    ("wall", "b_30", {"zoom": 3}),                                                                                                                    # 18 treinta mil
    ("wall", "b_90", {}),                                                                                                                             # 19 tres meses
    ("st", "calma", {"dist": 8.4, "dx": 0.2, "acts": [(0, "calma", {"face": "happy", "pose": {"armR": -60}, "hop": 0.1})]}),                          # 20 noventa días sin deudas
    ("face", "calma", {"acts": [(0, "calma", {"face": "happy"})]}),                                                                                   # 21 y ojo
    ("=",),                                                                                                                                           # 22 no se invierte en nada raro
    ("prop", "pila", {"dx": 1.6, "ay": 0.9, "az": -0.6, "dist": 3.0}),                                                                               # 23 cuenta aparte
    ("=",),                                                                                                                                           # 24 sacar rápido
    ("wall", "b_fondo", {}),                                                                                                                          # 25
    ("=",),                                                                                                                                           # 26
    ("wall", "b_vs", {}),                                                                                                                             # 27 cero o noventa
    ("=",),                                                                                                                                           # 28
    ("wall", "b_coment", {}),                                                                                                                         # 29 comenta
    ("st", "deuda", {"dist": 7.0, "zoom": 2, "acts": [(0, "deuda", {"face": "confused", "pose": {"head": 12}})]}),                                    # 30 próximo video
    ("=",),                                                                                                                                           # 31
    ("face", "deuda", {"acts": [(0, "deuda", {"face": "shocked", "shake": 0.4})]}),                                                                   # 32 ¿cuánto debes?
]
