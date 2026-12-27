"""Subtítulos con números en cifras (después de calcular times.json). Lee voice/words_voz.json -> voice/words_scribe.json"""
import json, re
d = json.load(open("voice/words_voz.json")); w = d["words"]
R = [("trescientos cuarenta millones de soles","S/ 340 millones"),("con diez capas","con 10 capas"),("dos mil tres","2003"),("más de cien","más de 100"),("dieron diez años","dieron 10 años"),("sesenta y ocho millones de soles","S/ 68 millones"),("Uno:","1:"),("uno o dos","1 o 2")]
n = lambda s: re.sub(r"[^\wáéíóúñ]", "", s.lower()); o = []; i = 0
while i < len(w):
    for a, b in R:
        A = a.lower().split()
        if [n(x["text"]) for x in w[i:i+len(A)]] == A:
            g = w[i:i+len(A)]; pre = re.match(r"^\W*", g[0]["text"]).group(); suf = re.search(r"\W*$", g[-1]["text"]).group()
            o.append(dict(g[0], text=pre+b+suf, end=g[-1]["end"])); i += len(A); break
    else: o.append(w[i]); i += 1
d["words"] = o; json.dump(d, open("voice/words_scribe.json", "w"), ensure_ascii=False); print([x["text"] for x in o if re.search(r"\d", x["text"])])
