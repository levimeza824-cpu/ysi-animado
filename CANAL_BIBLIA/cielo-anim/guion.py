import json
T="""P1|Vi a mi mejor amigo subir al cielo. Diez días después, me cayó fuego encima. Y no me quemé.|.12
P2|Y dos hombres de blanco nos dejaron una promesa que todavía no se cumple. Al final te la digo.|.25
M1|Señor, llevas cuarenta días con nosotros. ¿Ahora sí vas a ser el rey?|.2
S1|Eso no les toca saberlo, Mateo. Pero van a recibir poder.|.18
T1|¿Poder? ¿Nosotros? Si somos pescadores.|.2
S2|Cuenten lo que vieron, hasta el último rincón de la tierra. Yo voy a estar con ustedes, todos los días.|1.6
J1|Pedro, mira sus pies. ¡Ya no toca el suelo!|.12
P3|¡Señor! ¡No te vayas!|3.4
M2|Lo tapó una nube. Ya no lo veo.|.9
H1|Amigos, ¿por qué siguen mirando al cielo?|.15
T2|¿Y ustedes quiénes son?|1.5
J2|Cierren la puerta. Somos ciento veinte aquí adentro.|.18
A1|Mi hijo dijo que esperáramos. Vamos a orar.|1.8
T3|Ya van nueve días, Pedro. ¿Y si se olvidó de nosotros?|.18
P4|Yo lo negué tres veces, y él no se olvidó de mí. Yo espero.|.8
M3|¿Oyen eso? Parece un huracán.|.12
J3|¡Pero viene de adentro de la casa!|2.6
T4|¡Pedro! ¡Tienes fuego en la cabeza!|.12
P5|¡Y tú también! Pero no quema.|.2
A2|No tengan miedo. Es lo que él prometió.|2.0
E1|Yo vengo de Egipto. ¡Y ese hombre está hablando en mi idioma!|.12
R1|¡Y yo vengo de Roma, y también le entiendo!|.12
B1|¡Bah! ¡Lo que están es borrachos!|.12
P6|¿Borrachos? ¡Si son las nueve de la mañana!|.15
P7|Hace unas semanas, una criada me preguntó por él, y tuve miedo. Hoy ya no. ¡Jesús está vivo! ¡Nosotros lo vimos!|1.4
V1|¿Y ahora qué hacemos?|.18
P8|Cambien de vida, y bautícense. Dios los perdona.|1.6
T5|Juan, ¿cuántos creyeron hoy? ¿Treinta? ¿Trescientos?|1.7
J4|Tres mil, Tomás. ¡En un solo día!|1.0
P9|¿Y la promesa? Esto nos dijeron en el monte.|.15
H2|Jesús va a volver, igual que lo vieron irse.|.9
P10|Por eso dejamos de mirar al cielo, y salimos a contarlo.|.18
P11|Ahora dime tú. Si Jesús volviera hoy, ¿qué harías primero? A, le pides perdón. B, le das las gracias. Comenta tu letra.|.4
Q1|¡Voy a encontrar a todos los que siguen a Jesús!|1.2
S3|Saulo, ¿por qué me persigues?|.3
P12|Suscríbete y comenta, para que no te pierdas más videos.|0"""
V=dict(P="pedro",M="mateo",S="jesus",T="tomas",J="juan",H="blanco",A="maria",E="egipto",R="roma",B="burlon",V="hombre",Q="saulo"); L=[]
for l in T.split("\n"): a=l.split("|"); L.append([a[0],V[a[0][0]],a[1],float(a[2])])
json.dump({"cola":.7,"max_pausa":.15,"max_pausa_dialogo":.24,"lineas":L},open("guion.json","w"),ensure_ascii=False,indent=1)
