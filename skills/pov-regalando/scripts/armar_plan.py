"""Arma plan.json a partir de las palabras (ElevenLabs) y los cortes del video.

Uso: python armar_plan.py video.mp4 words.json cortes.json colores.json plan.json

- words.json: {"words":[{"text","start","end"}...]} (formato de ElevenLabs Scribe)
- cortes.json: lista de tiempos de corte del video (detectados con ffmpeg scene)
- colores.json: {"default":"blanco","amarillo":[[i0,i1],...],"naranja":[[i0,i1]]}
  rangos de índices de palabra (incluidos) que van en otro color
Reglas de la ficha:
  * se quitan las pausas >= GAP s entre dos palabras del mismo plano (corte de salto)
  * frases de 1 a 4 palabras; se corta en . , ? ! y en cambios de color o pausas > 0,25 s
  * se borran "." y "," al final de la frase; se dejan "?" y "!"
"""
import json, subprocess, sys

GAP, PAD = 0.18, 0.05
MAXSHOT = 2.3
MAXW = 4


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout)


def main(video, words_p, cuts_p, colors_p, out):
    W = [w for w in json.load(open(words_p))["words"] if w.get("type", "word") == "word"]
    cuts = json.load(open(cuts_p))
    colors = json.load(open(colors_p))
    total = dur(video)
    shot = lambda t: sum(1 for c in cuts if c <= t)

    # 1. trozos que se quedan: todo menos las pausas dentro de un mismo plano
    holes = []
    for a, b in zip(W, W[1:]):
        g0, g1 = a["end"] + PAD, b["start"] - PAD
        if b["start"] - a["end"] >= GAP and shot(a["end"]) == shot(b["start"]) and g1 > g0:
            holes.append((g0, g1))
    # 1b. planos de más de MAXSHOT s: se parten en la pausa entre palabras más cercana a la mitad
    #     y el trozo siguiente entra un 10 % más cerca (salto medido en la referencia: x1,09–1,21)
    bounds = [0.0] + list(cuts) + [total]
    zooms = []
    for s0, s1 in zip(bounds, bounds[1:]):
        pieces = [(s0, s1)]
        changed = True
        while changed:
            changed = False
            for k, (p0, p1) in enumerate(pieces):
                if p1 - p0 <= MAXSHOT:
                    continue
                gaps = [((a["end"] + b["start"]) / 2, a["end"], b["start"]) for a, b in zip(W, W[1:])
                        if p0 + 0.4 < a["end"] and b["start"] < p1 - 0.4]
                if not gaps:
                    continue
                mid, g0, g1 = min(gaps, key=lambda g: abs(g[0] - (p0 + p1) / 2))
                holes.append((min(g0 + 0.01, mid), max(g1 - 0.01, mid + 0.001)))
                pieces[k:k + 1] = [(p0, mid), (mid, p1)]
                changed = True
                break
        for k, (p0, p1) in enumerate(pieces):
            if k % 2 == 1:
                zooms.append([round(p0, 3), round(p1, 3), 1.1])
    holes.sort()
    keep, t = [], 0.0
    for h0, h1 in holes:
        if h0 > t:
            keep.append([round(t, 3), round(h0, 3)])
        t = max(t, h1)
    keep.append([round(t, 3), round(total, 3)])

    # 2. color por palabra
    col = [colors.get("default", "blanco")] * len(W)
    for name in ("amarillo", "naranja", "blanco"):
        for i0, i1 in colors.get(name, []) if name != colors.get("default") else []:
            for i in range(i0, i1 + 1):
                col[i] = name

    # 3. frases de 1 a 4 palabras
    groups, cur = [], []
    for i, w in enumerate(W):
        if cur:
            prev = W[cur[-1]]
            if (len(cur) >= MAXW or col[i] != col[cur[-1]] or w["start"] - prev["end"] > 0.25
                    or (prev["text"][-1] in ".,?!" and prev["text"] not in ("Mr.", "Mrs.", "Dr.", "Sr.", "Sra."))):
                groups.append(cur); cur = []
        cur.append(i)
    if cur:
        groups.append(cur)
    # partir las frases que no caben en el 71 % del ancho a 72 px
    from PIL import ImageFont
    import os
    fnt = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fuentes", "Montserrat[wght].ttf"), 72)
    fnt.set_variation_by_name("SemiBold")
    width = lambda g: fnt.getlength(" ".join(W[i]["text"] for i in g).rstrip(".,"))
    fit = []
    for g in groups:
        stack = [g]
        while stack:
            h = stack.pop(0)
            if width(h) <= 0.71 * 1080 - 10 or len(h) == 1:
                fit.append(h)
            else:
                m = (len(h) + 1) // 2
                stack[:0] = [h[:m], h[m:]]
    groups = fit
    caps = []
    for g in groups:
        text = " ".join(W[i]["text"] for i in g)
        text = text.rstrip(".,") if not text.endswith("..") else text
        caps.append({"t0": W[g[0]]["start"], "t1": W[g[-1]]["end"], "text": text, "color": col[g[0]], "idx": g})
    for a, b in zip(caps, caps[1:]):           # se queda hasta la siguiente frase (máx. +0,35 s)
        a["t1"] = round(min(b["t0"], a["t1"] + 0.35), 3)
    caps[-1]["t1"] = round(min(total, caps[-1]["t1"] + 0.35), 3)
    for k, c in enumerate(caps):                 # mínimo 0,3 s sin pisar la siguiente frase
        if c["t1"] - c["t0"] < 0.3:
            nxt = caps[k + 1]["t0"] if k + 1 < len(caps) else total
            c["t1"] = round(min(c["t0"] + 0.3, nxt), 3)

    plan = {"src": video.split("/")[-1], "keep": keep, "zoom": zooms, "captions": caps, "cta": True, "cta_text": "SUBSCRIBE",
            "music": None, "lufs": -13}
    json.dump(plan, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"{len(keep)} trozos, quitados {sum(h1 - h0 for h0, h1 in holes):.2f} s; {len(caps)} frases")
    for c in caps:
        print(f"  {c['t0']:6.2f}-{c['t1']:6.2f} {c['color']:8s} {c['text']}")


if __name__ == "__main__":
    main(*sys.argv[1:6])
