"""Escenas añadidas a Sansón: UNA sola lista que usan la imagen (este archivo), son.py y srt.py.
escenas.py lista            -> trabajos de imagen que faltan (uno por línea)
escenas.py viejo k a b red  -> trozo de la película original (cuadros a..b)
escenas.py nuevo X q n red  -> parte q de n de la escena X
escenas.py orden red        -> archivos en orden
Cada escena: C0,C1 cuadros de la película original entre los que entra; T segundo donde se abre la voz; P planos (clip, ini, fin, desde, hasta); V voces (archivo, desde, hasta, segundo, fuerza)"""
import sys,os,math
f=lambda s:math.ceil(s*24-1e-6)
n,n2,s,m,p="am_n.mp3","am_n2.mp3","am_s.mp3","am_m.mp3","am_p.mp3"
E=dict(
Z=dict(C0=f(251.20),C1=f(251.20),T=251.2,DUR=5.15,P=[("y25",0,5.15,.2,5.6)],V=[(n2,2.86,8.75,-.75,1)]),
A=dict(C0=f(142.04),C1=f(142.04),T=142.0,DUR=18.2,P=[("y1",0,5.1,0,4.9),("y2",5.1,7.3,.2,2.6),("y3",7.3,12.0,0,3.85),("y4",12.0,13.9,.0,1.85),("y26",13.9,15.3,0,1.25),("y28",15.3,18.2,.1,3.6)],
  V=[(n,0,1.75,.3,1),(n,2.0,4.95,2.3,1),(n,5.2,7.2,5.35,1),(n,7.3,10.05,7.55,1),(n,10.18,12.15,12.2,1),(n,12.52,16.35,14.55,1)]),
B=dict(C0=f(157.70),C1=f(157.70),T=158.65,DUR=12.2,P=[("y6",0,4.2,0,3.95),("y7",4.2,7.35,-.1,3.05),("y8",7.35,12.2,-.05,4.8)],
  V=[(n,16.7,19.85,1.1,1),(m,.3,3.3,4.3,1),(s,.08,1.8,7.4,1),(n,20.1,22.65,9.4,1)]),
K=dict(C0=f(427.95),C1=f(427.95),T=427.9,DUR=3.5,P=[("y16",0,3.5,.1,3.5)],V=[("am_n3.mp3",0,2.32,.45,1)]),
C=dict(C0=f(433.05),C1=f(434.90),T=434.0,DUR=18.2,P=[("y9",0,4.7,0,4.9),("y10",4.7,8.2,0,3.9),("y11",8.2,11.4,.1,3.3),("y12",11.4,18.2,.05,4.95)],
  V=[(n,23.3,25.95,.3,1),(n,26.35,28.2,3.4,1),(n,28.5,29.85,5.7,1),(n,30.1,30.9,7.2,1),(n,36.5,38.8,8.4,1),(n,31.12,32.6,11.6,1),(n,32.92,36.2,13.2,1),(n,39.1,40.95,16.5,1)]),
D=dict(C0=f(440.75),C1=f(440.75),T=440.6,DUR=11.3,P=[("y13",0,4.1,0,3.9),("y14",4.1,7.0,-.1,2.8),("y15",7.0,11.3,0,3.95)],
  V=[(n,41.35,42.9,.2,1),(n,43.1,45.3,1.8,1),(s,1.96,4.6,4.2,1.1),(n,45.7,49.4,7.4,1)]),
O=dict(C0=10878,C1=10885,T=10878/24,DUR=31.5,P=[],V=[("ojos_n.mp3",0,9.35,.55,1),("ojos_n.mp3",9.7,11.39,16.75,1),("ojos_p.mp3",.1,4.1,10.45,1.05),("ojos_s.mp3",.1,2.12,14.7,.9),(s,10.45,14.3,18.55,1.25),(n,49.75,52.1,23.3,1),(s,14.4,16.4,26.1,.85),("ojos_s.mp3",4.08,5.5,28.8,.4)]),
F=dict(C0=f(469.47),C1=f(469.47),T=469.47,DUR=10.0,P=[("y18",0,5.2,0,4.95),("y17",5.2,10.0,.05,4.9)],V=[(n,52.5,54.6,.1,1),(n,54.8,57.8,2.35,1),(n,58.17,62.3,5.55,1)]),
G=dict(C0=f(478.84),C1=f(478.84),T=478.7,DUR=4.3,P=[("y19",0,4.3,-.2,4.1)],V=[(s,4.93,7.6,.3,1)]),
H=dict(C0=f(510.98),C1=f(510.98),T=510.9,DUR=9.3,P=[("y20",0,6.05,0,4.95),("y21",6.05,9.3,-.05,3.2)],V=[(n,62.7,64.7,.2,1),(n,64.8,66.25,2.3,1),(n,66.4,68.65,3.85,1),(p,.96,3.2,6.1,1.15)]),
I=dict(C0=f(537.70),C1=f(537.70),T=537.0,DUR=2.6,P=[("x4",0,1.35,4.2,5.5),("x6",1.35,2.6,.6,1.9)],V=[("am_s2.mp3",.06,2.32,-1.1,1),(n2,24.15,28.35,1.35,1)]),
J=dict(C0=f(542.96),C1=f(545.05),T=544.0,DUR=12.1,P=[("y23",0,3.95,0,3.95),("y22",3.95,8.3,0,3.9),("y24",8.3,12.1,0,3.95)],
  V=[(s,7.7,10.35,.2,1.1),(n,69.0,70.6,3.3,1),(n,70.75,73.35,5.0,1),(n,73.6,76.2,8.3,1)]),
)
for e in E.values():e["N"]=round(e["DUR"]*24);e["D"]=(e["N"]-e["C1"]+e["C0"])/24
OR=sorted(E,key=lambda k:E[k]["C0"])
def S(t):return t+sum(e["D"] for e in E.values() if e["T"]<=t)
def L0(k):return E[k]["C0"]/24+sum(E[q]["D"] for q in OR if E[q]["C0"]<E[k]["C0"])     # segundo nuevo donde empieza la escena k
# frases sueltas de detalle bíblico que caben en pausas de la película original: archivo, desde, hasta, segundo original
SUELTAS=[(n2,0,2.6,91.15),(n2,9.12,11.75,290.8),(n2,12.1,15.15,305.8),(n2,15.2,16.55,342.4),(n2,16.6,18.8,373.4),(n2,18.83,20.8,383.75),(n2,20.86,22.98,391.05),(n2,28.36,30.1,561.6)]
SUMA=sum(e["D"] for e in E.values())
# citas arriba a la derecha: inicio, fin, texto (segundos originales) o (escena, ini, fin, texto)
CIT=[(56.6,61,"Jueces 13:3-5"),(91.2,95,"Jueces 13:20"),("A",.5,5,"Jueces 14:6"),("A",12.6,17.6,"Jueces 14:6"),(152.6,156.2,"Jueces 14:8"),("B",.6,5,"Jueces 14:9"),(176,180.5,"Jueces 14:14"),(208,212,"Jueces 14:19"),("Z",.3,4.8,"Jueces 15:4-5"),(259.5,263.5,"Jueces 15:6"),(287.2,292.6,"Jueces 15:14"),(296.2,300.5,"Jueces 15:15"),(303,308,"Jueces 15:18-19"),
(337,342,"Jueces 16:3"),(352.9,357,"Jueces 16:5"),(373,377,"Jueces 16:9"),(383.4,387.4,"Jueces 16:12"),(390.6,394.5,"Jueces 16:14"),("K",.2,3.3,"Jueces 16:18"),("C",.4,5,"Jueces 16:19"),("C",11.6,16,"Jueces 16:19"),("D",.3,5,"Jueces 16:20"),(455,458.4,"Jueces 16:21"),(480,485,"Jueces 16:22"),("H",.3,5.6,"Jueces 16:25"),(505.4,509.6,"Jueces 16:27"),(532.4,536,"Jueces 16:28"),("I",1.3,4.8,"Jueces 16:29"),("J",.3,3.6,"Jueces 16:30"),("J",8.4,11.6,"Jueces 16:30"),(557,561,"Jueces 16:31")]
def citas():
    for c in CIT:yield (S(c[0]),S(c[0])+c[1]-c[0],c[2]) if type(c[0]) is not str else (L0(c[0])+c[1],L0(c[0])+c[2],c[3])
# trozos: los de la película original que no cambian se reutilizan
CAMBIA=[(138.6,146.4),(156.7,161.8),(430.8,434.9)]      # planos o letreros corregidos
def trozos():
    import monta as M;o=[]
    for k in range(M.NT):
        a,b=M.rango(k);c=[(E[q]["C0"],E[q]["C1"],q) for q in OR if a<=E[q]["C0"]<b]
        su=bool(c) or any(E[q]["C0"]-5<b and E[q]["C1"]+5>a for q in OR) or any(x*24<b and y*24>a for x,y in CAMBIA)
        if not su:o.append(("viejo",k,a,b,f"{k:02d}"));continue
        x=a
        for c0,c1,q in c:
            if c0>x:o.append(("viejo",k,x,c0,f"{k:02d}_{q}"))
            o.append(("nuevo",q));x=max(c1,x)
        if x<b:o.append(("viejo",k,x,b,f"{k:02d}_z"))
        ANT=o[-1]
    # si una escena termina dentro del trozo siguiente
    r=[];fin=0
    for t in o:
        if t[0]=="nuevo":r.append(t);fin=E[t[1]]["C1"]
        elif t[3]>fin:r.append((t[0],t[1],max(t[2],fin),t[3],t[4]))
    return r
PART=80
def partes(q):return max(1,round(E[q]["N"]/PART))
def boton(a,b):
    import monta as M;return any(x<b/24 and x+4.6>a/24 for r in M.BT.values() for x in r)
def orden(red):
    o=[]
    for t in trozos():
        if t[0]=="nuevo":o+=[f"sal/yt_e{t[1]}{i}.mp4" for i in range(partes(t[1]))]
        else:o.append(f"sal/{red if red=='yt' or boton(t[2],t[3]) else 'yt'}_{t[4]}.mp4")
    return o
if __name__=="__main__":
    a=sys.argv
    if a[1]=="orden":print("\n".join(orden(a[2])))
    if a[1]=="lista":
        for t in trozos():
            if t[0]=="nuevo":
                for i in range(partes(t[1])):
                    if not os.path.exists(f"sal/yt_e{t[1]}{i}.mp4"):print("escenas.py nuevo",t[1],i,partes(t[1]))
            else:
                for r in ("yt","sig") if boton(t[2],t[3]) else ("yt",):
                    if not os.path.exists(f"sal/{r}_{t[4]}.mp4"):print("escenas.py viejo",t[4],t[2],t[3],r)
    if a[1]=="viejo":
        import monta as M,ojos;ojos.graba(f"sal/{a[5]}_{a[2]}.mp4",(M.cuadro(i,a[5]) for i in range(int(a[3]),int(a[4]))))
    if a[1]=="nuevo":
        import ojos;q,i,c=a[2],int(a[3]),int(a[4]);N=E[q]["N"];ojos.graba(f"sal/yt_e{q}{i}.mp4",(ojos.cuadro(q,j) for j in range(i*N//c,(i+1)*N//c)))
    if a[1]=="foto":
        import ojos;from PIL import Image
        for x in a[3:]:Image.fromarray(ojos.cuadro(a[2],int(float(x)*24))).resize((640,360)).save(f"hojas/f_{a[2]}_{x}.jpg")
    if a[1]=="mapa":
        for k in OR:print(k,round(L0(k),2),round(E[k]["D"],2))
        print("total",round(TOT:=__import__("json").load(open("voice/total.json"))+SUMA,2))
