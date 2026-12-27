"""Crea los planos que usan un tramo de otro clip (otro encuadre, espejo y ritmo). Correr después de empareja y antes de estira."""
import subprocess, json, sys, os
from concurrent.futures import ThreadPoolExecutor as P
T = json.load(open("times.json")); D = {i: b-a+.45 for (i, a), (_, b) in zip(T, T[1:])}
# archivo: (plano, origen, inicio, segundos, espejo, zoom, cx, cy)
B = {"48c": (2,48,1.9,2.1,0,1.1,.5,.45), "6b": (7,6,2.2,1.8,0,1.15,.6,.5), "12b": (13,12,2.1,1.9,0,1.45,.75,.3), "16b": (17,16,2.4,1.6,1,1.2,.5,.4), "8b": (18,8,.9,2.1,1,1.15,.5,.5),
     "10b": (71,10,0,1.7,1,1.25,.4,.3), "19b": (22,19,1.9,2.1,1,1.35,.4,.45), "5b": (29,5,1.4,2.6,1,1.05,.5,.5), "4b": (30,4,1.3,2.0,1,1.15,.5,.6), "8c": (31,8,2.35,1.65,0,1.1,.5,.4),
     "28b": (35,28,2.2,1.8,1,1.1,.5,.5), "40b": (72,40,2.3,1.7,1,1.5,.5,.9), "12c": (50,12,2.3,1.7,1,1.25,.7,.4), "53b": (54,53,1.9,2.1,1,1.2,.35,.55), "5c": (57,5,.1,2.7,0,1.4,.6,.6),
     "47b": (58,47,2.2,1.8,1,1.15,.5,.6), "6c": (59,6,.2,1.8,1,1.1,.5,.5), "61b": (73,61,1.8,2.2,0,1.12,.6,.4), "6d": (62,6,2.3,1.7,1,1.35,.65,.3), "56b": (64,"56p",.85,.9,1,1.7,.6,.85),
     "15b": (67,15,.9,2.3,1,1.2,.5,.6), "48b": (68,48,0,1.95,1,1.15,.5,.6), "9b": (69,9,1.5,2.5,1,1.15,.5,.5), "1b": (70,1,1.4,2.6,1,1.1,.5,.6),
     "26": (26,"26p",0,3.45,0,1,.5,.5), "56": (56,"56p",0,2.15,0,1,.5,.5), "60": (60,"60p",1.3,2.7,0,1,.5,.5)}
SOLO = sys.argv[1:]
os.makedirs("vid/crudo/par", exist_ok=True)
for n in ("26", "56", "60"):
    if not os.path.exists(f"vid/crudo/{n}p.mp4"): subprocess.run(["cp", f"vid/{n}.mp4", f"vid/crudo/{n}p.mp4"])
def f(k):
    p, o, a, d, e, z, x, y = B[k]; o = f"crudo/{o}" if str(o).endswith("p") else o; t = f"/tmp/tz_{k}.mp4"
    subprocess.run([sys.executable, "../../CANAL_BIBLIA/_motor/serie/suaviza.py", f"vid/{o}.mp4", t, f"{d/D[p]:.4f}", str(a), str(d)], check=True, stdout=subprocess.DEVNULL)
    v = f"crop=iw/{z}:ih/{z}:(iw-iw/{z})*{x}:(ih-ih/{z})*{y},scale=720:1280:flags=lanczos"+(",hflip" if e else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t, "-vf", v, "-an", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", f"vid/{k}.mp4"], check=True); os.remove(t); return k
print(list(P(4).map(f, SOLO or B)))
