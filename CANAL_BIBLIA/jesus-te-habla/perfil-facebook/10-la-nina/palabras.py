"""palabras.py: tiempo de cada palabra (subtítulos) a partir de los turnos y los silencios reales de la voz -> voice/words.json"""
import json,wave,subprocess,re,numpy as np
T=dict(n1="¡Mamá! ¡Mamá! ¿Dónde estás? ¡No te encuentro! ¡No te veo! ¿Quién me ayuda?",j1="Aquí estoy, pequeña. No llores sola.",n2="¿Tú también te vas a ir?",j2="No. Yo me quedo.",na="Es que la extraño mucho. Le guardé su silla, por si vuelve.",ja="Qué bonito la quieres.",nb="¿Fue mi culpa?",jb="No, pequeña. Mírame. No fue tu culpa.",nc="Cuando me preguntan, yo digo que estoy bien.",jc="¿Y estás bien?",nd="No.",jd="Entonces llora, tranquila. Llorar no es ser débil. Yo también lloré, cuando perdí a alguien que quería.",ne="¿Tú lloraste?",je="Sí. Mucho. ¿Te digo algo? Cuando te duela, no te lo guardes. Cuéntaselo a alguien que te quiera. Y en la noche, cuéntamelo a mí. Yo te escucho hasta cuando lloras bajito.",nf="¿Y si mañana vuelvo a estar triste?",jh="Mañana también voy a estar aquí. Y pasado mañana. Todos los días.",nk="¿Y no te molesto?",j5="Una vez, mis amigos no dejaban que los niños se me acercaran. Me molesté. Les dije: dejen que los niños vengan a mí. Y los abracé.",n4="¿A mí también me abrazas?",j6="A ti también.",ji="Ven aquí.",j7="¿Ya sabes quién es? Ese niño, esa niña, eres tú. Creciste, trabajaste, cuidaste a todos. Pero por dentro, a veces todavía preguntas: ¿quién me ayuda? Y hoy te respondo lo mismo: Aquí estoy. Yo me quedo.",j8="Ahora toca compartir, abre tu WhatsApp y envíaselo a alguien que un día te secó las lágrimas. Compártelo en tu Facebook.",j9="Y dime en los comentarios: ¿quién te abrazaba cuando eras niño? ¿Tu mamá, tu papá o tu abuela? Sígueme para más.")
subprocess.run("ffmpeg -v error -y -i voice/voice.wav -ar 16000 -ac 1 tmp/w16.wav",shell=True,check=True)
w=wave.open("tmp/w16.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; e=np.convolve([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,160)],np.ones(5)/5,"same")
O=[]; M=dict(n1=[('¡Mamá!',.05,.97),('¡Mamá!',1.27,2.33),('¿Dónde estás?',2.48,3.88),('¡No te encuentro!',4.05,5.34),('¡No te veo!',5.76,6.8),('¿Quién me ayuda?',6.95,8.06)],j1=[('Aquí estoy, pequeña.',8.32,9.47),('No llores sola.',9.69,10.56)],jb=[('No, pequeña.',22.14,22.92),('Mírame.',23.19,23.51),('No fue tu culpa.',23.79,24.62)])   # a mano
for k,(a,b) in json.load(open("voice/turnos.json")).items():
    s=e[int(a*100):int(b*100)]; v=s>np.percentile(s,95)*.07; G=[];i=0
    while i<len(v):
        j=i
        while j<len(v) and v[j]==v[i]: j+=1
        if not v[i] and j-i>=9 and i>0 and j<len(v): G.append((a+i/100,a+j/100))
        i=j
    i0=a+np.argmax(v)/100; i1=b-np.argmax(v[::-1])/100
    F=re.findall(r"[^.,:?!]+[.,:?!]+",T[k]); L=np.array([len(re.sub(r"\W","",f)) for f in F],float); n=len(F)-1   # frases y pausas: elige las n pausas que mejor cuadran con el largo de cada frase
    B=[(0,[],i0)]; best={(0,-1):(0.,[],0.)}; tot=i1-i0; r=L.sum()/max(.1,tot-sum(q-p for p,q in G))
    st={-1:(0.,[])}
    for f in range(n):
        ns={}
        for g,(c,R) in st.items():
            ini=i0 if g<0 else G[g][1]
            for h in range(g+1,len(G)):
                ha=sum(q-p for p,q in G[g+1:h]); d=max(.05,G[h][0]-ini-ha); m=c+abs(np.log((L[f]+2)/(d*r+2)))*(L[f]+2)-(G[h][1]-G[h][0])*4
                if h not in ns or m<ns[h][0]: ns[h]=(m,R+[h])
        if ns: st=ns
        else: print("faltan pausas",k); break
    def fn(g,R): ini=i0 if g<0 else G[g][1]; d=i1-ini-sum(q-p for p,q in G[g+1:]); return abs(np.log((L[-1]+2)/(max(.05,d)*r+2)))*(L[-1]+2)
    g=min(st,key=lambda g:st[g][0]+fn(g,0)); R=st[g][1]
    if len(R)<n: E=[(i0,i1)]; F=[T[k]]
    else: c=[i0]+[t for h in R for t in G[h]]+[i1]; E=list(zip(c[::2],c[1::2]))
    for f,(p,q) in zip(F,E):
        W=f.split(); l=np.cumsum([0]+[len(z)+1 for z in W])/sum(len(z)+1 for z in W)
        for z,m0,m1 in zip(W,l,l[1:]): O.append([z,round(p+(q-p)*m0,2),round(p+(q-p)*m1,2)])
    if k in M: E=[(p,q) for _,p,q in M[k]]; F=[z for z,_,_ in M[k]]; O=O[:-len(T[k].split())]; [O.append([z,round(p+(q-p)*i/len(f.split()),2),round(p+(q-p)*(i+1)/len(f.split()),2)]) for f,p,q in M[k] for i,z in enumerate(f.split())]
    print(k,[(f.strip()[:18],round(float(p),2),round(float(q),2)) for f,(p,q) in zip(F,E)])
json.dump(O,open("voice/words.json","w"),ensure_ascii=False)
