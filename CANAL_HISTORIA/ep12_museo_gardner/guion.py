# Guion del ep12 con voces. N = Erick. Genera guion.json y narrador.txt (con indicaciones de actuación).
import json,re
N=[
"[dramatic] Dos policías tocan tu puerta a la una de la madrugada. ¿Les abrirías?",
"Este guardia les abrió. Y fue el error más caro de su vida. ¡Porque no eran policías! En ochenta y un minutos se llevaron más de mil setecientos millones de soles. Nunca los atraparon. Y en una sala pasó algo que nadie puede explicar. Al final te lo cuento. [mysterious] Boston, mil novecientos noventa. En el museo Gardner solo hay dos guardias para cuidar miles de tesoros. El falso policía mira fijo al primero.",
"Y ahí estaba el truco. En ese escritorio estaba el único botón de alarma. Llaman al otro guardia. Y también lo esposan.",
"Los envuelven con cinta, y los dejan atados en el sótano. Ahora el museo entero es de ellos. [tense] Suben a oscuras, sin prisa. Arrancan un Rembrandt: un barco peleando contra la tormenta. Es el único mar que pintó en su vida. Y lo cortan de su marco, con una cuchilla. Después se llevan un Vermeer. Hoy es el cuadro robado más valioso del mundo. Pero mira qué raro. También cargan un vaso viejo de bronce. Y un águila de metal, que era solo el adorno de una bandera.",
"Ochenta y un minutos después, salen con trece obras. Y desaparecen en la noche. [serious] Los guardias pasan horas atados. En la mañana llega la policía. Esta vez, la de verdad.",
"El FBI siguió miles de pistas. Años después dijo que ya sabía quiénes eran los ladrones, y que habían muerto. Pero nunca dio sus nombres. ¿Y los cuadros? La pista se pierde en otra ciudad, Filadelfia. Hoy, el museo ofrece unos treinta y cuatro millones de soles a quien ayude a recuperarlos. Y si vas, los marcos siguen en la pared. Vacíos. Esperando. [mysterious] Y ahora sí, la sala que nadie puede explicar. El museo tenía sensores que anotaban cada paso. Arriba marcaron a los ladrones, sala por sala. Pero abajo, de otra sala, también robaron un cuadro pequeño. Y ahí, durante el robo, los sensores no marcaron a nadie. El último en pasar fue un guardia, en su ronda, antes del robo. Él siempre dijo que era inocente, y nunca lo acusaron. También dicen que el sensor pudo fallar. ¿Y el marco de ese cuadro? Apareció vacío, sobre la silla del jefe de seguridad. [serious] Ahora dime tú. ¿Dónde están los cuadros? Uno: escondidos en alguna casa. Dos: ya los destruyeron. Comenta uno o dos. Y escribe qué misterio quieres ver en el próximo video. Suscríbete y activa la campanita para no perdértelo."]
D=[("P1A","jefe","Policía de Boston. Recibimos un aviso. ¡Abra la puerta!"),("P2A","gordo","Yo a ti te conozco. Aléjate del escritorio."),("G1","guardia","¿Por qué me arrestan?"),
("P1B","jefe","No es un arresto. Caballeros, ¡esto es un robo!"),("P1C","jefe","¿Y eso para qué lo quieres?"),("P2B","gordo","No sé. Me gustó."),("R1","oficial","¿Hay alguien aquí abajo?")]
q=lambda s:re.sub(r"\[.*?\] ?","",s).strip()
X=["Y pasaron de largo frente a cuadros mucho más caros. ¿Eran expertos, o no sabían lo que hacían? Antes de irse, se llevan hasta el video de seguridad. Pero olvidaron algo.","La dueña dejó escrito que nada se podía cambiar de lugar.","Y la computadora guardó una copia que los ladrones no vieron."]   # 2.ª toma de Erick (erick2)
L=[]; o=["N","P1A","N","P2A","N","G1","P1B","N","P1C","P2B","N","R1","N"]; it=iter(N); d={x[0]:x for x in D}
for k in o: L.append(["N","erick",q(next(it)),.06] if k=="N" else [k,d[k][1],d[k][2],.08])
M=[]
for l in L:   # las frases de la 2.ª toma entran en su sitio
    if l[2].startswith("Ochenta y un minutos después"): M.append(["N","erick2",X[0],.08])
    if "Esperando. " in l[2]:
        a,b=l[2].split("Esperando. "); b1,b2=b.split("cada paso. "); M+=[["N","erick",a+"Esperando.",.08],["N","erick2",X[1],.1],["N","erick",b1+"cada paso.",.08],["N","erick2",X[2],.1],["N","erick",b2,l[3]]]
    else: M.append(l)
L=M
json.dump({"cola":.9,"max_pausa":.17,"max_pausa_dialogo":.24,"lineas":L},open("guion.json","w"),ensure_ascii=False,indent=1)
open("narrador.txt","w").write("\n\n".join(N)); print(len("\n\n".join(N)),sum(len(l[2].split()) for l in L))
