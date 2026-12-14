# Short: ¿Qué pasaría si dejas las horas extra para aprender algo? (Perú)  (voz: Fernando Martínez)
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

NAME = "horasextra"
TITLE = "¿Qué pasaría si dejas las HORAS EXTRA para aprender algo? ⏰📚"
OUTFILE = "Horas_extra.mp4"
HOOK_CARD = ('HORAS EXTRA VS. APRENDER', 'S/ 18.000', 'EN 2 AÑOS')
HOOK = ["¿QUÉ PASARÍA SI DEJAS", "LAS HORAS EXTRA?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI EMPIEZAS\nEL 2027 SIN DEUDAS?")
QUEDATE = "p7"
MARKS = (9, 28, 35)
SEED = 817
ICONS = ["reloj", "maletin", "cama", "auto", ("pila", "pila.png", 12, 420, 360, 10), ("billetes", "fajo_s.png", 4, 360, 160, 5)]


def draw(dr):
    props_extra.draw(dr, "libro")


BOARDS = {
    "b_a": ("PERSONA A", "+ S/ 500\nAL MES"),
    "b_6m": ("PRIMEROS 6 MESES", "A: + S/ 3.000"),
    "b_mil": ("DESPUÉS", "B: + S/ 1.000\nAL MES", GREEN),
    "b_2a": ("A LOS 2 AÑOS", "A: S/ 12.000\nB: S/ 18.000", BLUE),
    "b_cansa": ("EL CANSANCIO", "TAMBIÉN\nCUESTA"),
    "b_ley": ("EN PERÚ", "SON\nVOLUNTARIAS", BLUE),
    "b_25": ("LAS 2 PRIMERAS HORAS", "+ 25 %", GREEN),
    "b_35": ("LAS SIGUIENTES", "+ 35 %", GREEN),
    "b_debe": ("SI TE LAS PAGAN NORMAL", "TE ESTÁN\nDEBIENDO"),
    "b_coment": ("COMENTA", "¿QUÉ TE GUSTARÍA\nAPRENDER?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s500", "+ S/ 500 AL MES"), ("s3000", "A: + S/ 3.000"), ("s12k", "A: S/ 12.000"), ("s18k", "B: S/ 18.000", GREEN_T)]
STICKERS = [("p2", "s500", 1.8), ("p10", "s3000", 1.8), ("p18", "s12k", 1.8), ("p20", "s18k", 2.0)]
STATIONS = {
    "oficina": {"props": [("reloj_susto.png", 0.9, 0.7, -0.4, "azul"), ("pila.png", 1.0, -1.9, -0.5, False)], "hx": -0.4, "face": "nervous"},
    "casa": {"props": [("cama.png", 0.9, 0.9, -0.6, False), ("auto.png", 1.3, -2.5, -0.8, False)], "hx": -0.5, "face": "nervous"},
    "estudio": {"who": "x_town3", "props": [("libro_feliz.png", 0.8, 1.3, -0.4, "rosa")], "face": "happy"},
    "cliente": {"who": "x_town3", "props": [("maletin_feliz.png", 0.8, 1.3, -0.4, "azul"), ("fajo_s.png", 0.3, -1.6, -0.5, False, 0.4)], "face": "happy"},
    "lab": {"who": "prof", "props": [("reloj_feliz.png", 0.9, 1.4, -0.4, "azul"), ("libro_sobrado.png", 0.7, -1.7, -0.4, "rosa")], "face": "happy"},
    "final": {"props": [("libro_feliz.png", 0.8, 1.3, -0.4, "azul")], "face": "happy"},
}

SHOTS = [
    ("st", "oficina", {"dist": 6.4, "dx": 0.15, "zoom": 4, "acts": [(0, "oficina", {"face": "nervous", "pose": {"armR": -60}})]}),  # 0 hook
    F("oficina", "nervous"),                          # 1 A hace horas extra
    WL("b_a", zoom=3),                                # 2 500 más
    ("st", "casa", {"dist": 7.6, "dx": 0.3, "acts": [(0, "casa", {"face": "nervous", "pose": {"head": 12}})]}),    # 3 llega muerta
    ST("estudio", "happy", 7.2),                      # 4 B usa esas horas
    P("estudio", 1.3, ay=2.0, dist=3.4),                                # 5 seis meses
    E,                                                # 6 aprender
    F("estudio", "neutral"),                          # 7 quédate
    ST("lab", "happy", 7.6, pose={"armR": -60}),      # 8 regla
    WL("b_6m"),                                       # 9 gana A
    E,                                                # 10 tres mil
    F("estudio", "neutral", pose={"head": 10}),       # 11 B no gana
    E,                                                # 12 pierde el tiempo
    ST("cliente", "happy", 7.2),                      # 13 pero después
    P("cliente", 1.3, ay=2.0, dist=3.4),                                # 14 trabajo mejor
    WL("b_mil", zoom=3),                              # 15 mil más
    F("cliente", "happy", hop=0.12),                  # 16 sin horas extra
    F("oficina", "nervous"),                          # 17 a los dos años
    P("oficina", -1.9, ay=1.1, dist=3.6),             # 18 A 12 mil
    ST("cliente", "happy", 7.2, pose={"armL": 150, "armR": -150}),  # 19 B
    WL("b_2a", zoom=3),                               # 20 18 mil
    F("cliente", "happy"),                            # 21 sigue subiendo
    P("estudio", 1.3, ay=2.0, dist=3.4),                                # 22 nadie te lo quita
    F("casa", "nervous"),                             # 23 y ojo
    WL("b_cansa"),                                    # 24 cansancio cuesta
    P("casa", -2.5, ay=0.9, dist=4.0),                # 25 taxi
    E,                                                # 26 comida de la calle
    F("casa", "confused", pose={"head": -10}),        # 27 familia
    ST("lab", "happy", 7.6),                          # 28 ahora la regla
    F("lab", "neutral"),                              # 29 en Perú
    WL("b_ley"),                                      # 30 voluntarias
    WL("b_25"),                                       # 31 25 %
    WL("b_35"),                                       # 32 35 %
    F("oficina", "shocked", shake=0.4),               # 33 si te pagan igual
    WL("b_debe", zoom=3),                             # 34 te están debiendo
    ST("final", "happy", 7.2, pose={"armL": 150, "armR": -150}, hop=0.12),  # 35 ¿qué aprender?
    WL("b_coment"),                                   # 36 coméntalo
]
