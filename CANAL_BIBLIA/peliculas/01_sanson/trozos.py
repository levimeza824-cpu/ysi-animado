import monta,sys
S=set();C=set()
for p in monta.PL:
    if p[0] in sys.argv[1:]:
        for k in range(monta.NT):
            a,b=monta.rango(k)
            if a/24<p[2]+.2 and b/24>p[1]-.2:S.add(k)
for k in S:
    a,b=monta.rango(k)
    for p in monta.PL:
        if a/24<p[2]+.2 and b/24>p[1]-.2 and p[0]!="titulo":C.add(p[0])
print(*sorted(S));print(*sorted(C))
