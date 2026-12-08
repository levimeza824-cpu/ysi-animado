# Short: ¿Qué pasaría si vendes lo que ya sabes hacer?  (voz: Fernando Martínez)
NAME = "vender"
TITLE = "¿Qué pasaría si lo que haces GRATIS te pagara un SEGUNDO SUELDO? 🎂💸"
OUTFILE = "Vender_lo_que_sabes.mp4"
HOOK = ["¿QUÉ PASARÍA SI LO QUE HACES", "GRATIS TE PAGARA UN SUELDO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI GUARDAS TU DINERO\nDEBAJO DEL COLCHÓN 5 AÑOS?")
MARKS = (7, 16, 33)
SEED = 631
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["torta", "alcancia", "casa", "cama", ("telefono", "VENDO\nTORTAS", "S/ 35"),
         ("pila", "pila.png", 12, 420, 360, 10), ("billetes", "billetes.png", 14, 560, 300, 4)]
BOARDS = {
    "b_gratis": ("LO QUE HACES GRATIS", "YA ES UN\nNEGOCIO", GREEN),
    "b_costo": ("TE CUESTA", "S/ 15"),
    "b_precio": ("LA VENDES A", "S/ 35", GREEN),
    "b_ganas": ("TE QUEDAN", "S/ 20\nPOR TORTA", GREEN),
    "b_semana": ("10 TORTAS A LA SEMANA", "S/ 200", GREEN),
    "b_mes": ("AL MES", "~S/ 800", GREEN),
    "b_sin": ("NO NECESITAS", "LOCAL NI\nTARJETAS", BLUE),
    "b_p1": ("PASO 1", "ESCRIBE\n3 COSAS", BLUE),
    "b_p2": ("PASO 2", "5 CONOCIDOS\nPOR WHATSAPP", BLUE),
    "b_p3": ("PASO 3", "COBRA DESDE\nEL PRIMERO", GREEN),
    "b_foto": ("CLIENTE CONTENTO", "FOTO +\nRECOMIENDA", BLUE),
    "b_cliente": ("SE EMPIEZA CON", "EL PRIMER\nCLIENTE", GREEN),
    "b_coment": ("COMENTA", "¿QUÉ SABES\nHACER TÚ?", BLUE),
}
CHARTS = {"chart_sueldo": ([800, 1230], ["TORTAS", "SUELDO MÍN."], (40, 170, 90, 255), "SOLES AL MES (APROX.)")}
WALL = [n + ".png" for n in BOARDS] + ["chart_sueldo.png"]
STICKERS_IMG = [("s20", "+S/ 20"), ("s200", "+S/ 200"), ("s800", "+S/ 800 / MES"), ("s5", "5 CONOCIDOS")]
STICKERS = [("p11", "s20", 1.8), ("p13", "s200", 1.8), ("p15", "s800", 1.8), ("p23", "s5", 1.8)]
STATIONS = {
    "cocina": {"props": [("torta_feliz.png", 0.9, 1.3, -0.4, "rosa"), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "happy"},
    "cuenta": {"props": [("billetes.png", 0.8, 1.3, -0.4, "azul"), ("alcancia_feliz.png", 0.9, -1.6, -0.5, False)], "face": "happy"},
    "whatsapp": {"props": [("telefono_feliz.png", 1.2, 1.3, -0.4, "azul"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
    "cliente": {"props": [("torta_sobrado.png", 0.9, 1.3, -0.4, "rosa"), ("alcancia_feliz.png", 0.9, -1.6, -0.5, False)], "face": "happy"},
    "colchon": {"props": [("cama.png", 1.1, 0.4, -0.8, False)], "hx": -0.9, "face": "confused"},
}
SHOTS = [
    ("st", "cocina", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "cocina", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "cocina", {"acts": [(0, "cocina", {"face": "confused", "pose": {"head": 12}})]}),                        # 1 piensa
    ("prop", "cocina", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                         # 2 cocinas rico
    ("prop", "whatsapp", {"dx": 1.3, "ay": 2.0, "dist": 2.8}),                                                       # 3 celulares
    ("face", "cocina", {"acts": [(0, "cocina", {"face": "happy", "pose": {"armR": -60}})]}),                         # 4 mi hijo
    ("wall", "b_gratis", {"zoom": 3}),                                                                               # 5 ya es negocio
    ("face", "cocina", {"acts": [(0, "cocina", {"face": "nervous", "pose": {"head": -10}})]}),                       # 6 no cobras
    ("st", "cuenta", {"dist": 7.8, "dx": 0.3, "acts": [(0, "cuenta", {"face": "neutral", "pose": {"armR": -60}})]}),  # 7 haz la cuenta
    ("prop", "cocina", {"dx": 1.3, "ay": 1.9, "dist": 2.4, "zoom": 14}),                                             # 8 una torta
    ("wall", "b_costo", {}),                                                                                         # 9 15
    ("wall", "b_precio", {"zoom": 3}),                                                                               # 10 35
    ("wall", "b_ganas", {}),                                                                                         # 11 20
    ("st", "cuenta", {"dist": 7.4, "dx": 0.3, "acts": [(0, "cuenta", {"face": "happy", "pose": {"armL": 120}})]}),   # 12 diez a la semana
    ("wall", "b_semana", {"zoom": 3}),                                                                               # 13 200
    ("face", "cuenta", {"acts": [(0, "cuenta", {"face": "shocked", "shake": 0.3})]}),                                # 14 al mes
    ("wall", "b_mes", {"zoom": 3}),                                                                                  # 15 800
    ("wall", "chart_sueldo", {}),                                                                                    # 16 dos tercios
    ("st", "cocina", {"dist": 8.0, "dx": 0.3, "acts": [(0, "cocina", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 17 desde tu cocina
    ("face", "cocina", {"acts": [(0, "cocina", {"face": "shocked", "shake": 0.4})]}),                                # 18 y ojo
    ("wall", "b_sin", {}),                                                                                           # 19 sin local
    ("st", "whatsapp", {"dist": 7.8, "dx": 0.3, "acts": [(0, "whatsapp", {"face": "neutral", "pose": {"armR": -60}})]}),  # 20 paso uno
    ("wall", "b_p1", {"zoom": 3}),                                                                                   # 21
    ("face", "whatsapp", {"acts": [(0, "whatsapp", {"face": "happy", "pose": {"armR": -150}})]}),                    # 22 paso dos
    ("prop", "whatsapp", {"dx": 1.3, "ay": 2.0, "dist": 2.8}),                                                       # 23 whatsapp
    ("wall", "b_p2", {"zoom": 3}),                                                                                   # 24 hoy mismo
    ("st", "cliente", {"dist": 7.8, "dx": 0.3, "acts": [(0, "cliente", {"face": "neutral", "pose": {"armR": -60}})]}),  # 25 paso tres
    ("wall", "b_p3", {}),                                                                                            # 26 cobra
    ("face", "cliente", {"acts": [(0, "cliente", {"face": "nervous", "pose": {"head": 10}})]}),                      # 27 aunque sea poco
    ("prop", "cliente", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                        # 28 contento
    ("wall", "b_foto", {}),                                                                                          # 29 foto
    ("st", "cliente", {"dist": 8.0, "dx": 0.3, "acts": [(0, "cliente", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 30 así empiezan
    ("wall", "b_cliente", {"zoom": 3}),                                                                              # 31 primer cliente
    ("face", "cliente", {"acts": [(0, "cliente", {"face": "happy", "pose": {"armR": -60}})]}),                       # 32 no capital
    ("wall", "b_coment", {}),                                                                                        # 33 comenta
    ("face", "cocina", {"acts": [(0, "cocina", {"face": "happy", "hop": 0.1})]}),                                    # 34 primer cliente
    ("st", "colchon", {"dist": 8.0, "dx": 0.4, "acts": [(0, "colchon", {"face": "happy", "hop": 0.12})]}),           # 35 próximo video
    ("face", "colchon", {"acts": [(0, "colchon", {"face": "confused", "pose": {"head": 12}})]}),                     # 36 colchón
]
