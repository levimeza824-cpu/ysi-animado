"""Subtítulos para subir a YouTube (gratis): sal/Sanson_<red>.srt"""
import json,re,sys
import escenas as X
TX=dict(Z=["Atrapó zorras, y las ató de dos en dos, cola con cola, con una antorcha en medio."],
A=["El león lo tiró al suelo.","Entonces el Espíritu de Dios vino sobre él.","Sansón lo abrazó por detrás,","le metió las manos en la boca, y se la abrió,","hasta que la mandíbula se partió.","La Biblia dice que lo despedazó como quien despedaza un cabrito."],
B=["Les llevó miel a sus padres, y comieron felices.","¡Qué dulce! ¿De dónde la sacaste, hijo?","La encontré en el camino.","No les dijo que había salido de un león muerto."],K=["Y vinieron con la plata en la mano."],
C=["Sansón dormía en las rodillas de Dalila.","Y cayó la primera trenza.","Después otra.","Y otra.","Con cada una se le iba la fuerza.","Siete trenzas.","Una vida entera de promesa, tirada en el suelo.","Y él seguía durmiendo."],
D=["Golpeó como siempre.","Pero esta vez, nadie cayó.","¿Qué me pasa? ¿Dónde está mi fuerza?","El hombre que venció a mil, no pudo contra unos pocos."],
O=["Lo pusieron de rodillas junto al fuego. Con esos ojos había elegido a cada mujer. Con esos ojos se había enamorado de Dalila.","Y el hierro bajó.","Mira bien, Sansón. Es lo último que vas a ver.","¡No!","","Lo último que vio fue fuego.","No… no veo…",""],
F=["En la oscuridad no hay días.","Solo el ruido de la piedra, y las burlas.","El hombre que hacía temblar ciudades, ahora comía del suelo."],G=["Señor… ¿todavía me oyes?"],
H=["Lo empujaron de un lado a otro.","Lo hicieron tropezar.","Y el templo entero se reía.","¡Miren al hombre que mataba leones!"],I=["Y que paguen por mis dos ojos.","La mano derecha en una columna. La izquierda, en la otra."],
J=["","Primero cayó el polvo.","Y los que se reían, miraron hacia arriba.","Hasta su dios de piedra se vino abajo."])
TS=["Y el ángel subió en la llama del altar.","El Espíritu de Dios vino sobre él.","Dios abrió la peña, y brotó agua.","Frente a Hebrón.","Como estopa al tocar el fuego.","Las rompió como un hilo.","Arrancó la estaca, el telar.","Entre Zora y Estaol."]
def h(t):m=int(round(t*1000));return "%02d:%02d:%02d,%03d"%(m//3600000,m//60000%60,m//1000%60,m%1000)
for red in("yt","sig"):
    W=[w for w in json.load(open("voice/words_scribe.json"))["words"] if red=="yt" or not w["who"].endswith("yt")]
    if red=="sig":W=sorted(W+json.load(open("voice/sig.json"))["words"],key=lambda w:w["start"])
    W=[dict(w,start=X.S(w["start"]),end=X.S(w["start"])+w["end"]-w["start"]) for w in W]
    for k in X.OR:
        for q,z in zip(X.E[k]["V"],TX[k]):
            if z:W.append(dict(who=f"{k}{q[3]}",text=z,start=X.L0(k)+q[3]+.05,end=X.L0(k)+q[3]+q[2]-q[1]-.1,junto=1))
    for q,z in zip(X.SUELTAS,TS):W.append(dict(who=f"s{q[3]}",text=z,start=X.S(q[3])+.05,end=X.S(q[3])+q[2]-q[1]-.1))
    W=sorted(W,key=lambda w:w["start"])
    B=[];c=[]
    for w in W:
        if c and (w["who"]!=c[-1]["who"] or w["start"]-c[-1]["end"]>.7 or len(" ".join(x["text"] for x in c))+len(w["text"])>62 or (c[-1]["text"][-1] in ".?!" and len(c)>3)):B.append(c);c=[]
        c.append(w)
    B.append(c);open(f"textos/Sanson_{red}.srt","w").write("\n".join(f"{i+1}\n{h(b[0]['start'])} --> {h(min(b[-1]['end']+.25,B[i+1][0]['start']) if i+1<len(B) else b[-1]['end']+.25)}\n{' '.join(x['text'] for x in b)}\n" for i,b in enumerate(B)));print(red,len(B))
