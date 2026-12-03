---
name: pov-regalando
description: Edita cualquier video con el estilo "POV regalando" (vertical 9:16, cámara en mano desde quien regala, cortes secos de ≈1 s, cortes de salto que quitan pausas, subtítulos de 1–4 palabras en Montserrat SemiBold blanco/amarillo con contorno negro al 63,6 % del alto, y cierre con "SUBSCRIBE" y 3 flechas rojas que entran con pop). Úsala cuando el usuario diga "Edita [video] con el skill pov-regalando", pida este estilo, o quiera subtítulos y cierre como el video de referencia de Halloween. Incluye scripts para preparar, transcribir, armar el plan, renderizar y revisar.
---

# POV regalando: editar un video con este estilo

Habla con el usuario en su idioma y con palabras simples. Antes de cada paso di qué vas a hacer. Todas las medidas están en `references/ficha_estilo.md` (no inventes otras: si algo no está medido, dilo).

`PY` = el Python con numpy, scipy, pillow, opencv (en la nube de Claude Code: `/root/shorts-env/bin/python`; si no existe, `pip install numpy scipy pillow opencv-python-headless`). Necesita `ffmpeg`. `SK` = la carpeta de este skill.

## Qué hace falta y alternativas
- **Video del usuario** (cualquier formato; se recorta al centro a 9:16 y 1080×1920 a 30 fps). Ideal: grabado con el teléfono, **sin texto encima**.
- **Transcripción palabra por palabra**, en este orden de preferencia:
  1. ElevenLabs Scribe (`creative_transcribe_audio`, modelo `eleven_scribe_v1`). **Gasta créditos**: pide el sí del usuario y avísale el costo real (una prueba de 47 s se estimó en 53 y cobró 658 créditos). La herramienta solo acepta el audio por enlace público (`creative_attach_reference_file` con `url`): si no hay otra forma, pide permiso para subir `audio.mp3` a una rama temporal de un repo público del usuario y al terminar quita el archivo de la rama (y pide al usuario borrar la rama si no tienes permiso).
  2. `scripts/whisper_a_words.py` (gratis) si la red deja descargar el modelo (huggingface.co).
  3. Que el usuario pegue el texto: entonces crea `words.json` a mano con tiempos aproximados por frase.
- **Fuentes**: van en `assets/fuentes/` (Montserrat SemiBold para subtítulos, Bangers para SUBSCRIBE). Las originales ("Classic" de TikTok y una tipo Komika Axis) no son gratis.
- **Música**: la referencia tiene una base suave desde ≈27 % del video, 10–15 dB debajo de las voces; no se sabe cuál es. Si el usuario quiere música, pídele una pista libre de derechos (≈110–115 BPM) y ponla en `"music"` del plan con `"music_db": -14`. Si no, sin música (lo normal: el sonido real del video).
- **Higgsfield: no hace falta.** El estilo es grabación real + texto. No generes imágenes ni clips.

## Pasos (en orden)
Trabaja en una carpeta nueva, por ejemplo `trabajo/<nombre>/`, con el video copiado como `original.mp4`.

1. **Preparar**: `PY SK/scripts/preparar.py original.mp4 .`
   Da `datos.json`, `cortes.json`, `f1s/`, `hoja_1s.jpg`, `audio.mp3`. **Mira `hoja_1s.jpg`** para entender el video (quién graba, quién habla).
2. **¿Trae texto pegado?** Si preparar.py avisa que ya hay subtítulos en la imagen: explica al usuario que lo ideal es el video sin texto. Si quiere seguir: `PY SK/scripts/limpiar_subtitulos.py original.mp4 limpio.mp4` y usa `limpio.mp4` (vuelve a correr preparar.py sobre él para tener sus cortes). Si el video **no es del usuario**, avísale del riesgo de derechos de autor antes de publicarlo.
3. **Transcribir** (ver arriba) → `words.json` con `{"words":[{"text","start","end"}...]}`.
4. **Colores por quién habla**: lista las palabras con su índice, decide por el contexto y la hoja quién graba o habla a la cámara (blanco, por defecto) y quién responde (amarillo). Escribe `colores.json`:
   `{"default":"blanco","amarillo":[[15,15],[33,34]],"naranja":[]}` (rangos de índices, incluidos). Corrige en `words.json` palabras mal transcritas.
5. **Armar el plan**: `PY SK/scripts/armar_plan.py limpio.mp4 words.json cortes.json colores.json plan.json`
   Quita las pausas, parte los planos de más de 2,3 s con un acercamiento de 10 %, arma las frases de 1–4 palabras que caben en el 71 % del ancho. Revisa la lista que imprime; puedes editar `plan.json` a mano (texto, color, `"cta_text"`, `"cta": false` si no se quiere el cierre, `"music"`).
6. **Renderizar**: `PY SK/scripts/editar.py plan.json final.mp4` (1080×1920, 30 fps, −13 LUFS).
7. **Revisar**: `PY SK/scripts/revisar.py final.mp4 plan.json` y **mira `revision_hoja.jpg`**. Corrige y repite hasta que todo diga PASA (ver lista abajo).
8. **Entregar**: manda `final.mp4` (y la hoja) al usuario. No publiques nada sin su sí.

Si el usuario tiene el video de referencia y quiere comparar: `PY SK/scripts/comparar.py referencia.mp4 final.mp4 pares.json cmp` con `pares.json` = `[[t_ref, t_mio, "etiqueta"], ...]` (mide subtítulo y cierre con el mismo detector y arma una hoja lado a lado).

## Lista de revisión antes de entregar
- [ ] 1080×1920, 30 fps, sin barras (el video llena el cuadro).
- [ ] Ningún plano de más de 2,3 s; plano medio entre 0,8 y 1,25 s.
- [ ] Solo cortes secos (sin fundidos ni transiciones de plantilla).
- [ ] Subtítulos solo cuando alguien habla, 1–4 palabras, 1 línea, centrados con el centro en el 63,6 % del alto, mismo tamaño en todo el video, aparecen y desaparecen de golpe.
- [ ] Colores: blanco quien graba / amarillo quien responde, coherente en todo el video.
- [ ] Texto bien escrito (nombres, números) y sin "." ni "," al final.
- [ ] La premisa (el regalo o la situación) se ve y se dice en los primeros 3 s.
- [ ] Cierre: SUBSCRIBE + 3 flechas en los últimos 0,93 s, sin subtítulo encima.
- [ ] −13 LUFS ±1, sin pantallas negras ni imagen congelada.
- [ ] Mira 4–6 fotogramas del final (hoja de revisión) con tus propios ojos.

## Reglas fijas vs. lo que cambia
Fijo: todo lo de la lista. Cambia en cada video: qué se dice y quién (decide los colores), dónde va la ráfaga rápida (en las acciones repetidas), si hay música, el remate final y el texto del cierre (`cta_text`, por ejemplo "SUSCRÍBETE" si el canal es en español; la caja se estira al mismo tamaño).
