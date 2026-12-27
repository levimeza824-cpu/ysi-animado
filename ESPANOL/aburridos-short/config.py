# Short: negocios aburridos que dejan dinero  (voz: Fernando Martínez)
NAME = "aburridos"
TITLE = "¿Qué pasaría si abres el negocio MÁS ABURRIDO de tu barrio? 🧺"
OUTFILE = "Negocios_aburridos.mp4"
HOOK = ["¿QUÉ PASARÍA SI ABRES", "EL NEGOCIO MÁS ABURRIDO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI FIRMAS UN\nCONTRATO MILLONARIO?")
MARKS = (8, 17, 26)
SEED = 311
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["casa", "auto", "alcancia", "lavadora", "garrafon", "letrero_p", ("pila", "pila.png", 12, 420, 360, 10)]
BOARDS = {
    "b_cuenta": ("HAZ LA CUENTA", "6 LAVADORAS\nS/ 15 LA CARGA", BLUE),
    "b_dia": ("AL DÍA", "S/ 900"),
    "b_mes": ("AL MES", "S/ 27.000"),
    "b_gastos": ("LUZ, AGUA, ALQUILER…", "−75 %"),
    "b_queda": ("TE QUEDA", "S/ 6.750\nAL MES", GREEN),
    "b_secreto": ("EL SECRETO", "COBRAR POCO,\nMUCHAS VECES", GREEN),
    "b_numeros": ("ANTES DE INVERTIR", "HAZ LOS\nNÚMEROS", BLUE),
    "b_coment": ("COMENTA", "¿QUÉ NEGOCIO\nDE TU BARRIO?", BLUE),
}
CHARTS = {"chart_lava": ([27, 6.75], ["ENTRA", "TE QUEDA"], (40, 170, 90, 255), "MILES DE SOLES AL MES")}
WALL = [n + ".png" for n in BOARDS] + ["chart_lava.png"]
STICKERS_IMG = [("s2400", "S/ 900"), ("s18", "S/ 6.750")]
STICKERS = [("p8", "s2400", 1.8), ("p17", "s18", 2.0)]
STATIONS = {
    "colonia": {"props": [("lavadora_sobrado.png", 1.2, 1.4, -0.5, "rosa"), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "happy"},
    "lava": {"props": [("lavadora_feliz.png", 1.4, 1.4, -0.5, False), ("lavadora.png", 1.4, -1.7, -0.6, False)], "face": "happy"},
    "agua": {"props": [("garrafon_feliz.png", 1.1, 1.3, -0.4, "azul"), ("garrafon.png", 1.0, -1.6, -0.5, False)], "face": "happy"},
    "parking": {"props": [("letrero_p.png", 1.3, 1.4, -0.6, False), ("auto_feliz.png", 1.4, -2.0, -1.0, False)], "face": "happy"},
    "secreto": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "colonia", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "colonia", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "colonia", {"acts": [(0, "colonia", {"face": "confused", "pose": {"head": 12}})]}),                     # 1 ¿cuánto al mes?
    ("st", "lava", {"dist": 7.8, "dx": 0.3, "acts": [(0, "lava", {"face": "neutral", "pose": {"armR": -60}})]}),      # 2 nadie sueña
    ("face", "lava", {"acts": [(0, "lava", {"face": "happy", "hop": 0.1})]}),                                        # 3 nadie la pone
    ("wall", "b_cuenta", {}),                                                                                        # 4 haz la cuenta
    ("=",), ("=",), ("=",),                                                                                          # 5-7
    ("wall", "b_dia", {}),                                                                                           # 8
    ("wall", "b_mes", {"zoom": 3}),                                                                                  # 9
    ("st", "lava", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "lava", {"face": "shocked", "shake": 0.4})]}),    # 10 y ojo
    ("face", "lava", {"acts": [(0, "lava", {"face": "happy", "pose": {"armR": -150}})]}),                           # 11 la máquina trabaja
    ("=",),                                                                                                          # 12 tú no
    ("wall", "b_gastos", {}),                                                                                        # 13 luz
    ("=",), ("=",),                                                                                                  # 14-15
    ("wall", "chart_lava", {}),                                                                                      # 16
    ("wall", "b_queda", {"zoom": 3}),                                                                                # 17
    ("st", "agua", {"dist": 7.8, "dx": 0.3, "acts": [(0, "agua", {"face": "happy", "pose": {"armR": -60}})]}),        # 18 otro negocio
    ("=",),                                                                                                          # 19 purificadora
    ("face", "agua", {"acts": [(0, "agua", {"face": "neutral", "pose": {"head": -10}})]}),                           # 20 garrafón barato
    ("face", "agua", {"acts": [(0, "agua", {"face": "happy", "hop": 0.1})]}),                                        # 21 vuelve cada semana
    ("st", "parking", {"dist": 8.4, "dx": 0.3, "acts": [(0, "parking", {"face": "happy", "pose": {"armR": -150}})]}), # 22 uno más
    ("=",),                                                                                                          # 23
    ("face", "parking", {"acts": [(0, "parking", {"face": "happy", "hop": 0.1})]}),                                  # 24 cobra por hora
    ("=",),                                                                                                          # 25
    ("st", "secreto", {"dist": 7.6, "dx": 0.3, "acts": [(0, "secreto", {"face": "confused", "pose": {"head": 12}})]}),  # 26 ¿el secreto?
    ("wall", "b_secreto", {"zoom": 3}),                                                                              # 27
    ("=",),                                                                                                          # 28
    ("face", "secreto", {"acts": [(0, "secreto", {"face": "happy", "hop": 0.1})]}),                                  # 29 cliente regresa
    ("st", "colonia", {"dist": 7.8, "dx": 0.4, "acts": [(0, "colonia", {"face": "neutral", "pose": {"armR": -60}})]}),  # 30 lo aburrido
    ("=",),                                                                                                          # 31
    ("wall", "b_numeros", {}),                                                                                       # 32
    ("=",),                                                                                                          # 33
    ("wall", "b_coment", {}),                                                                                        # 34
    ("=",),                                                                                                          # 35 coméntalo
    ("st", "colonia", {"dist": 8.0, "dx": 0.4, "acts": [(0, "colonia", {"face": "happy", "hop": 0.12})]}),            # 35 próximo
    ("=",),                                                                                                          # 36
    ("face", "colonia", {"acts": [(0, "colonia", {"face": "confused", "pose": {"head": 12}})]}),                     # 37
]
