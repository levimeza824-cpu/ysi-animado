"""voz_palabras.py: tiempos de cada palabra a partir de las pausas medidas de voice.wav (reparto por sílabas) -> voice/words.json"""
import json,re
P="""0 .50|Espera.
.83 2.02|No pases tan rápido,
2.35 3.30|que esto es para ti.
3.70 6.21|Al final te voy a pedir que abras tu WhatsApp,
6.53 7.65|y vas a entender por qué.
8.13 10.50|Sé que llevas tiempo esperando una respuesta.
10.96 13.51|Tal vez hoy sonreíste delante de todos,
13.86 14.62|y por dentro
14.87 15.83|estabas cansado.
16.31 17.58|Sé que oraste de noche,
17.91 19.73|y te pareció que nadie escuchaba.
20.20 21.05|Yo te escuché.
21.46 24.08|Ni una sola lágrima tuya se me perdió.
24.55 26.78|Y no tienes que llegar a mí con todo arreglado.
27.15 28.08|Ven como estás.
28.56 30.46|Pero dime algo con sinceridad.
30.92 33.57|¿Te da vergüenza hablar de mí delante de tus amigos?
34.06 35.20|No te estoy regañando.
35.54 37.12|Pedro también tuvo vergüenza.
37.52 39.67|Dijo 3 veces que no me conocía,
40.00 41.52|y yo lo seguí queriendo.
41.99 43.85|¿Y sabes cómo llegó Pedro hasta mí?
44.32 45.44|No fue por un milagro.
45.81 47.06|Fue por su hermano Andrés,
47.37 48.76|que lo buscó y le dijo:
49.09 50.00|lo encontramos.
50.48 51.58|Una sola frase.
51.94 53.87|Andrés casi no sale en la historia.
54.21 55.34|Pero sin esa frase,
55.66 58.05|tal vez hoy nadie hablaría de Pedro.
58.54 59.01|Ahora sí.
59.49 62.39|Abre tu WhatsApp y mira el segundo nombre de la lista.
62.85 65.58|¿Hace cuánto no le preguntas cómo está de verdad?
66.05 70.20|A veces la persona que pide una señal está esperando un mensaje tuyo.
70.67 72.13|No tienes que darle un sermón.
72.62 72.85|Hoy,
73.18 74.57|tú puedes ser su Andrés.
75.04 75.61|Escríbele.
75.96 77.44|Y si crees que lo necesita,
77.76 78.87|envíale este video.
79.35 80.38|Después cuéntame aquí:
80.70 82.86|¿con qué letra empieza el nombre que te salió?
83.33 84.34|Sígueme para más."""
O=[]
for l in P.split("\n"):
    t,s=l.split("|"); a,b=map(float,t.split()); w=s.split(); n=[max(1,len(re.findall(r"[aeiouáéíóú]+",x.lower())))+.25*(len(x)>4) for x in w]
    for x,k in zip(w,n): d=(b-a)*k/sum(n); O.append([x,round(a,2),round(a+d,2)]); a+=d
json.dump(O,open("voice/words.json","w"),ensure_ascii=False); print(len(O),"palabras")
