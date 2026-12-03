"""Escena del short "¿Qué pasaría si la Tierra dejara de girar?" -> canal/tierra.json
Cada plano empieza en una palabra del guion (número de palabra en voice/words_raw.json).
Reglas: nada encima de las cabezas; carteles solo en primeros planos sin gente; locaciones cada 80."""
import json, os, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
NAME = "tierra"
W = json.load(open(os.path.join(HERE, "voice", "words_raw.json"), encoding="utf-8"))
with wave.open(os.path.join(HERE, "voice", "voice.wav")) as wv:
    DUR = wv.getnframes() / wv.getframerate()
LEAD = 0.08


def at(i):
    return round(max(0.0, W[i]["s"] - LEAD), 2) if i else 0.0


C = NAME + "/cards/"
P = "puppets/"

# locations
B, Cc, Sp, Hd, Nn, R, Dr = 0, 80, -80, 160, -160, 240, -240


def floor(x, col, w=30, d=20, tex=None):
    o = {"type": "box", "pos": [x, 0, -1], "size": [w, 0.04, d], "color": col}
    if tex:
        o["texture"] = tex
    return o


def card(img, x, y, z, w, h, rot=0):
    return {"type": "plane", "image": C + img, "pos": [x, y, z], "size": [w, h], "rotY": rot}


def box(x, y, z, w, h, d, col):
    return {"type": "box", "pos": [x, y, z], "size": [w, h, d], "color": col}


def house(x, z, w, h, d, roof, col):
    return {"type": "house", "pos": [x, 0, z], "size": [w, h, d], "roof": roof, "color": col}


props = [
    # B: playa del ecuador (mar al fondo, sombrilla, palmeras, la ola para "ni el mar")
    floor(B, "#ecd49e"), box(B, 0, -10.5, 30, 0.05, 9, "#2fa3d0"),
    card("umbrella.png", B - 2.4, 0, -1.4, 1.9, 2.35), card("palm.png", B + 4.2, 0, -3.2, 2.6, 3.8),
    card("palm.png", B - 5.5, 0, -3.8, 2.8, 4.1), card("palm.png", B + 8.5, 0, -4.4, 2.4, 3.5),
    card("wave.png", B - 7.5, 0, -5.4, 4.4, 3.7),
    house(B - 8.6, -3.4, 1.1, 0.9, 0.9, "#c8553d", "#3fc1c9"), house(B - 7.2, -3.0, 1.3, 1.1, 1.0, "#8a5a44", "#f6c945"),
    house(B - 5.9, -3.5, 1.0, 0.8, 0.9, "#c8553d", "#f28fb0"),
    card("plane.png", B - 4.0, 4.6, -2.5, 2.6, 1.1),
    # Cc: pueblo de casas de colores
    floor(Cc, "#d9c7a6"),
    house(Cc - 6.0, -7.0, 4.5, 3.6, 4, "#c8553d", "#3fc1c9"), house(Cc + 0.5, -8.5, 6, 4.6, 4.5, "#8a5a44", "#f6c945"),
    house(Cc + 6.8, -7.0, 4.5, 3.4, 4, "#c8553d", "#f28fb0"),
    card("palm.png", Cc - 3.0, 0, -4.2, 2.3, 3.4), card("palm.png", Cc + 3.8, 0, -4.6, 2.2, 3.2),
    card("cloud.png", Cc + 1.0, 2.7, -1.2, 1.8, 0.97), card("cloud.png", Cc - 1.1, 3.4, -1.6, 1.5, 0.81),
    # Sp: el espacio (estrellas; la Tierra con cara y los globos dibujados)
    floor(Sp, "#3a4290"), card("stars.png", Sp, -1.0, -4.0, 18, 10.1),
    card("globe.png", Sp - 5.5, 0.6, -3.0, 2.6, 2.6), card("globe_mega.png", Sp + 5.5, 0.6, -3.0, 2.6, 2.6),
    # Hd: desierto quemado (el sol sale detras de la duna)
    floor(Hd, "#e2a764"), card("hz_desierto.png", Hd, -0.6, -9.0, 30, 11.25),
    card("dune.png", Hd + 2.6, 0, -5.0, 6.0, 2.0), card("dune.png", Hd - 5.0, 0, -6.0, 5.0, 1.67),
    card("cactus.png", Hd - 2.6, 0, -2.2, 0.9, 1.56), card("cactus.png", Hd + 6.0, 0, -3.0, 1.1, 1.9),
    # Nn: noche helada (luna, pinos con nieve)
    floor(Nn, "#eef4fb"), card("hz_noche.png", Nn, -0.6, -9.0, 30, 11.25), card("moon.png", Nn + 3.4, 3.6, -6.0, 1.6, 1.6),
    card("snowtree.png", Nn - 3.4, 0, -3.0, 1.6, 2.4), card("snowtree.png", Nn + 4.6, 0, -3.6, 1.8, 2.7),
    card("snowtree.png", Nn - 6.5, 0, -4.5, 1.7, 2.55),
    # R: cuarto lila (reloj y calendario en la pared; sin gente)
    floor(R, "#b07a4f", 18, 12), {"type": "wall", "pos": [R, 0, -3.2], "size": [18, 4.6, 0.3], "color": "#c9a7e8"},
    card("clock.png", R - 2.6, 1.1, -3.0, 1.6, 1.6), card("calendar.png", R + 2.6, 1.0, -3.0, 1.5, 1.71),
    # Dr: la playa sin mar (barco varado, arena hasta el horizonte)
    floor(Dr, "#ead09a"), card("hz_seca.png", Dr, -0.8, -9.0, 30, 11.25),
    card("boat.png", Dr + 3.2, 0, -2.6, 2.6, 1.82), card("umbrella.png", Dr - 2.6, 0, -1.6, 1.9, 2.35),
    card("palm.png", Dr - 6.0, 0, -4.0, 2.6, 3.8),
]


def ch(i, puppet, x, z, h=1.8, face="neutral", y=0.0, flip=False):
    c = {"id": i, "puppet": P + puppet, "pos": [x, y, z], "height": h, "face": face}
    if flip:
        c["flip"] = True
    return c


chars = [
    ch("hB", "hero", B, 0.3, face="happy"), ch("tB", "o_tierra", B + 1.45, -0.4, 1.15, "susto", y=0.75),
    # pueblo
    ch("c1", "x_town0", Cc - 2.0, -0.8, 1.72), ch("c2", "x_town1", Cc - 0.7, -0.2, 1.65), ch("c3", "x_randy", Cc + 0.8, -0.4, 1.72),
    ch("c4", "x_mum", Cc + 2.1, -1.0, 1.66), ch("c5", "x_town3", Cc + 3.2, -1.8, 1.7), ch("c6", "x_angus", Cc - 3.2, -1.8, 1.75),
    # espacio
    ch("tS", "o_tierra", Sp, -0.2, 2.6, "saluda", y=0.25),
    # desierto
    ch("hH", "hero", Hd - 0.8, 0.4, face="nervous"), ch("iH", "o_helado", Hd + 0.4, 0.5, 0.9),
    ch("sH", "o_solgrande", Hd + 3.0, -4.6, 2.2, "feliz", y=-2.0),
    # noche
    ch("hN", "hero", Nn, 0.3, face="nervous"),
    # playa seca
    ch("hD", "hero", Dr - 0.6, 0.3, face="confused"), ch("fD", "o_pez", Dr + 0.9, 0.5, 0.9, "sudor"),
]


def act(t, who, **k):
    d = {"at": t, "who": who}
    d.update(k)
    return d


TOWN = ("c1", "c2", "c3", "c4", "c5", "c6")


def blown(t, ids, dx=7.0, up=2.5):
    out = []
    for k, i in enumerate(ids):
        c = next(c for c in chars if c["id"] == i)
        x, y, z = c["pos"]
        out += [act(t + 0.06 * k, i, face="shocked", pose={"armL": 150, "armR": -150, "body": -20}, shake=0.6),
                act(t + 0.25 + 0.06 * k, i, to=[x + dx, y + up + 0.4 * (k % 3), z], over=2.4 + 0.15 * k)]
    return out


AIR = [B + 3.0, 2.6, 0.3]  # where the hero hangs in the air
shots = [
    # 0 gancho: en la playa del ecuador, la Tierra asustada a su lado
    {"start": at(0), "anchor": [B + 0.62, 1.2, 0.0], "distance": 5.8, "yaw": -8, "pitch": 3, "zoom": 10, "pan": [10, 4],
     "actions": [act(0, "hB", face="happy", pose={"armR": -150}), act(1.0, "tB", face="frena", shake=0.8)]},
    # 1 la Tierra se frena de golpe
    {"start": at(7), "target": "tS", "headWidth": 0.78, "yaw": 0, "frameY": 0.05, "zoom": 12, "pan": [0, 6], "out": "cut",
     "actions": [act(0, "tS", face="frena", shake=1.6, pose={"body": -12})]},
    # 2 tu sigues volando hacia el este
    {"start": at(15), "anchor": [B + 2.5, 1.6, 0.0], "distance": 8.5, "yaw": -6, "pitch": 4, "zoom": 8, "pan": [-26, 0], "out": "cut",
     "actions": [act(0, "hB", face="shocked", pose={"armL": 150, "armR": -150, "body": -25}),
                 act(0.15, "hB", to=AIR, over=1.0), act(0.2, "tB", face="apretados")]},
    # 3 el suelo se frena
    {"start": at(28), "target": "tS", "headWidth": 0.72, "yaw": 10, "frameY": 0.05, "zoom": 10, "pan": [-14, 0],
     "actions": [act(0, "tS", face="apretados", pose={"body": 14}, shake=0.8)]},
    # 4 pero tu no (en el aire, gritando)
    {"start": at(33), "anchor": [AIR[0], AIR[1] + 1.4, AIR[2]], "distance": 3.8, "yaw": -18, "zoom": 12, "pan": [14, 0], "out": "cut",
     "actions": [act(0, "hB", face="shouting", shake=1.2, pose={"armL": 160, "armR": -160})]},
    # 5 ni el aire: nubes con rayas de viento sobre el pueblo
    {"start": at(36), "anchor": [Cc, 3.0, -1.4], "distance": 5.2, "yaw": 4, "pitch": 0, "zoom": 12, "pan": [-30, 0], "frameY": 0.0},
    # 6 ni el mar: la ola
    {"start": at(39), "anchor": [B - 7.5, 1.9, -5.4], "distance": 6.0, "yaw": -6, "frameY": 0.0, "zoom": 13, "pan": [24, 0], "out": "cut"},
    # 7 nada que no este pegado: la gente sale volando
    {"start": at(42), "anchor": [Cc + 0.5, 2.0, -1.0], "distance": 11.5, "yaw": 0, "pitch": 3, "zoom": 8, "pan": [-24, 0],
     "actions": blown(0.5, TOWN, up=2.2)},
    # 8 mas rapido que un avion
    {"start": at(62), "anchor": [B - 4.0, 4.6, -2.5], "distance": 6.5, "yaw": 0, "pitch": 2, "frameY": 0.0, "zoom": 10, "pan": [-30, 0],
     "actions": [act(0, "hB", to=[B + 3.0, 4.2, -1.6], over=0.05, face="happy", pose={"armL": 170, "armR": -170, "body": -40}),
                 act(0.2, "hB", to=[B - 9.0, 4.4, -1.6], over=2.4)]},
    # 9 el oceano barre ciudades
    {"start": at(73), "anchor": [B - 7.4, 1.5, -4.2], "distance": 7.5, "yaw": 6, "pitch": 4, "zoom": 10, "pan": [22, 0], "frameY": 0.0},
    # 10 pero digamos que se frena despacito
    {"start": at(79), "target": "tS", "headWidth": 0.68, "yaw": -12, "frameY": 0.05, "zoom": 6, "pan": [10, 0],
     "actions": [act(0, "tS", face="sobrado", pose={"body": 0, "head": 8})]},
    # 11 igual: un dia ya no dura 24 horas (reloj)
    {"start": at(85), "anchor": [R - 2.6, 1.9, -3.0], "distance": 4.6, "yaw": -8, "frameY": 0.16, "zoom": 12, "pan": [14, 0]},
    # 12 dura un año (calendario)
    {"start": at(93), "anchor": [R + 2.6, 1.85, -3.0], "distance": 4.8, "yaw": 8, "frameY": 0.16, "zoom": 14, "pan": [-12, 0], "out": "cut"},
    # 13 el sol sale una vez
    {"start": at(96), "anchor": [Hd + 2.0, 1.8, -3.5], "distance": 9.0, "yaw": -4, "pitch": 2, "zoom": 8, "pan": [12, 0], "frameY": -0.05,
     "actions": [act(0, "sH", to=[Hd + 3.0, 2.4, -4.6], over=1.4, face="feliz")]},
    # 14 cruza el cielo durante seis meses
    {"start": at(101), "anchor": [Hd, 2.0, -2.5], "distance": 13, "yaw": 0, "pitch": 4, "zoom": 6, "pan": [-16, 0],
     "actions": [act(0, "sH", to=[Hd - 4.0, 2.6, -4.6], over=1.9)]},
    # 15 y luego se esconde otros seis (noche)
    {"start": at(107), "anchor": [Nn + 1.0, 1.8, -2.0], "distance": 11, "yaw": 8, "pitch": 4, "zoom": 8, "pan": [-16, 0],
     "actions": [act(0, "hN", face="nervous", pose={"armL": 30, "armR": -30})]},
    # 16 seis meses de sol que lo quema todo: sudor y helado derretido
    {"start": at(113), "anchor": [Hd - 0.2, 1.1, 0.4], "distance": 4.4, "yaw": -10, "zoom": 10, "pan": [12, 0],
     "actions": [act(0, "hH", face="nervous", shake=0.6, pose={"armL": 40, "armR": -40}), act(1.0, "iH", face="derretido"),
                 act(1.3, "hH", face="shocked", hop=0.15)]},
    # 17 seis meses de noche que lo congela todo
    {"start": at(121), "target": "hN", "headWidth": 0.26, "yaw": 12, "zoom": 12, "pan": [-14, 0], "out": "cut",
     "actions": [act(0, "hN", face="shocked", shake=2.4, pose={"armL": -30, "armR": 30})]},
    # 18 y ojo: la Tierra mira de reojo
    {"start": at(130), "target": "tS", "headWidth": 0.72, "yaw": 14, "frameY": 0.05, "zoom": 10, "pan": [-12, 0],
     "actions": [act(0, "tS", face="reojo", pose={"head": -10})]},
    # 19 sin el giro, el agua se va a los polos (globo normal)
    {"start": at(137), "anchor": [Sp - 5.5, 1.9, -3.0], "distance": 9.5, "yaw": -6, "frameY": 0.14, "zoom": 10, "pan": [12, 0]},
    # 20 sale un continente gigante (globo con la franja)
    {"start": at(147), "anchor": [Sp + 5.5, 1.9, -3.0], "distance": 9.5, "yaw": 6, "frameY": 0.14, "zoom": 12, "pan": [-12, 0], "out": "cut"},
    # 21 dos oceanos, uno en cada polo
    {"start": at(156), "anchor": [Sp + 5.5, 1.9, -3.0], "distance": 8.0, "yaw": -8, "pitch": 6, "frameY": 0.14, "zoom": 8, "pan": [0, 18]},
    # 22 tu playa se queda sin mar
    {"start": at(164), "anchor": [Dr + 0.2, 1.0, 0.3], "distance": 5.0, "yaw": -10, "pitch": 4, "zoom": 10, "pan": [12, 0],
     "actions": [act(0, "hD", face="confused", pose={"armL": 50, "armR": -50, "head": 8}), act(0.8, "fD", shake=1.0)]},
    # 23 a miles de kilometros de la costa
    {"start": at(172), "anchor": [Dr, 1.4, -2.0], "distance": 13, "yaw": 6, "pitch": 6, "zoom": 6, "pan": [-14, 0],
     "actions": [act(0, "hD", face="shocked", hop=0.2)]},
    # 24 todo porque la Tierra dejo de hacer algo
    {"start": at(179), "target": "tS", "headWidth": 0.72, "yaw": -10, "frameY": 0.05, "zoom": 10, "pan": [12, 0],
     "actions": [act(0, "tS", face="sudor", shake=0.6)]},
    # 25 girar a 1.670 km/h
    {"start": at(190), "target": "tS", "headWidth": 0.68, "yaw": 0, "frameY": 0.05, "zoom": 10, "pan": [0, 8],
     "actions": [act(0, "tS", face="feliz", hop=0.25, pose={"body": 15}), act(1.0, "tS", pose={"body": -15}), act(2.0, "tS", pose={"body": 10})]},
    # 26 contigo encima (vuelve a la playa del cuadro 0)
    {"start": at(198), "anchor": [B + 0.62, 1.2, 0.0], "distance": 5.8, "yaw": -8, "pitch": 3, "zoom": 10, "pan": [10, 4],
     "actions": [act(0, "hB", to=[B, 0, 0.3], over=0.05, face="happy", pose={"armR": -150, "armL": 0, "body": 0}),
                 act(0.05, "tB", face="feliz"), act(0.3, "hB", hop=0.2)]},
]


def loc(s):
    x = next(c for c in chars if c["id"] == s["target"])["pos"][0] if "target" in s else s["anchor"][0]
    return round(x / 80)


for a, b in zip(shots, shots[1:]):
    if loc(a) != loc(b):
        a["out"] = "dissolve"
        a["outDur"] = 0.35
    elif a.get("out") == "dissolve":
        a["out"] = "glide"

MOODS = {
    "day": {"sun": {"azimuth": 35, "elevation": 55, "color": "#fff0c8", "intensity": 2.6},
            "sky": {"top": "#3fa9e6", "horizon": "#ffd9a0"}, "fill": {"sky": "#8ea2ff", "ground": "#6a3b6e", "intensity": 1.1}},
    "space": {"sun": {"azimuth": 60, "elevation": 30, "color": "#ffffff", "intensity": 2.4},
              "sky": {"top": "#0d1240", "horizon": "#2a2f7a"}, "fill": {"sky": "#aab4ff", "ground": "#5a5aaa", "intensity": 1.8}, "exposure": 1.35},
    "hot": {"sun": {"azimuth": 20, "elevation": 60, "color": "#ffc070", "intensity": 3.0},
            "sky": {"top": "#ff9040", "horizon": "#ffe0a0"}, "fill": {"sky": "#ffb070", "ground": "#8a4a30", "intensity": 1.2}},
    "night": {"sun": {"azimuth": -40, "elevation": 40, "color": "#a9bcff", "intensity": 1.8},
              "sky": {"top": "#1d2a6e", "horizon": "#6268b4"}, "fill": {"sky": "#7686ee", "ground": "#4c3f8c", "intensity": 1.6}, "exposure": 1.2},
}
MOOD_AT = {B: "day", Cc: "day", R: "day", Dr: "day", Sp: "space", Hd: "hot", Nn: "night"}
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
    "captions": {"wordsPer": 1},
    "moods": MOODS,
    "lighting": lighting,
    "ground": {"texture": "textures/arena_ecuador.jpg", "repeat": [120, 120]},
    "backdrop": {"image": "bg/ecuador_mar.jpg", "blur": 3},
    "ink": {"set": 4},
    "characters": chars,
    "props": props,
    "shots": shots,
    "end": "audio",
}
out = os.path.join(ROOT, "canal", NAME + ".json")
json.dump(scene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
short = [(k, round(b["start"] - a["start"], 2)) for k, (a, b) in enumerate(zip(shots, shots[1:])) if b["start"] - a["start"] < 0.9]
print(len(shots), "planos", f"{DUR:.2f}s ->", out, "| cortos:", short)
