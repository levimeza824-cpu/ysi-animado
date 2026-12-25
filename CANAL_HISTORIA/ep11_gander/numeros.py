"""Subtítulos con números en cifras (después de calcular times.json). Lee voice/words_voz.json -> voice/words_scribe.json"""
import json, re
d = json.load(open("voice/words_voz.json")); w = d["words"]
R = [("treinta y ocho","38"),("casi siete mil","casi 7.000"),("Once de septiembre de dos mil uno","11 de septiembre de 2001"),("diez mil","10.000"),("cinco horas","5 horas"),("veintiocho","28"),("siete mil","7.000"),
     ("noventa y cinco","95"),("cincuenta mil soles","S/ 50.000"),("tres millones de soles","S/ 3 millones"),("trescientos","300"),("cinco días","5 días")]
n = lambda s: re.sub(r"[^\wáéíóúñ]", "", s.lower()); o = []; i = 0
while i < len(w):
    for a, b in R:
        A = a.lower().split()
        if [n(x["text"]) for x in w[i:i+len(A)]] == A:
            g = w[i:i+len(A)]; pre = re.match(r"^\W*", g[0]["text"]).group(); suf = re.search(r"\W*$", g[-1]["text"]).group()
            o.append(dict(g[0], text=pre+b+suf, end=g[-1]["end"])); i += len(A); break
    else: o.append(w[i]); i += 1
d["words"] = o; json.dump(d, open("voice/words_scribe.json", "w"), ensure_ascii=False); print([x["text"] for x in o if re.search(r"\d", x["text"])])
