"""Caras para que un muñeco HABLE y MUEVA LOS OJOS (lip sync por cambio de cara).

Crea, a partir de la cabeza del muñeco (head.png), 12 caras:
  t<boca><ojos>.png   boca: 0 cerrada, 1 media, 2 abierta
                      ojos: c centro, l izquierda, r derecha, b parpadeo
y las registra en rig.json (faces). El escenario no hace "pop" con las caras t??.

Uso:  PY caras_habla.py canal/puppets/hero [config.json]
config (opcional, píxeles de head.png): {"mouth":[x,y], "erase":[x0,y0,x1,y1],
  "eyes":[[x,y],[x,y]], "eye_r":16, "skin":[r,g,b], "mw":40}
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw

HERO = {"mouth": [285, 377], "erase": [262, 364, 310, 384],
        "eyes": [[197, 287], [352, 287]], "eye_r": 16, "eye_clear": 23,
        "skin": [246, 244, 229], "mw": 50}

def build(pdir, cfg):
    pdir = Path(pdir); rig = json.loads((pdir / "rig.json").read_text())
    L = rig["layers"]["head"]
    base = Image.open(pdir / L["file"]).convert("RGBA")
    S = 4  # supersample para bordes suaves
    out = pdir / "faces"; out.mkdir(exist_ok=True)
    skin = tuple(cfg["skin"]) + (255,)
    mx, my = cfg["mouth"]; mw = cfg["mw"]
    for m in range(3):
        for e in "clrb":
            big = base.resize((base.width * S, base.height * S), Image.LANCZOS)
            d = ImageDraw.Draw(big)
            s = lambda *v: [x * S for x in v]
            # ojos
            for ex, ey in cfg["eyes"]:
                c = cfg["eye_clear"]
                d.ellipse(s(ex - c, ey - c, ex + c, ey + c - 2), fill=skin)
                r = cfg["eye_r"]
                if e == "b":
                    d.arc(s(ex - r, ey - r * 0.6, ex + r, ey + r * 0.9), 15, 165, fill=(0, 0, 0, 255), width=5 * S)
                else:
                    dx = {"c": 0, "l": -7, "r": 7}[e]
                    d.ellipse(s(ex + dx - r, ey - r, ex + dx + r, ey + r), fill=(0, 0, 0, 255))
                    d.ellipse(s(ex + dx - r * 0.55 + 4, ey - r * 0.6, ex + dx - r * 0.55 + 10, ey - r * 0.6 + 6), fill=(255, 255, 255, 255))
            # boca
            if m > 0:
                x0, y0, x1, y1 = cfg["erase"]; d.rectangle(s(x0, y0, x1, y1), fill=skin)
                w = mw * (0.75 if m == 1 else 1.0); h = 17 if m == 1 else 34
                box = s(mx - w / 2, my - h / 2 + 2, mx + w / 2, my + h / 2 + 2)
                d.ellipse(box, fill=(60, 20, 25, 255), outline=(0, 0, 0, 255), width=4 * S)
                if m == 2:  # lengua
                    d.chord(s(mx - w * 0.32, my + 2, mx + w * 0.32, my + h / 2 + 1), 0, 180, fill=(230, 110, 120, 255))
            img = big.resize(base.size, Image.LANCZOS)
            name = f"t{m}{e}"; img.save(out / f"{name}.png")
            rig.setdefault("faces", {})[name] = {
                "file": f"faces/{name}.png", "size": list(base.size),
                "pivot": [L["pivot"][0] - L["box"][0], L["pivot"][1] - L["box"][1]],
                "center": [rig["head"]["center"][0] - L["box"][0], rig["head"]["center"][1] - L["box"][1]],
                "diameter": rig["head"]["diameter"]}
    (pdir / "rig.json").write_text(json.dumps(rig, indent=1))
    print("ok:", out)

if __name__ == "__main__":
    cfg = dict(HERO)
    if len(sys.argv) > 2: cfg.update(json.loads(Path(sys.argv[2]).read_text()))
    build(sys.argv[1], cfg)
