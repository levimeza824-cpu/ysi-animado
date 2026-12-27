"""Títulos y descripciones llamativas (pedido del usuario, 4 dic 2026): gancho de curiosidad + llamada a la acción + adelanto de mañana.
Uso: python copys.py  -> escribe copys.json con el texto por red de cada short."""
import json

D = {
"centavo": dict(
  title="¿$1 MILLÓN hoy o 1 CENTAVO que se duplica? 🤯 Casi todos eligen MAL",
  body="Te doy a elegir: un millón de pesos HOY… o un centavo que se duplica cada día durante 30 días 🪙\n\nEl día 20 apenas tienes unos $5,000 y parece que perdiste. Pero lo que pasa en los últimos 10 días lo cambia TODO 😳",
  cta="👇 Antes de ver el final: ¿cuál elegiste tú? Escríbelo en los comentarios.\n🔁 Mándaselo al amigo que siempre elige rápido.",
  manana="⏭️ Mañana: lo que de verdad te cuesta pagar solo el MÍNIMO de tu tarjeta 💳",
  tags="#finanzaspersonales #dinero #interescompuesto #ahorro"),
"tarjeta": dict(
  title="Pagas SOLO el mínimo de tu tarjeta… mira cuánto terminas pagando 💳😱",
  body="Debes $10,000 en tu tarjeta y pagas solo el mínimo cada mes. Parece responsable, ¿verdad? 🤔\n\nEl banco hizo la cuenta por ti… y el número final es tan grande que nadie te lo dice en voz alta 😬",
  cta="👇 ¿Cuánto es tu pago mínimo? Escríbelo en los comentarios.\n📌 Guárdalo antes de tu próximo pago.",
  manana="⏭️ Mañana: pides $3,000 en una APP… y terminas debiendo más de DIEZ veces eso 📱",
  tags="#finanzaspersonales #dinero #tarjetadecredito #deudas"),
"app": dict(
  title="Pidió $3,000 en una APP y terminó debiendo $34,000 📱🚨",
  body="Te prestan $3,000 en 5 minutos, sin buró, sin papeles. Suena perfecto… hasta que llega el primer cobro 😰\n\nEn este video ves mes a mes cómo una deuda chiquita se convierte en una bola de nieve.",
  cta="👇 ¿Conoces a alguien que cayó en esto? Etiquétalo o mándale este video, puede salvarle el mes.\n💬 Comenta \"YO\" si te han ofrecido uno.",
  manana="⏭️ Mañana: tu café de cada mañana… ¿te está costando una CASA? ☕🏠",
  tags="#finanzaspersonales #dinero #prestamos #deudas"),
"cafe": dict(
  title="Tu CAFÉ de cada mañana te está costando una CASA ☕🏠 (haz la cuenta)",
  body="$50 al día no es nada… ¿o sí? ☕\n\nHicimos la cuenta de cuánto vale ese café si en vez de tomártelo lo pones a trabajar 20 años. El resultado te va a hacer mirar tu taza diferente 👀",
  cta="👇 ¿Cuál es TU gasto hormiga? Confiésalo en los comentarios.\n🔁 Compártelo con quien no vive sin su café.",
  manana="⏭️ Mañana: si tuvieras UN MILLÓN en el banco, ¿cuánto te pagaría cada día sin trabajar? 💰",
  tags="#finanzaspersonales #dinero #ahorro #gastohormiga"),
"millon": dict(
  title="Si tuvieras UN MILLÓN en el banco… ¿cuánto ganarías cada día SIN trabajar? 💰",
  body="Imagina que mañana tienes un millón de pesos guardado y no lo tocas 💰\n\n¿Cuánto te pagaría cada día mientras duermes? La respuesta es la diferencia entre trabajar por dinero… y que el dinero trabaje por ti 😏",
  cta="👇 Adivina el número ANTES de ver el video y escríbelo en los comentarios.\n💬 ¿Qué harías tú con ese dinero diario?",
  manana="⏭️ Mañana: un celular \"en pagos chiquitos\"… ¿trampa o ganga? 📲",
  tags="#finanzaspersonales #dinero #invertir #libertadfinanciera"),
"celular": dict(
  title="Celular de $12,000 por \"solo\" $400 a la semana… ¿TRAMPA? 📲🤔",
  body="\"Llévatelo hoy por solo $400 a la semana\" 📲\n\nSuena a ganga, pero nadie te dice cuántas semanas son ni cuánto pagas al final. Hicimos la cuenta… y casi te alcanzaba para DOS celulares 😳",
  cta="👇 ¿Te ha pasado? Cuéntanos qué compraste en \"pagos chiquitos\".\n📌 Guárdalo para la próxima vez que te ofrezcan uno.",
  manana="⏭️ Mañana: por qué guardar dinero bajo el colchón te hace más POBRE cada año 🛏️🔥",
  tags="#finanzaspersonales #dinero #ahorro #compras"),
"inflacion": dict(
  title="Guardar dinero bajo el COLCHÓN te hace más POBRE 🛏️🔥 (sin gastar nada)",
  body="No lo tocas, no lo gastas, nadie te lo roba… y aun así cada año vale menos 🛏️\n\nHay un ladrón silencioso que se lleva tu dinero sin abrir el colchón. En este video ves cuánto se lleva en 10 y 20 años 😬",
  cta="👇 ¿Tienes dinero guardado en casa? Comenta cuánto tiempo lleva ahí.\n🔁 Mándaselo a tu mamá o abuela, seguro guardan dinero así.",
  manana="⏭️ Mañana: dos amigos ahorran LO MISMO… pero uno termina con 4 millones más ⏳",
  tags="#finanzaspersonales #dinero #inflacion #ahorro"),
"empezar": dict(
  title="Dos amigos ahorran LO MISMO… uno termina con 4 MILLONES más ⏳🤯",
  body="Ana y Beto ahorran exactamente lo mismo cada mes. La única diferencia: Ana empieza 10 años antes ⏳\n\n¿Cuánto pueden valer 10 años? Spoiler: mucho más de lo que imaginas 😳",
  cta="👇 ¿Tú eres Ana o Beto? Dinos a qué edad empezaste a ahorrar.\n🏷️ Etiqueta al amigo que siempre dice \"empiezo el lunes\".",
  manana="⏭️ Mañana: si compras UN boleto de lotería cada semana… ¿cuándo ganarías? 🎟️",
  tags="#finanzaspersonales #dinero #interescompuesto #invertir"),
"loteria": dict(
  title="Compras UN boleto de lotería cada semana… ¿cuándo ganarías? 🎟️ (te va a doler)",
  body="Un boleto por semana, todas las semanas, sin fallar 🎟️\n\nHicimos la cuenta de cuánto tardarías en ganar en promedio… y de lo que tendrías si ese dinero lo hubieras invertido. Las dos respuestas te van a sorprender 😳",
  cta="👇 ¿Alguna vez has ganado algo en la lotería? Cuéntanos.\n🔁 Compártelo con quien juega cada semana.",
  manana="⏭️ Mañana: en qué se te va el AGUINALDO… y cuánto podría valer 🎁",
  tags="#finanzaspersonales #dinero #loteria #ahorro"),
"aguinaldo": dict(
  title="¿En qué se te va el AGUINALDO? 🎁 Invertido podría valer casi $700,000",
  body="Llega diciembre, llega el aguinaldo… y en enero ya no queda nada 🎁\n\n¿Y si cada año pusieras ese aguinaldo a trabajar? Hicimos la cuenta a 10, 20 y 30 años. El último número no te lo vas a creer 👀",
  cta="👇 ¿En qué se te va a ti el aguinaldo? Sé honesto en los comentarios.\n📌 Guárdalo para cuando te llegue este año.",
  manana="⏭️ Mañana: cuánto vale DE VERDAD una hora de tu trabajo ⏰",
  tags="#finanzaspersonales #dinero #aguinaldo #invertir"),
"hora": dict(
  title="¿Cuánto vale DE VERDAD una hora de tu trabajo? ⏰ Es menos de lo que crees",
  body="Divides tu sueldo entre tus horas y crees que ya sabes cuánto vale tu hora ⏰\n\nPero hay horas que trabajas para tu empleo… y que nadie te paga. Cuando las cuentas, tu hora vale bastante menos 😬",
  cta="👇 Comenta cuánto tardas en llegar a tu trabajo: ¿cuánto vale TU hora real?\n🔁 Compártelo con quien hace 2 horas de camino.",
  manana="⏭️ Mañana: las suscripciones que olvidaste… y que te cuestan una FORTUNA 📺",
  tags="#finanzaspersonales #dinero #sueldo #ahorro"),
"suscripciones": dict(
  title="5 suscripciones de $200 \"no son nada\"… hasta que ves esta cuenta 📺💸",
  body="Música, películas, una app de ejercicio que abriste dos veces… 📺\n\nComo se cobran solas, nunca las ves salir. Hicimos la cuenta a 10 años y el número asusta. Al final te dejo el truco para recuperar ese dinero ✂️",
  cta="👇 ¿Cuántas suscripciones pagas tú? Cuéntalas y escríbelo.\n📌 Guárdalo y revisa tu estado de cuenta hoy.",
  manana="⏭️ Mañana: el truco de UNA sola división para saber cuándo se duplica tu dinero 🧮",
  tags="#finanzaspersonales #dinero #suscripciones #ahorro"),
"regla72": dict(
  title="El truco de UNA división para saber cuándo se DUPLICA tu dinero 🧮",
  body="Los bancos lo saben, los inversionistas lo usan… y casi nadie te lo enseña 🧮\n\nCon UNA división sabes en cuántos años se duplica tu dinero (o tu deuda 😬). Sin calculadora, en 5 segundos.",
  cta="📌 GUÁRDALO para hacer la cuenta antes de invertir.\n👇 Prueba: ¿en cuántos años se duplica al 8%? Responde antes de ver el video.",
  manana="⏭️ Mañana: compras un auto a crédito… y pagas OTRO auto en intereses 🚗",
  tags="#finanzaspersonales #dinero #invertir #interescompuesto"),
"auto": dict(
  title="Compras un auto a crédito… y pagas OTRO auto en intereses 🚗💸",
  body="\"Sin enganche, cabe en tu sueldo\" 🚗\n\nFirmas feliz… pero nadie te dice el total que vas a pagar. Hicimos la cuenta de un crédito a 5 años y lo que pagas de más alcanzaba para OTRO auto completo 😳",
  cta="🔁 Compártelo con quien está por comprar auto, le puede ahorrar miles.\n👇 ¿Tu auto es a crédito o de contado?",
  manana="⏭️ Mañana: ¿qué pasaría si TODOS sacan su dinero del banco el mismo día? 🏦",
  tags="#finanzaspersonales #dinero #auto #credito"),
"banco": dict(
  title="¿Qué pasa si TODOS sacan su dinero del banco el mismo día? 🏦😱",
  body="Vas al banco, pides tu dinero… y no está 🏦\n\nNo es un robo: es cómo funcionan los bancos. Y no es teoría: en 2023 un banco de Estados Unidos cerró al día siguiente por esto 😱",
  cta="👇 ¿Sabías esto? Comenta SÍ o NO.\n🔁 Compártelo con alguien que guarda todo su dinero en un solo banco.",
  manana="⏭️ Mañana: cuánto cuesta DE VERDAD una cajetilla de cigarros al día 🚬",
  tags="#finanzaspersonales #dinero #bancos #ahorro"),
"cajetilla": dict(
  title="Una cajetilla al día te cuesta MÁS de un millón 🚬💸 Hicimos la cuenta",
  body="\"Es solo una cajetilla\" 🚬\n\nPero hicimos la cuenta de 20 años… y lo que se va en humo alcanzaba para vivir muy distinto. El número final no te lo esperas 😳",
  cta="👇 Comenta cuánto cuesta la cajetilla en tu país.\n🔁 Compártelo con alguien que fuma, puede cambiarle la vida.",
  manana="⏭️ En el próximo video: ¿cuánto le pagas al dueño si rentas 30 años? 🏠",
  tags="#finanzaspersonales #dinero #ahorro #invertir"),
"renta": dict(
  title="Rentas 30 años y le pagas al dueño MÁS de 5 MILLONES 🏠😱",
  body="Pagas la renta cada mes sin pensarlo 🏠\n\nPero hicimos la cuenta de 30 años con una renta que sube cada año… y el total es una locura. Y al final, las llaves siguen siendo del dueño 🔑",
  cta="👇 Comenta: ¿rentas o tienes casa propia?\n🔁 Compártelo con alguien que está por firmar un contrato de renta.",
  manana="⏭️ En el próximo video: si mañana te despiden, ¿cuántos días aguantas? 😰",
  tags="#finanzaspersonales #dinero #renta #casapropia"),
"despido": dict(
  title="¿Qué pasaría si MAÑANA te despiden? ¿Cuántos días aguantas? 😰💸",
  body="Nadie piensa en esto… hasta que pasa 😰\n\nHicimos la cuenta: sin ahorro, la respuesta da miedo. Pero hay un truco simple que cambia el número por completo, y empieza con tu próximo sueldo 💡",
  cta="👇 Comenta: ¿cuántos días aguantarías tú?\n📌 Guárdalo para empezar este mes.",
  manana="⏭️ En el próximo video: ¿qué pasaría si dejas una deuda sin pagar 5 años? 💀",
  tags="#finanzaspersonales #dinero #ahorro #fondodeemergencia"),
"deuda": dict(
  title="¿Qué pasaría si NO pagas una deuda en 5 años? 💀💸",
  body="\"Luego la pago\"… 💳\n\nHicimos la cuenta de una deuda chica que nadie paga durante 5 años. El número final asusta, y el culpable es el mismo truco que hace ricos a otros 😳",
  cta="👇 Comenta: ¿alguna vez dejaste crecer una deuda?\n🔁 Compártelo con quien dice \"luego la pago\".",
  manana="⏭️ En el próximo video: ¿qué pasaría si compras una casa a crédito y terminas pagando DOS casas y media? 🏡",
  tags="#finanzaspersonales #dinero #deudas #tarjetadecredito"),
"hipoteca": dict(
  title="¿Qué pasaría si compras una casa a crédito? Pagas DOS casas y media 🏡😱",
  body="Una casa de 2 millones… y terminas pagando casi 5 millones 🏦\n\nHicimos la cuenta de un crédito a 20 años y te mostramos a dónde se va tu primer pago. Al final, un truco sencillo que te ahorra más de 800 mil 💡",
  cta="👇 Comenta: ¿tienes o quieres un crédito de casa?\n🔁 Compártelo con quien está por firmar uno.",
  manana="⏭️ En el próximo video: ¿qué pasaría si te pagan UN MILLÓN de pesos en billetes de veinte? 💵",
  tags="#finanzaspersonales #dinero #hipoteca #creditohipotecario"),
"billetes": dict(
  title="¿Qué pasaría si te pagan UN MILLÓN en billetes de $20? 💵😱",
  body="50.000 billetes, 14 horas contando sin parar 💵\n\nPero lo loco viene después: le dimos la vuelta a la cuenta con un solo billete de 20 al día… y el resultado cambia según dónde lo guardes 😳",
  cta="👇 Comenta cuántos años tienes y cuánto te faltaría.\n📌 Guárdalo para empezar hoy.",
  manana="⏭️ En el próximo video: ¿qué pasaría si tu jefe te sube el sueldo cada año… y aun así eres más pobre? 📉",
  tags="#finanzaspersonales #dinero #ahorro #invertir"),
"sueldo": dict(
  title="¿Qué pasaría si te suben el sueldo cada año… y eres MÁS pobre? 📉😱",
  body="Te suben el sueldo cada año y aun así no te alcanza 🤔\n\nHicimos la cuenta de 10 años con aumentos del 5 %… y descubrimos un ladrón silencioso que nadie ve en el recibo de nómina 😳",
  cta="👇 Comenta cuánto te subieron el sueldo este año.\n🔁 Compártelo con quien está por pedir aumento.",
  manana="⏭️ En el próximo video: ¿qué pasaría si nunca más tuvieras que trabajar? ¿Cuánto dinero necesitarías? 🏖️",
  tags="#finanzaspersonales #dinero #inflacion #sueldo"),
"libertad": dict(
  title="¿Qué pasaría si nunca más tuvieras que trabajar? ¿Cuánto necesitas? 🏖️💸",
  body="Dejar de trabajar para siempre tiene un número exacto 🏖️\n\nHicimos la cuenta con una regla que usan los que se retiran temprano… y te mostramos cuánto tendrías que invertir al mes para llegar. Spoiler: empezar tarde sale carísimo 😳",
  cta="👇 Comenta cuánto necesitarías al mes para vivir tranquilo.\n📌 Guárdalo para hacer tu cuenta.",
  manana="⏭️ En el próximo video: ¿qué pasaría si tienes dos deudas y solo $3.000 para pagar? Elegir mal te cuesta caro ⚔️",
  tags="#finanzaspersonales #dinero #invertir #libertadfinanciera"),
"deudas2": dict(
  title="¿Qué pasaría si tienes DOS deudas y solo $3.000? Elegir mal te cuesta $9.000 ⚔️💸",
  body="Dos deudas, poco dinero… ¿a cuál le pagas primero? 🤔\n\nCasi todos eligen la equivocada. Hicimos la cuenta con el mismo dinero y la diferencia son meses y miles de pesos 😳",
  cta="👇 Comenta cuántas deudas tienes.\n📌 Guárdalo para cuando te toque decidir.",
  manana="⏭️ En el próximo video: ¿qué pasaría si guardas $100 cada día? ¿Cuántos años tardas en tener un millón? 💯",
  tags="#finanzaspersonales #dinero #deudas #salirdedeudas"),
"cien": dict(
  title="¿Qué pasaría si guardas $100 CADA DÍA? ¿Cuándo llegas al MILLÓN? 💯",
  body="$100 al día parece poco… pero ¿cuántos años tardas en juntar UN MILLÓN? 🤔\n\nHicimos la cuenta de dos formas: en el colchón y bien invertido. La diferencia es de más de una década 😳",
  cta="👇 Comenta cuánto podrías guardar tú cada día.\n📌 Guárdalo y empieza hoy.",
  manana="⏭️ En el próximo video: ¿qué pasaría si guardas $1 el día 1, $2 el día 2…? ¿Cuánto juntas en un año? 🐷",
  tags="#finanzaspersonales #dinero #ahorro #invertir"),
"reto365": dict(
  title="¿Qué pasaría si guardas $1 el día 1, $2 el día 2… todo el AÑO? 🐷",
  body="Empiezas con UN peso. Al día siguiente, dos. Parece un juego de niños… 🐷\n\nPero al final del año el número te va a sorprender. Y hay un truco para que diciembre no te arruine el reto 😉",
  cta="👇 Comenta \"ME ANIMO\" si empiezas el reto.\n🔁 Compártelo con quien siempre dice que no puede ahorrar.",
  manana="⏭️ En el próximo video: ¿qué pasaría si ganas $12.000 y los repartes con una sola regla? ¿Cuánto queda para ti? 📊",
  tags="#finanzaspersonales #dinero #ahorro #reto365"),
"regla503020": dict(
  title="¿Qué pasaría si ganas $12.000 y los repartes con UNA regla? 📊",
  body="Te pagan y en una semana ya no sabes dónde quedó el dinero… 🤔\n\nHay una regla de 3 números que reparte tu sueldo sin hojas de cálculo. Y el error que casi todos cometen está en el último 😉",
  cta="👇 Comenta qué parte de tu sueldo se te va más rápido.\n📌 Guárdalo para tu próximo día de pago.",
  manana="⏭️ En el próximo video: ¿qué pasaría si guardas $50 la primera semana, $100 la segunda… y no paras? 🎯",
  tags="#finanzaspersonales #dinero #presupuesto #ahorro"),
"reto52": dict(
  title="¿Qué pasaría si guardas $50, luego $100… 52 SEMANAS seguidas? 🎯",
  body="Empiezas con $50 y cada semana subes $50 más. El primer mes juntas apenas $500… 🤔\n\nPero al final del año el número sorprende. Y ojo con diciembre: ahí está la trampa (y cómo evitarla) 😉",
  cta="👇 Comenta si lo empiezas en enero.\n📌 Guárdalo para tu plan de ahorro del próximo año.",
  manana="⏭️ En el próximo video: ¿qué pasaría si mejoras solo 1 % cada día? 📈",
  tags="#finanzaspersonales #ahorro #reto52semanas #dinero"),
"unoxciento": dict(
  title="¿Qué pasaría si mejoras solo 1 % CADA DÍA durante un año? 📈",
  body="1 % parece nada: 10 minutos de lectura, unas monedas guardadas… 🤔\n\nPero en un año no eres el doble de bueno. El número real es mucho más loco. Y al revés, también 😬",
  cta="👇 ¿Cuál es tu 1 % de hoy? Escríbelo en una palabra.\n🔁 Compártelo con alguien que siempre lo deja para el lunes.",
  manana="⏭️ En el próximo video: ¿qué pasaría si inviertes S/ 1.000 al mes durante 30 años? 💰",
  tags="#finanzaspersonales #habitos #ahorro #dinero"),
"mil30": dict(
  title="¿Qué pasaría si inviertes S/ 1.000 al mes durante 30 AÑOS? 💰",
  body="De tu bolsillo salen S/ 360.000. Ni un sol más… 🤔\n\nPero el número final es otra historia. Y lo más loco pasa en los últimos 10 años 😉",
  cta="👇 ¿Cuánto podrías invertir tú al mes? Comenta tu número.\n📌 Guárdalo y compártelo con quien siempre dice \"empiezo el próximo mes\".",
  manana="⏭️ En el próximo video: ¿qué pasaría si abres el negocio más aburrido de tu barrio? 🧺",
  tags="#finanzaspersonales #invertir #interescompuesto #dinero"),
"aburridos": dict(
  title="¿Qué pasaría si abres el negocio MÁS ABURRIDO de tu barrio? 🧺",
  body="Nadie sueña con poner uno de estos negocios… y justo por eso casi nadie lo hace 🤔\n\nHicimos la cuenta de uno con máquinas que trabajan solas. El número sorprende. Y hay 2 más igual de aburridos 😉",
  cta="👇 ¿Qué negocio aburrido de tu barrio siempre tiene clientes? Coméntalo.\n📌 Guárdalo para cuando tengas tu primer ahorro.",
  manana="⏭️ En el próximo video: ¿qué pasaría si firmas un contrato millonario… y terminas en la quiebra? ⚽",
  tags="#negocios #emprendimiento #finanzaspersonales #dinero"),
"quiebra": dict(
  title="¿Qué pasaría si firmas un contrato MILLONARIO… y terminas en la QUIEBRA? ⚽💸",
  body="A los 18 le pagaban S/ 50.000 al mes. A los 40 no tenía ni para el pasaje 😳\n\nNo fue mala suerte: fueron 3 errores que también puedes cometer tú, aunque nunca hayas pateado un balón 👀",
  cta="👇 Con tu primer sueldo grande, ¿qué harías: A) gastarlo o B) guardarlo? Comenta A o B.\n🔁 Compártelo con el amigo que gasta todo el día de pago.",
  manana="⏭️ En el próximo video: ¿cuánto gana Mbappé mientras tú ganas el sueldo mínimo? ⚽",
  tags="#futbol #finanzaspersonales #dinero #ahorro"),
"mbappe": dict(
  title="¿Cuánto gana MBAPPÉ mientras tú ganas el SUELDO MÍNIMO? ⚽💸",
  body="Tú trabajas todo un mes por S/ 1.230… y él gana eso en menos tiempo del que tardas en tomarte un café ☕😳\n\nHicimos la cuenta por día, por minuto y por año. El último número es de otro planeta 👀",
  cta="👇 Comenta cuánto tardas tú en ganar lo que él gana en un minuto.\n🔁 Compártelo con el amigo que es fan de Mbappé.",
  manana="⏭️ En el próximo video: ¿qué pasaría si vendes lo que ya sabes hacer? 💡",
  tags="#futbol #mbappe #sueldominimo #finanzaspersonales"),
"vender": dict(
  title="¿Qué pasaría si lo que haces GRATIS te pagara un SEGUNDO SUELDO? 🎂💸",
  body="Eso que siempre te piden tu familia y tus amigos ya es un negocio… solo que todavía no cobras 👀\n\nHicimos la cuenta con algo tan simple como una torta. El número al mes te va a sorprender 😳",
  cta="👇 Comenta qué sabes hacer tú: alguien en los comentarios puede ser tu primer cliente.\n📌 Guárdalo para hacer los 3 pasos hoy.",
  manana="⏭️ En el próximo video: ¿qué pasaría si guardas tu dinero debajo del colchón cinco años? 🛏️",
  tags="#emprendimiento #negocio #ingresosextra #finanzaspersonales"),
"colchon": dict(
  title="¿Qué pasaría si guardas tu dinero DEBAJO DEL COLCHÓN 5 años? 🛏️💸",
  body="Escondes S/ 10.000, pasan 5 años y siguen ahí, completitos… pero algo ya no es igual 👀\n\nHicimos la cuenta: colchón vs. depósito a plazo. La diferencia te va a doler 😳",
  cta="👇 Comenta dónde guardas tus ahorros tú.\n🔁 Compártelo con quien todavía ahorra en el colchón.",
  manana="⏭️ En el próximo video: ¿qué pasaría si pides un préstamo a un gota a gota? ⚠️",
  tags="#ahorro #inflacion #finanzaspersonales #peru"),
"invito": dict(
  title="¿Qué pasaría si SIEMPRE dices \"invito yo\"? 🍽️💸",
  body="Suena bonito: tú pagas la cena de todos y quedas como el mejor amigo 😎\n\nPero hicimos la cuenta de un año entero… y hay un experimento que muestra que cuando paga otro, todos piden más 👀",
  cta="👇 ¿Tú eres el que invita o el invitado? Comenta A o B.\n🔁 Compártelo con el amigo que siempre dice \"invito yo\".",
  manana="⏭️ En el próximo video: ¿qué pasaría si tu amigo SIEMPRE olvida la billetera? 👛",
  tags="#amigos #ahorro #finanzaspersonales #peru"),
"billetera": dict(
  title="¿Qué pasaría si tu amigo SIEMPRE olvida la billetera? 👛😬",
  body="Una vez es mala suerte. Dos veces al mes… ya es un sistema 🙃\n\nHicimos la cuenta de cuánto te cuesta ese amigo en diez años. El número final no es el que crees 👀",
  cta="👇 ¿Tienes un amigo así: sí o no? Etiquétalo 😅\n🔁 Compártelo en el grupo de amigos.",
  manana="⏭️ En el próximo video: ¿qué pasaría si SIEMPRE compras el 2x1? 🛒",
  tags="#amigos #ahorro #finanzaspersonales #peru"),
"dosxuno": dict(
  title="¿Qué pasaría si SIEMPRE compras el 2x1? 🛒🏷️",
  body="Parece que ahorras… pero llegas a casa con cosas que no pensabas comprar 🙃\n\nTe contamos el truco del cartel del supermercado que hace que la gente compre casi el doble 👀",
  cta="👇 ¿Tú caíste alguna vez: sí o no?\n📌 Guárdalo para tu próxima compra.",
  manana="⏭️ En el próximo video: ¿qué pasaría si pides delivery todos los días? 🛵",
  tags="#supermercado #ofertas #ahorro #finanzaspersonales"),
"delivery": dict(
  title="¿Qué pasaría si pides DELIVERY todos los días? 🛵🍱",
  body="Dos vecinos ganan lo mismo: uno pide por app y el otro lleva táper 🍱\n\nHicimos la cuenta en un año y en cinco… y hay un cobro escondido en la app que casi nadie revisa 👀",
  cta="👇 ¿Tú eres el vecino A o el B?\n🔁 Compártelo con el que pide delivery todos los días.",
  manana="⏭️ En el próximo video: ¿qué pasaría si aceptas la tarjeta que te ofrecen en la caja? 💳",
  tags="#delivery #ahorro #finanzaspersonales #peru"),
"tarjetacaja": dict(
  title="¿Qué pasaría si aceptas la TARJETA que te ofrecen en la caja? 💳🛒",
  body="\"Sáquela ahora y tiene 10 % de descuento\"… firmas en dos minutos y te vas contento 😊\n\nPero hicimos la cuenta, y esa tarjeta te puede cerrar una puerta que ni imaginas 👀",
  cta="👇 ¿Tú te la sacaste: sí o no?\n🔁 Compártelo con quien siempre dice que sí en la caja.",
  manana="⏭️ En el próximo video: ¿qué pasaría si tu vecino se compra un auto nuevo? 🚗",
  tags="#tarjetadecredito #deudas #finanzaspersonales #peru"),
"vecino": dict(
  title="¿Qué pasaría si tu vecino se compra un AUTO NUEVO? 🚗💸",
  body="Dos vecinos ganan lo mismo. Uno estrena auto y el otro ahorra la cuota cada mes 🤔\n\nPasan cinco años… y al final te contamos qué autos manejan los millonarios de verdad 👀",
  cta="👇 ¿Quién es más rico: el vecino A o el B?\n🔁 Compártelo con el que quiere un auto nuevo.",
  manana="⏭️ En el próximo video: ¿qué pasaría si dejas las horas extra para aprender algo? ⏰",
  tags="#autos #ahorro #finanzaspersonales #peru"),
"horasextra": dict(
  title="¿Qué pasaría si dejas las HORAS EXTRA para aprender algo? ⏰📚",
  body="Una persona hace horas extra. La otra usa ese tiempo para aprender algo que se paga mejor 📚\n\nHicimos la cuenta a dos años… y al final te contamos una regla de las horas extra en Perú que casi nadie conoce 👀",
  cta="👇 ¿Qué te gustaría aprender? Coméntalo en una palabra.\n📌 Guárdalo para revisar tu boleta.",
  manana="⏭️ En el próximo video: más cuentas de la vida diaria que nadie te hace 💡",
  tags="#trabajo #horasextra #finanzaspersonales #peru"),
"gotagota": dict(
  title="¿Qué pasaría si pides un préstamo a un GOTA A GOTA? 🌧️💀",
  body="Te prestan S/ 500 al toque, sin papeles y sin preguntas. Solo S/ 25 al día… ¿qué podría salir mal? 👀\n\nHicimos la cuenta y te contamos qué pasa el día que no pagas 😰",
  cta="👇 Comenta si conoces a alguien que cayó en un gota a gota.\n🔁 Compártelo: le puede salvar el mes a alguien.\n📌 Guárdalo para cuando lo necesites.",
  manana="⏭️ En el próximo video: ¿qué pasaría si usas tu CTS para pagar tus deudas? 💼",
  tags="#gotaagota #prestamos #deudas #peru"),
}

COVER_MS = 100  # TikTok: la miniatura va en los primeros 0,2 s

def textos(n):
    c = D[n]
    yt = f"{c['body']}\n\n{c['cta']}\n\n{c['manana']}\n\n🔔 Suscríbete a @Dinero_En_1_Minuto: 1 short nuevo cada día a las 7 PM.\n\n(Ejemplo ilustrativo, antes de impuestos.) {c['tags']} #shorts"
    tk = f"{c['body']}\n\n{c['cta']}\n\n{c['manana']}\n➕ Sígueme para no perdértelo.\n\n{c['tags']} #parati"
    ig = f"{c['title']}\n\n{c['body']}\n\n{c['cta']}\n\n{c['manana']}\n➕ Sígueme para no perdértelo.\n\n{c['tags']} #reels"
    fb = f"{c['title']}\n\n{c['body']}\n\n{c['cta']}\n\n{c['manana']}\n👍 Sigue la página para no perdértelo.\n\n{c['tags']}"
    return dict(title=c["title"], youtube=yt, tiktok=tk, instagram=ig, facebook=fb)

if __name__ == "__main__":
    out = {n: textos(n) for n in D}
    for n, t in out.items():
        assert len(t["title"]) <= 100, n
        assert len(t["tiktok"]) <= 2200 and len(t["instagram"]) <= 2200, n
    json.dump(out, open("copys.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(out))
