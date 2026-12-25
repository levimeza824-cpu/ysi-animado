"""Sube a Blotato los videos cuyo enlace firmado se pidió en esta sesión (se lee del registro). Guarda publicar/serie_urls.json  uso: sube_blotato.py nombre.mp4=ruta …"""
import json, glob, os, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
L = max(glob.glob("/root/.claude/projects/*/*.jsonl"), key=os.path.getmtime); use, url = {}, {}
for ln in open(L):
    if "presigned" not in ln: continue
    try: c = json.loads(ln)["message"]["content"]
    except Exception: continue
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use" and b["name"].endswith("presigned_upload_url"): use[b["id"]] = b["input"].get("filename")
        if b.get("type") == "tool_result" and b.get("tool_use_id") in use:
            r = b["content"]; r = r if isinstance(r, str) else r[0]["text"]
            try: url[use[b["tool_use_id"]]] = json.loads(r)
            except Exception: pass
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "serie_urls.json"); O = json.load(open(F)) if os.path.exists(F) else {}
def sube(a):
    n, p = a.split("="); u = url[n]
    c = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H", "Content-Type: video/mp4", "--data-binary", "@"+p, u["presignedUrl"]], capture_output=True, text=True).stdout
    h = subprocess.run(["curl", "-sSI", u["publicUrl"]], capture_output=True, text=True).stdout.lower(); s = [l.split(":")[1].strip() for l in h.splitlines() if l.startswith("content-length")]
    ok = s and int(s[0]) == os.path.getsize(p); print(n, c, "OK" if ok else "FALLA", s, os.path.getsize(p), flush=True); return n, u["publicUrl"], ok
for n, u, ok in ThreadPoolExecutor(3).map(sube, sys.argv[1:]):
    if ok: O[n] = u
json.dump(O, open(F, "w"), indent=1)
