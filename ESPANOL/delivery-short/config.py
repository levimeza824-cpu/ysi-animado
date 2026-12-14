# Short: ¿Qué pasaría si pides delivery todos los días? (Perú)  (voz: Fernando Martínez)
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

NAME = "delivery"
TITLE = "¿Qué pasaría si pides DELIVERY todos los días? 🛵🍱"
OUTFILE = "Delivery.mp4"
HOOK_CARD = ('DELIVERY VS. TÁPER', 'S/ 4.680', 'DE DIFERENCIA AL AÑO')
HOOK = ["¿QUÉ PASARÍA SI PIDES", "DELIVERY TODOS LOS DÍAS?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI ACEPTAS\nLA TARJETA DE LA CAJA?")
QUEDATE = "p4"
MARKS = (6, 27, 37)
SEED = 814
ICONS = [("telefono", "PIDE\nYA", "S/ 30"), "maletin"]


def draw(dr):
    props_extra.draw(dr, "plato", "taper", "mochila")


BOARDS = {
    "b_app": ("POR APP", "S/ 30\nCON ENVÍO"),
    "b_taper": ("DE TÁPER", "S/ 12", GREEN),
    "b_dif": ("DIFERENCIA", "S/ 18\nPOR DÍA"),
    "b_mes": ("AL MES", "CASI\nS/ 400"),
    "b_ano": ("EN UN AÑO", "S/ 4.680"),
    "b_5": ("EN 5 AÑOS", "+ S/ 23.000", GREEN),
    "b_precio": ("EL MISMO PLATO", "EN LA APP:\nMÁS CARO"),
    "b_paga": ("PAGAS", "ENVÍO + PROPINA\n+ PLATO CARO"),
    "b_viernes": ("EL DELIVERY", "SOLO EL\nVIERNES", GREEN),
    "b_coment": ("COMENTA", "¿ERES EL\nVECINO A O B?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s90", "S/ 90 A LA SEMANA", RED_T, "x"), ("s4680", "S/ 4.680 AL AÑO", RED_T, "x"), ("s23k", "S/ 23.400")]
STICKERS = [("p14", "s90", 1.8), ("p18", "s4680", 2.0), ("p24", "s23k", 2.0)]
STATIONS = {
    "calle": {"props": [("mochila.png", 0.9, 0.2, -0.6, False)], "hx": -0.9, "face": "happy",
              "extra": [("b1", "x_town1", 1.3, "happy", True)]},
    "vecA": {"props": [("telefono.png", 1.0, 1.3, -0.4, "azul"), ("mochila_sobrado.png", 1.0, -1.8, -0.5, False)], "face": "happy"},
    "vecB": {"who": "x_town1", "props": [("taper_feliz.png", 0.6, 1.3, -0.4, "rosa")], "face": "happy"},
    "local": {"who": "x_official", "props": [("plato.png", 0.75, 1.3, -0.4, "azul")], "face": "happy"},
    "final": {"props": [("maletin_feliz.png", 0.8, 1.3, -0.4, "azul"), ("taper.png", 0.5, -1.6, -0.5, False)], "face": "happy"},
}

SHOTS = [
    ("st", "calle", {"dist": 7.4, "dx": 0.2, "zoom": 4, "acts": [(0, "calle", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12}),
                                                               (0, "b1", {"face": "happy"})]}),  # 0 hook
    ("st", "calle", {"dist": 7.4, "dx": 0.2, "acts": [(0, "calle", {"face": "happy", "hop": 0.1}), (0, "b1", {"face": "happy", "hop": 0.1})]}),  # 1 dos vecinos
    P("vecA", 1.3),                                   # 2 pide por app
    ST("vecB", "happy", 7.2),                         # 3 cocina
    F("vecA", "neutral"),                             # 4 quédate
    ST("local", "happy", 7.4),                        # 5 cobro escondido
    F("vecA", "happy", pose={"armR": -60}),           # 6 almuerzo por app
    WL("b_app", zoom=3),                              # 7 treinta
    P("vecA", -1.8, ay=1.1, dist=3.6),                # 8 con envío
    P("vecB", 1.3),                                   # 9 el de táper
    WL("b_taper"),                                    # 10 doce
    WL("b_dif", zoom=3),                              # 11 diferencia
    F("vecA", "confused"),                            # 12 parece poco
    E,                                                # 13 cinco días
    F("vecA", "nervous"),                             # 14 noventa
    WL("b_mes"),                                      # 15 al mes
    E,                                                # 16 casi 400
    F("vecA", "shocked", shake=0.4),                  # 17 en un año
    WL("b_ano", zoom=3),                              # 18 4680
    F("vecB", "neutral"),                             # 19 y ojo
    ST("vecB", "happy", 7.2),                         # 20 no come peor
    F("vecB", "happy", hop=0.12),                     # 21 planificó
    P("vecB", 1.3),                                   # 22 cocinó
    ST("final", "neutral", 7.2),                      # 23 en cinco años
    WL("b_5", zoom=3),                                # 24 23 mil
    P("final", 1.3),                                  # 25 viaje
    F("final", "happy", pose={"armL": 150, "armR": -150}),  # 26 negocio
    ST("local", "happy", 7.2),                        # 27 ahora
    E,                                                # 28 lo escondido
    P("local", 1.3),                                  # 29 compara menú
    WL("b_precio"),                                   # 30 precios más altos
    F("local", "happy"),                              # 31 comisión
    F("vecA", "nervous"),                             # 32 así que
    WL("b_paga"),                                     # 33 envío y propina
    F("vecA", "shocked", shake=0.3),                  # 34 plato más caro
    ST("final", "happy", 7.2),                        # 35 no dejes
    WL("b_viernes"),                                  # 36 viernes
    WL("b_coment"),                                   # 37 A o B
]
