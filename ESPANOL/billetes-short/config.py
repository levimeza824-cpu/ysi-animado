# Short 21: un millón en billetes de veinte  (voz: Fernando Martínez)
NAME = "billetes"
TITLE = "¿Qué pasaría si te pagan UN MILLÓN en billetes de $20? 💵😱"
OUTFILE = "Billetes.mp4"
HOOK = ["¿QUÉ PASARÍA SI", "TE PAGAN $1 MILLÓN EN BILLETES DE $20?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI TE SUBEN EL\nSUELDO Y ERES MÁS POBRE?")
MARKS = (5, 11, 19)
SEED = 211
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["alcancia", "banco", "maletin", ("billetes", "fajo.png", 10, 560, 260, 7), ("pila", "pila.png", 12, 420, 360, 3)]
BOARDS = {
    "b_billetes": ("$1.000.000 EN BILLETES DE $20", "50.000\nBILLETES"),
    "b_horas": ("1 BILLETE POR SEGUNDO", "CASI\n14 HORAS"),
    "b_cancha": ("EN EL PISO CUBREN", "CASI UNA\nCANCHA"),
    "b_137": ("GUARDANDO $20 AL DÍA", "137\nAÑOS"),
    "b_27": ("INVIRTIENDO AL 10 %", "27\nAÑOS", GREEN),
    "b_110": ("MISMO BILLETE", "110 AÑOS\nMENOS", GREEN),
    "b_secreto": ("EL SECRETO", "EL\nTIEMPO", BLUE),
    "b_coment": ("COMENTA", "¿CUÁNTOS\nAÑOS\nTIENES?", BLUE),
}
CHARTS = {"chart_anios": ([137, 27], ["GUARDAR", "INVERTIR"], (220, 60, 70, 255), "AÑOS PARA $1 MILLÓN")}
WALL = [n + ".png" for n in BOARDS] + ["chart_anios.png"]
STICKERS_IMG = [("s50", "50.000 BILLETES"), ("s137", "137 AÑOS", (255, 140, 120, 255), "x")]
STICKERS = [("p1", "s50", 2.0), ("p11", "s137", 2.4)]
STATIONS = {
    "conteo": {"props": [("fajo.png", 1.1, 1.6, -0.5, False), ("fajo.png", 0.8, 2.3, -1.2, False)], "face": "happy"},
    "piso": {"props": [("fajo.png", 0.9, 1.6, -0.3, False), ("fajo.png", 0.9, -1.8, -0.3, False)], "face": "happy"},
    "cajon": {"props": [("alcancia_susto.png", 0.9, 1.1, -0.4, "rosa")], "face": "confused"},
    "invierte": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul"), ("banco_feliz.png", 1.6, -2.1, -1.0, False)], "face": "happy"},
    "oficina": {"props": [("maletin_sobrado.png", 0.9, 1.5, -0.4, False)], "face": "confused", "hx": 0.3,
                "extra": [("jefe", "x_official", -1.6, "happy")]},
}
SHOTS = [
    ("st", "conteo", {"dist": 8.2, "dx": 0.5, "zoom": 4, "acts": [(0, "conteo", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("wall", "b_billetes", {"zoom": 3}),                                                                            # 1 50.000
    ("st", "conteo", {"dist": 7.2, "dx": 0.4, "acts": [(0, "conteo", {"face": "nervous", "pose": {"armR": -60}})]}),   # 2 a uno por segundo
    ("face", "conteo", {"acts": [(0, "conteo", {"face": "nervous", "shake": 0.3})]}),                               # 3 sin comer
    ("wall", "b_horas", {}),                                                                                         # 4 14 horas
    ("st", "piso", {"dist": 8.6, "dx": 0.3, "acts": [(0, "piso", {"face": "happy", "pose": {"armL": 120}})]}),        # 5 en el piso
    ("=",),                                                                                                          # 6
    ("wall", "b_cancha", {}),                                                                                        # 7 cancha
    ("face", "piso", {"acts": [(0, "piso", {"face": "happy", "hop": 0.1})]}),                                        # 8 muchísimo dinero
    ("st", "cajon", {"dist": 7.6, "dx": 0.5, "acts": [(0, "cajon", {"face": "confused", "pose": {"head": 12}})]}),    # 9 al revés
    ("=",),                                                                                                          # 10 ¿cuánto tardas?
    ("wall", "b_137", {"zoom": 3}),                                                                                  # 11 137 años
    ("face", "cajon", {"acts": [(0, "cajon", {"face": "shocked", "shake": 0.4})]}),                                  # 12 ni tus nietos
    ("st", "cajon", {"dist": 7.0, "zoom": 2, "acts": [(0, "cajon", {"face": "neutral"})]}),                          # 13 y ojo
    ("=",),                                                                                                          # 14
    ("face", "cajon", {"acts": [(0, "cajon", {"face": "confused", "pose": {"head": -12}})]}),                        # 15 no crecen
    ("st", "invierte", {"dist": 8.4, "dx": 0.2, "acts": [(0, "invierte", {"face": "happy", "hop": 0.12})]}),          # 16 inviertes
    ("wall", "b_27", {"zoom": 3}),                                                                                   # 17 27 años
    ("wall", "chart_anios", {}),                                                                                     # 18 mismo billete
    ("wall", "b_110", {"zoom": 3}),                                                                                  # 19 110 años menos
    ("face", "invierte", {"acts": [(0, "invierte", {"face": "happy"})]}),                                            # 20 el secreto
    ("wall", "b_secreto", {}),                                                                                       # 21 tiempo
    ("st", "conteo", {"dist": 7.4, "dx": 0.6, "acts": [(0, "conteo", {"face": "happy", "pose": {"armR": -150}})]}),   # 22 empieza hoy
    ("=",),                                                                                                          # 23
    ("wall", "b_coment", {}),                                                                                        # 24 comenta
    ("st", "oficina", {"dist": 8.4, "acts": [(0, "jefe", {"face": "happy", "pose": {"armR": -60}})]}),                # 25 próximo video
    ("face", "oficina", {"acts": [(0, "oficina", {"face": "shocked", "shake": 0.4})]}),                              # 26
]
