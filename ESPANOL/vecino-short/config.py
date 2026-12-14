# Short: ¿Qué pasaría si tu vecino se compra un auto nuevo? (Perú)  (voz: Fernando Martínez)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_dinero"))
import props_extra

GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
RED_T = (255, 120, 120, 255)
GREEN_T = (120, 235, 140, 255)
E = ("=",)
F = lambda st, face, **k: ("face", st, {"acts": [(0, st, {"face": face, **k})]})
ST = lambda st, face="happy", dist=7.4, **k: ("st", st, {"dist": dist, "acts": [(0, st, {"face": face, **k})]})
WL = lambda b, **k: ("wall", b, k)
P = lambda st, dx, ay=1.9, dist=2.6: ("prop", st, {"dx": dx, "ay": ay, "dist": dist})

NAME = "vecino"
TITLE = "¿Qué pasaría si tu vecino se compra un AUTO NUEVO? 🚗💸"
OUTFILE = "Vecino.mp4"
HOOK_CARD = ("EN 5 AÑOS AHORRA CASI", "S/ 140.000", "SIN AUTO NUEVO")
HOOK = ["¿QUÉ PASARÍA SI TU VECINO", "SE COMPRA UN AUTO NUEVO?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI DEJAS\nLAS HORAS EXTRA?")
QUEDATE = "p6"
MARKS = (1, 23, 31)
SEED = 816
ICONS = ["auto", "alcancia", ("pila", "pila.png", 12, 420, 360, 10)]


def draw(dr):
    props_extra.draw(dr, "auto_viejo", "libro")


BOARDS = {
    "b_nuevo": ("AUTO NUEVO", "S/ 80.000"),
    "b_cuota": ("CUOTA x 5 AÑOS", "S/ 2.000\nAL MES"),
    "b_mitad": ("5 AÑOS DESPUÉS", "EL AUTO VALE\nLA MITAD"),
    "b_extra": ("ADEMÁS PAGÓ", "SEGURO +\nINTERESES"),
    "b_140": ("VECINO B AL 6 %", "CASI\nS/ 140.000", GREEN),
    "b_rico": ("A PARECE RICO", "B ES\nRICO", BLUE),
    "b_usados": ("LOS MILLONARIOS", "AUTOS\nUSADOS", GREEN),
    "b_libro": ("EL LIBRO", "\"EL MILLONARIO\nDE AL LADO\"", BLUE),
    "b_coment": ("COMENTA", "¿QUIÉN ES MÁS\nRICO: A O B?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s80k", "S/ 80.000"), ("s2000", "AHORRA S/ 2.000", GREEN_T), ("s140", "S/ 140.000", GREEN_T)]
STICKERS = [("p2", "s80k", 1.8), ("p5", "s2000", 1.8), ("p19", "s140", 2.0)]
STATIONS = {
    "vecA": {"props": [("auto_sobrado.png", 1.2, 0.9, -0.6, False)], "hx": -0.6, "face": "happy",
             "extra": [("c1", "x_town0", -1.9, "happy")]},
    "vecB": {"who": "x_town2", "props": [("auto_viejo.png", 1.5, 1.9, -0.6, False), ("alcancia.png", 0.8, -1.7, -0.4, "rosa")], "face": "happy"},
    "vecA5": {"props": [("auto_susto.png", 1.2, 0.9, -0.6, False), ("pila.png", 0.8, -1.9, -0.5, False)], "hx": -0.6, "face": "nervous"},
    "ahorro": {"who": "x_town2", "props": [("pila.png", 1.3, 1.5, -0.5, False), ("alcancia_feliz.png", 0.9, -1.7, -0.4, "azul")], "face": "happy"},
    "lab": {"who": "prof", "props": [("libro_feliz.png", 0.8, 1.4, -0.4, "azul"), ("auto_viejo_feliz.png", 1.4, -2.1, -0.6, False)], "face": "happy"},
    "final": {"props": [("auto_viejo_sobrado.png", 1.2, 0.9, -0.6, False)], "hx": -0.6, "face": "happy"},
}

SHOTS = [
    ("st", "vecA", {"dist": 8.8, "dx": 0.6, "zoom": 4, "acts": [(0, "vecA", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12}),
                                                              (0, "c1", {"face": "happy"})]}),  # 0 hook
    P("vecA", 0.9, ay=0.9, dist=3.6),                 # 1 A estrena
    WL("b_nuevo", zoom=3),                            # 2 80 mil
    WL("b_cuota"),                                    # 3 cuotas
    ST("vecB", "happy", 7.6),                         # 4 B auto viejo
    P("vecB", -1.7),                                  # 5 ahorra 2000
    F("vecB", "neutral"),                             # 6 quédate
    ST("lab", "happy", 7.6, pose={"armR": -60}),      # 7 millonarios
    ("st", "vecA", {"dist": 8.8, "dx": 0.6, "acts": [(0, "vecA", {"face": "happy"})]}),                         # 8 al principio
    ("st", "vecA", {"dist": 6.6, "dx": -1.25, "acts": [(0, "c1", {"face": "happy", "hop": 0.12}),
                                          (0, "vecA", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),  # 9 estrella
    F("vecA", "happy", hop=0.1),                      # 10 le preguntan
    F("vecB", "neutral", pose={"head": 10}),          # 11 B no avanza
    ("st", "vecA5", {"dist": 8.8, "dx": 0.6, "acts": [(0, "vecA5", {"face": "neutral"})]}),                      # 12 pasan cinco años
    WL("b_mitad"),                                    # 13 vale la mitad
    P("vecA5", 0.9, ay=0.9, dist=3.6),                # 14 pierde valor
    F("vecA5", "nervous"),                            # 15 seguro
    WL("b_extra"),                                    # 16 mantenimiento
    ST("ahorro", "happy", 7.6),                       # 17 B
    P("ahorro", -1.7),                                # 18 al 6 %
    WL("b_140", zoom=3),                              # 19 140 mil
    F("ahorro", "neutral"),                           # 20 y ojo
    F("vecA", "happy"),                               # 21 A parece rico
    WL("b_rico"),                                     # 22 B es rico
    ST("lab", "happy", 7.6),                          # 23 sorpresa
    F("lab", "neutral"),                              # 24 dos investigadores
    E,                                                # 25 Stanley y Danko
    P("lab", 1.4),                                    # 26 miles de millonarios
    P("lab", -2.1, ay=1.0, dist=3.8),                 # 27 no autos de lujo
    WL("b_usados"),                                   # 28 autos usados
    WL("b_libro"),                                    # 29 el libro
    F("vecA5", "shocked", shake=0.4),                 # 30 el que parece rico
    ("st", "final", {"dist": 8.8, "dx": 0.6, "acts": [(0, "final", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),  # 31 ¿quién es más rico?
    WL("b_coment"),                                   # 32 A o B
]
