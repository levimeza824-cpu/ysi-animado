# Short: ¿Qué pasaría si pagas la cuenta de TODOS una vez al mes? (Perú)  (voz: Fernando Martínez)
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_dinero"))
import props_extra

NAME = "invito"
TITLE = "¿Qué pasaría si pagas la cuenta de TODOS una vez al mes? 🍽️💸"
OUTFILE = "Invito_yo.mp4"
HOOK_CARD = ('1 CENA AL MES', 'S/ 2.880', 'AL AÑO')
HOOK = ["¿QUÉ PASARÍA SI SIEMPRE", "DICES \"INVITO YO\"?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI TU AMIGO\nSIEMPRE OLVIDA LA BILLETERA?")
QUEDATE = "p5"
MARKS = (7, 28, 40)
SEED = 811
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = [("telefono", "CELULAR\nNUEVO", "S/ 2.880"), "casa", "alcancia", ("pila", "pila.png", 12, 420, 360, 10), ("billetes", "fajo_s.png", 4, 360, 160, 5)]


def draw(dr):
    props_extra.draw(dr, "plato", "billetera")


BOARDS = {
    "b_cena": ("CENA PARA 5", "S/ 300"),
    "b_tuyo": ("LO TUYO", "S/ 60", GREEN),
    "b_regalo": ("REGALASTE", "S/ 240"),
    "b_ano": ("1 VEZ AL MES", "S/ 2.880\nAL AÑO"),
    "b_dos": ("2 VECES AL MES", "S/ 5.760\nAL AÑO"),
    "b_hoy": ("TUS AMIGOS", "¿Y HOY NO\nINVITAS?", BLUE),
    "b_estudio": ("EXPERIMENTO REAL", "CUENTA\nDIVIDIDA", BLUE),
    "b_mas": ("SI PAGA OTRO", "TODOS\nPIDEN MÁS"),
    "b_coment": ("COMENTA", "¿INVITAS O\nERES INVITADO?", BLUE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s300", "S/ 300"), ("s240", "−S/ 240", (255, 120, 120, 255), "x"), ("s2880", "S/ 2.880 AL AÑO"),
                ("s5760", "S/ 5.760 AL AÑO", (255, 120, 120, 255), "x")]
STICKERS = [("p8", "s300", 1.8), ("p11", "s240", 1.8), ("p13", "s2880", 2.0), ("p17", "s5760", 2.0)]
STATIONS = {
    "mesa": {"props": [("plato.png", 0.75, 2.1, -0.4, "azul"), ("fajo_s.png", 0.3, -2.0, -0.5, False, 0.4)], "hx": 0.0, "face": "happy",
             "extra": [("a1", "x_town0", -1.05, "happy"), ("a2", "x_town1", 1.05, "happy", True)]},
    "cuenta": {"props": [("billetera.png", 0.8, 1.3, -0.4, "rosa"), ("pila.png", 1.0, -1.8, -0.5, False)], "face": "nervous"},
    "gastos": {"props": [("telefono.png", 1.0, 1.3, -0.4, "azul"), ("casa.png", 2.2, -2.2, -1.6, False)], "face": "confused"},
    "grupo": {"props": [("plato_sobrado.png", 0.75, 2.1, -0.4, "rosa")], "hx": 0.0, "face": "nervous",
              "extra": [("g1", "x_town2", -1.05, "happy"), ("g2", "x_town3", 1.05, "happy", True)]},
    "lab": {"who": "prof", "props": [("plato_feliz.png", 0.75, 1.4, -0.4, "azul"), ("plato_susto.png", 0.75, -1.6, -0.4, "rosa")], "face": "happy"},
    "final": {"props": [("alcancia_feliz.png", 0.9, 1.3, -0.4, "azul")], "face": "happy"},
}

E = ("=",)
F = lambda st, face, **k: ("face", st, {"acts": [(0, st, {"face": face, **k})]})
ST = lambda st, face="happy", dist=7.4, **k: ("st", st, {"dist": dist, "acts": [(0, st, {"face": face, **k})]})
WL = lambda b, **k: ("wall", b, k)
P = lambda st, dx, ay=1.9, dist=2.6: ("prop", st, {"dx": dx, "ay": ay, "dist": dist})

SHOTS = [
    ("st", "mesa", {"dist": 8.4, "dx": 0.0, "zoom": 4, "acts": [(0, "mesa", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12}),
                                                    (0, "a1", {"face": "happy", "hop": 0.1}), (0, "a2", {"face": "happy"})]}),  # 0 hook
    F("mesa", "happy", pose={"armR": -60}),          # 1 tranquilos
    E,                                               # 2 invito yo
    ("st", "mesa", {"dist": 8.2, "dx": 0.0, "acts": [(0, "a1", {"face": "happy", "hop": 0.12}), (0, "a2", {"face": "happy", "hop": 0.12})]}),  # 3 suena bonito
    F("mesa", "nervous"),                            # 4 hagamos la cuenta
    F("mesa", "neutral", pose={"head": 10}),         # 5 quédate
    ST("lab", "happy", 7.6, pose={"armR": -60}),     # 6 experimento
    P("mesa", 2.1),                                  # 7 cena para cinco
    WL("b_cena", zoom=3),                            # 8 300
    WL("b_tuyo"),                                    # 9 sesenta
    F("cuenta", "nervous"),                          # 10 o sea
    WL("b_regalo", zoom=3),                          # 11 240
    ST("cuenta", "nervous", 7.2),                    # 12 una vez al mes
    WL("b_ano"),                                     # 13 2880
    P("gastos", 1.3),                                # 14 celular
    P("gastos", -2.2, ay=1.1, dist=4.2),             # 15 alquiler
    F("cuenta", "shocked", shake=0.4),               # 16 dos veces
    WL("b_dos", zoom=3),                             # 17 5760
    F("grupo", "neutral"),                           # 18 y ojo
    ("st", "grupo", {"dist": 8.2, "dx": 0.0, "acts": [(0, "grupo", {"face": "nervous"})]}),                     # 19 siempre pagas tú
    E,                                               # 20 dejan de ofrecer
    F("grupo", "confused", pose={"head": 12}),       # 21 no por malos
    E,                                               # 22 se acostumbran
    F("grupo", "nervous"),                           # 23 el día que no puedes
    ("st", "grupo", {"dist": 8.2, "dx": 0.0, "acts": [(0, "g1", {"face": "happy", "hop": 0.1}), (0, "g2", {"face": "happy"})]}),  # 24 alguien te dice
    WL("b_hoy"),                                     # 25 ¿y hoy no invitas?
    ST("lab", "neutral", 7.6),                       # 26 ahora
    E,                                               # 27 la sorpresa
    WL("b_estudio"),                                 # 28 experimento
    P("lab", 1.4),                                   # 29 cuenta dividida
    E,                                               # 30 pedía más
    F("lab", "neutral", shake=0.3, pose={"armL": 150}),  # 31 cuando pagaba otro
    WL("b_mas", zoom=3),                             # 32 todavía más
    P("lab", -1.6),                                  # 33 si paga otro
    ("st", "mesa", {"dist": 8.2, "dx": 0.0, "acts": [(0, "a1", {"face": "happy", "hop": 0.12}), (0, "a2", {"face": "happy", "hop": 0.12}),
                                         (0, "mesa", {"face": "nervous"})]}),  # 34 comen con más hambre
    F("cuenta", "shocked", shake=0.3),               # 35 no cuesta 300
    E,                                               # 36 cuesta más
    ST("final", "neutral", 7.2),                     # 37 no se trata de ser tacaño
    F("final", "happy", pose={"armL": 150, "armR": -150}, hop=0.12),  # 38 invita cuando quieras
    E,                                               # 39 no cuando te miren
    WL("b_coment"),                                  # 40 comenta
]
