"""Baja los clips de Higgsfield listados en clips.json a clips/<n>.mp4 (necesita d8j0ntlcm91z4.cloudfront.net permitido)."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(H, "clips"), exist_ok=True)
for n, url in json.load(open(os.path.join(H, "clips.json"))).items():
    f = os.path.join(H, "clips", f"{n}.mp4")
    if not os.path.exists(f) or os.path.getsize(f) < 10000:
        r = subprocess.run(["curl", "-sSfL", "-o", f, url])
        print(n, "ok" if r.returncode == 0 else "FALLO")
