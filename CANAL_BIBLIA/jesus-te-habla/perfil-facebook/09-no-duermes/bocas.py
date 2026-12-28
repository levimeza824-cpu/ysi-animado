"""bocas.py n: ajusta la boca de la toma n a la voz real (bloques clip -> audio dado) y empareja el movimiento. vid/n_orig.mp4 -> vid/n.mp4"""
import sys,subprocess as sp
from plan import S,XF,A,TOTAL
D={"1":[(.07,.43,.02,.42),(.76,2.5,.72,2.04),(3.5,5.1,2.47,3.65),(5.95,7.26,3.95,5.2),(8.2,9.77,5.6,7.32)],
"2":[(.11,.85,.1,.88),(1.28,2.72,1.2,2.68),(4.0,6.83,3.1,6.03)],
"3":[(.07,2.5,.1,2.56)],
"4":[(.08,.96,.08,.95),(1.23,2.35,1.25,2.53),(2.91,4.66,2.95,4.58)],
"5":[(.1,1.1,.1,1.1),(1.23,2.33,1.23,2.34),(2.73,3.42,2.75,3.4),(3.56,5.13,3.53,5.38),(5.68,6.42,5.66,6.31)],
"6":[(.07,1.36,.1,1.47),(1.8,3.62,1.79,3.02)],
"7":[(.05,.98,.1,1.07),(1.37,2.95,1.36,2.98)],
"8":[(.11,.7,.1,.68),(.9,1.73,.9,1.81),(2.29,3.47,2.23,3.39),(3.74,4.14,3.67,4.04),(4.41,5.01,4.32,4.89),(5.27,5.93,5.17,5.77),(6.37,7.18,6.18,7.14)]}
n=sys.argv[1]; a,b=[(x[1],x[2]) for x in S if x[0]==n][0]; a0=max(0,a-XF/2); o=A[n]-a0; fin=(b+XF/2 if b<TOTAL else b+.1)-a0
J=lambda i,o:" ".join(f"w{k}@{r[i]+o:.3f}-{r[i+1]+o:.3f}" for k,r in enumerate(D[n]))
sp.run([sys.executable,"../boca.py",f"vid/{n}_orig.mp4",J(0,0),J(2,o),f"{fin+.09:.3f}",f"tmp/bo{n}.mp4"],check=True)
sp.run([sys.executable,"../../../_motor/serie/empareja.py",f"tmp/bo{n}.mp4",f"vid/{n}.mp4","1.6"],check=True)
