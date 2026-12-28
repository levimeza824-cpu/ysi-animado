"""apoyo.py n…: clips de apoyo: quita cuadros repetidos, empareja el movimiento y los estira al largo del plano (+0,12 s)"""
import sys,subprocess as sp
from plan import S,XF,TOTAL
INI={"b1":.3,"b2":.8,"b3":0,"b4":1.3,"b5":1.0,"b6":0,"b7":.9,"b8":.4,"b9":.6,"b10":2.3,"b10b":.1,"b11":.5,"b12":1.5,"b13":0,"b14":0,"b15":.2}
for n in sys.argv[1:]:
    a,b=[(x[1],x[2]) for x in S if x[0]==n][0]; L=b-a+XF+.12
    d=float(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vid/{n}_orig.mp4"])); ini=INI[n]; ini=max(0,min(ini,d-L)); V=min(1.0,(d-ini-.09)/L)
    sp.run([sys.executable,"../../../_motor/serie/suaviza.py",f"vid/{n}_orig.mp4",f"tmp/s{n}.mp4",f"{V:.4f}",f"{ini:.3f}",f"{min(d-ini,L*V+.1):.3f}"],check=True)
    sp.run([sys.executable,"../../../_motor/serie/empareja.py",f"tmp/s{n}.mp4",f"vid/{n}.mp4","2.5"],check=True); print(n,"largo pedido",round(L*24),"vel",round(V,2))
