"""Baja resultados de Higgsfield sin copiar enlaces. uso: baja.py <jobs.json {id: job_id}> <carpeta> <png|mp4> <HHMMSS envío UTC> [segundos hacia adelante=40]
El nombre lleva la hora de creación del pedido; prueba las horas cercanas hasta encontrarlo."""
import json, sys, os, datetime as dt, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
J = json.load(open(sys.argv[1])); D, X, T = sys.argv[2:5]; N = int(sys.argv[5]) if len(sys.argv) > 5 else 40
B = "https://d8j0ntlcm91z4.cloudfront.net/user_3MhEZWjRE9CLDzIA9JcoAFEQQmE/hf_"; day = dt.datetime.utcnow().date()
t0 = dt.datetime.combine(day, dt.time(int(T[:2]), int(T[2:4]), int(T[4:])))
def one(kv):
    i, j = kv; f = f"{D}/{i}.{X}"; m = f"{D}/.{i}.job"
    if os.path.exists(f) and os.path.exists(m) and open(m).read() == j: return i, True
    for s in range(-3, N):
        u = B+(t0+dt.timedelta(seconds=s)).strftime("%Y%m%d_%H%M%S")+f"_{j}.{X}"
        try: b = urllib.request.urlopen(u, timeout=30).read(); open(f, "wb").write(b); open(m, "w").write(j); return i, True
        except urllib.error.HTTPError: pass
        except Exception as e: err = e
    return i, False
with ThreadPoolExecutor(16) as p: R = list(p.map(one, J.items()))
print("listos", sum(o for _, o in R), "de", len(R), "faltan", [i for i, o in R if not o])
