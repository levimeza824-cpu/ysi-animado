"""Planos sin boca: vid/<n>_orig.mp4 (y recuerdos de otros capítulos) -> vid/<n>.mp4, desde el mejor segundo, parejos y con 0,34 s de adelanto."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__))); T = json.load(open("times.json")); D = {str(a[0]): b[1]-a[1] for a, b in zip(T, T[1:])}
o = lambda n: f"vid/{n}_orig.mp4"
C = {"4": (o(4), 0), "11": (o(11), .9), "14": (o(14), 2.6), "15": (o(15), 1.5), "21": (o(21), 1.0), "27": (o(27), 0.15), "28": (o(28), .45), "32": (o(32), .6), "39": (o(39), 1.2), "42": (o(42), 0), "44": (o(44), .9), "49": (o(49), 0), "53": (o(53), .3), "54": (o(54), .4),
 "2>t2": (o(14), .2), "1>1a": ("vid/1.mp4", 0), "3>1b": ("vid/1.mp4", 2.09), "23>t23": ("../cena-anim/vid/56.mp4", 1.0), "37>t37": ("../cena-anim/vid/58.mp4", 0), "56>t56": ("../cena-anim/vid/59.mp4", 0),
 "57>t57": ("../tumba-anim/vid/55.mp4", 1.6), "58>t58": ("../tumba-anim/vid/65.mp4", 1.0), "59>t59": ("../tumba-anim/vid/77.mp4", 1.6)}
def f(k):
    s, a = C[k]; p, _, q = k.partition(">"); q = q or p; d = D[p]+.44+.09; t = f"rev/.{q}.mp4"
    if s == "vid/1.mp4": t = f"vid/{q}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", s, "-t", str(round(d, 3)), "-an", "-r", "24", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", t], check=True)
    return q+" "+(subprocess.check_output([sys.executable, "../_motor/serie/empareja.py", t, f"vid/{q}.mp4"], text=True).strip() if t[0] == "r" else "ok")
with ThreadPoolExecutor(4) as P:
    for r in P.map(f, sys.argv[1:] or C): print(r)
