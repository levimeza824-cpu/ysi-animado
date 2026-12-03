"""Escena del short "¿Qué pasaría si te quedaras despierto 11 días?" -> canal/sueno.json
Cada plano empieza en una palabra del guion (número de palabra en voice/words_raw.json).
Reglas: nada encima de las cabezas; carteles solo en primeros planos sin gente; locaciones cada 80."""
import json, os, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
NAME = "sueno"
W = json.load(open(os.path.join(HERE, "voice", "words_raw.json"), encoding="utf-8"))
with wave.open(os.path.join(HERE, "voice", "voice.wav")) as wv:
    DUR = wv.getnframes() / wv.getframerate()
LEAD = 0.08


def at(i):
    return round(max(0.0, W[i]["s"] - LEAD), 2) if i else 0.0


C = NAME + "/cards/"
P = "puppets/"

# locaciones: R cuarto lila (noche), D calle de día, N calle de noche, G gimnasio de la feria, L laboratorio celeste, Rb cuarto de Randy
R, D, N, G, L, Rb = 0, 80, -80, 160, -160, 240


def floor(x, col, w=30, d=20):
    return {"type": "box", "pos": [x, 0, -1], "size": [w, 0.04, d], "color": col}


def card(img, x, y, z, w, h, rot=0):
    return {"type": "plane", "image": C + img, "pos": [x, y, z], "size": [w, h], "rotY": rot}


def box(x, y, z, w, h, d, col):
    return {"type": "box", "pos": [x, y, z], "size": [w, h, d], "color": col}


def wall(x, col, w=18, h=4.6, z=-3.2):
    return {"type": "wall", "pos": [x, 0, z], "size": [w, h, 0.3], "color": col}


def house(x, z, w, h, d, roof, col):
    return {"type": "house", "pos": [x, 0, z], "size": [w, h, d], "roof": roof, "color": col}


def bed_set(x, z=-2.3):
    """cama + manta delante (el muñeco va entre las dos, tapado hasta la cintura)"""
    return [card("bed.png", x, 0, z, 3.2, 1.99), card("blanket.png", x, 0.05, z + 0.35, 3.2, 1.07)]


IN_BED = 0.6  # altura del muñeco metido en la cama
props = [
    # R: dormitorio lila de noche (reloj, calendario y ventana en la pared; copias del reloj con cara en otros puntos)
    floor(R, "#b07a4f", 18, 12), wall(R, "#c9a7e8"), *bed_set(R),
    card("clock.png", R - 2.4, 1.6, -3.0, 1.3, 1.3), card("calendar.png", R - 4.5, 1.3, -3.0, 1.3, 1.49),
    card("window.png", R + 3.4, 1.5, -3.0, 1.5, 1.6), card("lamp.png", R + 2.2, 0, -2.4, 0.6, 1.12),
    box(R + 2.2, 0, -2.4, 0.9, 0.0, 0.6, "#8a5a44"),
    card("clock_abiertos.png", R + 6.2, 1.6, -3.0, 1.3, 1.3), card("clock_dormido.png", R - 7.0, 1.6, -3.0, 1.3, 1.3),
    # D: calle de día (casas, conos y el coche de juguete)
    floor(D, "#c9c9d2"), card("hz_dia.png", D, -0.6, -9.0, 30, 11.25),
    house(D - 6.0, -6.0, 4.0, 3.2, 3.5, "#c8553d", "#3fc1c9"), house(D + 6.5, -6.5, 4.5, 3.4, 3.5, "#8a5a44", "#f28fb0"),
    card("cone.png", D + 2.0, 0, -1.6, 0.5, 0.65), card("cone.png", D + 3.6, 0, -1.2, 0.5, 0.65),
    card("cone.png", D + 5.2, 0, -1.7, 0.5, 0.65), card("car.png", D + 3.0, 0, -0.9, 1.9, 1.05),
    # N: calle de noche (farol y la señal; copias con cara a los lados)
    floor(N, "#5c5c78"), card("hz_noche.png", N, -0.6, -9.0, 30, 11.25),
    card("streetlamp.png", N - 2.6, 0, -2.4, 0.75, 2.5), card("sign.png", N + 1.6, 0, -1.6, 0.9, 1.93),
    card("sign_abiertos.png", N + 6.0, 0, -1.6, 0.9, 1.93), card("sign_feliz.png", N - 6.5, 0, -1.6, 0.9, 1.93),
    # G: gimnasio de madera con la feria de ciencias
    floor(G, "#c08a58"), card("gym_wall.png", G, 0, -4.0, 16, 6),
    card("fair.png", G - 0.4, 0, -1.8, 2.6, 2.02),
    # L: laboratorio celeste (jaula sobre una mesa; copia con susto a la derecha; cartel del cerebro en la pared)
    floor(L, "#e8f2f6"), wall(L, "#bfe6f5"),
    box(L - 1.2, 0, -2.0, 2.6, 0.8, 1.0, "#9aa7b8"), card("cage.png", L - 1.2, 0.8, -2.1, 2.2, 1.93),
    box(L + 4.2, 0, -2.0, 2.6, 0.8, 1.0, "#9aa7b8"), card("cage_susto.png", L + 4.2, 0.8, -2.1, 2.2, 1.93),
    card("brain.png", L - 6.0, 1.2, -3.0, 2.2, 1.96), card("brain_feliz.png", L + 8.0, 1.2, -3.0, 2.2, 1.96),
    # Rb: cuarto de Randy (cama; trofeo enojado y el cartel de prohibido al otro lado)
    floor(Rb, "#a06e48", 18, 12), wall(Rb, "#a9c4ee"), *bed_set(Rb - 0.6),
    box(Rb + 4.6, 0, -2.7, 1.4, 0.9, 0.6, "#8a5a44"), card("trophy_enojado.png", Rb + 4.6, 0.9, -2.6, 1.0, 1.28),
    card("prohibido.png", Rb + 7.2, 1.3, -3.0, 1.5, 1.5),
]


def ch(i, puppet, x, z, h=1.8, face="neutral", y=0.0, flip=False):
    c = {"id": i, "puppet": P + puppet, "pos": [x, y, z], "height": h, "face": face}
    if flip:
        c["flip"] = True
    return c


BED_Z = -2.3 + 0.17
chars = [
    ch("hR", "hero", R - 0.3, BED_Z, face="ojeras", y=IN_BED),
    ch("hD", "hero", D - 1.4, 0.2, face="happy"), ch("fD", "x_town1", D - 0.2, 0.0, 1.7, "happy", flip=True),
    ch("p1", "x_town0", D - 4.5, -2.5, 1.7), ch("p2", "x_mum", D + 6.5, -3.0, 1.66),
    ch("rN", "x_randy", N - 0.5, 0.3, 1.75, "happy"),
    ch("rG", "x_randy", G + 1.5, -1.3, 1.75, "happy", flip=True),
    ch("g1", "x_town0", G - 1.5, 0.4, 1.7, flip=True), ch("g2", "x_town2", G - 0.7, 1.3, 1.65, flip=True),
    ch("g3", "x_scientist", G + 2.9, 0.6, 1.8), ch("g4", "x_town3", G + 2.3, -0.4, 1.7),
    ch("sL", "x_scientist", L + 0.9, -0.6, 1.8, "neutral", flip=True),
    ch("rB", "x_randy", Rb - 0.9, BED_Z, 1.75, "neutral", y=0.3),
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


WIDE0 = dict(anchor=[R - 0.9, 2.05, -2.2], distance=7.6, yaw=-6, pitch=3, zoom=10, pan=[10, 0])
shots = [
    # 0 gancho: tú en la cama con ojeras, el reloj y el calendario tachado detrás
    {"start": at(0), **WIDE0, "actions": [act(0, "hR", face="ojeras", pose={"armL": 30, "armR": -30}), act(1.4, "hR", shake=0.5)]},
    # 1 tu cerebro empieza a dormirse a pedazos (la cara se apaga y se prende)
    {"start": at(7), **closeup("hR", 0.34, -8), "zoom": 12, "pan": [8, 0], "out": "cut",
     "actions": [act(0.5, "hR", face="dormido"), act(0.9, "hR", face="ojeras", hop=0.05), act(1.4, "hR", face="dormido", pose={"head": 14}),
                 act(1.8, "hR", face="ojeras", pose={"head": 0})]},
    # 2 aunque tengas los ojos bien abiertos (el reloj abre los ojos)
    {"start": at(14), **on(R + 6.2, 2.25, -3.0, 3.4, 6), "zoom": 14, "pan": [-10, 0], "out": "cut"},
    # 3 las primeras dieciséis horas, todo normal (calle de día)
    {"start": at(20), **on(D - 0.8, 1.3, -0.4, 7.0, -6), "pitch": 3, "zoom": 8, "pan": [12, 0], "frameY": 0.05,
     "actions": [act(0, "hD", face="happy", pose={"armR": -140}), act(0.1, "fD", face="happy")]},
    # 4 pero a las veinticuatro horas sin dormir
    {"start": at(26), **closeup("hD", 0.3, -10), "zoom": 12, "pan": [10, 0], "out": "cut",
     "actions": [act(0, "hD", face="ojeras", pose={"armR": 0, "head": 10})]},
    # 5 tu cuerpo funciona igual que si hubieras tomado alcohol (se tambalea)
    {"start": at(33), **on(D - 1.4, 1.2, 0.2, 4.6, 10), "zoom": 10, "pan": [-12, 0], "frameY": 0.05,
     "actions": [act(0, "hD", face="confused", pose={"body": 14, "armL": 40, "armR": -40}), act(0.9, "hD", pose={"body": -14}),
                 act(1.8, "hD", pose={"body": 12}), act(2.6, "hD", pose={"body": -8})]},
    # 6 más de lo que la ley permite para manejar (coche entre conos)
    {"start": at(42), **on(D + 3.4, 0.6, -1.2, 4.4, -12), "pitch": 6, "zoom": 12, "pan": [24, 0], "out": "cut"},
    # 7 después, tu cerebro se toma siestas sin pedirte permiso (charla con un amigo)
    {"start": at(51), **on(D - 0.8, 1.35, 0.1, 5.0, 4), "zoom": 8, "pan": [-10, 0], "frameY": 0.05,
     "actions": [act(0, "hD", face="ojeras", pose={"head": 0, "body": 0, "armL": 0, "armR": 0}),
                 act(0, "fD", face="happy", pose={"armL": 60}), act(0.8, "fD", pose={"armL": 20}), act(1.6, "fD", pose={"armL": 70})]},
    # 8 se apaga unos segundos, en plena conversación
    {"start": at(60), **closeup("hD", 0.3, -14), "zoom": 10, "pan": [8, 0], "out": "cut",
     "actions": [act(0, "hD", face="dormido", pose={"head": 18})]},
    # 9 y ni te enteras (despierta de golpe; el amigo extrañado)
    {"start": at(67), **on(D - 0.8, 1.35, 0.1, 4.6, -4), "zoom": 10, "pan": [10, 0], "frameY": 0.05,
     "actions": [act(0, "hD", face="nervous", pose={"head": 0}, hop=0.12), act(0, "fD", face="shocked", pose={"armL": 0})]},
    # 10 y ojo: esto ya se probó (el cartel de la feria)
    {"start": at(71), **on(G - 0.4, 1.5, -1.8, 3.6, 0), "zoom": 12, "pan": [0, 6], "out": "cut"},
    # 11 en 1964 un estudiante de diecisiete años, Randy Gardner (la feria con público)
    {"start": at(77), **on(G + 0.5, 1.4, -0.6, 10.5, 0), "pitch": 4, "zoom": 8, "pan": [-12, 0],
     "actions": [act(0, "rG", face="happy", pose={"armR": -150}), act(0.3, "g1", face="happy", hop=0.15),
                 act(0.5, "g4", face="happy", hop=0.15), act(1.2, "g3", face="happy")]},
    # 12 aguantó once días sin dormir para un proyecto de ciencias
    {"start": at(90), **closeup("rG", 0.32, 8), "zoom": 12, "pan": [-8, 0], "out": "cut",
     "actions": [act(0, "rG", face="happy", pose={"armR": -120, "armL": 120}), act(1.6, "rG", face="neutral", pose={"armR": 0, "armL": 0}, shake=0.4)]},
    # 13 al cuarto día vio una señal de tránsito (calle de noche)
    {"start": at(100), **on(N + 0.5, 1.4, -0.6, 6.4, -6), "pitch": 3, "zoom": 8, "pan": [12, 0],
     "actions": [act(0, "rN", face="neutral", pose={"head": 10})]},
    # 14 y creyó que era una persona (la señal abre los ojos)
    {"start": at(108), **on(N + 6.0, 1.55, -1.6, 2.8, 8), "zoom": 14, "pan": [-10, 0], "out": "cut"},
    # 15 (Randy la saluda)
    {"start": at(111), **closeup("rN", 0.32, -10), "zoom": 10, "pan": [8, 0], "out": "cut",
     "actions": [act(0, "rN", face="happy", pose={"armR": -160}), act(0.4, "rN", pose={"armR": -120}), act(0.8, "rN", pose={"armR": -160})]},
    # 16 se le olvidaba lo que acababa de decir
    {"start": at(114), **on(N - 0.5, 1.5, 0.3, 3.6, 14), "zoom": 10, "pan": [-10, 0], "frameY": 0.05,
     "actions": [act(0, "rN", face="neutral", pose={"armR": 0, "head": -14}), act(0.9, "rN", pose={"head": 14})]},
    # 17 y se enojaba por todo
    {"start": at(122), **closeup("rN", 0.3, 0), "zoom": 14, "pan": [0, 6], "out": "cut",
     "actions": [act(0, "rN", face="shocked", shake=1.4, pose={"armL": 150, "armR": -150, "head": 0})]},
    # 18 ¿cómo se recuperó? durmió catorce horas seguidas
    {"start": at(127), **on(Rb - 0.8, 1.4, -1.8, 6.4, -4), "pitch": 4, "zoom": 8, "pan": [10, 0],
     "actions": [act(0, "rB", face="neutral"), act(0.9, "rB", face="dormido", pose={"head": 16})]},
    # 19 y su cerebro volvió a la normalidad
    {"start": at(134), **closeup("rB", 0.32, 8), "zoom": 10, "pan": [-8, 0], "out": "cut",
     "actions": [act(0, "rB", face="happy", pose={"head": 0, "armL": 140, "armR": -140}, hop=0.12)]},
    # 20 pero en ratas, quedarse sin dormir fue mortal (laboratorio)
    {"start": at(141), **on(L - 0.2, 1.4, -0.8, 8.0, -6), "pitch": 3, "zoom": 8, "pan": [12, 0], "frameY": 0.05,
     "actions": [act(0, "sL", face="neutral"), act(1.0, "sL", face="shocked")]},
    # 21 entre once y treinta y dos días (la rata asustada)
    {"start": at(149), **on(L + 4.2, 1.75, -2.1, 3.2, 6), "zoom": 14, "pan": [-10, 0], "out": "cut"},
    # 22 por eso Guinness dejó de aceptar este récord (el trofeo enojado)
    {"start": at(156), **on(Rb + 4.6, 1.55, -2.6, 2.6, -8), "zoom": 12, "pan": [10, 0], "out": "cut"},
    # 23 es demasiado peligroso (prohibido)
    {"start": at(164), **on(Rb + 7.2, 2.05, -3.0, 2.8, 6), "zoom": 14, "pan": [0, 6], "out": "cut"},
    # 24 así que cuando apagas la luz (tu cuarto, ahora duermes)
    {"start": at(167), **WIDE0, "actions": [act(0, "hR", face="ojeras", pose={"armL": 0, "armR": 0}), act(0.9, "hR", face="dormido", pose={"head": 14})]},
    # 25 tu cerebro no está perdiendo el tiempo
    {"start": at(173), **closeup("hR", 0.34, 10), "zoom": 8, "pan": [-8, 0], "out": "cut",
     "actions": [act(0, "hR", face="dormido", pose={"head": 14})]},
    # 26 se está limpiando por dentro (cerebro con escoba)
    {"start": at(180), **on(L + 8.0, 2.18, -3.0, 3.3, -6), "zoom": 12, "pan": [12, 0], "out": "cut"},
    # 27 y once días sin hacerlo (el calendario tachado)
    {"start": at(185), **on(R - 4.5, 2.05, -3.0, 2.9, 6), "zoom": 14, "pan": [-8, 0], "out": "cut"},
    # 28 bastaron para ver cosas (la señal sonriente)
    {"start": at(190), **on(N - 6.5, 1.55, -1.6, 2.8, -8), "zoom": 14, "pan": [10, 0], "out": "cut"},
    # 29 que no existen -> vuelve al cuadro 0 (loop)
    {"start": at(194), **WIDE0, "actions": [act(0, "hR", face="ojeras", pose={"head": 0, "armL": 30, "armR": -30}, shake=0.5)]},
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
    "room": {"sun": {"azimuth": 50, "elevation": 45, "color": "#ffd9a8", "intensity": 2.2},
             "sky": {"top": "#2a2f7a", "horizon": "#6a5aa8"}, "fill": {"sky": "#b8a6ff", "ground": "#6a3b6e", "intensity": 1.4}, "exposure": 1.1},
    "night": {"sun": {"azimuth": -40, "elevation": 40, "color": "#a9bcff", "intensity": 1.8},
              "sky": {"top": "#1d2a6e", "horizon": "#6268b4"}, "fill": {"sky": "#7686ee", "ground": "#4c3f8c", "intensity": 1.6}, "exposure": 1.2},
}
MOOD_AT = {R: "room", D: "day", N: "night", G: "day", L: "day", Rb: "room"}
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
    "ground": {"texture": "textures/madera_cuarto.jpg", "repeat": [120, 120]},
    "backdrop": {"image": "bg/city_night.jpg", "blur": 3},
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
