# Busca la URL de resultados de Higgsfield probando la hora (HHMMSS) en una ventana. Uso: findjobs.py <carpeta> img|vid AAAAMMDD HHMMSS_ini HHMMSS_fin id...
import json, os, sys, subprocess, concurrent.futures as cf
d, kind, day, a, b = sys.argv[1:6]; ids = sys.argv[6:]
J = json.load(open(os.path.join(d, "img_jobs.json" if kind == "img" else "clip_jobs.json")))
ext = "png" if kind == "img" else "mp4"
def secs(h): return int(h[:2]) * 3600 + int(h[2:4]) * 60 + int(h[4:])
def hh(s): return f"{s//3600:02d}{s%3600//60:02d}{s%60:02d}"
B = "https://d8j0ntlcm91z4.cloudfront.net/user_3MhEZWjRE9CLDzIA9JcoAFEQQmE/hf_"
def find(i):
    for s in range(secs(a), secs(b) + 1):
        u = f"{B}{day}_{hh(s)}_{J[i]}.{ext}"
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-I", u], capture_output=True, text=True).stdout
        if r == "200":
            subprocess.run(["curl", "-sS", "-o", os.path.join(d, kind, f"{i}.{ext}"), u]); return i, hh(s)
    return i, None
with cf.ThreadPoolExecutor(48) as ex:
    for i, t in ex.map(find, ids): print(i, t)
