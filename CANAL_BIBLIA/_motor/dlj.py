# uso: python dlj.py <carpeta_historia> img|vid <YYYYMMDD> id:HHMMSS ...   (lee img_jobs.json o clip_jobs.json)
import json, os, subprocess, sys
d, kind, day = sys.argv[1], sys.argv[2], sys.argv[3]
J = json.load(open(os.path.join(d, "img_jobs.json" if kind == "img" else "clip_jobs.json")))
ext = "png" if kind == "img" else "mp4"
args = []
for p in sys.argv[4:]:
    i, t = p.split(":")
    args += [i, f"https://d8j0ntlcm91z4.cloudfront.net/user_3MhEZWjRE9CLDzIA9JcoAFEQQmE/hf_{day}_{t}_{J[i]}.{ext}"]
subprocess.run(["bash", os.path.join(d, "dl.sh"), os.path.join(d, kind), ext] + args, check=True)
print("ok", len(args) // 2)
