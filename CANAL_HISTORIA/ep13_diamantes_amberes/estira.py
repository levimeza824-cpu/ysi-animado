"""Alarga con cuadros nuevos (flujo óptico) los clips más cortos que su plano, para que el motor no repita cuadros. Deja el anterior en vid/crudo/par/"""
import json, os, subprocess, sys
sys.path.insert(0, "."); from plan import S; from concurrent.futures import ThreadPoolExecutor as P
T = json.load(open("times.json")); B = {i: b-a+.40 for (i, a), (_, b) in zip(T, T[1:])}
def f(s):
    v = s[2][1] if isinstance(s[2], tuple) else f"vid/{s[0]}.mp4"
    o = "vid/crudo/par/"+os.path.basename(v)
    if not os.path.exists(o): subprocess.run(["cp", v, o])
    L = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", o]))
    if L >= B[s[0]]: return
    k = L/(B[s[0]]+.05); subprocess.run([sys.executable, "../../CANAL_BIBLIA/_motor/serie/suaviza.py", o, v, f"{k:.4f}"], check=True, stdout=subprocess.DEVNULL); return s[0], round(k, 2)
print([x for x in P(4).map(f, S) if x])
