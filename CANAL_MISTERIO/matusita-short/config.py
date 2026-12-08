# Leyendas de Medianoche #1: ¿Qué pasaría si pasas una noche en la casa Matusita?  (voz: Leon - Deep Cinematic Narrator)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _misterio import *

NAME = "matusita"
TITLE = "¿Qué pasaría si pasas UNA NOCHE en la casa MATUSITA? 👻🏚️"
OUTFILE = "Casa_Matusita.mp4"
HOOK = ["¿QUÉ PASARÍA SI DUERMES EN LA", "CASA MÁS EMBRUJADA DEL PERÚ?"]
TEASER = ("EN EL PRÓXIMO VIDEO:", "¿QUÉ PASARÍA SI ESCUCHAS UN SILBIDO\nEN LA SELVA Y LO CONTESTAS?")
MARKS = (6, 13, 22)
SEED = 913
BACKDROP = {"image": "bg/city_night.jpg", "blur": 3}
ICONS = []


def draw_set_wall(dr):
    wall_ciudad(dr)


def draw(dr):
    fantasma()
    casa_matusita(dr); farol(dr); tele(dr); sillon(dr)


BOARDS = {
    "b_lima": ("CENTRO DE LIMA", "CASA\nMATUSITA", PURPLE),
    "b_piso": ("LA LEYENDA", "EL 2.º\nPISO", RED),
    "b_ruidos": ("DICEN QUE…", "PASOS\nLUCES\nMUEBLES", PURPLE),
    "b_70": ("AÑOS 70", "1 SEMANA\nADENTRO", BLUE),
    "b_noche": ("SALIÓ", "ESA MISMA\nNOCHE", RED),
    "b_truco": ("AÑOS DESPUÉS", "¿UN TRUCO\nDE TV?", BLUE),
    "b_vacio": ("HASTA HOY", "2.º PISO\nVACÍO", RED),
    "b_ciencia": ("LA CIENCIA", "CASA VIEJA\nCRUJE", GREEN),
    "b_coment": ("COMENTA", "¿TÚ\nENTRARÍAS?", PURPLE),
}
WALL = [n + ".png" for n in BOARDS]
STICKERS_IMG = [("s70", "AÑOS 70", (255, 255, 255, 255), "luna"), ("snoche", "¡1 SOLA NOCHE!", (255, 120, 120, 255), "ojos")]
STICKERS = [("p10", "s70", 1.8), ("p13", "snoche", 1.8)]
STATIONS = {
    "calle": {"props": [("casa_matusita.png", 4.2, 1.9, -1.4, False), ("farol.png", 3.0, -1.7, -0.6, False)], "hx": -0.4, "face": "nervous"},
    "ventana": {"props": [("casa_luz.png", 4.2, 1.9, -1.4, False), ("farol.png", 3.0, -1.7, -0.6, False)], "hx": -0.4, "face": "shocked"},
    "cuarto": {"props": [("sillon_susto.png", 1.0, 1.4, -0.6, False)], "who": "o_fantasma", "h": 1.5, "hx": -0.6, "hy": 0.4, "face": "neutral"},
    "tv": {"props": [("tele_susto.png", 1.0, 1.3, -0.4, "azul"), ("farol.png", 3.0, -1.8, -0.8, False)], "face": "neutral"},
    "ciencia": {"props": [("casa_matusita.png", 3.2, 1.9, -1.4, False)], "hx": -0.3, "face": "confused"},
}
SFX = [(6, "pasos", 0.5), (8, "creak", 0.3), (9, "golpe", 0.0), (13, "puerta", 0.0), (19, "creak", 0.6)]
SHOTS = [
    ("st", "calle", {"dist": 8.6, "dx": 0.6, "zoom": 4, "acts": [(0, "calle", {"face": "nervous", "shake": 1.2})]}),      # 0 hook
    ("wall", "b_lima", {"zoom": 3}),                                                                                         # 1 centro de Lima
    ("st", "calle", {"dist": 9.0, "dx": 0.8, "acts": [(0, "calle", {"face": "neutral", "dto": [1.0, 0, 0], "walk": True, "over": 1.6})]}),  # 2 esquina
    ("prop", "calle", {"dx": 1.9, "ay": 2.1, "dist": 5.6, "zoom": 6}),                                                       # 3 de día
    ("face", "calle", {"acts": [(0, "calle", {"face": "happy", "pose": {"armR": -60}})]}),                                  # 4 una casa más
    ("st", "ventana", {"dist": 8.6, "dx": 0.6, "acts": [(0, "ventana", {"face": "neutral"}), (1.6, "ventana", {"face": "shocked", "hop": 0.15})]}),  # 5 la leyenda
    ("st", "cuarto", {"dist": 6.4, "dx": 0.3, "acts": [(0, "cuarto", {"face": "neutral", "dto": [1.2, 0.2, 0], "over": 2.2})]}),  # 6 pasos
    ("prop", "ventana", {"dx": 2.7, "ay": 2.85, "dist": 2.2, "zoom": 10}),                                                   # 7 luces
    ("prop", "cuarto", {"dx": 1.4, "ay": 0.55, "dist": 2.4}),                                                                # 8 muebles
    ("face", "calle", {"acts": [(0, "calle", {"face": "shocked", "shake": 0.6})]}),                                         # 9 y ojo
    ("st", "tv", {"dist": 7.6, "dx": 0.3, "acts": [(0, "tv", {"face": "neutral", "pose": {"armR": -60}})]}),                # 10 años setenta
    ("wall", "b_70", {"zoom": 3}),                                                                                           # 11 una semana
    ("prop", "tv", {"dx": 1.3, "ay": 1.9, "dist": 2.6}),                                                                     # 12 todo el país
    ("st", "calle", {"dist": 9.4, "dx": 0.0, "zoom": 2, "acts": [(0, "calle", {"face": "shouting", "flip": True, "dto": [-3.2, 0, 0.4], "walk": True, "over": 1.3})]}),  # 13 salió
    ("wall", "b_noche", {}),                                                                                                 # 14 no quiso contar
    ("face", "tv", {"acts": [(0, "tv", {"face": "confused", "pose": {"head": 12}})]}),                                       # 15 años después
    ("wall", "b_truco", {"zoom": 3}),                                                                                        # 16 truco
    ("st", "ventana", {"dist": 8.0, "dx": 0.6, "acts": [(0, "ventana", {"face": "nervous", "pose": {"head": -10}})]}),       # 17 hasta hoy
    ("st", "cuarto", {"dist": 6.0, "dx": 0.4, "acts": [(0, "cuarto", {"face": "sobrado", "dto": [0.5, 0.3, 0], "over": 1.6}), (1.4, "cuarto", {"face": "happy"})]}),  # 18 vacío
    ("wall", "b_ciencia", {}),                                                                                               # 19 la ciencia
    ("st", "ciencia", {"dist": 7.8, "dx": 0.5, "acts": [(0, "ciencia", {"face": "confused", "pose": {"head": 12}})]}),      # 20 el miedo
    ("face", "cuarto", {"acts": [(0, "cuarto", {"face": "sobrado"}), (1.0, "cuarto", {"face": "enojado", "shake": 0.4})]}),  # 21 otra cosa
    ("wall", "b_coment", {"zoom": 3}),                                                                                       # 22 ¿tú entrarías?
    ("st", "calle", {"dist": 8.2, "dx": 0.6, "acts": [(0, "calle", {"face": "happy", "hop": 0.12})]}),                       # 23 próximo video
    ("face", "calle", {"acts": [(0, "calle", {"face": "confused", "pose": {"head": 12}})]}),                                 # 24 silbido
]
