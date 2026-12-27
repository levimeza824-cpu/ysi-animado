"""Subtítulos con números en cifras (después de calcular times.json). Lee voice/words_voz.json -> voice/words_scribe.json"""
import json, re
d = json.load(open("voice/words_voz.json")); w = d["words"]
R = [("ochenta y un","81"),("mil setecientos millones de soles","S/ 1.700 millones"),("mil novecientos noventa","1990"),("trece","13"),("treinta y cuatro millones de soles","S/ 34 millones")]
n = lambda s: re.sub(r"[^\wáéíóúñ]", "", s.lower()); o = []; i = 0
while i < len(w):
    for a, b in R:
        A = a.lower().split()
        if [n(x["text"]) for x in w[i:i+len(A)]] == A:
            g = w[i:i+len(A)]; pre = re.match(r"^\W*", g[0]["text"]).group(); suf = re.search(r"\W*$", g[-1]["text"]).group()
            o.append(dict(g[0], text=pre+b+suf, end=g[-1]["end"])); i += len(A); break
    else: o.append(w[i]); i += 1
d["words"] = o; json.dump(d, open("voice/words_scribe.json", "w"), ensure_ascii=False); print([x["text"] for x in o if re.search(r"\d", x["text"])])
