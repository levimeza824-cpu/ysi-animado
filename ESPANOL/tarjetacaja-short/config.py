# Short: ¿Qué pasaría si aceptas la tarjeta de la caja? (Perú)  (voz: Fernando Martínez)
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

NAME = "tarjetacaja"
TITLE = "¿Qué pasaría si aceptas la TARJETA que te ofrecen en la caja? 💳🛒"
OUTFILE = "Tarjeta_caja.mp4"
HOOK_CARD = ('AHORRAS S/ 20 HOY…', '+S/ 200', 'DE DEUDA EN UN AÑO')
HOOK = ["¿QUÉ PASARÍA SI ACEPTAS", "LA TARJETA DE LA CAJA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI TU VECINO\nSE COMPRA UN AUTO NUEVO?")
QUEDATE = "p2"
MARKS = (4, 19, 29)
SEED = 815
ICONS = ["tarjeta", "banco", "casa", "alcancia", ("pila", "pila.png", 12, 420, 360, 10), ("billetes", "fajo_s.png", 4, 360, 160, 5)]


def draw(dr):
    props_extra.draw(dr, "caja", "carrito")


BOARDS = {
    "b_compra": ("COMPRAS S/ 200", "AHORRAS\nS/ 20", GREEN),
    "b_interes": ("INTERÉS (EJEMPLO)", "6 %\nAL MES"),
    "b_400": ("EN 1 AÑO", "S/ 200 →\nS/ 400"),
    "b_cambio": ("AHORRASTE S/ 20", "PARA DEBER\nS/ 200 MÁS"),
    "b_hoy": ("DESCUENTO: SOLO HOY", "INTERÉS:\nCADA MES"),
    "b_linea": ("TU LÍNEA", "S/ 3.000", BLUE),
    "b_menos": ("TU PRÉSTAMO", "TE PRESTAN\nMENOS"),
    "b_cancela": ("SI NO LA USAS", "PIDE QUE LA\nCANCELEN", GREEN),
    "b_coment": ("COMENTA", "¿TE LA\nSACASTE?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s20", "AHORRAS S/ 20", GREEN_T), ("s400", "DEBES S/ 400", RED_T, "x"), ("s3000", "S/ 3.000")]
STICKERS = [("p5", "s20", 1.8), ("p12", "s400", 2.0), ("p21", "s3000", 1.8)]
STATIONS = {
    "caja": {"props": [("caja.png", 1.0, 0.4, -0.4, "azul"), ("carrito.png", 1.2, -2.4, -0.5, False)], "hx": -0.8, "face": "happy",
             "extra": [("k1", "x_mum", 1.5, "happy", True)]},
    "tarjeta": {"props": [("tarjeta.png", 0.8, 1.3, -0.4, "azul"), ("fajo_s.png", 0.3, -1.6, -0.5, False, 0.4)], "face": "happy"},
    "deuda": {"props": [("tarjeta_enojado.png", 0.8, 1.3, -0.4, "rosa"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "nervous"},
    "banco": {"who": "x_official", "props": [("banco_sobrado.png", 1.4, 1.4, -0.4, "rosa"), ("casa.png", 2.0, -2.2, -1.6, False)], "face": "happy"},
    "final": {"props": [("alcancia_feliz.png", 0.9, 1.3, -0.4, "azul")], "face": "happy"},
}

SHOTS = [
    ("st", "caja", {"dist": 7.6, "dx": 0.3, "zoom": 4, "acts": [(0, "caja", {"face": "happy", "hop": 0.12}),
                                                              (0, "k1", {"face": "happy", "pose": {"armR": -60}})]}),  # 0 hook
    ("face", "k1", {"acts": [(0, "k1", {"face": "happy", "pose": {"armR": -60}})]}),  # 1 sáquela ahora
    F("caja", "neutral"),                             # 2 quédate
    ST("banco", "happy", 7.4),                        # 3 cerrar una puerta
    P("caja", -2.4, ay=1.1, dist=3.6),                # 4 compras 200
    WL("b_compra"),                                   # 5 ahorras 20
    F("caja", "happy"),                               # 6 hasta ahí
    E,                                                # 7 perfecto
    ST("tarjeta", "happy", 7.2, pose={"armR": -60}, hop=0.12),  # 8 firmas
    P("tarjeta", 1.3, ay=1.8, dist=3.6),              # 9 intereses altos
    WL("b_interes"),                                  # 10 6 % al mes
    F("tarjeta", "nervous"),                          # 11 si no pagas
    WL("b_400", zoom=3),                              # 12 200 -> 400
    WL("b_cambio"),                                   # 13 ahorraste 20
    F("deuda", "neutral"),                            # 14 y ojo
    WL("b_hoy"),                                      # 15 solo hoy
    P("deuda", 1.3, ay=1.8, dist=3.6),                                  # 16 todos los meses
    F("deuda", "confused"),                           # 17 mantenimiento
    E,                                                # 18 aunque no la uses
    ST("banco", "happy", 7.2),                        # 19 sorpresa
    ("st", "tarjeta", {"dist": 7.2, "acts": [(0, "tarjeta", {"face": "neutral"})]}),  # 20 línea
    WL("b_linea", zoom=3),                            # 21 3000
    F("tarjeta", "confused", pose={"head": 10}),      # 22 aunque nunca la uses
    P("banco", 1.4, ay=2.1, dist=3.8),                                  # 23 deuda posible
    F("banco", "neutral"),                            # 24 gastarla mañana
    P("banco", -2.2, ay=1.0, dist=4.4),               # 25 préstamo casa
    WL("b_menos", zoom=3),                            # 26 te prestan menos
    ST("final", "happy", 7.2),                        # 27 si ya la tienes
    WL("b_cancela"),                                  # 28 cancelen
    F("final", "happy", pose={"armL": 150, "armR": -150}, hop=0.12),  # 29 ¿te la sacaste?
    WL("b_coment"),                                   # 30 sí o no
]
