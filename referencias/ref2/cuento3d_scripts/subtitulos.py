"""cuento-3d: subtítulos de la ficha (1-3 palabras, Montserrat Black, blanco, contorno y sombra negros, y=1350, sin animación).
Uso: subtitulos.py words.json salida.ass [tamaño=105]
words.json: lista [{"w","s","e"}] o {"words":[...]} (formato del escenario)."""
import json, re, sys, os
sys.path.insert(0, "/home/user/YSiAnimado/ESPANOL/_dinero")
src, dst = sys.argv[1], sys.argv[2]
SIZE = int(sys.argv[3]) if len(sys.argv) > 3 else 105
W = json.load(open(src)); W = W.get("words", W) if isinstance(W, dict) else W
W = [{"w": x["w"], "s": x.get("s", x.get("t0")), "e": x.get("e", x.get("t1"))} for x in W]
try:
    from kit import sub_tokens          # números en cifras (canal de finanzas)
    T = sub_tokens(W)
except Exception:
    T = W
WEAK = set("y e o u de del a al en la el los las lo que por un una con su tu mi se te no para es son le les me nos ni".split())
bare = lambda w: re.sub(r"[^\wáéíóúñü]", "", w.lower())
ends = lambda w: bool(re.search(r"[.,;:?!…\"»]$", w))
blocks, cur = [], []
for i, t in enumerate(T):
    cur.append(t)
    dur = cur[-1]["e"] - cur[0]["s"]
    nxt = T[i + 1] if i + 1 < len(T) else None
    join = (nxt is not None and len(cur) < 3 and not ends(t["w"]) and nxt["s"] - t["e"] < 0.15
            and bare(t["w"]) in WEAK and (len(cur) == 1 or (all(bare(x["w"]) in WEAK for x in cur) and dur < 0.25)))
    if not join:
        blocks.append(cur); cur = []
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C3D,Montserrat Black,{SIZE},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,6,6,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out = [head]
for k, b in enumerate(blocks):
    s = b[0]["s"]; e = b[-1]["e"]
    nx = blocks[k + 1][0]["s"] if k + 1 < len(blocks) else e + 0.4
    e = nx if nx - e < 0.35 else e + 0.15          # ficha: el bloque se queda hasta el siguiente (pausas ≤0,16 s)
    txt = " ".join(x["w"] for x in b).replace("“", '"').replace("”", '"')
    out.append(f"Dialogue: 0,{ts(s)},{ts(e)},C3D,,0,0,0,,{{\\an5\\pos(540,1350)}}{txt}\n")
open(dst, "w").write("".join(out))
from collections import Counter
c = Counter(len(b) for b in blocks); d = sorted(b[-1]["e"] - b[0]["s"] for b in blocks)
print(len(blocks), "bloques", dict(c), "mediana", round(d[len(d)//2], 2), "s")
