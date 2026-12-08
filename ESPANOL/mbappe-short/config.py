# Short: ¿Cuánto gana Mbappé mientras tú ganas el sueldo mínimo? (Perú)  (voz: Fernando Martínez)
NAME = "mbappe"
TITLE = "¿Cuánto gana MBAPPÉ mientras tú ganas el SUELDO MÍNIMO? ⚽💸"
OUTFILE = "Mbappe_sueldo_minimo.mp4"
HOOK = ["¿CUÁNTO GANA MBAPPÉ MIENTRAS", "TÚ GANAS EL SUELDO MÍNIMO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI VENDES\nLO QUE YA SABES HACER?")
MARKS = (7, 18, 29)
SEED = 523
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["balon", "trofeo", "reloj", "piramide", "alcancia", "casa", ("pila", "pila.png", 12, 420, 360, 10),
         ("billetes", "billetes.png", 14, 560, 300, 4)]
BOARDS = {
    "b_minimo": ("SUELDO MÍNIMO PERÚ", "S/ 1.230\nAL MES", BLUE),
    "b_mbappe": ("MBAPPÉ · SUELDO FIJO", "€31 MILL.\nAL AÑO", GREEN),
    "b_soles": ("EN SOLES", "+S/ 120\nMILLONES", GREEN),
    "b_dia": ("UN DÍA SUYO", "+S/ 300.000", GREEN),
    "b_20": ("= SUELDO MÍNIMO DE", "~20 AÑOS"),
    "b_minuto": ("POR MINUTO", "+S/ 200", GREEN),
    "b_5min": ("TU SUELDO DEL MES", "= 5 MINUTOS\nDE MBAPPÉ"),
    "b_7000": ("SU AÑO = TU SUELDO DE", "7.000\nAÑOS"),
    "b_impuestos": ("ANTES DE IMPUESTOS", "~50 %\nA HACIENDA", BLUE),
    "b_pregunta": ("PREGÚNTATE", "¿QUÉ SABES\nHACER?", BLUE),
    "b_coment": ("COMENTA", "¿CUÁNTO\nTARDAS TÚ?", BLUE),
}
CHARTS = {"chart_neto": ([31, 16], ["BRUTO", "NETO"], (40, 170, 90, 255), "MILLONES DE € AL AÑO (APROX.)")}
WALL = [n + ".png" for n in BOARDS] + ["chart_neto.png"]
STICKERS_IMG = [("s1230", "S/ 1.230"), ("s300", "+S/ 300.000"), ("s200", "+S/ 200 / MIN"), ("s7000", "7.000 AÑOS")]
STICKERS = [("p3", "s1230", 1.8), ("p8", "s300", 1.8), ("p11", "s200", 1.8), ("p18", "s7000", 1.8)]
STATIONS = {
    "estadio": {"props": [("balon_sobrado.png", 0.9, 1.3, -0.4, "azul"), ("trofeo_feliz.png", 1.2, -1.6, -0.5, False)], "face": "happy"},
    "peru": {"props": [("alcancia_susto.png", 0.9, 1.2, -0.4, "rosa"), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "happy"},
    "reloj": {"props": [("reloj_susto.png", 1.0, 1.3, -0.4, "azul"), ("billetes.png", 0.8, -1.8, -0.5, False)], "face": "happy"},
    "piramide": {"props": [("piramide_dormido.png", 1.6, 2.0, -1.2, False), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
    "secreto": {"props": [("balon_feliz.png", 0.9, 1.3, -0.4, "rosa"), ("alcancia_feliz.png", 0.9, -1.6, -0.5, False)], "face": "happy"},
}
SHOTS = [
    ("st", "estadio", {"dist": 8.2, "dx": 0.3, "zoom": 4, "acts": [(0, "estadio", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),  # 0 hook
    ("face", "estadio", {"acts": [(0, "estadio", {"face": "confused", "pose": {"head": 12}})]}),                      # 1 ¿un solo día?
    ("st", "peru", {"dist": 7.8, "dx": 0.3, "acts": [(0, "peru", {"face": "neutral", "pose": {"armR": -60}})]}),       # 2 en Perú
    ("wall", "b_minimo", {"zoom": 3}),                                                                                 # 3 1.230
    ("wall", "b_mbappe", {}),                                                                                          # 4 31 millones
    ("face", "estadio", {"acts": [(0, "estadio", {"face": "shocked", "shake": 0.3})]}),                                # 5 en soles
    ("wall", "b_soles", {"zoom": 3}),                                                                                  # 6 120 millones
    ("st", "reloj", {"dist": 7.8, "dx": 0.3, "acts": [(0, "reloj", {"face": "happy", "pose": {"armR": -60}})]}),       # 7 un día suyo
    ("wall", "b_dia", {"zoom": 3}),                                                                                    # 8 300 mil
    ("wall", "b_20", {}),                                                                                              # 9 20 años
    ("prop", "reloj", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                            # 10 por minuto
    ("wall", "b_minuto", {"zoom": 3}),                                                                                 # 11 200
    ("face", "reloj", {"acts": [(0, "reloj", {"face": "shocked", "shake": 0.3})]}),                                    # 12 o sea
    ("st", "peru", {"dist": 7.4, "dx": 0.3, "acts": [(0, "peru", {"face": "nervous", "pose": {"head": -10}})]}),       # 13 tu sueldo del mes
    ("wall", "b_5min", {}),                                                                                            # 14 5 minutos
    ("face", "peru", {"acts": [(0, "peru", {"face": "confused", "pose": {"head": 12}})]}),                             # 15 mientras ves
    ("prop", "reloj", {"dx": -1.8, "ay": 0.6, "dist": 2.8}),                                                           # 16 otros 200
    ("st", "piramide", {"dist": 8.4, "dx": 0.3, "acts": [(0, "piramide", {"face": "neutral", "pose": {"armR": -60}})]}),  # 17 para juntar
    ("wall", "b_7000", {"zoom": 3}),                                                                                   # 18 7.000 años
    ("prop", "piramide", {"dx": 2.0, "ay": 0.9, "dist": 3.8}),                                                         # 19 pirámides
    ("st", "piramide", {"dist": 7.4, "dx": 0.3, "zoom": 2, "acts": [(0, "piramide", {"face": "shocked", "shake": 0.4})]}),  # 20 pero ojo
    ("wall", "b_impuestos", {}),                                                                                       # 21 antes de impuestos
    ("face", "piramide", {"acts": [(0, "piramide", {"face": "neutral", "pose": {"head": -10}})]}),                     # 22 en España
    ("wall", "chart_neto", {}),                                                                                        # 23 la mitad
    ("st", "secreto", {"dist": 7.6, "dx": 0.3, "acts": [(0, "secreto", {"face": "confused", "pose": {"head": 12}})]}),  # 24 ¿su secreto?
    ("prop", "secreto", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                          # 25 millones quieren ver
    ("face", "secreto", {"acts": [(0, "secreto", {"face": "happy", "pose": {"armR": -60}})]}),                         # 26 no eres Mbappé
    ("=",),                                                                                                            # 27 pregúntate
    ("wall", "b_pregunta", {"zoom": 3}),                                                                               # 28 ¿qué sabes hacer?
    ("wall", "b_coment", {}),                                                                                          # 29 comenta
    ("st", "estadio", {"dist": 8.0, "dx": 0.4, "acts": [(0, "estadio", {"face": "happy", "hop": 0.12})]}),             # 30 próximo video
    ("face", "estadio", {"acts": [(0, "estadio", {"face": "confused", "pose": {"head": 12}})]}),                       # 31
]
