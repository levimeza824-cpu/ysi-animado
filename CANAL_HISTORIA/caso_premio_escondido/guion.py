# Guion con voces, sin narrador. Saca guion.json (YouTube) y fb/guion.json (las dos frases "sígueme").
import json
G=[l.split("|") for l in """T1|tomas|¿Me estás pidiendo el divorcio? ¿Así, de la nada?|.1
D1|diana|Firma, Tomás. No preguntes.|.08
T2|tomas|¡Son años de casados! ¿Hay otro hombre?|.1
D2|diana|No. No hay otro.|.16
D3|diana|Hay algo peor. Quédate, y mira lo que le escondí.|.25
R1|rosa|¡Diana! ¡Los números! ¡Ganamos la lotería!|.08
D4|diana|No juegues con eso, Rosa.|.08
R2|rosa|¡Míralos! ¡Te tocan más de cuatro millones de soles! ¡Un cheque cada año, durante veinte años!|.08
D5|diana|Baja la voz.|.1
R3|rosa|¿Qué pasa? ¿No vas a llamar a tu esposo?|.12
D6|diana|Mi esposo no se puede enterar. Nunca.|.12
R4|rosa|¿Le vas a mentir en su cara?|.1
D7|diana|Le voy a pedir el divorcio. Antes de que llegue el primer cheque.|.25
D8|diana|Mamá, van a llegar unas cartas a tu casa. No las abras.|.1
M1|mama|¿Cartas de quién?|.1
D9|diana|De la lotería.|.14
M2|mama|¿Y Tomás lo sabe?|.12
D10|diana|Si él pregunta, tú no sabes nada.|.12
M3|mama|Me estás pidiendo que le mienta a tu esposo. Hija, los secretos siempre encuentran la puerta.|.22
R5|rosa|Si esta novela te está gustando, suscríbete aquí arriba. Y ahora mira cómo le miente en su cara.|.22
T3|tomas|Ya está. Firmé. ¿Hay algo que deba saber, Diana?|.1
D11|diana|Nada. Ya te lo dije todo.|.1
T4|tomas|Mírame a los ojos. ¿Nada de dinero? ¿Nada escondido?|.12
D12|diana|¿Qué te voy a esconder, Tomás? Si no tenemos nada.|.14
T5|tomas|Entonces, que te vaya bien.|.16
D13|diana|Me va a ir muy bien.|.3
T6|tomas|¿Una carta para Diana? ¿Aquí? Compramos su premio de lotería. ¿Qué premio?|.75
T7|tomas|¿Cuándo ganaste, Diana?|.12
D14|diana|¿Quién te dijo?|.08
T8|tomas|¡Contéstame! ¿Antes o después de pedirme el divorcio?|.18
D15|diana|Antes.|.12
T9|tomas|¿Cuánto antes?|.2
D16|diana|Once días.|.2
T10|tomas|Once días. Dormiste a mi lado, siendo millonaria, y no me dijiste nada.|.1
D17|diana|¡Ese dinero es mío!|.1
T11|tomas|Eso lo va a decidir un juez.|.3
T15|tomas2|Suegra, míreme. ¿Usted también lo sabía?|.12
M4|mama2|Yo se lo advertí, hijo. Los secretos siempre encuentran la puerta.|.3
J1|juez|Señora, ¿por qué no declaró el premio?|.1
D18|diana|¡Porque fue un regalo de mi compañera!|.06
T12|tomas|¡Mentira! ¡Me miraste a los ojos, y me dijiste que no había nada!|.06
J2|juez|¡Silencio! Señora, no le creo lo del regalo. Usted lo ocultó a propósito.|.1
D19|diana|¡Yo tenía mis razones! ¡Tenía miedo de perderlo todo!|.06
T13|tomas|¡Y yo tenía derecho a saber la verdad!|.14
D20|diana|Está bien. Le doy la mitad.|.14
J3|juez|La mitad era si decía la verdad. Ahora, todo es de él.|.12
D21|diana|¿Todo?|.12
J4|juez|Hasta el último centavo.|.2
D23|diana2|Lo perdí todo, por once días de silencio.|.2
R8|rosa2|¡Ay, amiga! Perdiste más de cuatro millones de soles, por no decir la verdad.|.25
T14|tomas|A: el juez hizo lo justo.|.1
D22|diana|B: quitarme todo fue demasiado.|.1
R6|rosa|Comenta A o B. Y envíale este video por WhatsApp a tu pareja, y pregúntale si te lo contaría.|.25
W1|mujer|Sorpresa. Todavía estoy viva.|.3
R7|rosa|Suscríbete, para que no te pierdas el próximo caso.|.1""".split("\n")]
L=[[a,b,c,round(max(.0,float(d)-(.1 if float(d)<.7 else 0)),2)] for a,b,c,d in G]
json.dump({"cola":1.0,"max_pausa":.17,"max_pausa_dialogo":.24,"lineas":L},open("guion.json","w"),ensure_ascii=False,indent=1)
json.dump({"cola":.5,"max_pausa":.17,"max_pausa_dialogo":.24,"lineas":[["R5","rosafb",L[19][2].replace("suscríbete","sígueme"),.3],["R7","rosafb",L[-1][2].replace("Suscríbete","Sígueme"),.3]]},open("fb/guion.json","w"),ensure_ascii=False,indent=1)
print(sum(len(l[2].split()) for l in L),"palabras")
