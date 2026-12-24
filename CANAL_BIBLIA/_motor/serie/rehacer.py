"""rehacer.py <carpeta> id… -> clip_req.json solo con esos clips (clave "r")"""
import sys, os, json, subprocess
H = os.path.abspath(sys.argv[1]); ids = {int(x) for x in sys.argv[2:]}
subprocess.run([sys.executable, H+"/plan.py", "clips"], check=True, stdout=subprocess.DEVNULL); D = json.load(open(H+"/clip_req.json"))
R = [x for v in D.values() for x in v if x["index"] in ids]; json.dump({"r": R}, open(H+"/clip_req.json", "w")); print([x["index"] for x in R]); print(json.dumps(R[0], ensure_ascii=False)[:400])
