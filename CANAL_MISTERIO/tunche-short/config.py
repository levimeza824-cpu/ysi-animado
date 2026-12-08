# Leyendas de Medianoche #2: ¿Qué pasaría si escuchas un silbido en la selva y lo contestas? (el Tunche)  (voz: Leon)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _misterio import *

NAME = "tunche"
TITLE = "¿Qué pasaría si escuchas un SILBIDO en la selva… y lo CONTESTAS? 🌳👀"
OUTFILE = "El_Tunche.mp4"
HOOK = ["¿QUÉ PASARÍA SI ESCUCHAS UN", "SILBIDO EN LA SELVA Y LO CONTESTAS?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI VES LUCES RARAS\nSOBRE LA PLAYA DE CHILCA?")
MARKS = (11, 14, 28)
SEED = 377
AMB = "selva"
FLOOR, ROOM = "#35584a", "#3e6a64"
GROUND = {"color": "#2e4a3c"}
ICONS = []


def draw_set_wall(dr):
    wall_selva(dr)


def draw(dr):
    global BACKDROP
    tunche()
    carpa(dr); linterna(dr); palafito(dr); ave(dr)


BACKDROP = backdrop_selva()
BOARDS = {
    "b_regla": ("LA REGLA DE LOS ABUELOS", "NO\nRESPONDAS", RED),
    "b_tunche": ("LA LEYENDA", "EL\nTUNCHE", PURPLE),
    "b_lejos": ("SI SUENA LEJOS…", "ESTÁ\nCERCA", RED),
    "b_vuelta": ("SI LE SILBAS", "VIENE A\nBUSCARTE", RED),
    "b_luz": ("LORETO Y UCAYALI", "SILENCIO\n+ LUZ", GREEN),
    "b_perdidos": ("ALGUNOS CUENTAN", "AMANECIERON\nPERDIDOS", PURPLE),
    "b_ave": ("OTROS DICEN", "UN AVE\nNOCTURNA", GREEN),
    "b_coment": ("COMENTA", "¿TÚ LE\nSILBARÍAS?", PURPLE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("scerca", "¡ESTÁ CERCA!", (255, 120, 120, 255), "ojos"), ("sloreto", "LORETO · UCAYALI", (255, 255, 255, 255), "luna")]
STICKERS = [("p13", "scerca", 1.6), ("p17", "sloreto", 1.8)]
STATIONS = {
    "campamento": {"props": [("carpa.png", 2.6, 1.8, -1.2, False), ("linterna_feliz.png", 0.7, -1.2, -0.3, False)], "hx": -0.2, "face": "nervous"},
    "monte": {"props": [], "who": "o_tunche", "h": 2.2, "face": "neutral"},
    "comunidad": {"props": [("palafito.png", 3.2, 1.9, -1.4, False)], "hx": -0.2, "face": "neutral",
                  "extra": [("abuelo", "x_prospector", -1.6, "neutral", False)]},
    "ave": {"props": [("ave_abiertos.png", 1.2, 1.3, -0.4, "azul")], "face": "confused"},
    "perdido": {"props": [("linterna_susto.png", 0.7, 1.0, -0.3, False)], "hx": -0.8, "face": "nervous",
                "extra": [("tunche2", "o_tunche", 2.3, "happy", True)]},
}
SFX = [(0, "silbido", 0.9), (5, "silbido", 0.4), (9, "silbido", 0.1), (13, "golpe", 0.0), (15, "pasos", 0.2), (26, "silbido", 1.6)]
SHOTS = [
    ("st", "campamento", {"dist": 8.0, "dx": 0.4, "zoom": 4, "acts": [(0, "campamento", {"face": "nervous", "pose": {"head": 12, "armR": -40}}), (1.2, "campamento", {"shake": 0.8})]}),  # 0
    ("face", "campamento", {"acts": [(0, "campamento", {"face": "nervous", "pose": {"head": -10}})]}),       # 1 de noche
    ("=",),                                                                                                    # 2 y lo contestas
    ("st", "comunidad", {"dist": 9.0, "dx": 0.4, "acts": [(0, "comunidad", {"face": "neutral"})]}),           # 3 Amazonía
    ("face", "abuelo", {"acts": [(0, "abuelo", {"face": "neutral"})]}),                                       # 4 los abuelos
    ("st", "campamento", {"dist": 7.0, "dx": 0.2, "acts": [(0, "campamento", {"face": "shocked", "pose": {"head": 14}, "shake": 0.6})]}),  # 5 silbido largo
    ("wall", "b_regla", {"zoom": 3}),                                                                          # 6 no respondas
    ("st", "monte", {"dist": 7.4, "dx": -0.3, "acts": [(0, "monte", {"face": "neutral", "dto": [-0.7, 0, 0], "walk": True, "over": 2.2})]}),  # 7 el Tunche
    ("wall", "b_tunche", {}),                                                                                  # 8 espíritu
    ("face", "monte", {"acts": [(0, "monte", {"face": "dormido"})]}),                                          # 9 triste
    ("=",),                                                                                                    # 10 largo y lejano
    ("face", "campamento", {"acts": [(0, "campamento", {"face": "shocked", "shake": 0.5})]}),                 # 11 pero ojo
    ("st", "monte", {"dist": 12.0, "dx": 0.0, "acts": [(0, "monte", {"face": "neutral"})]}),                  # 12 suena lejos
    ("face", "monte", {"out": "cut", "hw": 0.45, "acts": [(0, "monte", {"face": "happy"})]}),                  # 13 muy cerca
    ("st", "campamento", {"dist": 7.4, "dx": 0.2, "acts": [(0, "campamento", {"face": "shocked", "hop": 0.18, "pose": {"armL": 150, "armR": -150}})]}),  # 14 si le silbas
    ("st", "monte", {"dist": 7.0, "dx": 0.0, "zoom": 6, "acts": [(0, "monte", {"face": "enojado", "dto": [0, 0, 1.6], "walk": True, "over": 1.4})]}),  # 15 viene
    ("st", "comunidad", {"dist": 8.6, "dx": 0.4, "acts": [(0, "comunidad", {"face": "neutral", "pose": {"armR": -60}})]}),  # 16 por eso
    ("=",),                                                                                                    # 17 Loreto y Ucayali
    ("prop", "campamento", {"dx": -1.2, "ay": 0.4, "dist": 1.8}),                                              # 18 cuando se escucha
    ("wall", "b_luz", {"zoom": 3}),                                                                            # 19 prende una luz
    ("st", "perdido", {"dist": 8.8, "dx": 1.0, "acts": [(0, "perdido", {"face": "nervous", "dto": [1.2, 0, 0], "walk": True, "over": 2.6}), (0, "tunche2", {"face": "happy"})]}),  # 20 lo siguieron
    ("wall", "b_perdidos", {}),                                                                                # 21 lejos de su casa
    ("wall", "b_ave", {"zoom": 3}),                                                                            # 22 ave nocturna
    ("prop", "ave", {"dx": 1.3, "ay": 2.0, "dist": 2.6}),                                                      # 23 difícil de ver
    ("face", "abuelo", {"acts": [(0, "abuelo", {"face": "shocked"})]}),                                       # 24 no arriesgarse
    ("st", "campamento", {"dist": 7.8, "dx": 0.4, "acts": [(0, "campamento", {"face": "neutral", "pose": {"armR": -60}})]}),  # 25 así que
    ("=",),                                                                                                    # 26 escuchas un silbido
    ("face", "campamento", {"acts": [(0, "campamento", {"face": "shocked", "pose": {"armR": -150}})]}),       # 27 no contestes
    ("wall", "b_coment", {"zoom": 3}),                                                                         # 28 ¿tú le silbarías?
    ("st", "campamento", {"dist": 8.0, "dx": 0.4, "acts": [(0, "campamento", {"face": "happy", "hop": 0.12})]}),  # 29 próximo video
    ("face", "campamento", {"acts": [(0, "campamento", {"face": "confused", "pose": {"head": 12}})]}),        # 30 Chilca
]
