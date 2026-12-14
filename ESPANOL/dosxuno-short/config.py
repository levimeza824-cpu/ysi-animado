# Short: ¿Qué pasaría si siempre compras el 2x1? (Perú)  (voz: Fernando Martínez)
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

NAME = "dosxuno"
TITLE = "¿Qué pasaría si SIEMPRE compras el 2x1? 🛒🏷️"
OUTFILE = "Dos_por_uno.mp4"
HOOK = ["¿QUÉ PASARÍA SI SIEMPRE", "COMPRAS EL 2X1?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI PIDES\nDELIVERY TODOS LOS DÍAS?")
QUEDATE = "p3"
MARKS = (5, 20, 32)
SEED = 813
ICONS = ["alcancia", ("pila", "pila.png", 12, 420, 360, 10)]


def draw(dr):
    props_extra.draw(dr, "cartel2x1", "carrito", "lata")


BOARDS = {
    "b_50": ("UN 2X1 QUE NO NECESITABAS", "S/ 50"),
    "b_ano": ("AL AÑO", "S/ 1.200"),
    "b_cartel": ("LO ÚNICO BARATO", "EL\nCARTEL"),
    "b_limite": ("CARTEL CON LÍMITE", "MÁXIMO 12\nPOR PERSONA", BLUE),
    "b_doble": ("RESULTADO", "COMPRAN\nEL DOBLE"),
    "b_pregunta": ("ANTES DE UN 2X1", "¿LO IBA A\nCOMPRAR IGUAL?", GREEN),
    "b_coment": ("COMENTA", "¿CAÍSTE\nALGUNA VEZ?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s50", "S/ 50"), ("s100", "S/ 100 AL MES", RED_T, "x"), ("s1200", "S/ 1.200 AL AÑO", RED_T, "x")]
STICKERS = [("p6", "s50", 1.8), ("p12", "s100", 2.0), ("p14", "s1200", 2.0)]
STATIONS = {
    "super": {"props": [("cartel2x1.png", 1.0, 1.4, -0.4, "azul"), ("carrito.png", 1.2, -1.8, -0.5, False)], "hx": -0.2, "face": "happy",
              "extra": [("c1", "x_mum", -3.4, "happy")]},
    "casa": {"props": [("lata_dormido.png", 0.8, 1.3, -0.4, "rosa"), ("lata_susto.png", 0.7, -1.6, -0.5, False)], "face": "confused"},
    "tienda": {"who": "x_official", "props": [("cartel2x1_sobrado.png", 1.0, 1.3, -0.4, "rosa"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
    "lab": {"who": "prof", "props": [("lata_feliz.png", 0.8, 1.4, -0.4, "azul"), ("carrito.png", 1.2, -1.9, -0.5, False)], "face": "happy"},
    "final": {"props": [("alcancia_feliz.png", 0.9, 1.3, -0.4, "azul")], "face": "happy"},
}

SHOTS = [
    ("st", "super", {"dist": 8.6, "dx": 0.0, "zoom": 4, "acts": [(0, "super", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12}),
                                                                (0, "c1", {"face": "happy"})]}),  # 0 hook
    F("super", "happy"),                              # 1 parece que ahorras
    F("super", "nervous", pose={"head": 10}),         # 2 pero mira
    F("super", "neutral"),                            # 3 quédate
    ST("tienda", "happy", 7.4),                       # 4 truco del supermercado
    P("super", 1.4),                                  # 5 ves un 2x1
    WL("b_50", zoom=3),                               # 6 cincuenta
    F("super", "happy", pose={"armR": -60}),          # 7 porque está barato
    ST("casa", "happy", 7.2),                         # 8 llegas a casa
    P("casa", 1.3),                                   # 9 lo usas tarde
    E,                                                # 10 se vence
    F("casa", "confused"),                            # 11 o lo regalas
    P("super", -1.8, ay=1.1, dist=3.6),               # 12 cien soles
    WL("b_ano", zoom=3),                              # 13 al año
    E,                                                # 14 mil doscientos
    F("tienda", "happy"),                             # 15 y ojo
    ST("tienda", "happy", 7.2),                       # 16 no pierde nada
    P("tienda", 1.3),                                 # 17 vendió el doble
    F("super", "happy", hop=0.12),                    # 18 te fuiste feliz
    WL("b_cartel", zoom=3),                           # 19 lo único barato
    ST("lab", "happy", 7.6),                          # 20 ahora el truco
    F("lab", "neutral"),                              # 21 estudio
    WL("b_limite"),                                   # 22 cartel con límite
    E,                                                # 23 máximo doce
    WL("b_doble", zoom=3),                            # 24 casi el doble
    P("lab", 1.4),                                    # 25 doce latas
    F("super", "nervous"),                            # 26 se va a acabar
    E,                                                # 27 tu cerebro dice
    ("st", "super", {"dist": 7.2, "acts": [(0, "super", {"face": "nervous", "hop": 0.12, "pose": {"armR": -60}})]}),  # 28 llevo varias
    ST("final", "happy", 7.2),                        # 29 antes de un 2x1
    E,                                                # 30 una pregunta
    WL("b_pregunta"),                                 # 31 ¿lo iba a comprar?
    F("final", "happy", pose={"armL": 150, "armR": -150}, hop=0.12),  # 32 ¿caíste?
    WL("b_coment"),                                   # 33 sí o no
]
