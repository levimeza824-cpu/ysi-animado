"""Crea los planos que usan un tramo de otro clip (otro encuadre, espejo y ritmo). Correr después de empareja y antes de estira."""
import subprocess, json, sys, os
from concurrent.futures import ThreadPoolExecutor as P
T = json.load(open("times.json")); D = {i: b-a+.45 for (i, a), (_, b) in zip(T, T[1:])}
# archivo: (plano, origen, inicio, segundos, espejo, zoom, cx, cy)
B = {"28b": (7,28,2.5,1.45,1,1.1,.5,.5), "4b": (11,4,1.6,2.35,0,1.55,.75,.4), "17b": (30,17,1.5,2.45,1,1.2,.5,.45), "33b": (35,33,1.6,1.6,1,1.15,.5,.4), "8c": (39,8,0,2.7,1,1,.5,.5),
     "18b": (41,18,1,2.95,1,1.3,.45,.6), "8b": (43,8,1.1,2.85,0,1.35,.6,.45), "10b": (44,10,1.9,2.05,0,1.7,.5,1), "2b": (45,2,0,2.1,1,1.15,.2,.4), "40b": (46,40,1.5,2.45,1,1.25,.4,.8),
     "38b": (48,38,1.4,2.55,1,1.35,.5,.45), "22b": (50,22,.6,2,1,1.2,.5,.4), "6b": (57,6,1.7,2.25,1,1,.5,.5), "6c": (51,6,0,1.9,1,1.2,.4,.5), "9b": (52,9,1.8,2.15,1,1.2,.5,.5),
     "1b": (53,1,0,3.2,1,1.2,.5,.35), "23b": (54,23,1.3,2.65,1,1.25,.5,.4), "24b": (55,24,1.7,2.25,1,1.1,.6,.4), "29b": (56,29,2.2,1.75,0,1.05,.5,.5), "28c": (36,28,1.3,2.6,1,1.15,.5,.5),
     "34": (34,"crudo/34p",0,1.86,0,1,.5,.5), "34b": (58,"crudo/34p",1.96,1.6,0,1,.5,.5), "13": (13,"crudo/13p",0,2.25,0,1,.5,.5), "33": (33,"crudo/33p",0,2.2,0,1,.5,.5), "22": (22,"crudo/22p",.55,2.6,0,1,.5,.5)}
SOLO = sys.argv[1:]
for n in ("13", "33", "22", "34"):
    if not os.path.exists(f"vid/crudo/{n}p.mp4"): subprocess.run(["cp", f"vid/{n}.mp4", f"vid/crudo/{n}p.mp4"])
def f(k):
    p, o, a, d, e, z, x, y = B[k]; o = f"crudo/{o}p" if str(o) in ("13", "33", "22", "34") else o; t = f"/tmp/tz_{k}.mp4"
    subprocess.run([sys.executable, "../../CANAL_BIBLIA/_motor/serie/suaviza.py", f"vid/{o}.mp4", t, f"{d/D[p]:.4f}", str(a), str(d)], check=True, stdout=subprocess.DEVNULL)
    v = f"crop=iw/{z}:ih/{z}:(iw-iw/{z})*{x}:(ih-ih/{z})*{y},scale=720:1280:flags=lanczos"+(",hflip" if e else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t, "-vf", v, "-an", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", f"vid/{k}.mp4"], check=True); os.remove(t); return k
print(list(P(4).map(f, SOLO or B)))
