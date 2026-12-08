# Leyendas de Medianoche #3: los ovnis de Chilca  (voz: Leon; look más oscuro y realista, música de terror)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _misterio import *

NAME = "chilca"
TITLE = "No mires la luz que NO PARPADEA… 🛸 Los ovnis de Chilca"
OUTFILE = "Ovnis_de_Chilca.mp4"
HOOK = ["NO MIRES LA LUZ", "QUE NO PARPADEA…"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI ENCUENTRAS DIBUJOS\nGIGANTES QUE SOLO SE VEN DESDE EL CIELO?")
MARKS = (10, 14, 18)
SEED = 1974
MUSIC = "terror"
MUSIC_DB = 8
TAIL = 1.9
AMB = "mar"
MOODS = {"noche_fria": {"sun": {"azimuth": 200, "elevation": 40, "color": "#b4c0ff", "intensity": 2.2},
                        "sky": {"top": "#0a0e22", "horizon": "#2a3050"},
                        "fill": {"sky": "#8a94c8", "ground": "#3a3440", "intensity": 1.5}, "exposure": 1.12}}
FLOOR, ROOM = "#5a4e50", "#4a5070"
GROUND = {"color": "#4a4044"}
POST_VF = "eq=contrast=1.12:saturation=0.78:gamma=1.02,colorbalance=bs=0.06:bm=0.03:rs=-0.03,vignette=PI/4,noise=alls=7:allf=t+u"
ICONS = []


def draw_set_wall(dr):
    wall_chilca(dr)


def draw(dr):
    ovni(); gris()
    carpa(dr); fogata(dr); radio(dr); linterna_real(dr)


BACKDROP = backdrop_chilca()
BOARDS = {
    "b_chilca": ("A 1 HORA DE LIMA", "CHILCA", PURPLE),
    "b_1974": ("AÑO 1974", "UNA NAVE\nEN LA PAMPA", RED),
    "b_fap": ("FUERZA AÉREA DEL PERÚ", "OFICINA\nOVNI", BLUE),
    "b_escep": ("LOS ESCÉPTICOS", "SATÉLITES\nO AVIONES", GREEN),
    "b_amigo": ("CUÉNTASELO A UN AMIGO", "¿SE\nATREVERÍA?", RED),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("savist", "+ AVISTAMIENTOS DEL PERÚ", (255, 255, 255, 255), "ojos"),
                ("szig", "¡EN ZIGZAG!", (255, 120, 120, 255), "ojos"),
                ("smira", "TE MIRA", (255, 120, 120, 255), "ojos")]
STICKERS = [("p3", "savist", 2.2), ("p7", "szig", 1.4), ("p14", "smira", 1.2)]
STATIONS = {
    "playa": {"props": [("carpa.png", 2.4, 1.9, -1.3, False), ("fogata.png", 0.9, -1.0, 0.2, False)], "hx": -0.1, "face": "nervous",
              "extra": [("amigo", "x_town1", 1.0, "neutral", True), ("ovni0", "o_ovni", 0.6, "happy", False, {"hy": 2.5, "hz": -1.2, "h": 1.3})]},
    "cielo": {"props": [], "who": "o_ovni", "hy": 2.4, "h": 2.2, "face": "neutral"},
    "pescador": {"props": [], "who": "x_prospector", "face": "shocked",
                 "extra": [("camp1", "x_town0", -1.1, "shocked", False), ("camp2", "x_town2", 1.1, "shocked", True)]},
    "jovenes": {"props": [("fogata_off.png", 0.8, 0.2, 0.6, False)], "hx": -0.8, "face": "shocked",
                "extra": [("joven2", "x_town3", 0.8, "shocked", True)]},
    "linterna": {"props": [("linterna_off.png", 0.55, 0.7, 0.4, False)], "who": "x_randy", "hx": -0.1, "face": "neutral"},
    "radio": {"props": [("radio.png", 0.6, 0.0, 0.3, False)], "who": None},
    "gris": {"props": [], "who": "o_gris", "h": 2.3, "hz": -1.6, "face": "neutral"},
    "ciencia": {"props": [], "who": "x_scientist", "face": "happy"},
}
SFX = [(1, "ovni", 0.2), (6, "ovni", 0.0), (10, "apagon", 1.8), (11, "estatica", 0.2), (17, "pasos", 0.4), (21, "ovni", 0.0)]
SHOTS = [
    ("st", "playa", {"dist": 8.6, "dx": 0.3, "zoom": 5, "acts": [(0, "playa", {"face": "nervous", "pose": {"head": 14}}), (0, "amigo", {"face": "shocked"}), (0, "ovni0", {"face": "happy", "dto": [0.4, -0.2, 0], "over": 4.0})]}),  # 0 desierto de noche
    ("st", "cielo", {"dist": 6.0, "ay": 3.2, "zoom": 6, "acts": [(0, "cielo", {"face": "neutral", "dto": [0, -0.5, 0], "over": 2.4})]}),  # 1 algo baje del cielo
    ("wall", "b_chilca", {"zoom": 3}),                                                                          # 2 Chilca
    ("st", "cielo", {"dist": 5.6, "ay": 3.2, "acts": [(0, "cielo", {"face": "happy", "dto": [0.5, 0, 0], "over": 3.5})]}),  # 3 avistamientos
    ("st", "pescador", {"dist": 9.6, "dx": 0.0, "ay": 1.0, "acts": [(0, "pescador", {"face": "shocked", "pose": {"head": 16, "armR": -120}})]}),  # 4 pescadores
    ("face", "cielo", {"hw": 1.3, "acts": [(0, "cielo", {"face": "happy"})]}),                                  # 5 no parpadean
    ("st", "cielo", {"dist": 7.5, "ay": 3.1, "zoom": 3, "acts": [(0, "cielo", {"face": "happy", "dto": [-0.8, 0.1, 0], "over": 2.0})]}),  # 6 flotan sobre el mar
    ("st", "cielo", {"dist": 6.0, "ay": 3.3, "out": "cut", "acts": [(0, "cielo", {"face": "shocked", "dto": [0.6, 0.2, 0], "over": 0.35}),
                                                                   (0.45, "cielo", {"dto": [-0.6, -0.1, 0], "over": 0.35}),
                                                                   (0.9, "cielo", {"dto": [0.4, 0.1, 0], "over": 0.35})]}),  # 7 zigzag
    ("wall", "b_1974", {"zoom": 3}),                                                                            # 8 1974
    ("st", "jovenes", {"dist": 7.6, "dx": 0.0, "acts": [(0, "jovenes", {"face": "shocked", "hop": 0.12, "pose": {"head": 16}}), (0, "joven2", {"face": "shocked"})]}),  # 9 vieron una nave
    ("st", "linterna", {"dist": 5.4, "dx": 0.2, "acts": [(0, "linterna", {"face": "neutral", "pose": {"head": -12}}), (1.8, "linterna", {"face": "shocked", "shake": 0.6})]}),  # 10 linternas se apagan
    ("prop", "radio", {"dx": 0.0, "ay": 0.35, "dist": 1.9, "az": 0.2}),                                         # 11 radios ruido
    ("face", "playa", {"acts": [(0, "playa", {"face": "nervous", "pose": {"head": 10}})]}),                     # 12 y que
    ("st", "cielo", {"dist": 5.6, "ay": 3.1, "zoom": 10, "acts": [(0, "cielo", {"face": "enojado", "dto": [0, -0.3, 0], "over": 2.0})]}),  # 13 miras la luz
    ("face", "gris", {"hw": 0.75, "out": "cut", "zoom": 14, "acts": [(0, "gris", {"face": "neutral"}), (0.9, "gris", {"face": "shocked"})]}),  # 14 te mira
    ("wall", "b_fap", {"zoom": 3}),                                                                             # 15 Fuerza Aérea
    ("st", "ciencia", {"dist": 6.6, "acts": [(0, "ciencia", {"face": "happy", "pose": {"armR": -60}})]}),   # 16 escépticos
    ("st", "gris", {"dist": 7.5, "ay": 1.3, "zoom": 6, "acts": [(0, "gris", {"face": "neutral", "dto": [0, 0, 1.0], "walk": True, "over": 3.0})]}),  # 17 nadie explica
    ("st", "playa", {"dist": 7.6, "dx": 0.4, "acts": [(0, "playa", {"face": "happy", "pose": {"armR": -60}}), (0, "amigo", {"face": "neutral"})]}),  # 18 amigo valiente
    ("wall", "b_amigo", {"zoom": 3}),                                                                           # 19 pregúntale
    ("face", "amigo", {"acts": [(0, "amigo", {"face": "shocked", "shake": 0.4})]}),                             # 20 ¿se atrevería?
    ("st", "cielo", {"dist": 6.0, "ay": 3.2, "acts": [(0, "cielo", {"face": "happy", "dto": [3.0, 1.6, 0], "over": 1.6})]}),  # 21 próximo video
    ("st", "playa", {"dist": 9.4, "dx": 0.3, "acts": [(0, "playa", {"face": "confused", "pose": {"head": 14}})]}),  # 22 teaser
]
