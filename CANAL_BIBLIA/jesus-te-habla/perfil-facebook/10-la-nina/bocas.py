"""bocas.py n: ajusta la boca de la toma n a la voz real (bloques clip -> audio dado) y empareja el movimiento. vid/n_orig.mp4 -> vid/n.mp4"""
import sys,subprocess as sp
from plan import S,XF,A,TOTAL
D={"n1":[(.08,1.03,.1,.8),(1.25,1.98,1.24,1.98),(2.08,2.5,2.08,2.41),(2.68,3.84,2.68,3.81),(4.03,4.33,4.04,4.29),(4.48,5.57,4.48,5.55),(5.75,7.04,5.76,6.8)],
"A":[(.5,1.65,.47,1.62),(1.84,2.72,1.84,2.71),(3.0,4.46,3.01,4.34),(4.69,4.96,4.67,4.95),(5.18,5.94,5.16,5.79)],
"B":[(.12,1.84,.12,1.76),(1.95,2.22,1.96,2.21),(2.5,5.04,2.5,4.95)],
"C":[(.15,1.34,.13,1.34),(3.28,4.05,3.26,4.04),(4.34,4.68,4.31,4.63),(4.93,5.84,4.91,5.74)],
"D":[(.49,1.6,.49,1.59),(1.77,3.18,1.79,3.17),(4.36,4.95,4.37,4.88)],
"E":[(.13,.97,.11,.97),(1.24,2.76,1.24,2.72),(4.75,4.95,4.8,4.95),(5.25,5.63,5.22,5.6),(6.14,6.79,5.85,6.49)]}
n=sys.argv[1]; a,b=[(x[1],x[2]) for x in S if x[0]==n][0]; a0=max(0,a-XF/2); o=A[n]-a0; fin=(b+XF/2 if b<TOTAL else b+.1)-a0
J=lambda i,o:" ".join(f"w{k}@{r[i]+o:.3f}-{r[i+1]+o:.3f}" for k,r in enumerate(D[n]))
sp.run([sys.executable,"../boca.py",f"vid/{n}_orig.mp4",J(0,0),J(2,o),f"{fin+.09:.3f}",f"tmp/bo{n}.mp4"],check=True)
sp.run([sys.executable,"../../../_motor/serie/empareja.py",f"tmp/bo{n}.mp4",f"vid/{n}.mp4","1.6"],check=True)
