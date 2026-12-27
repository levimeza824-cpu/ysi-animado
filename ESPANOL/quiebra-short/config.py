# Short: el futbolista que se quedó en la quiebra (voz: Fernando Martínez)
NAME = "quiebra"
TITLE = "¿Qué pasaría si firmas un contrato MILLONARIO… y terminas en la QUIEBRA? ⚽💸"
OUTFILE = "Futbolista_en_quiebra.mp4"
HOOK = ["¿QUÉ PASARÍA SI FIRMAS", "UN CONTRATO MILLONARIO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿CUÁNTO GANA MBAPPÉ MIENTRAS\nTÚ GANAS EL SUELDO MÍNIMO?")
MARKS = (13, 22, 30)
SEED = 417
MINOR = True
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["balon", "trofeo", "auto", "casa", "alcancia", ("pila", "pila.png", 12, 420, 360, 10),
         ("billetes", "billetes.png", 14, 560, 300, 4)]
BOARDS = {
    "b_sueldo": ("LE PAGAN", "S/ 50.000\nAL MES", GREEN),
    "b_carrera": ("UNA CARRERA DURA", "~10 AÑOS", BLUE),
    "b_negocio": ("NEGOCIO \"SEGURO\"", "−S/ 500.000"),
    "b_cero": ("A LOS 33 AÑOS", "SUELDO:\nS/ 0"),
    "b_4de10": ("EN INGLATERRA", "HASTA\n4 DE 10\nEN QUIEBRA"),
    "b_problema": ("EL PROBLEMA", "CUÁNTO\nSE QUEDABA", BLUE),
    "b_l1": ("LECCIÓN 1", "TU SUELDO\nNO ES ETERNO", BLUE),
    "b_l2": ("LECCIÓN 2", "GUARDA\nPRIMERO", GREEN),
    "b_l3": ("LECCIÓN 3", "SI NO LO\nENTIENDES,\nNO INVIERTAS", BLUE),
    "b_coment": ("TU PRIMER SUELDO", "A) GASTARLO\nB) GUARDARLO", BLUE),
}
CHARTS = {"chart_retiro": ([0, 30], ["ENTRA", "SALE"], (230, 60, 70, 255), "AL RETIRARSE (MILES S/ AL MES)")}
WALL = [n + ".png" for n in BOARDS] + ["chart_retiro.png"]
STICKERS_IMG = [("s50", "S/ 50.000"), ("s500", "−S/ 500.000", (255, 120, 120, 255), "x"), ("s0", "S/ 0", (255, 120, 120, 255), "x")]
STICKERS = [("p5", "s50", 1.8), ("p16", "s500", 1.8), ("p19", "s0", 1.8)]
STATIONS = {
    "cancha": {"props": [("balon_feliz.png", 0.9, 1.3, -0.4, "azul"), ("trofeo_feliz.png", 1.2, -1.6, -0.5, False)], "face": "happy"},
    "lujo": {"props": [("auto_sobrado.png", 1.5, 1.9, -0.8, False), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "happy"},
    "negocio": {"props": [("billetes.png", 0.8, 1.3, -0.4, "rosa"), ("alcancia_susto.png", 0.9, -1.6, -0.5, False)], "face": "happy"},
    "retiro": {"props": [("balon_susto.png", 0.9, 1.3, -0.4, "rosa"), ("auto_susto.png", 1.4, -2.0, -1.0, False)], "face": "shocked"},
    "leccion": {"props": [("alcancia_feliz.png", 0.9, 1.2, -0.4, "azul"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "cancha", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "cancha", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "cancha", {"acts": [(0, "cancha", {"face": "nervous", "pose": {"head": 10}})]}),                          # 1 muchos futbolistas
    ("st", "cancha", {"dist": 7.6, "dx": 0.3, "acts": [(0, "cancha", {"face": "happy", "pose": {"armR": -60}})]}),      # 2 imagina a Lucho
    ("prop", "cancha", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                           # 3 debuta
    ("face", "cancha", {"acts": [(0, "cancha", {"face": "shouting", "pose": {"armL": 150, "armR": -150}, "hop": 0.14})]}),  # 4 mete goles
    ("wall", "b_sueldo", {"zoom": 3}),                                                                                 # 5 50 mil
    ("st", "lujo", {"dist": 8.0, "dx": 0.3, "acts": [(0, "lujo", {"face": "happy", "pose": {"armR": -60}})]}),          # 6 primero
    ("prop", "lujo", {"dx": 1.9, "ay": 0.75, "dist": 3.6}),                                                            # 7 auto deportivo
    ("face", "lujo", {"acts": [(0, "lujo", {"face": "happy", "hop": 0.1})]}),                                          # 8 luego
    ("prop", "lujo", {"dx": 1.9, "ay": 0.75, "dist": 3.2, "zoom": 18}),                                                # 9 otro
    ("st", "lujo", {"dist": 8.6, "dx": -0.6, "acts": [(0, "lujo", {"face": "happy", "pose": {"armL": 120}})]}),          # 10 después
    ("=",),                                                                                                            # 11 casa
    ("face", "lujo", {"acts": [(0, "lujo", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),   # 12 fiestas
    ("st", "lujo", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "lujo", {"face": "shocked", "shake": 0.4})]}),      # 13 y ojo
    ("wall", "b_carrera", {}),                                                                                         # 14 diez años
    ("st", "negocio", {"dist": 7.8, "dx": 0.3, "acts": [(0, "negocio", {"face": "happy", "pose": {"armR": -60}})]}),     # 15 negocio seguro
    ("prop", "negocio", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                          # 16 medio millón
    ("wall", "b_negocio", {"zoom": 3}),                                                                                # 17 quiebra
    ("st", "retiro", {"dist": 7.8, "dx": 0.3, "acts": [(0, "retiro", {"face": "nervous", "pose": {"head": -12}})]}),     # 18 se lesiona
    ("wall", "b_cero", {"zoom": 3}),                                                                                   # 19 sueldo cero
    ("wall", "chart_retiro", {}),                                                                                      # 20 siguen cobrando
    ("face", "retiro", {"acts": [(0, "retiro", {"face": "shocked", "shake": 0.3})]}),                                  # 21 en Inglaterra
    ("wall", "b_4de10", {}),                                                                                           # 22 4 de 10
    ("st", "leccion", {"dist": 7.6, "dx": 0.3, "acts": [(0, "leccion", {"face": "confused", "pose": {"head": 12}})]}),   # 23 ¿el problema?
    ("face", "leccion", {"acts": [(0, "leccion", {"face": "neutral", "pose": {"armR": -60}})]}),                       # 24 no era cuánto ganaba
    ("wall", "b_problema", {"zoom": 3}),                                                                               # 25 cuánto se quedaba
    ("st", "leccion", {"dist": 8.0, "dx": 0.3, "acts": [(0, "leccion", {"face": "happy", "pose": {"armR": -150}})]}),   # 26 tres lecciones
    ("wall", "b_l1", {}),                                                                                              # 27
    ("wall", "b_l2", {}),                                                                                              # 28
    ("wall", "b_l3", {}),                                                                                              # 29
    ("face", "leccion", {"acts": [(0, "leccion", {"face": "confused", "pose": {"head": 12}})]}),                       # 30 tu primer sueldo
    ("=",),                                                                                                            # 31 ¿qué harías?
    ("wall", "b_coment", {}),                                                                                          # 32 A o B
    ("=",), ("=",), ("=",), ("=",),                                                                                    # 33-36
    ("st", "cancha", {"dist": 8.0, "dx": 0.4, "acts": [(0, "cancha", {"face": "happy", "hop": 0.12})]}),               # 31 próximo video
    ("face", "cancha", {"acts": [(0, "cancha", {"face": "confused", "pose": {"head": 12}})]}),                         # 32 ¿cuánto gana Mbappé?
]
