"""voz_palabras.py: tiempos de cada palabra a partir de las pausas medidas de voice.wav (reparto por sílabas) -> voice/words.json"""
import json,re
P="""0.03 0.46|Espera.
0.76 2.06|Si deslizas ahora,
2.39 4.28|te vas a perder lo que vine a decirte.
4.73 5.28|Escúchame.
5.79 7.54|No llegaste aquí por accidente.
7.99 9.18|Tú cuidas a todos.
9.63 10.06|¿Y a ti,
10.36 11.08|quién te cuida?
11.55 14.20|Al final te voy a pedir que abras tu WhatsApp,
14.52 15.63|y vas a entender por qué.
16.07 17.56|Sé que te levantas primero
17.72 18.87|y te acuestas al último.
19.19 20.11|Sé que dices:
20.37 20.97|estoy bien,
21.27 22.25|cuando no lo estás.
22.56 24.65|Y sé que a veces lloras a solas,
24.96 26.19|para que nadie te oiga.
26.64 28.54|Hubo una mujer que vivía encorvada.
28.84 30.77|18 años mirando el suelo.
31.08 32.35|No podía enderezarse.
32.65 34.47|Casi nadie la miraba a la cara.
34.95 35.84|Un sábado
36.01 37.57|entró al lugar donde yo enseñaba.
37.87 38.68|Estaba lleno.
39.12 39.75|Pero yo la vi.
40.07 41.03|Dejé de hablar,
41.33 41.84|y la llamé.
42.15 43.82|Puse mis manos sobre ella,
44.14 44.92|y se enderezó.
45.36 46.36|Uno se molestó.
46.67 48.28|Dijo que ese no era el día.
48.60 50.54|Y yo la defendí delante de todos.
50.85 52.11|Y aquí está lo que
52.23 53.37|casi nadie nota.
53.82 55.46|Ella nunca me pidió nada.
55.76 56.78|Ni una palabra.
57.22 58.17|Yo la vi primero.
58.47 59.56|Y delante de todos,
59.86 60.30|la llamé
60.47 61.26|hija de Abraham.
61.70 62.95|Yo también te veo a ti.
63.40 64.63|Veo lo que cargas,
64.80 65.89|aunque no lo digas.
66.34 66.59|Hoy,
66.89 68.22|deja que alguien te ayude.
68.52 70.06|Y descansa un momento conmigo.
70.51 70.98|Ahora sí.
71.29 72.37|Abre tu WhatsApp,
72.55 74.72|y busca a la mujer que más te ha cuidado:
75.02 75.62|tu mamá,
75.82 77.26|tu hermana o una amiga.
77.56 78.92|Envíale este video.
79.36 79.62|Hoy,
79.92 81.19|tú puedes ser quien la vea.
81.50 82.98|Y compártelo en tu Facebook,
83.14 84.80|porque alguien que conoces
84.90 86.85|está cansado y no lo dice.
87.29 88.04|Y dime aquí,
88.21 89.13|en los comentarios:
89.44 90.62|¿qué te pesa más hoy,
90.92 91.45|la salud,
91.75 92.38|la familia
92.60 93.13|o el dinero?
93.58 94.54|Sígueme para más."""
O=[]
for l in P.split("\n"):
    t,s=l.split("|"); a,b=map(float,t.split()); w=s.split(); n=[max(1,len(re.findall(r"[aeiouáéíóú]+",x.lower())))+.25*(len(x)>4) for x in w]
    for x,k in zip(w,n): d=(b-a)*k/sum(n); O.append([x,round(a,2),round(a+d,2)]); a+=d
json.dump(O,open("voice/words.json","w"),ensure_ascii=False); print(len(O),"palabras")
