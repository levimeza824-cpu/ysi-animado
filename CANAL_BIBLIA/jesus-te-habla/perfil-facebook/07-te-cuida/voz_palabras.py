"""voz_palabras.py: tiempos de cada palabra a partir de las pausas medidas de voice.wav (reparto por sílabas) -> voice/words.json"""
import json,re
P="""0 1.69|¿Hace cuánto no te llama tu hijo?
2.05 2.45|Quédate,
2.82 3.78|que esto es para ti.
4.15 6.52|Te voy a contar de un papá que esperó como tú,
6.88 7.79|y de una frase
8.01 9.19|que no dejó terminar.
9.56 10.88|Sé que miras el teléfono,
11.25 11.80|y no suena.
12.18 14.37|Sé que todavía guardas sus fotos de niño.
14.73 16.55|Y sé que de noche te preguntas
16.74 17.65|en qué fallaste.
18.01 18.32|Yo vi
18.55 19.81|todo lo que hiciste por él.
20.19 22.29|Y vi lo que lloraste cuando cerró la puerta.
22.66 26.36|Yo conté la historia de un hijo que pidió su herencia y se fue lejos.
26.73 27.61|Lo gastó todo.
27.97 29.34|Terminó cuidando cerdos,
29.62 30.19|con hambre
30.45 30.89|y solo.
31.26 32.84|Entonces decidió volver.
33.20 34.28|Y preparó un discurso:
34.65 34.99|papá,
35.35 36.77|ya no merezco ser tu hijo,
37.14 39.12|trátame como a uno de tus trabajadores.
39.51 41.28|Pero cuando todavía estaba lejos,
41.52 42.34|su papá lo vio.
42.71 44.84|Como quien nunca dejó de mirar el camino.
45.21 45.80|Y corrió,
46.12 46.83|lo abrazó
47.00 47.59|y lo besó.
47.96 48.81|Y aquí está
48.96 49.88|lo que casi nadie nota.
50.24 51.78|El hijo empezó su discurso,
52.04 53.88|pero nunca dijo la última parte.
54.26 54.83|Su papá
55.10 56.23|no lo dejó terminar.
56.59 57.69|Pidió la mejor ropa,
57.98 58.61|un anillo
58.79 59.55|y una fiesta.
59.92 61.26|No recibió a un trabajador.
61.63 62.70|Recibió a su hijo.
63.08 64.15|Si esperas a alguien,
64.30 65.45|no apagues la luz.
65.80 67.14|Y si el que se fue eres tú,
67.48 67.92|vuelve.
68.29 69.90|Nadie te va a pedir un discurso.
70.26 70.84|A veces
70.98 72.10|basta con una llamada.
72.47 72.77|Dime,
73.13 74.08|¿a quién esperas tú:
74.44 75.01|a un hijo,
75.35 76.07|a un hermano
76.38 77.03|o a un amigo?
77.40 80.96|Y envíale este video a una mamá que hoy espera una llamada.
81.32 82.28|Sígueme para más."""
O=[]
for l in P.split("\n"):
    t,s=l.split("|"); a,b=map(float,t.split()); w=s.split(); n=[max(1,len(re.findall(r"[aeiouáéíóú]+",x.lower())))+.25*(len(x)>4) for x in w]
    for x,k in zip(w,n): d=(b-a)*k/sum(n); O.append([x,round(a,2),round(a+d,2)]); a+=d
json.dump(O,open("voice/words.json","w"),ensure_ascii=False); print(len(O),"palabras")
