import sys,urllib.request; sys.path.insert(0,"../_motor/serie"); from once import gens
N={"OhX3N1ymJnjcWrWhh53P":"pedro","SYJGdd62L3imfzgTqyem":"jesus","JIfdwGbJNfJKbPNRYqP2":"tomas","U7gtAPRc1sw2h98tq3fp":"mateo","A2ekoyYWxhBmOk8bT2mw":"juan","EGuq18jUC3ilTnuBn2wj":"blanco","QEIGKjGpQkPi1Fkscuqc":"maria","zJtOCbdQjTZt7YZtkRDP":"egipto","LG5CpCuzWTE7pUsAnHo2":"roma","SbMj2UFx6WJvILenwe1D":"burlon","w1rsvPqUG3rlqfR8qlTU":"hombre","OLmSqlYzB06EIKJRy5b0":"saulo"}
T={}
for s,g in gens().items():
    if g.get("voice") in N and "url" in g and g["voice"] and ("amigo subir" in g["prompt"] or N[g["voice"]]!="pedro"): T[N[g["voice"]]]=g
for n,g in T.items():
    open(f"voice/{n}.mp3","wb").write(urllib.request.urlopen(g["url"]).read()); dentro=False; o=[]
    for w in g.get("words",[]):
        t=w["text"]
        if t.startswith("["): dentro=True
        if not dentro: o.append(f"{t}@{w['start']:.2f}-{w['end']:.2f}")
        if t.endswith("]"): dentro=False
    print(n,len(o),"palabras",round(g.get("cred") or 0)); 
    if o: open(f"voice/{n}_w.txt","w").write(" ".join(o)+"\n")
