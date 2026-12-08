# Short: ¿Qué pasaría si guardas tu dinero debajo del colchón 5 años? (Perú)  (voz: Fernando Martínez)
NAME = "colchon"
TITLE = "¿Qué pasaría si guardas tu dinero DEBAJO DEL COLCHÓN 5 años? 🛏️💸"
OUTFILE = "Dinero_bajo_el_colchon.mp4"
HOOK = ["¿QUÉ PASARÍA SI GUARDAS TU DINERO", "DEBAJO DEL COLCHÓN 5 AÑOS?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI PIDES UN\nPRÉSTAMO A UN GOTA A GOTA?")
MARKS = (5, 14, 26)
SEED = 709
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["cama", "banco", "casa", "alcancia", "reloj", ("pila", "pila.png", 12, 420, 360, 10),
         ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_10mil": ("ESCONDES", "S/ 10.000", GREEN),
    "b_5anos": ("5 AÑOS DESPUÉS", "S/ 10.000\n¿IGUAL?", BLUE),
    "b_inflacion": ("INFLACIÓN", "LOS PRECIOS\nSUBEN"),
    "b_pierdes": ("SIN GASTAR NADA", "−S/ 1.400"),
    "b_2022": ("PERÚ 2022", "+8 %\nEN 1 AÑO"),
    "b_riesgos": ("EL COLCHÓN NO TE PROTEGE", "ROBO\nINCENDIO\nHUMEDAD"),
    "b_plazo": ("DEPÓSITO A PLAZO", "5 %\nAL AÑO", GREEN),
    "b_seguro": ("BANCOS Y CAJAS SUPERVISADAS", "SEGURO DE\nDEPÓSITOS", BLUE),
    "b_sbs": ("ANTES DE ABRIR", "COMPARA\nTASA + SBS", BLUE),
    "b_coment": ("COMENTA", "¿DÓNDE\nAHORRAS TÚ?", BLUE),
}
CHARTS = {
    "chart_colchon": ([10000, 8626], ["HOY", "EN 5 AÑOS"], (230, 60, 70, 255), "LO QUE COMPRAN TUS S/ 10.000"),
    "chart_comp": ([10000, 12763], ["COLCHÓN", "DEPÓSITO"], (40, 170, 90, 255), "EN 5 AÑOS (SOLES)"),
}
WALL = [n + ".png" for n in BOARDS] + ["chart_colchon.png", "chart_comp.png"]
STICKERS_IMG = [("s10000", "S/ 10.000"), ("s1400", "−S/ 1.400", (255, 120, 120, 255), "x"), ("s8", "+8 % EN 2022", (255, 120, 120, 255), "x"),
                ("s2763", "+S/ 2.763")]
STICKERS = [("p1", "s10000", 1.8), ("p11", "s1400", 1.8), ("p14", "s8", 1.8), ("p21", "s2763", 1.8)]
STATIONS = {
    "cuarto": {"props": [("cama.png", 1.1, 0.6, -0.8, False), ("fajo_s.png", 0.3, 1.0, -0.5, False, 0.62)], "hx": -1.0, "face": "happy"},
    "inflacion": {"props": [("reloj_susto.png", 1.0, 1.3, -0.4, "rosa"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "nervous"},
    "riesgo": {"props": [("alcancia_susto.png", 0.9, 1.2, -0.4, "rosa"), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "shocked"},
    "banco": {"props": [("banco_sobrado.png", 1.8, 2.0, -1.0, False), ("alcancia_feliz.png", 0.9, -1.6, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "cuarto", {"dist": 7.6, "dx": 0.0, "zoom": 4, "acts": [(0, "cuarto", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("wall", "b_10mil", {"zoom": 3}),                                                                                # 1 diez mil
    ("st", "cuarto", {"dist": 7.0, "dx": 0.0, "acts": [(0, "cuarto", {"face": "neutral", "pose": {"head": -10}})]}),   # 2 pasan cinco años
    ("face", "cuarto", {"acts": [(0, "cuarto", {"face": "happy", "pose": {"armR": -60}})]}),                         # 3 los sacas
    ("wall", "b_5anos", {}),                                                                                         # 4 diez mil
    ("face", "cuarto", {"acts": [(0, "cuarto", {"face": "shocked", "shake": 0.4})]}),                                # 5 pero ojo
    ("=",),                                                                                                          # 6 no compran lo mismo
    ("st", "inflacion", {"dist": 7.8, "dx": 0.3, "acts": [(0, "inflacion", {"face": "nervous", "pose": {"armR": -60}})]}),  # 7 precios suben
    ("wall", "b_inflacion", {"zoom": 3}),                                                                            # 8 inflación
    ("prop", "inflacion", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                      # 9 tres por ciento
    ("wall", "chart_colchon", {}),                                                                                   # 10 8.600
    ("wall", "b_pierdes", {"zoom": 3}),                                                                              # 11 -1.400
    ("face", "inflacion", {"acts": [(0, "inflacion", {"face": "shocked", "shake": 0.3})]}),                          # 12 en 2022
    ("=",),                                                                                                          # 13 en Perú
    ("wall", "b_2022", {"zoom": 3}),                                                                                 # 14 8 %
    ("st", "riesgo", {"dist": 7.8, "dx": 0.3, "acts": [(0, "riesgo", {"face": "shocked", "pose": {"armL": 150}})]}),  # 15 además
    ("prop", "riesgo", {"dx": 1.2, "ay": 1.9, "dist": 2.6}),                                                         # 16 robo
    ("wall", "b_riesgos", {}),                                                                                       # 17 incendio
    ("st", "banco", {"dist": 8.4, "dx": 0.3, "acts": [(0, "banco", {"face": "happy", "pose": {"armR": -60}})]}),     # 18 ahora
    ("wall", "b_plazo", {"zoom": 3}),                                                                                # 19 5 %
    ("wall", "chart_comp", {}),                                                                                      # 20 12.700
    ("face", "banco", {"acts": [(0, "banco", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 21 casi tres mil
    ("prop", "banco", {"dx": 2.0, "ay": 1.0, "dist": 4.0}),                                                          # 22 bancos y cajas
    ("wall", "b_seguro", {}),                                                                                        # 23 seguro
    ("face", "banco", {"acts": [(0, "banco", {"face": "neutral", "pose": {"head": 10}})]}),                          # 24 hasta un tope
    ("wall", "b_sbs", {"zoom": 3}),                                                                                  # 25 SBS
    ("wall", "b_coment", {}),                                                                                        # 26 comenta
    ("st", "cuarto", {"dist": 7.4, "dx": 0.0, "acts": [(0, "cuarto", {"face": "happy", "hop": 0.12})]}),             # 27 próximo video
    ("face", "cuarto", {"acts": [(0, "cuarto", {"face": "confused", "pose": {"head": 12}})]}),                       # 28 gota a gota
]
