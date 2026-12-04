"""Escena del short "¿Un millón o un centavo?" -> canal/centavo.json
Cada plano empieza en una palabra del guion (número de palabra en voice/words_raw.json).
Reglas: nada encima de las cabezas; calendarios y curva en la pared C, en primeros planos sin gente; locaciones cada 80."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
NAME = "centavo"
W = json.load(open(os.path.join(HERE, "voice", "words_raw.json"), encoding="utf-8"))
END = 61.2          # voz 58,64 s + cierre visual
LEAD = 0.08


def at(i):
    return round(max(0.0, W[i]["s"] - LEAD), 2) if i else 0.0


C_ = NAME + "/cards/"
P = "puppets/"
# locaciones: S estudio (el reto), G sala de las pilas (días 1-20), M sala grande (días 25-30 y final),
#             C pared de calendarios (primeros planos), T tiendita
S, G, M, C, T = 0, 80, 160, -80, -160


def floor(x, w=46, d=22):
    return {"type": "box", "pos": [x, 0, -1], "size": [w, 0.04, d], "color": "#7a48be"}


def card(img, x, y, z, w, h, rot=0):
    return {"type": "plane", "image": C_ + img, "pos": [x, y, z], "size": [w, h], "rotY": rot}


def wall(x, col, w=40, h=5.0, z=-3.2):
    return {"type": "wall", "pos": [x, 0, z], "size": [w, h, 0.3], "color": col}


PED_H = 1.4


def ped(x, z, kind, top=None, top_w=1.5, top_h=1.14):
    out = [card(f"pedestal_{kind}.png", x, 0, z, 1.2, PED_H)]
    if top:
        out.append(card(top, x, PED_H - 0.08, z + 0.02, top_w, top_h))
    return out


def tv_back(x):
    return card("set_wall.png", x, 0, -4.5, 24, 9)


# piles: (img, w, h) en unidades del mundo, mismas proporciones que el png
PILA = {"1": ("pila_1.png", 0.48, 0.36), "10": ("pila_10.png", 0.9, 0.48), "15": ("pila_15.png", 1.56, 0.9),
        "20": ("pila_20.png", 2.28, 1.26), "25": ("pila_25.png", 3.3, 2.1), "M": ("montana.png", 6.0, 4.33)}


def pila(k, x, z):
    img, w, h = PILA[k]
    return card(img, x, 0, z, w, h)


props = [
    # S: estudio de TV. Centro: maletín (izq.) y moneda (der.). Copias con otras caras a los lados.
    floor(S), tv_back(S), tv_back(S + 22),
    *ped(S - 1.55, -0.7, "azul", "maletin.png"), *ped(S + 1.55, -0.7, "rosa", "moneda.png", 0.75, 0.75),
    *ped(S + 9.0, -0.7, "rosa", "moneda_feliz.png", 0.75, 0.75),           # el centavo saluda
    *ped(S - 9.0, -0.7, "azul", "maletin_feliz.png"),                     # tú abrazas el maletín
    *ped(S + 15.0, -0.7, "rosa", "moneda_dormido.png", 0.75, 0.75),        # el centavo triste
    *ped(S + 21.0, -0.7, "azul", "maletin_feliz.png"),                    # el del millón se ríe
    # G: sala de las pilas (día 1, 10, 15, 20, doble pila, la puerta)
    floor(G), tv_back(G - 10), tv_back(G + 12),
    pila("1", G - 12 + 0.9, -0.4), pila("10", G - 5 + 1.0, -0.5), pila("15", G + 1 + 1.3, -0.6), pila("20", G + 8 + 1.7, -0.7),
    pila("20", G + 15 - 1.3, -0.8), pila("20", G + 15 + 1.3, -0.8),
    card("puerta.png", G + 21.5, 0, -1.6, 1.3, 2.35),
    # M: sala grande (día 25, 28 con el maletín asustado, montaña del día 30, final)
    floor(M), tv_back(M - 8), tv_back(M + 14),
    pila("25", M - 8 + 2.0, -1.0),
    pila("M", M + 1.5, -1.6), *ped(M - 1.8, -0.3, "azul", "maletin_susto.png"),
    pila("M", M + 10, -1.4),
    pila("M", M + 20.5, -1.8), *ped(M + 18.6, -0.3, "azul", "maletin_susto.png"),
    # C: pared de calendarios, reloj y curva (solo primeros planos)
    floor(C), wall(C, "#3b2a80"),
    *[card(f"cal_{d}.png", C - 12 + k * 3, 1.2, -3.0, 1.3, 1.42) for k, d in enumerate([1, 10, 15, 20, 25, 28, 30])],
    card("reloj.png", C + 9.5, 1.3, -3.0, 1.3, 1.3), card("curva.png", C + 14.5, 0.9, -3.0, 1.85, 2.6),
    # T: tiendita
    {"type": "box", "pos": [T, 0, -1], "size": [30, 0.04, 20], "color": "#c9c9d2"},
    card("tiendita.png", T + 0.6, 0, -2.2, 3.2, 2.49),
]


def ch(i, puppet, x, z, h=1.8, face="neutral", y=0.0, flip=False):
    c = {"id": i, "puppet": P + puppet, "pos": [x, y, z], "height": h, "face": face}
    if flip:
        c["flip"] = True
    return c


MONT_TOP = 4.0
chars = [
    ch("hS", "hero", S, 0.4, face="confused"),
    ch("hM", "hero", S - 9.0 + 0.9, 0.0, face="happy", flip=True),
    ch("rS", "x_town0", S + 21.0 - 1.0, 0.0, 1.75, "happy"),
    ch("h1", "hero", G - 12, 0.2, face="neutral"),
    ch("h10", "hero", G - 5, 0.2, face="confused"),
    ch("h15", "hero", G + 1, 0.2, face="neutral"),
    ch("h20", "hero", G + 8, 0.2, face="nervous"),
    ch("hD", "hero", G + 15, 0.4, face="shocked"),
    ch("hP", "hero", G + 20.4, -0.4, face="nervous", flip=True),
    ch("hT", "hero", T - 0.4, 0.2, face="happy", flip=True),
    ch("kT", "x_town2", T + 1.1, -1.4, 1.7, "neutral"),
    ch("h25", "hero", M - 8, 0.2, face="shocked"),
    ch("h28", "hero", M - 3.6, 0.3, face="happy"),
    ch("hTop", "hero", M + 10, -1.0, face="happy", y=MONT_TOP),
    ch("rF", "x_town0", M + 17.3, 0.3, 1.75, "shocked"),
]


def act(t, who, **k):
    d = {"at": t, "who": who}
    d.update(k)
    return d


def closeup(cid, hw=0.3, yaw=0, **k):
    s = {"target": cid, "headWidth": hw, "yaw": yaw}
    s.update(k)
    return s


def on(x, y, z, dist, yaw=0, **k):
    s = {"anchor": [x, y, z], "distance": dist, "yaw": yaw, "frameY": 0.0}
    s.update(k)
    return s


def cal(k, **kw):   # primer plano del calendario k (0..6) en la pared C
    x = C - 12 + k * 3
    return on(x, 1.2 + 0.71, -3.0, 2.5, kw.pop("yaw", 0), zoom=kw.pop("zoom", 14), pan=kw.pop("pan", [0, 6]), out="cut", **kw)


WIDE0 = dict(anchor=[S, 1.2, -0.3], distance=11.0, yaw=0, pitch=4, zoom=8, pan=[0, 0])
shots = [
    # 0 Te doy un millón… (cuadro 0: tú, el maletín y el centavo)
    {"start": at(0), **WIDE0, "actions": [act(0, "hS", face="confused", pose={"armL": 60, "armR": -60}), act(1.2, "hS", pose={"head": -12}), act(2.0, "hS", pose={"head": 12})]},
    # 1 o un centavo que se duplica (el centavo saluda)
    {"start": at(8), **on(S + 9.0, PED_H + 0.38, -0.7, 2.2, -6), "zoom": 14, "pan": [-8, 0], "out": "cut"},
    # 2 cada día durante treinta días (tú pensando)
    {"start": at(14), **closeup("hS", 0.32, 8), "zoom": 10, "pan": [-8, 0], "out": "cut",
     "actions": [act(0, "hS", face="confused", pose={"armL": 0, "armR": -120, "head": 10})]},
    # 3 tienes tres segundos (reloj)
    {"start": at(19), **on(C + 9.5, 1.95, -3.0, 2.4, 0), "zoom": 16, "pan": [0, 0], "out": "cut"},
    # 4 si elegiste el millón (abrazas el maletín)
    {"start": at(22), **on(S - 8.6, 1.3, -0.3, 4.6, -10), "pitch": 3, "zoom": 10, "pan": [10, 0],
     "actions": [act(0, "hM", face="happy", pose={"armL": 150, "armR": -150}, hop=0.15), act(0.8, "hM", pose={"armL": 60, "armR": -60})]},
    # 5 parece lo lógico (el centavo, triste)
    {"start": at(27), **on(S + 15.0, PED_H + 0.38, -0.7, 2.2, 8), "zoom": 12, "pan": [8, 0], "out": "cut"},
    # 6 día uno (calendario)
    {"start": at(30), **cal(0)},
    # 7 un centavo (tú con una monedita en el piso)
    {"start": at(32), **on(G - 11.4, 0.9, -0.2, 4.2, -8), "pitch": 6, "zoom": 10, "pan": [10, 0],
     "actions": [act(0, "h1", face="neutral", pose={"head": 16, "armR": -40})]},
    # 8 día diez: cinco pesos (puñito de monedas)
    {"start": at(34), **on(G - 4.6, 1.0, -0.2, 4.4, 6), "pitch": 5, "zoom": 10, "pan": [-10, 0], "out": "cut",
     "actions": [act(0, "h10", face="confused", pose={"armL": 50, "armR": -50})]},
    # 9 ni para un chicle (tiendita: el vendedor dice que no)
    {"start": at(38), **on(T + 0.3, 1.3, -0.6, 5.2, -6), "pitch": 3, "zoom": 10, "pan": [10, 0],
     "actions": [act(0, "hT", face="happy", pose={"armR": -100}), act(0.2, "kT", face="neutral", pose={"head": -14}),
                 act(0.5, "kT", pose={"head": 14}), act(0.8, "kT", pose={"head": -14}), act(1.0, "hT", face="nervous", pose={"armR": 0})]},
    # 10 día quince (calendario)
    {"start": at(42), **cal(2, yaw=-6)},
    # 11 ciento sesenta y tres pesos (pila chica)
    {"start": at(44), **on(G + 1.8, 1.0, -0.3, 4.8, -6), "pitch": 5, "zoom": 8, "pan": [10, 0],
     "actions": [act(0, "h15", face="neutral", pose={"armR": -60})]},
    # 12 y ojo: ya se fue la mitad del mes
    {"start": at(49), **closeup("h15", 0.32, -10), "zoom": 12, "pan": [8, 0], "out": "cut",
     "actions": [act(0, "h15", face="nervous", pose={"armR": 0, "head": 8})]},
    # 13 día veinte (calendario)
    {"start": at(58), **cal(3, yaw=6)},
    # 14 cinco mil pesos (pila mediana)
    {"start": at(60), **on(G + 9.0, 1.1, -0.4, 5.6, 6), "pitch": 4, "zoom": 8, "pan": [-10, 0],
     "actions": [act(0, "h20", face="nervous", pose={"armL": 40, "armR": -40})]},
    # 15 el del millón se está riendo de ti
    {"start": at(63), **on(S + 20.4, 1.4, -0.4, 4.4, -8), "pitch": 3, "zoom": 10, "pan": [10, 0],
     "actions": [act(0, "rS", face="happy", pose={"armR": -150, "armL": 40}, hop=0.12), act(0.6, "rS", hop=0.12, pose={"body": 10}),
                 act(1.2, "rS", hop=0.12, pose={"body": -10})]},
    # 16 pero aquí pasa algo raro
    {"start": at(71), **closeup("h20", 0.32, 10), "zoom": 14, "pan": [-6, 0], "out": "cut",
     "actions": [act(0, "h20", face="shocked", pose={"armL": 0, "armR": 0}, shake=0.6)]},
    # 17 cada día ganas todo lo que ya tenías (la pila se copia: dos pilas iguales)
    {"start": at(76), **on(G + 15, 1.0, -0.5, 6.2, 0), "pitch": 5, "zoom": 8, "pan": [0, 4],
     "actions": [act(0, "hD", face="shocked", pose={"armL": 120, "armR": -120}, hop=0.15)]},
    # 18 así que el último día vale más que todos los anteriores juntos (la curva)
    {"start": at(84), **on(C + 14.5, 2.2, -3.0, 5.4, -6), "zoom": 8, "pan": [10, 0], "out": "cut"},
    # 19 día veinticinco (calendario)
    {"start": at(96), **cal(4)},
    # 20 ciento sesenta y siete mil (pila más alta que tú)
    {"start": at(98), **on(M - 6.6, 1.3, -0.4, 6.6, -6), "pitch": 4, "zoom": 8, "pan": [10, 0],
     "actions": [act(0, "h25", face="shocked", pose={"armL": 150, "armR": -150})]},
    # 21 día veintiocho (calendario)
    {"start": at(103), **cal(5, yaw=-6)},
    # 22 un millón trescientos mil (la montaña pasa al maletín)
    {"start": at(105), **on(M - 0.6, 2.0, -0.6, 9.0, 4), "pitch": 6, "zoom": 8, "pan": [-8, 0],
     "actions": [act(0, "h28", face="happy", pose={"armL": 150, "armR": -150}, hop=0.15)]},
    # 23 ya le ganaste (el maletín asustado)
    {"start": at(109), **on(M - 1.8, PED_H + 0.6, -0.3, 2.6, 8), "zoom": 14, "pan": [-8, 0], "out": "cut"},
    # 24 y el día treinta (calendario verde)
    {"start": at(112), **cal(6, zoom=18)},
    # 25 cinco millones trescientos mil (tú encima de la montaña)
    {"start": at(116), **on(M + 10, 3.4, -1.2, 11.0, 0), "pitch": 2, "zoom": 10, "pan": [0, 6],
     "actions": [act(0, "hTop", face="happy", pose={"armL": 160, "armR": -160}, hop=0.25), act(0.9, "hTop", hop=0.25), act(1.8, "hTop", hop=0.25)]},
    # 26 esa es la idea del interés compuesto (la curva)
    {"start": at(121), **on(C + 14.5, 2.2, -3.0, 4.8, 6), "zoom": 10, "pan": [-8, 0], "out": "cut"},
    # 27 al principio no pasa nada (una monedita)
    {"start": at(128), **on(G - 11.4, 0.9, -0.2, 3.8, 8), "pitch": 6, "zoom": 8, "pan": [-8, 0],
     "actions": [act(0, "h1", face="dormido", pose={"head": 16, "armR": 0})]},
    # 28 y al final pasa todo (la montaña)
    {"start": at(133), **on(M + 10, 3.6, -1.2, 10.0, -6), "pitch": 2, "zoom": 12, "pan": [8, 0], "out": "cut",
     "actions": [act(0, "hTop", face="happy", pose={"armL": 160, "armR": -160}, hop=0.25)]},
    # 29 por eso, el que se rinde en el día veinte (se va por la puerta)
    {"start": at(138), **on(G + 20.8, 1.2, -0.8, 4.4, -8), "pitch": 3, "zoom": 8, "pan": [10, 0],
     "actions": [act(0, "hP", face="nervous", pose={"armL": 20, "armR": -20}), act(1.0, "hP", pose={"head": 14})]},
    # 30 nunca ve el día treinta (calendario verde)
    {"start": at(148), **cal(6, yaw=8, zoom=10)},
    # 31 y el que eligió el millón perdió más de cuatro millones (loop: el maletín diminuto junto a la montaña)
    {"start": at(153), **on(M + 18.5, 2.2, -0.6, 13.0, 0), "pitch": 4, "zoom": 6, "pan": [0, 4],
     "actions": [act(0, "rF", face="shocked", pose={"armL": 150, "armR": -150}, shake=0.8), act(2.0, "rF", pose={"head": 12})]},
]


def loc(s):
    x = next(c for c in chars if c["id"] == s["target"])["pos"][0] if "target" in s else s["anchor"][0]
    return round(x / 80)


for a, b in zip(shots, shots[1:]):
    if loc(a) != loc(b) and a.get("out") != "cut":
        a["out"] = "dissolve"
        a["outDur"] = 0.3
    elif a.get("out") == "dissolve":
        a["out"] = "glide"
    if loc(a) == loc(b) and "out" not in a:
        a["out"] = "cut"

MOODS = {
    "show": {"sun": {"azimuth": 30, "elevation": 55, "color": "#fff0d8", "intensity": 2.4},
             "sky": {"top": "#2a1a6e", "horizon": "#ff8ac2"}, "fill": {"sky": "#b8a6ff", "ground": "#6a3b6e", "intensity": 1.5}, "exposure": 1.1},
    "day": {"sun": {"azimuth": 35, "elevation": 55, "color": "#fff0c8", "intensity": 2.6},
            "sky": {"top": "#3fa9e6", "horizon": "#ffd9a0"}, "fill": {"sky": "#8ea2ff", "ground": "#6a3b6e", "intensity": 1.1}},
}
MOOD_AT = {S: "show", G: "show", M: "show", C: "show", T: "day"}
lighting, last = [], None
for s in shots:
    m = MOOD_AT[loc(s) * 80]
    if m != last:
        lighting.append({"t": s["start"], "mood": m, "fade": 0.2})
        last = m

scene = {
    "fps": 30,
    "audio": {"voice": NAME + "/audio/voice.mp3"},
    "words": NAME + "/audio/words.json",
    "captions": False,
    "moods": MOODS,
    "lighting": lighting,
    "ground": {"texture": "textures/piso_concurso.jpg", "repeat": [120, 120]},
    "backdrop": {"image": "bg/town.jpg", "blur": 3},
    "ink": {"set": 4},
    "characters": chars,
    "props": props,
    "shots": shots,
    "end": END,
}
out = os.path.join(ROOT, "canal", NAME + ".json")
json.dump(scene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
short = [(k, round(b["start"] - a["start"], 2)) for k, (a, b) in enumerate(zip(shots, shots[1:])) if b["start"] - a["start"] < 0.9]
print(len(shots), "planos ->", out, "| cortos:", short)
