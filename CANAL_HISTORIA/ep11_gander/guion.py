# Guion del ep11 con voces. N = Erick. Genera guion.json y narrador.txt (con indicaciones de actuación).
import json,re
N=[
"[dramatic] Imagina que vives en un pueblito, y de pronto el cielo se llena de aviones gigantes. Uno. Diez. ¡Treinta y ocho! Y todos aterrizan en tu casa. Adentro vienen casi siete mil desconocidos. No tienen maletas, ni cama, ni saben dónde están. ¿Tú les abrirías la puerta? Este pueblo lo hizo. Y en el avión de vuelta pasó algo que todavía hoy cambia vidas. Al final te lo cuento. [tense] Once de septiembre de dos mil uno. Atacan Estados Unidos, y el país cierra todo su cielo. Cientos de aviones están sobre el océano. No pueden seguir. Y a muchos no les alcanza el combustible para volver. Entonces, treinta y ocho pilotos reciben la misma orden.",
"Gander. Un pueblo de unos diez mil habitantes, en una isla de Canadá. Los aviones aterrizan uno detrás de otro. Pero nadie puede bajar. Pasan cinco horas. Diez. Hay un avión que espera veintiocho. Y afuera, el alcalde se hace una pregunta.",
"[warm] La respuesta la dio el pueblo entero. Los choferes de los buses escolares estaban en huelga.",
"Y manejaron toda la noche. Las escuelas y las iglesias se volvieron dormitorios. Las farmacias regalaron las medicinas. Los vecinos cocinaron tanto que la comida ya no cabía. ¿Sabes dónde la guardaron? En la pista de hockey. ¡El refrigerador más grande del país! Y cuando se acabaron las camas, la gente abrió su propia casa.",
"[mysterious] Pero alguien se acordó de otros pasajeros. Los que nadie veía. En la bodega de los aviones había perros, gatos, y hasta dos monos bonobo que iban a un zoológico. Una mujer llamada Bonnie se arrastró entre las maletas, en la oscuridad, para llevarles agua y comida.",
"[warm] Y en uno de los refugios, un inglés llamado Nick le habló a una desconocida.",
"Ella era Diane, de Texas. Un año después, se casaron. ¿Y la luna de miel? Volvieron a la isla donde se conocieron. [moved] Pasaron unos cinco días, y el cielo se abrió. Había gente de noventa y cinco países. Llegaron como extraños, y se fueron llorando, abrazados. Y ahora sí, el avión de vuelta. En pleno vuelo, una pasajera tomó el micrófono.",
"Pasaron una hoja, asiento por asiento. Al aterrizar, ya habían prometido unos cincuenta mil soles para becas. Ese fondo siguió creciendo. Hoy pasa los tres millones de soles. Y más de trescientos jóvenes han ido a estudiar gracias a él. Todo empezó con un plato de comida, para un desconocido. [serious] Ahora dime la verdad. Si siete mil desconocidos llegaran hoy a tu barrio, ¿qué harías? Uno: les abro mi casa. Dos: les llevo comida, pero a mi casa no entran. Comenta uno o dos. Y escribe qué historia quieres ver en el próximo video. Suscríbete y activa la campanita para no perdértelo."]
D=[("K1","control","Todos los aviones, ¡bajen en Gander!"),("A1","alcalde","¿Qué hacemos con siete mil personas?"),("H1","chofer","La huelga puede esperar. ¡Suban, suban!"),
("V1","vecina","Pasen, báñense. Aquí hay café."),("B1","bonnie","Tranquilo, pequeño. Ya no estás solo."),("I1","nick","¿Puedo usar la cama de al lado?"),("Y1","diane","Claro. Está libre."),("P1","pasajera","Hagamos algo por los hijos de esta gente.")]
q=lambda s:re.sub(r"\[.*?\] ?","",s).strip()
L=[]; o=[["N"],["K1"],["N"],["A1"],["N"],["H1"],["N"],["V1"],["N"],["B1"],["N"],["I1","Y1"],["N"],["P1"],["N"]]; it=iter(N); d={x[0]:x for x in D}
for g in o:
    for k in g:
        if k=="N": L.append(["N","erick",q(next(it)),.06])
        else: L.append([k,d[k][1],d[k][2],.08])
json.dump({"cola":.9,"max_pausa":.17,"max_pausa_dialogo":.24,"lineas":L},open("guion.json","w"),ensure_ascii=False,indent=1)
open("narrador.txt","w").write("\n\n".join(N)); print(sum(len(q(n)) for n in N),len("\n\n".join(N)),sum(len(l[2].split()) for l in L))
