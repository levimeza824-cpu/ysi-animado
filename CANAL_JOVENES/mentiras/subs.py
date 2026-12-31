# subtitulos en espanol para revisar. python3 subs.py salida.ass
import sys
L='''0 ¿Y si cada mentira te hiciera un kilo más pesado?
3.28 Nadie lo nota.
4.6 Te ves exactamente igual.
6.56 Lunes. Mamá pregunta: «¿Hiciste la tarea?»
9.55 «¡Sí!» Un kilo más.
11.38 «¿Te lavaste los dientes?»
12.62 «¡Claro!» Otro kilo.
14.42 Tu profe pregunta: «¿Otra vez se la comió el perro?»
17.25 «Los dos perros.»
18.26 Ni siquiera tienes perro.
19.82 Te sientas…
21.3 y la silla se rinde.
22.06 El viernes ya pesas trescientos kilos.
24.75 El bus se inclina hacia tu lado.
26.78 Tu mejor amigo, Leo, se sube al sube y baja…
29.3 y sale del planeta.
30.62 «¡Oye! ¿Estás bien?»
32.06 «Estoy bien.» Uy, esa fue grande.
34.8 ¡Crac!
35.54 Entonces descubres la regla.
37.18 Mentira pequeña, un kilo.
38.86 Mentira grande, mil.
40.58 Y solo la verdad te lo quita.
42.54 Así que decides no mentir nunca más.
44.9 Gran plan. Hasta que ves el camión.
47.34 Sin conductor. Sin frenos.
49.1 ¡Rueda directo hacia Leo!
50.46 Saltas delante, y solo hay una forma de pararlo.
53.14 «¡Me encantan las matemáticas!»
53.98 «¡Nunca llego tarde!»
54.78 «¡Leí los términos y condiciones!»
56.5 Cinco mil kilos.
58.0 ¡Bum! El camión se detiene.
59.74 Tú no te mueves ni un centímetro.
61.14 Leo está temblando. «¿Cómo hiciste eso?»
63.54 Podrías mentir. Solo un kilo más.
65.86 «¿La verdad? Tenía mucho miedo.»
67.8 Y por primera vez en la semana…
69.66 te sientes más ligero.
70.7 Tres mil. Trescientos. Treinta. Cero…
73.78 Espera. ¿Por qué no se detiene?'''.split('\n')
h=lambda s:'%d:%02d:%05.2f'%(s//3600,s//60%60,s%60)
o='''[Script Info]
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: D,Montserrat Black,82,&H00FFFFFF,&H00301C14,&H00000000,0,1,6,0,2,120,120,46
[Events]
Format: Layer,Start,End,Style,Text
'''
P=[(float(a),b) for a,b in (l.split(' ',1) for l in L)]
for i,(a,b) in enumerate(P):o+=f'Dialogue: 0,{h(a)},{h(P[i+1][0] if i+1<len(P) else 77.2)},D,{b}\n'
open(sys.argv[1],'w').write(o)
