"""Baja lo generado en ElevenLabs. uso: trae11.py session_id=archivo …"""
import sys, urllib.request, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from once import gens
G = gens()
for a in sys.argv[1:]:
    s, f = a.split("=", 1); g = G.get(s, {})
    if g.get("status") != "completed" or not g.get("url"): print("FALTA", f, g.get("status")); continue
    open(f, "wb").write(urllib.request.urlopen(g["url"]).read()); print(f, g.get("cred"))
