"""Escena del short de regalos, estilo "escenarios detallados" (prueba, 12 dic 2026).

Cada lugar es una ilustración grande (Higgsfield) puesta como decorado detrás de los muñecos,
con el piso 3D del mismo color. Los planos se atan a las frases de la voz (voice/words_raw.json).
Sin voz todavía, usa tiempos estimados (para revisar fotos fijas).

    PY build.py            -> canal/regalos.json
"""
import json, os, re, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
N = "regalos"
C = N + "/cards/"
SETW = 16.0

# lugar: (x, imagen, color del piso)
SETS = {"calle": (0, "set_calle.jpg"), "tienda": (80, "set_tienda.jpg"), "sala": (160, "set_sala.jpg"), "parque": (-80, "set_parque.jpg")}

CHARS = [  # id, muñeco, lugar, dx, dz, alto, cara, flip
    ("santa", "santa", "calle", -1.2, 0.4, 1.8, "t0c", False),
    ("santa_s", "santa", "sala", -2.6, 0.6, 1.8, "t0c", False),
    ("luis_t", "x_randy", "tienda", 0.4, 0.3, 1.75, "happy", False),
    ("luis_s", "x_randy", "sala", 0.3, 0.3, 1.75, "neutral", False),
    ("hijo_s", "x_randy", "sala", 1.6, 0.5, 1.05, "happy", True),
    ("luis_p", "x_randy", "parque", -0.6, 0.3, 1.75, "happy", False),
    ("hijo_p", "x_randy", "parque", 0.7, 0.4, 1.05, "happy", True),
]

PROPS = [  # imagen, lugar, dx, y, dz, alto
    ("tarjeta.png", "tienda", 1.5, 0.95, 0.2, 0.32),
    ("l_3000.png", "tienda", -1.9, 1.3, -0.3, 0.9),
    ("b_poquito.png", "tienda", 1.75, 1.95, 0.25, 0.75),
    ("cal_enero.png", "sala", -1.0, 1.3, -1.4, 0.75),
    ("cal_junio.png", "sala", -0.2, 1.3, -1.4, 0.75),
    ("cal_dic.png", "sala", 0.6, 1.3, -1.4, 0.75),
    ("l_interes.png", "tienda", 1.5, 1.2, 0.18, 0.42),
    ("l_pagado.png", "sala", 2.6, 1.15, -0.2, 0.75),
    ("l_debe.png", "sala", 2.6, 1.15, -0.25, 0.75),
    ("b_cuanto.png", "sala", 1.45, 1.95, 0.3, 0.75),
    ("b_parque.png", "parque", 1.65, 1.35, 0.4, 0.7),
    ("l_gratis.png", "parque", -2.2, 1.1, 0.0, 0.8),
]

def X(loc): return SETS[loc][0]

# Un plano por frase. tipos: wide(lugar, dx, dist) · face(quien) · obj(lugar, dx, y, dist)
BEATS = [
    ("wide", "calle", -0.4, 6.0, [(0, "santa", {"to": [-0.2, 0, 0.4], "walk": True, "over": 2.6})]),       # ¿Qué pasaría si…?
    ("wide", "tienda", 0.0, 5.2, [(0, "luis_t", {"hop": 0.12, "pose": {"armR": -120}})]),                   # Luis lo hizo.
    ("obj", "tienda", -1.9, 1.0, 3.2, []),                                                                   # $3.000 en regalos
    ("face2", "luis_t", 0.55, 2.6, [(0, "luis_t", {"face": "happy", "pose": {"armR": -70}})]),               # "lo pago de a poquito"
    ("face", "santa", [(0, "santa", {"pose": {"armR": -60}})]),                                              # Quédate hasta el final
    ("obj", "sala", -1.0, 1.4, 2.6, []),                                                                     # Enero / febrero
    ("obj", "tienda", 1.5, 1.15, 2.0, []),                                                                   # 4 % de interés
    ("face", "luis_s", [(0, "luis_s", {"face": "shocked", "shake": 0.4})]),                                  # se lo come el interés
    ("obj", "sala", -0.2, 1.4, 2.4, []),                                                                     # Llega junio
    ("obj", "sala", 1.6, 1.2, 3.6, [(0, "luis_s", {"face": "neutral"})]),                                    # pagó 882
    ("obj", "sala", 1.6, 1.2, 3.6, [(0, "luis_s", {"face": "shocked", "shake": 0.4})]),                      # debe 2.820
    ("wide", "sala", -1.2, 6.0, [(0, "santa_s", {"to": [-1.4, 0, 0.6], "walk": True, "over": 1.6})]),       # bajó solo 180
    ("obj", "sala", 0.6, 1.4, 2.4, []),                                                                      # diciembre
    ("face2", "luis_s", 0.55, 2.8, [(0, "luis_s", {"face": "shocked"})]),                                     # debe 2.640
    ("wide", "tienda", 0.2, 5.6, [(0, "luis_t", {"face": "shocked", "shake": 0.5})]),                         # nueva Navidad debiendo
    ("face", "santa", [(0, "santa", {"hop": 0.1})]),                                                          # ¿La sorpresa?
    ("wide", "sala", 0.9, 4.2, [(0, "hijo_s", {"hop": 0.1})]),                                                # le preguntaron al hijo
    ("face", "hijo_s", [(0, "hijo_s", {"face": "neutral", "pose": {"head": 12}})]),                           # no dijo la consola
    ("wide", "parque", 0.4, 5.0, [(0, "hijo_p", {"hop": 0.2}), (0.6, "luis_p", {"hop": 0.15})]),             # el día en el parque
    ("wide", "parque", -0.6, 6.2, [(0, "luis_p", {"to": [0.0, 0, 0.3], "walk": True, "over": 1.4})]),        # no costó nada
    ("wide", "calle", -0.2, 5.0, [(0, "santa", {"pose": {"armR": -150}, "hop": 0.1})]),                      # ¿efectivo o tarjeta?
]

def phrases(W):
    ph, cur = [], []
    for i, w in enumerate(W):
        cur.append(i)
        if re.search(r"[,.:?!…\"”]$", w["w"]) and re.search(r"[.?!…\"”]", w["w"]) or w["w"].endswith(":"):
            ph.append(cur); cur = []
    if cur: ph.append(cur)
    return ph

def main():
    wp = os.path.join(HERE, "voice", "words_raw.json")
    if os.path.exists(wp):
        W = json.load(open(wp, encoding="utf-8"))
        PH = phrases(W)
        starts = [max(0.0, W[p[0]]["s"] - 0.08) if k else 0.0 for k, p in enumerate(PH)]
        end = round(W[-1]["e"] + 2.0, 2)
    else:
        starts = [k * 3.0 for k in range(len(BEATS))]; end = len(BEATS) * 3.0; PH = BEATS
    assert len(PH) == len(BEATS), f"{len(BEATS)} planos para {len(PH)} frases"
    props, chars, shots = [], [], []
    for loc, (x, img) in SETS.items():
        im = Image.open(os.path.join(CANAL, N, img)).convert("RGB"); w, h = im.size
        H = SETW * h / w
        floor = im.getpixel((w // 2, h - 8))
        props.append({"type": "plane", "image": C.replace("cards/", "") + img, "pos": [x, -H / 3, -2.6], "size": [SETW, H], "rotY": 0})
        props.append({"type": "box", "pos": [x, 0, 0], "size": [SETW + 2, 0.04, 6], "color": "#%02x%02x%02x" % floor})
    for img, loc, dx, y, dz, hh in PROPS:
        w, h = Image.open(os.path.join(CANAL, N, "cards", img)).size
        props.append({"type": "plane", "image": C + img, "pos": [X(loc) + dx, y - hh / 2, dz], "size": [hh * w / h, hh], "rotY": 0})
    for cid, pup, loc, dx, dz, hh, face, fl in CHARS:
        c = {"id": cid, "puppet": "puppets/" + pup, "pos": [X(loc) + dx, 0, dz], "height": hh, "face": face}
        if fl: c["flip"] = True
        chars.append(c)
    sgn = 1
    for k, (b, t) in enumerate(zip(BEATS, starts)):
        sgn = -sgn; kind = b[0]
        if kind == "wide":
            s = {"anchor": [X(b[1]) + b[2], 1.15, 0], "distance": b[3], "yaw": 5 * sgn, "pitch": 3, "zoom": 6, "pan": [6 * sgn, 0], "frameY": 0.0}
        elif kind == "face":
            s = {"target": b[1], "headWidth": 0.30, "yaw": 9 * sgn, "zoom": 10, "pan": [-6 * sgn, 0]}
        elif kind == "face2":   # personaje + su globo/etiqueta al lado
            c0 = next(c for c in chars if c["id"] == b[1])["pos"]
            s = {"anchor": [c0[0] + b[2], 1.55, c0[2]], "distance": b[3], "yaw": 5 * sgn, "pitch": 2, "zoom": 8, "pan": [-5 * sgn, 0], "frameY": 0.0}
        elif kind == "obj":
            s = {"anchor": [X(b[1]) + b[2], b[3], 0], "distance": b[4], "yaw": 4 * sgn, "pitch": 2, "zoom": 8, "pan": [0, 5], "frameY": 0.0}
        acts = b[-1]
        s["start"] = round(t, 2)
        s["actions"] = [dict(at=a[0], who=a[1], **a[2]) for a in acts]
        for a in s["actions"]:
            if "to" in a:
                c0 = next(c for c in chars if c["id"] == a["who"])
                a["to"] = [X(next(ch[2] for ch in CHARS if ch[0] == a["who"])) + a["to"][0], a["to"][1], a["to"][2]]
        shots.append(s)
    loc = lambda s: round((s["anchor"][0] if "anchor" in s else next(c for c in chars if c["id"] == s["target"])["pos"][0]) / 80)
    for a, b in zip(shots, shots[1:]):
        a["out"] = "cut" if loc(a) == loc(b) else "dissolve"
        if a["out"] == "dissolve": a["outDur"] = 0.3
    sc = {"fps": 30, "audio": {"voice": N + "/audio/voice.mp3"}, "captions": False,
          "moods": {"dia": {"sun": {"azimuth": 25, "elevation": 55, "color": "#fff4e0", "intensity": 2.2},
                            "sky": {"top": "#5aa0ff", "horizon": "#ffe2b0"}, "fill": {"sky": "#dfe8ff", "ground": "#8a6a4a", "intensity": 1.5}, "exposure": 1.0}},
          "lighting": [{"t": 0, "mood": "dia", "fade": 0.2}],
          "ground": {"texture": "textures/plaster.jpg", "repeat": [120, 120]},
          "backdrop": {"image": "bg/town.jpg", "blur": 3}, "ink": {"set": 4},
          "characters": chars, "props": props, "shots": shots, "end": end}
    if os.path.exists(wp):
        sc["words"] = N + "/audio/words.json"
    json.dump(sc, open(os.path.join(CANAL, N + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(shots), "planos,", end, "s")

if __name__ == "__main__":
    main()
