"""sube.py <archivo>=<media_id> …  PUT a la URL firmada que dio media_upload (la busca en la conversación)."""
import re, glob, os, subprocess, sys
t = open(max(glob.glob("/root/.claude/projects/*/*.jsonl"), key=os.path.getmtime)).read()
CT = {"json": "application/json", "png": "image/png", "mp3": "audio/mpeg"}
for a in sys.argv[1:]:
    f, i = a.split("="); e = f.rsplit(".", 1)[1]
    m = re.findall(r'https://upload\.higgsfield\.ai/[^"\\ \']*/'+i+r'[0-9a-f-]*\.'+e+r'\?[^"\\ \']+', t)
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "PUT", "-H", "Content-Type: "+CT[e], "-H", "If-None-Match: *", "--data-binary", "@"+f, m[-1]], capture_output=True, text=True)
    print(f, r.stdout)
