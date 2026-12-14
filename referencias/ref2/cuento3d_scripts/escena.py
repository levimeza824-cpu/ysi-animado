"""cuento-3d: convierte una escena del escenario (canal/<n>.json) al ritmo de la ficha.
Uso: escena.py canal/invito.json canal/invito_cuento.json [planos=24] [insertos.json]
insertos.json: [{"t": 22.44, "replace": false, "shot": {...plano del escenario sin start...}}, ...]
  Planos de personajes que se meten en ese segundo (replace=true sustituye al plano que empieza ahí).
  Úsalos cuando muchos planos seguidos son carteles: la referencia muestra personajes casi todo el tiempo."""
import json, sys, copy
src, dst = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 24
d = json.load(open(src))
S = d["shots"]; END = d["end"]
dur = lambda i, L: (L[i+1]["start"] if i+1 < len(L) else END) - L[i]["start"]
# 1) gancho: 3 planos en los primeros ~3 s (ficha: cortes a 0.83 y 3.07 s, glide a 2.2 s)
s0 = S[0]; first = [s0]
if dur(0, S) > 2.0:
    a = copy.deepcopy(S[1]); a["start"] = 0.85; a["actions"] = copy.deepcopy(s0["actions"]) if "target" not in a else a["actions"]
    b = copy.deepcopy(s0); b["start"] = round(min(2.2, S[1]["start"] - 0.6), 2); b["yaw"] = -s0.get("yaw", 0); b["distance"] = s0.get("distance", 8) * 0.8
    first = [s0, a, b]
L = first + [copy.deepcopy(x) for x in S[1:]]
# 1b) insertos de personajes
if len(sys.argv) > 4:
    for ins in json.load(open(sys.argv[4])):
        sh = dict(ins["shot"]); sh["start"] = ins["t"]; sh["_keep"] = True
        if ins.get("replace"):
            L = [x for x in L if abs(x["start"] - ins["t"]) > 0.05]
        L.append(sh)
    L.sort(key=lambda x: x["start"])
# 2) quitar planos cortos (fuera del gancho) hasta N planos: el más corto se une al anterior
while len(L) > N:
    cand = [(dur(i, L), i) for i in range(3, len(L)) if not L[i].get("_keep")]
    _, i = min(cand)
    L.pop(i)
# 3) movimiento y transiciones de la ficha
for i, s in enumerate(L):
    T = dur(i, L)
    close = "target" in s or s.get("distance", 9) < 5
    board = "target" not in s and s.get("distance", 9) < 5
    if board:              # cartel u objeto en primer plano: acercamiento suave para que el texto no se corte
        s["zoom"] = 3 if T > 3 else 5; s["pan"] = [12 if i % 2 else -12, 0]
    elif T > 4.5:          # plano largo de explicación: recorrido
        s["zoom"] = 7; s["pan"] = [60 if i % 2 else -60, 0]
    elif i % 5 == 4:       # algunos se alejan (ficha: -1 a -5 %/s)
        s["zoom"] = -3; s["pan"] = [25 if i % 2 else -25, 0]
    else:                  # la mayoría se acerca +6 a +10 %/s
        s["zoom"] = 10 if close else 7; s["pan"] = [30 if i % 2 else -30, 0]
    for a in s.get("actions", []):
        a.pop("shake", None)          # ficha: sin temblor
    s["out"] = "dissolve"; s["outDur"] = 0.3
# cierre: se aleja despacio y centrado, así el último cartel o personaje entra completo
L[-1]["zoom"] = -3; L[-1]["pan"] = [0, 0]
if "target" not in L[-1] and L[-1].get("distance", 9) < 5:
    L[-1]["distance"] = round(L[-1]["distance"] * 1.15, 2)
L[0]["out"] = "cut"; L[0].pop("outDur")
L[1]["out"] = "glide"; L[1]["outDur"] = 0.6 if L[2].get("anchor") == L[0].get("anchor") else 0.3
if L[1]["out"] == "glide" and "target" in L[1]: L[1]["out"] = "cut"; L[1].pop("outDur")
L[2]["out"] = "cut"; L[2].pop("outDur")
L[-1].pop("out", None); L[-1].pop("outDur", None)
for x in L: x.pop("_keep", None)
d["shots"] = L; d["captions"] = False
json.dump(d, open(dst, "w"), ensure_ascii=False, indent=1)
ds = [round(dur(i, L), 2) for i in range(len(L))]
import statistics as st
print(len(L), "planos; media", round(sum(ds)/len(ds), 2), "mediana", st.median(ds), "min", min(ds), "max", max(ds))
print([(round(s["start"], 2), s.get("out","fin")) for s in L])
