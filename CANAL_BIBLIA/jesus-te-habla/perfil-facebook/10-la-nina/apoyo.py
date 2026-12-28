"""apoyo.py n…: clips de apoyo: quita cuadros repetidos, empareja el movimiento y los estira al largo del plano (+0,12 s)"""
import sys,subprocess as sp
from plan import S,XF,TOTAL
INI={"blamp":0,"borar":0,"bprado":.5,"bprado2":3.0,"bdisc":0,"bninos":0,"bhug":0,"bmayor":0,"bfoto":0,"babrazo":0,"btel":0,"bcamino":0,"bcierre":0}; FINU={"bfoto":2.95,"bmayor":3.1}   # FINU: último segundo útil
for n in sys.argv[1:]:
    a,b=[(x[1],x[2]) for x in S if x[0]==n][0]; L=b-a+XF+.12
    d=float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vid/{n}_orig.mp4"])); d=FINU.get(n,d); ini=INI[n]; ini=max(0,min(ini,d-L)); V=min(1.0,(d-ini-.09)/L)
    sp.run([sys.executable,"../../../_motor/serie/suaviza.py",f"vid/{n}_orig.mp4",f"tmp/s{n}.mp4",f"{V:.4f}",f"{ini:.3f}",f"{min(d-ini,L*V+.1):.3f}"],check=True)
    sp.run([sys.executable,"../../../_motor/serie/empareja.py",f"tmp/s{n}.mp4",f"vid/{n}.mp4","2.5"],check=True); print(n,"largo pedido",round(L*24),"vel",round(V,2))
