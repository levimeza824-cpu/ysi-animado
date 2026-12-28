"""plan.py: (toma, fin); las que empiezan con b son tomas de apoyo, sin boca. PREV=1 -> solo la primera parte (0-39,9 s)"""
import os
XF=.24
C=[('n1',7.2),('A',13.13),('B',18.1),('C',24.2),('D',29.3),('blamp',32.95),('E',39.95)]
S=[];a=0
for n,b in C: S.append((n,a,b,int(n[0]!="b"))); a=b
TOTAL=S[-1][2]
A={'n1':0,'A':7.09,'B':13.14,'C':18.12,'D':24.25,'E':33.02,'F':47.64,'H':44.57,'I':70.7,'J':93.87}  # inicio en la voz del audio dado a cada clip
