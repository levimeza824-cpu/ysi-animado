"""plan.py: (toma, fin); las que empiezan con b son tomas de apoyo, sin boca. DD = lo que se corrió todo al alargar el inicio"""
import os
XF=.24
C=[('busca',6.86),('llega',13.89),('B',18.86),('C',24.96),('D',30.06),('blamp',33.71),('E',40.71),('borar',48.46),('F',55.36),('bprado',57.46),('bdisc',61.2),('bninos',66.1),('bprado2',68.7),('bhug',71.42),('I',75.42),('bmayor',79.3),('bfoto',83.2),('babrazo',87.25),('btel',91.3),('bcamino',94.55),('bcierre',102.2)]
S=[];a=0
for n,b in C: S.append((n,a,b,int(n=="busca" or n[0]!="b"))); a=b
TOTAL=S[-1][2]
DD=.76; A={"busca":0,"llega":0}; A.update({k:round(v+DD,2) for k,v in {"A":7.09,"B":13.14,"C":18.12,"D":24.25,"E":33.02,"F":47.64,"I":70.66}.items()})  # inicio en la voz del audio dado a cada clip
