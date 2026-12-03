# Ficha de estilo: "historia real con clips de IA" (referencia: El Caballero Legendario, Nueva York)

Medido en `referencia.mp4` = parteA (40,57 s) + parteB (38,63 s) unidas. Entre las dos partes se perdió un trozo corto (en la unión se ve "LENAPE" → destello → "SUYA"); se mide como un corte más.
Archivos: `cortes.txt`, `analisis/medidas.json`, `transcripcion.tsv`, `words.json`, `frames_1s/`, `frames_cortes/`, `analisis/movimiento.json`.

## 1. Datos técnicos
| Dato | Medido |
|---|---|
| Duración | 79,23 s (las dos partes) |
| Formato | 9:16, 720×1280 (así vino de TikTok; para publicar: 1080×1920) |
| fps | 30 |
| Volumen | −14,3 / −14,1 LUFS (parte A / B); rango de volumen 1,1–1,5 LU (muy parejo) |

## 2. Ritmo (32 planos)
| Medida | Valor |
|---|---|
| Duración del plano | media **2,48 s**, mediana 2,33 s, mín. 1,20 s, máx. 6,33 s |
| Primer plano | **6,33 s** (es el gancho: ciudad que se transforma en bosque) |
| Por tercios | 0–26 s: 2,60 s · 26–53 s: **2,29 s** (lo más rápido: llegada de los holandeses y el trueque) · 53–79 s: 2,55 s |
| Plano más largo después del gancho | 4,20 s (Nueva Ámsterdam, cuando la historia "respira") |
| Voz | **3,3 palabras por segundo**, casi sin pausas: el hueco más largo sin subtítulo dura 0,50 s |

## 3. Imagen y movimiento
- **Todo son clips de video generados con IA**, realistas, nada grabado. La gente camina, el agua se mueve y la cámara avanza dentro de cada clip.
- El primer clip es una **transformación (morph)**: Manhattan desde el aire → el mismo paisaje como bosque, entre 1,5 y 3 s.
- La **cámara se mueve muy poco**, porque el movimiento viene del clip y no hay zoom de edición. Medido con flujo óptico en 32 planos:
  - Zoom mediano **0,6 %/s** (6 planos acercan hasta 3,8 %/s, 2 alejan, 24 casi sin zoom).
  - Paneo mediano 0,5 %/s; 5 planos con desplazamiento lateral de ≈4 %/s.
- Sin reencuadres, sin sacudidas y sin punch-in (acercamiento de golpe).
- Encuadres: tomas aéreas y paisajes abiertos (la isla, ríos, barcos), planos medios de personas (lenape, holandeses, multitudes) y primeros planos de objetos (manos con hachas y telas, ollas, alcantarilla).

## 4. Transiciones (31 cambios de plano, **ningún corte seco**)
| Tipo | Veces | Cómo es (medido) |
|---|---|---|
| **Fundido a negro** | 16 (52 %) | baja en 5 cuadros (mediana), negro total 4 cuadros, sube en 6; 4 de 16 suben lento (16–18 cuadros) |
| **Empuje con desenfoque** (zoom/whip) | 7 | 2–4 cuadros de desenfoque de movimiento hacia adentro o de lado |
| **Destello de luz** (light leak cálido) | 6 | 3–4 cuadros de luz blanca y naranja que tapa la imagen |
| **Giro / deslizamiento** | 2 | 3–4 cuadros |
| Entrada del video | — | arranca con un **zoom con desenfoque radial** de 3 cuadros hacia la ciudad |

El fundido a negro va más o menos cada 2 planos (uno cada ≈4,7 s); los otros tipos se reparten entre ellos.

## 5. Subtítulos (medidos en 155 palabras)
| Regla | Valor |
|---|---|
| Unidad | **1 palabra a la vez**, en MAYÚSCULAS, siempre |
| Posición | centrada; centro en **y = 963/1280 (75,3 %)**, x = 360 (centro exacto) |
| Tamaño | mayúsculas de **36–42 px de alto en 1280** (≈3,0–3,3 % del alto); ≈39 px de ancho por letra; la palabra más larga ("RASCACIELOS") ocupa ≈60 % del ancho |
| Letra | palo seco **muy gruesa (Black)**, ancha; la más parecida gratis: *Archivo Black*, *Roboto Black* o *Montserrat Black* |
| Color | **degradado vertical tipo metal**: arriba `#F8FDFC`, medio `#D3D5D5`, abajo `#9C9D9C` |
| Contorno y sombra | contorno oscuro fino (≈2–3 px, casi negro) + sombra suave hacia abajo |
| Animación | **ninguna**: la palabra aparece y desaparece de golpe; dura lo que dura en la voz (mediana 0,27 s, desde 1 cuadro hasta 0,9 s) |
| Resaltados | ninguno: todas las palabras son iguales (sin color ni emojis) |
| Huecos | 22 huecos sin texto de 0,13–0,50 s (respiraciones y transiciones) |

## 6. Textos y gráficos
Solo los subtítulos. No hay título, emojis, flechas, barra de progreso, logo ni stickers. El único texto dentro de la imagen es parte de la escena (un cartel "NEW YORK" en la toma del duque).

## 7. Color
- Paleta (8 grupos de 79 cuadros, sin la franja del texto):
  - `#181A0F` 24 % (sombras verdosas)
  - `#494724` 18 % y `#79734E` 13 % (verdes oliva y tierra)
  - `#1A75BC` 12 % y `#5CA9DC` 10 % (cielo y agua)
  - `#B2A185` 9 % (arena)
  - `#C9D5D9` 7 % (nubes)
  - `#254458` 7 % (agua oscura)
- Saturación media **0,54** (alta), contraste (desviación de L) 22,7, negros p2 = 2,7, blancos p98 = 85,1, brillo medio 40,6/100.
- Look: **sol fuerte de mediodía, cielo azul intenso, verdes saturados**, "documental de verano". Solo 1 escena de noche (lobos y luna).

## 8. Audio
- **Voz** en off continua, casi sin pausas; es la de mayor volumen.
- **Música** de fondo pareja todo el video, ≈**15 dB debajo de la voz** (las pausas quedan en −34 dB contra la voz en −18,6 dB de mediana). No pude identificar qué música es: el pulso más fuerte en graves es de 1,27 s, sin un ritmo claro.
- **Efectos**: el agudo (4–12 kHz) en los cortes no sube más que en cualquier punto al azar (+19 contra +19 dB), así que **no hay whoosh claro**. En 6 transiciones (destellos y empujes en 11,6 / 16,6 / 39,3 / 40,7 / 47,4 / 69,8 s) los graves suben +13 a +22 dB contra +6 al azar: hay un **golpe grave (boom)** en algunas transiciones.

## 9. Estructura
1. **Gancho (0–3 s):** "¿Sabías que Nueva York, la ciudad más famosa del mundo, antes era una isla de puro bosque…?", sobre una toma aérea de la ciudad que se vuelve bosque. Pregunta + contraste antes/ahora en la primera imagen.
2. **Desarrollo en orden de tiempo:**
   - Cómo era (osos, lobos, el nombre Manhattan).
   - Quién vivía ahí (los lenape: pesca, caza, siembra, ostras, castores).
   - Llegan los holandeses: el trato, Nueva Ámsterdam, el muro que da nombre a Wall Street, el camino que se vuelve Broadway.
   - Llegan los ingleses: Nueva York.
   - Millones de inmigrantes, rascacielos.
3. **Cierre (76–79 s):** un dato que sigue vivo hoy y te incluye: "los ríos de Manhattan siguen corriendo **bajo tus pies**", sobre una toma que baja de la calle a un túnel con río. Sin pedir likes ni suscripción, sin logo.

## 10. REGLAS FIJAS vs. lo que cambia en cada video
**Fijo (el estilo):**
- 9:16 a 30 fps; clips realistas de IA con sol fuerte y colores saturados.
- Un plano cada 2,3–2,5 s (el primero más largo, de 5–6 s, con transformación antes/ahora).
- Nunca corte seco:
  - Fundido a negro (5+4+6 cuadros) en la mitad de los cambios.
  - El resto: empuje con desenfoque, destello cálido o giro, de 2–5 cuadros.
- Subtítulo de 1 palabra en MAYÚSCULAS: letra Black, degradado metal `#F8FDFC`→`#9C9D9C`, contorno oscuro, sombra, centro al 75,3 % del alto, ≈3,2 % de alto, sin animación.
- Voz rápida (≈3,3 palabras/s) sin pausas, música ≈15 dB abajo, −14 LUFS.
- Gancho "¿Sabías que…?" con contraste antes/ahora; cierre con un dato que sigue hoy, sin pedir nada.

**Cambia en cada video:**
- El tema (lugar o historia) y las escenas de cada clip.
- Cuáles transiciones van con golpe grave (en la referencia, las de destello y empuje).
- La duración exacta (la referencia dura 79 s; nuestro canal pide 60–65 s).
- La música.
- Si hay escena de noche.

## 11. Lo que no pude medir o no sé
- **Transcripción:** leída de los subtítulos del video, cuadro a cuadro. No usé audio a texto: Whisper no se puede descargar aquí y ElevenLabs cobra créditos.
  - Faltan unas 10 palabras cortas que duraban 1 cuadro ("las", "de", "un").
  - Hay 2 palabras dudosas: "(PES?)CABAN" y "BALARON" (en pantalla dice así; probablemente "pescaban" y "talaron"). "MANAJATA" es como sale escrito.
- **El programa de IA** que generó los clips y **la música**: no se pueden saber desde el video.
- **El nombre exacto de la letra:** no lo sé, solo propongo las más parecidas.
