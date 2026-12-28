"""Guion del ep14 con voces. N = Erick. Genera guion.json y voice/<voz>.txt (lo que se pide a ElevenLabs, 1 toma cada uno)."""
import json, re
T = """N|[dramatic] ¿Qué pasaría si trescientos policías rodean tu banco, y tú desapareces?
P1|[shouting, confused] ¡Aquí no hay nadie! Solo… ¿pistolas de juguete?
N|Pasó en Argentina. Esta banda se llevó unos sesenta y cinco millones de soles. La policía no los encontraba. Hasta que los delató la persona menos pensada. Al final te digo quién. [mysterious] Trece de enero de dos mil seis. Un barrio de ricos, cerca de Buenos Aires. Es mediodía, y hace mucho calor. Unos hombres entran a un banco.
G1|[calm, elegant, polite] Buenas tardes. Esto es un robo. Tranquilos, nadie va a salir herido.
N|[tense] Adentro hay veintitrés personas. En minutos, la calle se llena de patrullas. Francotiradores en los techos. Cámaras de televisión. Todo el país mirando. Están atrapados. [mysterious] O eso parecía. El Hombre del Traje Gris habla con la policía. Tranquilo, educado. Y pide algo muy raro.
G2|[polite, amused] Tenemos hambre. Mándenos pizzas. Y gaseosas.
N|Y mira esto. Una de las personas atrapadas cumplía años. ¿Qué hicieron los ladrones? Le cantaron.
C|[singing off-key, cheerful] ¡Que los cumplas feliz!
N|Afuera, la policía creía que estaban nerviosos. Pero solo estaban ganando tiempo. [mysterious] Porque el robo de verdad pasaba abajo, en el sótano. Ahí abrían las cajas de seguridad, una por una. Más de ciento cuarenta. Dólares, oro, joyas.
I|[whispering, hurried] Apúrense. El bote ya está listo.
N|Sí. Un bote. Debajo de un banco. ¿Cómo? Meses antes, ellos habían cavado un túnel. Salía detrás de un mueble del sótano, y llegaba a un desagüe enorme que corre bajo la ciudad. Nunca pensaron salir por la puerta. [tense] Arriba, el teléfono deja de sonar. Pasa una hora. Nadie contesta. Ya son las siete de la noche, y la policía entra.
P2|[shouting] ¡Quietos todos! [confused] ¿Todos quiénes?
N|Los rehenes, sanos y salvos. Los ladrones, ninguno. En el piso, las armas de juguete, bien ordenadas. Y en la pared, una nota.
G3|[amused, like reading a poem] En barrio de ricachones, sin armas ni rencores, es solo plata y no amores.
N|A esa hora, ellos ya navegaban en botes de goma, bajo los pies de trescientos policías. Más adelante los esperaba una camioneta, parada justo encima de una alcantarilla. El plan era perfecto. Sin disparos. Sin heridos. [mysterious] Pero uno de ellos cometió un error, y no fue en el banco. Fue en su casa.
E|[furious] ¿Con que tienes otra? [on the phone, vengeful] Aló, ¿policía? Yo sé quién robó ese banco.
N|Los delató su propia esposa. Uno por uno, fueron cayendo. Les dieron entre nueve y quince años de cárcel. Hoy, todos ellos están libres. [mysterious] Pero falta algo. La mayor parte de la plata nunca apareció. Y dicen que faltan dos ladrones. Les decían el Doc y el Nene. La justicia nunca pudo ponerles nombre. [serious] ¿Tú qué crees? Uno: ellos dos tienen la plata. Dos: ya se la gastaron. Comenta uno o dos. [excited] Próximo capítulo: una empresa vendía pasto de mentira. Y debajo, cavaba un túnel hasta el Banco Central de Brasil. Suscríbete, para que no te pierdas más videos."""
FB = "Sígueme, para que no te pierdas más videos."
V = dict(N="erick", P="policia", G="gris", C="coro", I="ingeniero", E="esposa")
limpio = lambda s: re.sub(r"\[.*?\] ?", "", s).strip(); X = {}; L = []
for l in T.split("\n"):
    k, t = l.split("|"); v = V[k[0]]; X.setdefault(v, []).append(t); L.append([k, v, limpio(t), .06 if k == "N" else .1])
X["erick"].append(FB); json.dump({"cola": .7, "max_pausa": .17, "max_pausa_dialogo": .24, "lineas": L}, open("guion.json", "w"), ensure_ascii=False, indent=1)
for v, t in X.items(): open(f"voice/{v}.txt", "w").write("\n\n".join(t)); print(v, len("\n\n".join(t)))
print(sum(len(l[2].split()) for l in L), "palabras")
