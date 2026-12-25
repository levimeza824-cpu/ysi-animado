import json
T="""N|¿Quién movió la piedra? Había soldados cuidando la tumba. Y aun así, amaneció vacía. A esos soldados les pagaron para mentir. Y días después, Jesús preparó una fogata que escondía un mensaje para Pedro. Al final te digo cuál. Es domingo. Todavía está oscuro. De pronto, la tierra tiembla.|1.7
N|Un ángel baja del cielo y hace rodar la piedra. Los soldados caen al suelo, muertos de miedo.
R1|¡No está! ¡El cuerpo no está!
N|Corren a contarlo. Y los jefes del templo les ponen una bolsa de monedas en la mano.
C1|Digan que se lo robaron mientras dormían.
N|Piénsalo. Si estaban dormidos, ¿cómo sabían quién fue? Afuera de la tumba, María Magdalena llora. Mira adentro, y solo ve las telas dobladas. Entonces un hombre se le acerca. Ella cree que es el jardinero.
S1|¿Por qué lloras?|.17
G1|Se llevaron a mi Señor, y no sé dónde está.
N|Y él le dice una sola palabra.
S2|María.
N|Ella conoce esa voz. Se da la vuelta. Es él. Está vivo.
G2|¡Maestro!
N|Corre a contarlo. Y los discípulos no le creen. Piensan que son locuras. Esa noche, las puertas están cerradas con llave. Y de repente, Jesús está en medio de ellos. Pero falta uno. Tomás.
T1|Si no veo sus manos, no lo creo.
N|Ocho días después, Jesús vuelve. Y va directo hacia él.
S3|Tomás, mira mis manos.
T2|¡Señor mío, y Dios mío!
N|Una mañana, Pedro y sus amigos vuelven del lago sin un solo pez. Alguien les grita desde la orilla.
S4|¡Tiren la red al otro lado!
N|La red casi revienta. ¿Cuántos peces había? La Biblia da el número exacto. Escribe el tuyo ahora, antes de que te lo diga. Pedro salta al agua y nada hasta la orilla. Jesús lo espera con pan, pescado y una fogata. Y Pedro baja la mirada. Lo había negado tres veces.
S5|Pedro, ¿me quieres?
P1|Señor, tú sabes que te quiero.
N|Se lo pregunta tres veces. Una por cada vez que lo negó.
S6|Cuida a mis ovejas.
N|¿Y el mensaje de la fogata? Pedro negó a Jesús calentándose junto a unas brasas. Y Jesús lo perdonó junto a otras brasas. Lo llevó de vuelta al lugar donde falló, para empezar de nuevo. ¿Y los peces? Eran ciento cincuenta y tres. ¿Acertaste? Dime tú. ¿Con quién te identificas hoy? Uno, María, que lloraba. Dos, Tomás, que dudaba. Tres, Pedro, que falló. Comenta tu número. En el próximo capítulo, Jesús sube al cielo. Y luego cae fuego sobre sus amigos. Suscríbete y sígueme para que no te pierdas más videos.|0"""
V=dict(N="mark",R="soldado",C="caifas",S="jesus",G="magdalena",T="tomas",P="pedro"); L=[]
for l in T.split("\n"):
    a=l.split("|"); L.append([a[0],V[a[0][0]],a[1],float(a[2]) if len(a)>2 else (.03 if a[0]=="N" else .02)])
json.dump({"cola":.7,"max_pausa":.15,"max_pausa_dialogo":.24,"lineas":L},open("guion.json","w"),ensure_ascii=False,indent=1)
