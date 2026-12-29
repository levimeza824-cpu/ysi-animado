"""Cuadros limpios de la película (sin letreros, citas ni botón) en el tiempo de la película terminada. cuadro(n) -> 720x1280x3"""
import os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."));sys.path.insert(0,".")
import monta as M,escenas as X,ojos as J
M.LET=[];M.BT={"yt":[],"sig":[]};J.LETR=(-9,-8,"","")
TR=[];_n=0;_x=0
for k in X.OR:
    e=X.E[k];d=e["C0"]-_x;TR.append((_n,_n+d,None,_x));_n+=d;TR.append((_n,_n+e["N"],k,0));_n+=e["N"];_x=e["C1"]
TR.append((_n,_n+M.NF-_x,None,_x))
def donde(n):
    for a,b,k,x in TR:
        if a<=n<b:return k,x+n-a
def cuadro(n):
    k,m=donde(n);return M.cuadro(m,"yt") if k is None else J.cuadro(k,m)
def plano(n):
    """(nombre del clip, cuadro de la película donde empieza)"""
    k,m=donde(n);t=m/24
    if k is None:
        p=[p for p in M.PL if p[1]<=t][-1];return p[0]
    P=J.P if k=="O" else X.E[k]["P"];return [q for q in P if q[1]<=t][-1][0]
