# Short: ¿Qué pasaría si tu amigo siempre "olvida" la billetera? (Perú)  (voz: Fernando Martínez)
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

NAME = "billetera"
TITLE = "¿Qué pasaría si tu amigo SIEMPRE olvida la billetera? 👛😬"
OUTFILE = "Billetera.mp4"
HOOK_CARD = ('TU AMIGO TE CUESTA CASI', 'S/ 8.000', 'EN 10 AÑOS')
HOOK = ["¿QUÉ PASARÍA SI TU AMIGO", "SIEMPRE OLVIDA LA BILLETERA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI SIEMPRE\nCOMPRAS EL 2X1?")
QUEDATE = "p3"
MARKS = (5, 27, 34)
SEED = 812
ICONS = [("taza", "S/ 5"), "hormigas", "alcancia", "curva", "torta", ("pila", "pila.png", 12, 420, 360, 10)]


def draw(dr):
    props_extra.draw(dr, "plato", "billetera")


BOARDS = {
    "b_sistema": ("2 VECES AL MES", "ES UN\nSISTEMA"),
    "b_25": ("CADA VEZ", "S/ 25"),
    "b_ano": ("AL AÑO", "S/ 600"),
    "b_prox": ("TU AMIGO", "\"LA PRÓXIMA\nTE PAGO\"", BLUE),
    "b_diez": ("EN 10 AÑOS AL 6 %", "CASI\nS/ 8.000", GREEN),
    "b_salida": ("LA SALIDA", "CADA UNO\nLO SUYO", GREEN),
    "b_coment": ("COMENTA", "¿TIENES UN\nAMIGO ASÍ?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s50", "S/ 50 AL MES", RED_T, "x"), ("s600", "S/ 600 AL AÑO", RED_T, "x"), ("s8000", "S/ 7.900")]
STICKERS = [("p10", "s50", 1.8), ("p12", "s600", 2.0), ("p30", "s8000", 2.0)]
STATIONS = {
    "mesa": {"props": [("plato.png", 0.75, 1.1, -0.4, "azul")], "hx": 0.0, "face": "nervous",
             "extra": [("a1", "x_randy", 2.2, "happy", True)]},
    "cuenta": {"props": [("billetera_dormido.png", 0.8, 1.3, -0.4, "rosa"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "nervous"},
    "cafe": {"props": [("taza.png", 0.9, 1.3, -0.4, "azul"), ("hormigas.png", 0.7, -1.8, -0.5, False)], "face": "confused"},
    "amigo": {"who": "x_randy", "props": [("torta_feliz.png", 0.8, 1.3, -0.4, "rosa")], "face": "happy"},
    "lab": {"who": "prof", "props": [("alcancia_feliz.png", 0.9, 1.4, -0.4, "azul"), ("curva.png", 1.6, -1.9, -0.6, False)], "face": "happy"},
    "final": {"props": [("billetera_feliz.png", 0.8, 1.3, -0.4, "azul")], "face": "happy"},
}

SHOTS = [
    ("st", "mesa", {"dist": 9.6, "dx": 1.1, "zoom": 4, "acts": [(0, "mesa", {"face": "nervous", "pose": {"armR": -60}}),
                                                               (0, "a1", {"face": "happy", "hop": 0.12})]}),  # 0 hook
    F("mesa", "confused", pose={"head": 10}),         # 1 una vez mala suerte
    WL("b_sistema", zoom=3),                          # 2 dos veces: sistema
    F("mesa", "neutral"),                             # 3 quédate
    ST("lab", "happy", 7.6, pose={"armR": -60}),      # 4 cuánto cuesta en 10 años
    WL("b_25"),                                       # 5 25 soles
    P("mesa", 1.1),                                   # 6 un menú
    E,                                                # 7 gaseosa
    F("mesa", "nervous"),                             # 8 pasaje
    P("cuenta", 1.3),                                 # 9 dos veces al mes
    E,                                                # 10 cincuenta
    WL("b_ano", zoom=3),                              # 11 al año
    E,                                                # 12 600
    F("cuenta", "confused"),                          # 13 no lo sientes
    E,                                                # 14 nunca de golpe
    P("cafe", 1.3),                                   # 15 factor café
    P("cafe", -1.8, ay=1.0, dist=3.4),                # 16 se comen tu plata
    F("amigo", "neutral"),                            # 17 y ojo
    ST("amigo", "happy", 7.2),                        # 18 no es pobre
    P("amigo", 1.3),                                  # 19 cumpleaños
    F("amigo", "happy", hop=0.12, pose={"armL": 150, "armR": -150}),  # 20 concierto
    E,                                                # 21 también
    F("mesa", "nervous"),                             # 22 le recuerdas
    ("st", "mesa", {"dist": 9.4, "dx": 1.1, "acts": [(0, "a1", {"face": "happy", "hop": 0.1})]}),  # 23 te dice
    ("face", "a1", {"acts": [(0, "a1", {"face": "happy", "pose": {"armR": -60}})]}),          # 24 uy
    WL("b_prox"),                                     # 25 la próxima te pago
    F("mesa", "confused", pose={"head": -10}),        # 26 nunca llega
    ST("lab", "happy", 7.6),                          # 27 sorpresa
    P("lab", 1.4),                                    # 28 ahorraras al 6 %
    F("lab", "neutral"),                              # 29 no seis mil
    WL("b_diez", zoom=3),                             # 30 casi ocho mil
    F("cuenta", "shocked", shake=0.4),                # 31 precio real
    ST("final", "happy", 7.2),                        # 32 salida fácil
    WL("b_salida"),                                   # 33 cada uno lo suyo
    F("final", "happy", pose={"armL": 150, "armR": -150}, hop=0.12),  # 34 amigo así
    E,                                                # 35 sí o no
    WL("b_coment"),                                   # 36 etiquétalo
]
