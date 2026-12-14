# Ficha del estilo: video de referencia "jarra de los dragones"

Todo lo de esta ficha está medido sobre el video de referencia (`referencia.mp4`); no hay datos supuestos.
Los archivos de trabajo están en esta carpeta: `f1s/` (1 fotograma por segundo), `cands_*.jpg` (fotogramas en cada corte), `subtitulos_medidos.json` (texto y tiempos de cada subtítulo), `stems/` (voz y fondo separados) y `edits.json` (puntos de edición).

## 1. Datos técnicos
| Dato | Valor |
|---|---|
| Duración | 64,90 s |
| Resolución del archivo | 360 × 640 (es una copia reducida; el original seguramente era 1080 × 1920) |
| Formato | 9:16 vertical |
| fps | 30 |
| Volumen total | −14,0 LUFS (pico −2,1 dB) |
| Voz sola | −14,2 LUFS |
| Fondo (música y efectos) | −30,7 LUFS, es decir unos **16,5 LU por debajo de la voz** |

> Todas las medidas en píxeles se dan en 1080 × 1920: lo medido en 360 × 640, multiplicado por 3.

## 2. Ritmo y cortes
- **24 planos** con 23 puntos de edición. Duración por plano: media **2,70 s**, mediana **2,34 s**, mínimo 0,83 s y máximo 6,95 s.
- **Tipos de transición** (vistos en los fotogramas):
  - 2 cortes secos, a los 0,83 s y 3,07 s, los dos dentro del gancho.
  - 16 fundidos cortos de unos **0,3 s** (de 8 a 10 cuadros): 7,43 · 13,5 · 17,87 · 20,4 · 22,57 · 24,07 · 26,9 · 29,7 · 31,87 · 33,07 · 37,23 · 40,43 · 43,63 · 46,03 · 48,65 · 61,7.
  - 4 "vuelos" de cámara: la cámara se desliza rápido de un lugar a otro sin cortar, en 0,2–0,4 s (2,2 · 5,35 · 47,4 · 59,5).
  - 1 fundido muy corto de 0,1 s, a los 55,6 s.
- **Dónde se acelera o se frena:**
  - 0–7 s (gancho): planos de 0,8 a 2,3 s, con cortes secos y vuelos.
  - 7–13 s: un plano largo de 6 s; la cámara recorre la jarra mientras se explica cómo funciona.
  - 17–33 s: planos de 1,2 a 2,8 s, todos unidos por fundidos.
  - 46–48,6 s (clímax, "el palacio era un montón de escombros"): planos de 1,25 a 1,4 s.
  - 48,6–55,6 s (cómo funciona por dentro): un plano largo de 7 s con la cámara girando dentro de la jarra.
  - 59–65 s: vuelo de cámara y luego un corte en sección del suelo, que muestra el terremoto.

## 3. Encuadre y movimiento de cámara
- La cámara está **siempre en movimiento**; no hay ningún plano fijo.
- En los planos medidos con fiabilidad (más de 100 puntos de referencia):
  - **acercamiento lento de +6 a +10 % por segundo** (planos 1, 2, 11, 14, 17);
  - o **alejamiento lento de −1 a −5 % por segundo** (planos 10, 12, 18, 19);
  - con paneo suave de 10 a 110 px/s.
- Hay un alejamiento rápido de −32 % por segundo a los 2,2–3,0 s: pasa del dragón a la sala del trono.
- **Planos largos (6–7 s):** la cámara recorre el decorado 3D con giros grandes (48,6–55,6 s y 7,4–13,5 s).
- **Primeros planos de cara** en los momentos de emoción: el emperador serio (21–22 s) y el inventor detrás de las rejas (38–40 s).
- No hay sacudidas de cámara ni cambios de encuadre digitales: todo el movimiento es de la cámara 3D.

## 4. Subtítulos
- **Se muestran por bloques de 1 a 3 palabras** (no frase completa): 174 bloques; 118 de 1 palabra, 52 de 2 y 4 de 3.
- **Duración de cada bloque:** media 0,37 s, mediana 0,40 s, mínimo 0,13 s y máximo 0,87 s. Cada bloque cambia justo cuando se dice la palabra.
- **Posición:** centrados en horizontal; el centro del texto queda en **y = 1350 px**, es decir al **70,3 % de la altura**. No se mueven en ningún momento del video.
- **Tamaño:** altura de mayúscula ≈ 48 px, equivalente a una letra de **66 px** en Montserrat Black. Medida de control: "The next morning," ocupa 660 px de ancho.
- **Tipo de letra:** la más parecida es **Montserrat Black (peso 900)**. A esa altura de mayúscula da el mismo ancho medido (220 px en la copia de 360 de ancho). Tiene la "a" de dos pisos y la "g" de un piso, igual que en la referencia.
- **Mayúsculas y minúsculas:** normales, como en una frase ("The whole court"), con su puntuación (coma, punto, signo de pregunta).
- **Color:** texto blanco **#FFFFFF**. **Contorno** negro **#000000** de unos 6 px y **sombra** negra desplazada unos 6 px hacia abajo y a la derecha.
- **Sin resaltado:** ninguna palabra va en otro color.
- **Sin animación de entrada:** el bloque aparece completo en 1 cuadro, sin pop ni escala. Verificado cuadro a cuadro.

## 5. Textos y gráficos
- **Ninguno**: no hay título, gancho escrito en pantalla, emojis, flechas, barra de progreso, stickers, logo ni marca de agua.
- Comprobado: ninguna esquina tiene un elemento fijo (todas varían igual que el resto de la imagen).

## 6. Color
- **Paleta principal** (agrupada en 10 colores, de mayor a menor presencia):
  - #67443C (14 %), #9B6C52 (13 %), #352130 (12 %), #3C3C63 (12 %), #706071 (12 %)
  - #EDBB95 (10 %), #9C8C97 (8 %), #CE946F (8 %), #3F5BB5 (7 %), #D8D9DE (5 %)
- **Tonos dominantes:** marrones cálidos y madera, morados y azules oscuros, durazno y dorado.
- **Saturación media** 0,40, **brillo medio** 0,44 y **contraste** (desviación del brillo) 0,164: contraste medio y ambiente cálido de "cuento".
- **Iluminación por escena:**
  - interior dorado (sala del trono);
  - día celeste (ejército);
  - atardecer rosado y naranja (colina);
  - noche azul con luna (de 33 a 46 s);
  - mañana dorada con humo (de 46 a 48 s).
- No hay filtros encima de la imagen: el color viene de la iluminación de cada escena.

## 7. Audio
- **Voz:** narrador en inglés, rápido: **3,6 palabras por segundo** (234 palabras en 64,9 s). Las pausas están recortadas al máximo: la más larga dura 0,16 s y solo 5 pasan de 0,15 s.
- **Fondo** (separado de la voz con un modelo de separación):
  - nivel medio de −38 a −41 dB, **16,5 LU por debajo de la voz**;
  - **sube al final**: de −38 dB pasa a −31 dB entre los 60 y 65 s, como cierre;
  - tempo estimado de **~96 pulsos por minuto**;
  - sonido tonal (planicidad espectral 0,002–0,01), es decir, música con notas y no ruido.
- **Golpes y efectos medidos en el fondo**, coincidentes con lo que pasa en pantalla:
  - notas o golpes cortos (de 0,3 a 0,6 s) cuando cae una bola: 1,8 · 10,0 · 19,0 · 36,1 s;
  - golpes más largos (de 1,3 a 2 s) en el clímax: 34,4 · 35,1 · 45,9 s;
  - **ruido grave** (un estruendo, con planicidad más alta) en 46,5 s (palacio destruido) y 61,1 s (terremoto).
- **Lo que no pude medir:** el instrumento exacto y si los golpes son efectos o notas de la propia música. No puedo escuchar el audio; solo lo analizo.

## 8. Estructura
- **Gancho, de 0 a 5 s:** empieza en plena acción con una advertencia misteriosa: "He put a bronze ball in a dragon's mouth and told the emperor, if this ever falls out, run."
  - Muestra el objeto (la jarra con dragones) en el cuadro 0, con el personaje al lado.
  - Hay 3 planos en los primeros 3 s.
- **Desarrollo, de 5 a 46 s:** se burlan de él → explicación del objeto → falsa alarma ("nothing happened") → lo expulsan → noche: caen las 8 bolas → nadie le cree (diálogo de los guardias).
- **Giro, de 46 a 48 s:** "The next morning, the palace was a pile of rubble."
- **Explicación, de 48 a 60 s:** cómo funciona por dentro (péndulo, varillas), con planos largos.
- **Cierre, de 60 a 65 s:** la frase de mayor impacto ("the biggest earthquake… was right underneath them") sobre un corte en sección del suelo. **No hay llamado a la acción** ni pedido de suscripción.

## REGLA FIJA del estilo (igual en todos los videos)
1. Vertical 9:16, 1080 × 1920, 30 fps, de 60 a 65 s, −14 LUFS.
2. Plano medio de 2,3–2,7 s; ningún plano fijo. Acercamiento de +6 a +10 % por segundo o alejamiento de −1 a −5 % por segundo en cada plano.
3. Transición normal: fundido de 0,3 s. En el gancho, cortes secos y vuelos de cámara de 0,2–0,4 s.
4. Gancho: 3 planos en los primeros 3 s.
5. Subtítulos:
   - bloques de 1 a 3 palabras (sobre todo de 1) que cambian con cada palabra;
   - Montserrat Black de 66 px, en mayúsculas y minúsculas normales;
   - blancos (#FFFFFF), con contorno negro de 6 px y sombra negra de 6 px abajo a la derecha;
   - centrados en y = 1350 px (70 % de la altura), sin animación y sin resaltado.
6. Sin ningún gráfico encima (ni título, emojis, stickers ni logo).
7. Voz rápida (unas 3,6 palabras por segundo) con pausas de 0,15 s como máximo. Fondo musical 16,5 LU por debajo de la voz, que sube unos 7 dB en los últimos 5 s.
8. Golpes de sonido justo cuando pasa algo en pantalla (algo cae, se rompe o tiembla).
9. Cierre con el dato o la frase más fuerte, sin llamado a la acción.

## DEPENDE DEL CONTENIDO (cambia en cada video)
- El texto, el idioma y la voz.
- Los lugares, la iluminación de cada escena y por lo tanto la paleta: la del cuento es cálida, pero otra historia tendrá otros colores.
- Dónde van los planos largos de explicación (de 6 a 7 s) y dónde va el clímax con planos rápidos.
- Qué efectos de sonido van y en qué momento.
- Los primeros planos de cara en los momentos de emoción.

## Nota importante
La imagen de la referencia (muñecos 2D dibujados en un mundo 3D) es el mismo tipo de imagen que hace la skill `ricksclips-short-style`, que ya usamos en los shorts de finanzas. Para recrear el estilo se copian **las reglas de edición** de esta ficha, no los personajes, dibujos ni la historia de la referencia.
