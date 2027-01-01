# ¿Y Si...? Animado: cómo trabajamos

> Canal creado el 2026-12-02 con la skill `shorts-animados-claude`. Completa con el usuario lo que está entre paréntesis.

## El canal
| Cuenta | Idioma | Público | Quién sube |
|---|---|---|---|
| ¿Y Si...? Animado (es) | es | Todo público, hispanohablantes (país/región: por confirmar) | El usuario, desde su tableta |

- **Nombre nuevo (finanzas):** Dinero en 1 Minuto (@Dinero_En_1_Minuto en YouTube; poner el @ en las descripciones de los shorts). Imagen de marca elegida: `oficina/marca/salida/perfil_2.png` `portada_2.jpg`, `portada_facebook.jpg` y marca de agua `marca_agua_2_suscribete.png` (se generan con `oficina/marca/make_marca.py`).
- **Nicho y promesa del canal:** "¿Qué pasaría si…?": situaciones locas explicadas con ciencia real, para todo público.
- **Voz de ElevenLabs:** Orozco - Narrador Joven Redes Sociales (voice_id `MFczlrjgpEos5t8Rwlto`, modelo `eleven_v4`). Claude la genera con el conector de ElevenLabs, con permiso del usuario para cada gasto. Plan actual (revisado el 15 dic 2026): **Pro**, unos 675.000 créditos al mes, permite uso comercial (monetizar).
- **Mascota:** `canal/puppets/hero` (por ahora, el muñeco de ejemplo del escenario, con 6 caras: happy, nervous, shocked, shouting, confused, neutral). Cuando el canal tenga su mascota propia, ponla con ese mismo nombre o cambia el nombre en las escenas.
- **Escenario 3D:** `node /root/.claude/skills/ricksclips-short-style/scripts/stage/render.mjs` (esta fábrica corre en la nube de Claude Code, Linux, sin Google Chrome: renderizar **sin** `--chrome`, usa el Chromium instalado)
- **Python del entorno (PY):** `/root/shorts-env/bin/python`
- **Dónde trabaja:** computadora en la nube (temporal). El usuario trabaja desde una tableta: los videos e imágenes se le entregan en la conversación. Guardar el trabajo antes de cerrar la sesión.
- **Créditos autorizados:** voz de ElevenLabs para los shorts diarios de finanzas (voz Fernando Martínez `dlGxemPxFMTY7iXagmOj`, `eleven_v4`, 1 toma, ~912 créditos por short), autorizado por el usuario el 4 dic 2026. Todo lo demás: preguntar.

---

# El método completo: Shorts animados con Claude Code

Este archivo es la base del `CLAUDE.md` de cada canal. Habla con el usuario en palabras simples y explica cada paso antes de hacerlo.

## 1. Reglas fijas
- **Duración: 1:00–1:05.** Tiene que pasar de 60 s, porque TikTok solo paga videos de más de 1 minuto. Son unas 155 palabras en español; en inglés y en francés, unas 150–165.
- **Voz:** la genera el usuario en ElevenLabs con una voz de la biblioteca (no la voz de una persona real). Claude escribe el guion y espera el mp3.
- **Subtítulos quemados EN ESPAÑOL (pedido del usuario, 4 dic 2026; reemplaza a los de inglés):** las mismas palabras de la voz, en bloques de hasta 4 palabras, con los números en cifras ($12.000, 8 %), los arma `kit.py final` (`es_events`). Nunca subtítulos en inglés. El campo EN de config.py ya no se usa.
- **Datos reales con fuentes**, anotadas en el `SCRIPT.md` de cada short. No se dibujan logos reales.
- **Inspiración:** de otros canales se copia solo la estructura y el ritmo, nunca sus historias, personajes ni estilo visual.
- **Créditos:** preguntar siempre antes de gastar créditos de cualquier servicio. Si el usuario autoriza un tope (por ejemplo, "hasta 2 créditos por short"), anotarlo en el `CLAUDE.md`.
- **Publicar:** nunca subir ni publicar nada sin un "sí" explícito del usuario.

## 2. Fórmula del guion
1. **Gancho (pedido del usuario, 5 dic 2026): TODOS los videos empiezan con una pregunta hipotética fuerte**, del tipo "¿Qué pasaría si…?", "¿Cómo sería si…?", "Si tú fueras…, ¿cuánto tendrías?". El gancho en pantalla repite esa pregunta y el adelanto del cierre también se plantea así ("¿Qué pasaría si…?"). Además, la primera frase mete al espectador en una situación concreta, en segunda persona y con peligro o algo raro. Ejemplo: "Si cavas un hoyo en la selva para esconderte de las bombas…". En historias de personajes reales, el resultado como paradoja ("El estudiante que llegó tarde resolvió dos problemas que nadie había resuelto").
2. **Directo al primer dato.** Nada de "pero empecemos desde el principio" ni "vamos paso a paso".
3. **Cadena de causas:** cada frase empuja a la siguiente ("pero… así que…"). La imagen cambia cada 1,5–3 s.
4. **Un comentario irónico o casual** ("Y ojo: …", "Y claro, …").
5. **Cierre con un número o dato que impacte.** Sin pedir likes ni suscripción.

**Tono:** casual, como contarle algo increíble a un amigo.

**Sin relleno:** nada de "¿Sabías que…?", "esto te volará la cabeza", "increíble" o "impactante". Cada frase aporta un dato. Evita los "¡…!", porque hacen sobreactuar la voz. Los números van escritos con letras, para que la voz los lea bien.

## 3. Cómo elegir el tema
- Preguntas cotidianas con respuesta sorprendente ("¿por qué no tiramos la basura a un volcán?") o un "¿Qué pasaría si…?".
- Investiga varias ideas y elige la más fuerte: tiene que **entenderse sin saber nada antes** y **poder dibujarse fácil**.
- Lo que más funciona: **una catástrofe física que se dibuja en 1 imagen** (el Sol se apaga, la Luna choca, todo el mundo salta a la vez). Lo que menos: lo abstracto que no se ve en el cuadro 0.
- Cada short cambia de categoría (cuerpo, animales, espacio, historia, ingeniería) y **no repite el objeto de los últimos 5 shorts** ni el de uno que todavía está subiendo.
- Datos de universidades, museos, agencias oficiales o medios serios.

## 4. Organización de carpetas
```
MI_CANAL/
  CLAUDE.md                  este método + los datos del canal
  _kit/herramientas/         scripts de ayuda
  _kit/ejemplos/             código de ejemplo (short)
  _kit/motor_sonido/         motor de música y efectos
  canal/                     biblioteca: muñecos, fondos, texturas y escenas del render (va junta)
  oficina/                   tablero, ideas, aprendizajes, calendario
  ESPANOL/<nombre>-short/    cada short en su carpeta (SCRIPT.md, voice/, sound/, mp4 final)
  INGLES/en-<nombre>-short/  (si el canal tiene más idiomas)
```
Las escenas viven en `canal/<nombre>.json`, con sus archivos en `canal/<nombre>/` (audio, cards, out). **El render no acepta rutas fuera de la carpeta que contiene el json.**

## 5. Paso a paso de un short nuevo
`PY` es el Python del entorno. `<carpeta>` es la carpeta del short, por ejemplo `ESPANOL/hoyo-short`.

1. **Tema y guion.** Escribe `<carpeta>/SCRIPT.md` con datos, fuentes, guion y título (plantilla: `_kit/SCRIPT_plantilla.md`). Muéstraselo al usuario y espera su visto bueno.
2. **Voz.** El usuario la genera en ElevenLabs y deja `original.mp3` en `<carpeta>/voice/`.
   - `PY _kit/herramientas/preparar_voz.py <carpeta>/voice/original.mp3 <carpeta>/voice`. Recorta las pausas largas y crea los wav de 48 kHz (sonido) y 16 kHz (transcripción).
   - Si queda en más de 65 s, pide recortar el guion. Si queda en menos de 60 s, recorta menos las pausas (`preparar_voz.py original.mp3 voice 0.5 0.45`) o pide alargarlo.
3. **Tiempos de las palabras.**
   - `PY _kit/herramientas/transcribe.py <carpeta>/voice/voice16k.wav <carpeta>/voice/words_raw.json es`
   - Corrige dentro del json los nombres y las palabras mal escritas ("Hoyas" → "Ollas").
   - `PY _kit/herramientas/palabras_stage.py <carpeta>/voice/words_raw.json <carpeta>/voice/voice.wav canal/<nombre>/audio`
4. **Mundo propio y utilería.** Fondo, suelo y carteles dibujados con PIL (ejemplo: `_kit/ejemplos/short_mosquito/make_world.py` y `make_cards.py`). Guárdalos en `canal/<nombre>/`.
5. **Escena.** Copia `_kit/ejemplos/short_mosquito/beats.py` y `build_scene.py` dentro de `<carpeta>` (sus rutas cuentan con eso) y adáptalos. Usa solo muñecos que existan en `canal/puppets/` (un canal nuevo trae `hero`, `prof`, personajes de fondo `x_town0–3`, `x_mum`, `x_nurse`, `x_scientist`, `x_driver`, `x_collector`, `x_official`, `x_prospector`, `x_randy`, `x_angus`, objetos con cara `o_*`, y texturas y fondos de partida en `canal/textures` y `canal/bg`). **Ata cada plano al tiempo de una palabra del guion**: así, cambiar la voz o el idioma solo pide recalcular los tiempos.
6. **Prueba en fotos fijas.** `node %USERPROFILE%\.claude\skills\ricksclips-short-style\scripts\stage\render.mjs canal/<nombre>.json canal/<nombre>/out/v1.mp4 --stills --chrome` y revisa las imágenes.
7. **Render de la imagen.** El mismo comando sin `--stills` y con `--no-audio`. Unos 4–5 minutos por short; córrelo en segundo plano.
8. **Sonido.** Adapta `_kit/ejemplos/short_mosquito/make_sound.py`: copia el motor de `_kit/motor_sonido/` y edita los tiempos de los planos (`SHOT_T`), las secciones de música (`SECT`), los golpes musicales (stingers) y los efectos (`sfx()`) atados a frases. Deja `mix.wav` en −15 LUFS, con la voz sin tocar, la música +3 dB y los efectos −6 dB.
9. **Unir todo.** `make_hook.py "TEXTO DEL GANCHO" hook.png` y `make_final.py` unen imagen, sonido, el gancho en pantalla (primeros 2,6 s) y los stickers (ícono + número, con pop, atados a palabras).
10. **Control de calidad.** Revisa con ffmpeg:
    - `ebur128`: volumen en −15 LUFS ±1.
    - `blackdetect`: sin pantallas negras.
    - `freezedetect`: sin imagen congelada.
    - Duración: entre 60 y 65 s.
    - `PY _kit/herramientas/popscan.py video.mp4 canal/<nombre>.json`: busca saltos raros cuadro a cuadro; cada "REVISAR" tiene que ser un salto querido.
    - Mira 4–6 cuadros sueltos del mp4 final.

## 6. Reglas de imagen (obligatorias)
- **Cuadro 0 = la premisa**, grande y centrada como una miniatura: personaje + la cosa + el lugar.
- **Nada encima de los personajes:** ningún cartel, foco, signo de pregunta ni nube flotando sobre las cabezas. Los carteles de pared van al otro lado de la sala y se muestran en primeros planos sin gente. Las medallas y objetos se llevan a la altura del pecho o de la mano.
- **Cada short con su propio mundo:** fondo, suelo y utilería que vayan con el tema, hechos con PIL. Mezcla exteriores (calle con casas de colores, plaza) e interiores de colores distintos (laboratorio celeste, sala de madera, dormitorio lila).
- **Extras:** personajes secundarios como gente de fondo; multitudes que aplauden y saltan; gente que cruza la toma.
- **Dinamismo:** cámara con zoom de 8–14 % por segundo y paneo. Cortes secos (`out: "cut"`) en los momentos fuertes y disolvencias cortas (0,35 s) al cambiar de lugar.
- **Un gag por momento**, que haría reír a un niño: un objeto que cobra vida y abre los ojos (`caritas.py`), toma aire antes de explotar, ojos "> <" de susto, una gota de sudor, algo que regresa.
- **Cambios de dibujo dentro de un movimiento o en un corte**, nunca con fundido entre dos dibujos. Para cambiar la cara de un cartel, pon las 2 versiones en el mismo lugar y muéstralas en planos distintos.
- **Lo que dice la voz se ve en pantalla:** stickers con ícono y número, arriba del cuadro.
- **Final que conecta con el inicio (loop):** el último plano repite o responde al primero.
- **Encuadre de objetos:** `frameY: 0` en los primeros planos de objetos para que no se corten arriba.
- **Miniaturas:** letra chica y bajada a la zona segura del centro, nunca pegada arriba ni de borde a borde (`miniatura.py`).

## 7. Lecciones de render (evitan horas de errores)
- **Suelo:** termina antes de x=320. Pon las locaciones entre −240 y 240, cada 80 unidades; más allá se ve un vacío.
- **Cambios de locación:** siempre `out: "dissolve"`. Un `glide` cruza suelo vacío.
- **Utilería fija:** pon una copia del muñeco por locación (hA, hB…) en vez de teletransportarlo.
- **Aviso PURE_BLACK:** salta si más del 3 % de la imagen es negro puro. Cambia el ángulo de la cámara o aclara lo oscuro.
- **Edificios altos:** el vertical es angosto. Aleja la cámara y ponles techo para que se lean como torre.
- **Personaje vs. carteles:** no pongas un personaje entre la cámara y un cartel de pared al que haces primer plano.
- **Voz:** el motor de sonido exige 48 kHz y Whisper 16 kHz. Las pausas se recortan con numpy (`preparar_voz.py`), no con el `silenceremove` de ffmpeg.
- **Caritas:** las coordenadas de `caritas.face()` son relativas (0–1), no en píxeles.

## 8. Varios idiomas a la vez
- **`beats.py`:** lista, por plano, la palabra donde empieza en cada idioma y la busca en orden en `words_raw.json`. `build_scene.py es|en|fr` arma las escenas con los mismos planos; `make_sound.py es en fr` hace los sonidos.
- **Carteles sin texto**, para no rehacerlos por idioma.
- Los guiones se **adaptan**, no se traducen: los ganchos tienen que sonar naturales. Para EE. UU. van mejor las historias de "underdog"; para Francia, las universales.
- Un idioma por cuenta. Nunca mezclar idiomas en un mismo canal.

## 9. La oficina de agentes
- **5 agentes** en `.claude/agents/`: `investigador` (tema), `guionista` (guion), `productor` (video), `miniaturista` (portada y título) y `analista` (mide y escribe lecciones).
- **Carpeta `oficina/`:** `TABLERO.md` (estado de cada short; lo actualizan todos), `IDEAS.md`, `APRENDIZAJES.md` (lecciones medidas; el guionista las aplica), `CALENDARIO.md` y `YOUTUBE_2026.md`.
- **Lo humano no se automatiza:** el visto bueno del guion, la voz en ElevenLabs y subir los videos.
- **Trabajo por lotes:** se producen varios shorts seguidos y se programan las subidas en YouTube Studio. Así se publica todos los días aunque la computadora esté apagada.

**Miniaturas (pedido del usuario, 4 dic 2026):** por cada short nuevo, generar con `oficina/miniaturas/make_miniaturas.py` las 4 miniaturas (instagram, tiktok, facebook 1080x1920 con CTA propio de cada red; youtube 1280x720), copiarlas a `publicados/miniaturas/<red>/` y ENVIÁRSELAS AL USUARIO automáticamente (SendUserFile) junto con el video, sin que lo pida. Miniatura en TODAS las redes (pedido del usuario, 4 dic 2026): Instagram lleva coverImageUrl; TikTok y Facebook reciben su propia versión del video con la miniatura como primeros 0,2 s (`oficina/miniaturas/portada_en_video.sh <nombre>` → `publicados/<nombre>_tiktok.mp4` y `_facebook.mp4`; TikTok con videoCoverTimestamp 100); YouTube lleva thumbnailUrl (raw GitHub de `publicados/miniaturas/youtube/<nombre>_youtube.jpg`): canal verificado y Blotato reconectado el 4 dic 2026, los 15 primeros ya la tienen. En la descripción de YouTube va "2 shorts nuevos cada día".

**Títulos y descripciones (pedido del usuario, 4 dic 2026):** cada publicación lleva título llamativo y descripción muy curiosa con llamada a la acción: gancho que NO revela el resultado, 👇 comentar / 🔁 compartir / 📌 guardar, ⏭️ adelanto de mañana y "sígueme". Se escriben en `oficina/textos/copys.py` (diccionario D: title, body, cta, manana, tags) y se usa el texto de cada red de `copys.json`.

**Horario (pedido del usuario, 4 dic 2026):** el usuario vive en Perú. Desde el lun 7 dic 2026 se publican **2 shorts diarios**: 13:00 Lima (18:00Z) y 20:00 Lima (01:00Z del día siguiente), en orden de número de día. Nunca varios a la misma hora. Para los nuevos, el adelanto dice "EN EL PRÓXIMO VIDEO" en lugar de "MAÑANA" (el de la 1 PM anuncia el de las 8 PM). Siguientes huecos: día 16 = 2026-12-13T18:00Z, día 17 = 2026-12-14T01:00Z, y así hasta el día 30 = 2026-12-20T18:00Z (dom 20 dic 1 PM Lima).

**Hiperrealista (pedido del usuario, 4 dic 2026):** el día 16 (cajetilla) se hizo en versión hiperrealista mixta (13 fotos + 1 clip MAGI-2, ~31 créditos Higgsfield; método en `HIPERREAL/METODO.md`) como prueba A/B contra los animados. SIN etiqueta "IA" en pantalla (el usuario la quitó porque confunde): la IA se declara solo con los flags al publicar (YouTube containsSyntheticMedia, TikTok/Instagram/Facebook isAiGenerated). El día 17 (renta) se hizo totalmente animado con IA (16 imágenes + 12 clips MAGI-2, ~200 créditos; subtítulos de 1 palabra). Para seguir en hiperrealista hay que pedir créditos de Higgsfield cada vez.

**Publicación completa de CADA video (pedido del usuario, 6 dic 2026, "no te olvides"):** por cada short nuevo, además de los 4 posts del short (YouTube, TikTok, Instagram, Facebook):
1. **Historia** en Instagram y Facebook 20 min después del short: `oficina/historias/make_historias.py` (añadir el nombre a SHORTS o MEMES) → `publicados/historias/historia_<n>.jpg`, mediaType "story". Registro: `oficina/historias/programadas.md`.
2. **Foto** de feed 4:5 en Instagram y Facebook a las 11:00 AM Lima (16:00Z) del día del short de la 1 PM (o del día siguiente si el short es de las 8 PM): recorte 1080x1350 de `<n>_instagram.jpg` + franja roja "VIDEO COMPLETO EN MI PERFIL" → `publicados/fotos/foto_<n>.jpg`. Texto: título + 1ª línea del cuerpo + "🎬 El video completo sale hoy a la 1 PM en mi perfil/página" + 4 hashtags (Instagram máx. 5). Registro: `publicados/fotos/programadas.md`.
3. **Memes** (1 diario a las 5 PM Lima, 22:00Z, cuando el usuario los pida): `oficina/memes/make_meme.py`, mismo video en las 4 redes, Instagram máx. 5 hashtags.

**Canal de historias de Jesús (pedido del usuario, 8 dic 2026):** ESTILO ACTUAL (aprobado 8 dic 2026): dibujo animado 2D plano y brillante con PERSONAJES QUE SE MUEVEN (caminan, lloran, se abrazan), no muñecos ni pintura. Láminas de personajes: Jesús + mujer `6048388b-3148-482f-b4d3-9c5fa1f4eab7`, Jairo + Pedro `45f3ac71-fd1d-42e0-9c5e-874d621dd7bb` (imágenes gpt_image_2_6 9:16 con esas láminas como image_references; en escenas sin Jesús usar solo una referencia de la mujer `4f260be6-…` y escribir "Jesus is NOT in this scene", si no aparece colado). Cada escena se anima con seedance_2_0_mini 720p 9:16 sin audio (start_image + image_references), 4–8 s. Montaje con `CANAL_BIBLIA/_motor/motion.py` (render con clips, subtítulos karaoke arriba, overlay). Ejemplo completo: `CANAL_BIBLIA/manto-anim/` (make_video.py, make_sound.py, make_mini.py). **Créditos autorizados: TODO ANIMADO, ~180 Higgsfield por video** (~30 imágenes + ~28 clips) + voz ElevenLabs. Duración **2:00–2:30** (las historias grandes hasta 2:50 máx.). Gancho con misterio, historia en 3 partes con mini suspenso, enseñanza en 1 frase, adelanto del siguiente. **LLAMADO A LA ACCIÓN en TODOS los videos (pedido del usuario, 8 dic 2026):** al final, después del adelanto, la voz dice "Suscríbete y comenta, para que no te pierdas ningún video" y aparece el botón rojo SUSCRÍBETE que una mano toca (queda SUSCRITO) + globo COMENTA (`overlay` de manto-anim/make_video.py). Miniatura: título grande arriba con palabra en rojo + caja amarilla abajo. Contar con palabras propias (la RVR1960 tiene derechos); sin sangre en la Pasión.

**Fe Animada (canal de Jesús, 8 dic 2026):** nombre "Fe Animada", usuario **@FeAnimada.Oficial** en YouTube; Facebook: página "Fe Animada", usuario **facebook.com/HistoriasFeAnimada** (FeAnimada.Oficial estaba ocupado; categoría Creador digital, 8 dic 2026). TikTok: **@historiasfeanimada** (nombre "Fe Animada 🕊️", creada 8 dic 2026; Blotato accountId 74276). Blotato (8 dic 2026): YouTube Fe Animada accountId 61878; Facebook (reconectado el 8 dic 2026: la cuenta cambió de 68648 a **70152**; reconectar BORRA todas las publicaciones programadas de Facebook, respaldo en publicados/fb_borrados_8dic.json) página Fe Animada accountId 70152 + pageId 1076409892232627. Instagram de Fe Animada: **@historiafeanimada** (nombre "Fe Animada", creada 8 dic 2026, vinculada a la página de Facebook Fe Animada, categoría Creador digital visible; conectada a Blotato el 8 dic 2026, accountId **93795**; las Instagram conectadas son las personales, no usarlas para Fe Animada).
**Regla fija Fe Animada:** (12 dic 2026) en YouTube se sube SIEMPRE la versión con la miniatura como primer cuadro (`salida/<n>_portada.mp4`, y `momento_<n>_portada.mp4` para los momentos), porque YouTube ignora la miniatura de los Shorts subidos por Blotato. Cada video sale 7 PM Lima en YouTube + Facebook reel + TikTok + Instagram reel (93795, coverImageUrl mini_instagram, máx. 5 hashtags; desde 8 dic 2026), con historia en Facebook e Instagram 20 min después y carrusel "¿SABÍAS QUE…?" (3 imágenes) a las 12 PM en Facebook y TikTok; material con `CANAL_BIBLIA/publicar/make_publi.py`, registro en `CANAL_BIBLIA/publicar/PUBLICACIONES.md`. Las historias de TikTok van a mano (Blotato no las admite). Si Blotato está en el límite de 200, se añaden a `publicar/pendientes.json` (también los de finanzas, claves din_*) y la tarea trig_01195PfMCviaH9bm7FjtvzVp (8:37 AM y 8:37 PM Lima) las programa en orden de fecha con los espacios libres. Canal de YouTube = el que antes era "Leyendas de Medianoche" (UCV7Johux9JVrCjEm0VeqfBw, estaba vacío; el usuario decidió el 8 dic 2026 quedárselo como Fe Animada). Leyendas de Medianoche ya NO tiene canal de YouTube: si se retoma, crear uno nuevo. Marca en `CANAL_BIBLIA/marca/` (`make_marca.py`: perfil, portadas YouTube 2560x1440 y Facebook 1640x624 con SUSCRÍBETE, marca de agua). Plan de 30 días (10 dic 2026 – 8 ene 2027): https://claude.ai/artifact/MEvXsNzRj9n6LPBAjZCufJ (fuente `CANAL_BIBLIA/plan30/plan.html`): 14 historias nuevas (Navidad 20/22/24 dic, Reyes 6 ene a las 5 PM), 14 "momentos clave" de 60 s recortados (gratis), 2 videos largos horizontales (25 dic y 7 ene); todo a las 7 PM Lima (00:00Z).

**Decisión del usuario (9 dic 2026), Dinero en 1 Minuto:** NO cancelar el nicho de finanzas. Facebook funciona (reels de 200–300 vistas; "Pedí $3.000… debo $34.000" llegó a 1.000), YouTube tiene 0 vistas (problema del canal, no del nicho). Primero se publica todo lo que ya está programado; cuando termine, se revisa qué funcionó (con estadísticas) y se hacen nuevos shorts copiando eso (historias de deudas que crecen). Pendiente sugerido: prueba de subir 1 short a mano en YouTube.

**Dinero en 1 Minuto, YouTube (12 dic 2026):** shorts largos Y memes van a YouTube. Se probó dejar solo memes, pero los shorts largos nuevos (hora 1K, suscripciones 786, regla 72 561) rinden igual o mejor, así que se revirtió el mismo día.

**Regla de comentarios (12 dic 2026), para todas las redes y las dos marcas:** cada texto termina con una pregunta fácil de responder.
- Fe Animada: `Comenta "AMÉN" si <frase de la historia>`. En YouTube: `👉 Suscríbete y comenta "AMÉN" si …`.
- Carruseles "¿Sabías esto?": `👇 ¿Cuál no sabías: 1, 2 o 3? Comenta el número.`
- Finanzas: pregunta de A o B o de un número (`¿Tú qué harías: A o B?`, `Comenta cuánto…`). Nunca un "comenta" genérico.

**Calidad antes que cantidad (pedido del usuario, 12 dic 2026), Dinero en 1 Minuto:** el usuario prefiere menos videos y mejor hechos. Lo ya programado (hasta el 22–23 dic) se publica igual. Los nuevos se hacen con más tiempo cada uno:
- tema elegido de `oficina/ideas/TEMAS_VIDA_DIARIA.md`;
- guion aprobado por el usuario;
- revisión cuadro por cuadro;
- 2 portadas para elegir.
**Frecuencia nueva (decidida por el usuario el 12 dic 2026), desde el 23 dic 2026:** 1 short y 1 meme al día, intercalando la hora: un día meme a la 1 PM Lima (18:00Z) y short a las 8 PM (01:00Z del día siguiente); al día siguiente al revés, short a la 1 PM y meme a las 8 PM. El 23 dic empieza con meme 1 PM + short 8 PM. Cada short lleva historia (20 min después) y foto (11 AM). Se acabaron los 2 shorts diarios. Lo ya programado hasta el 22–23 dic se publica como está. Después de 3–4 semanas, comparar las vistas por horario y quedarse con lo que funcione.

**"Quédate hasta el final" (pedido del usuario, 12 dic 2026), shorts nuevos de finanzas:**
- Entre los segundos 10 y 15, la voz dice "Quédate hasta el final, porque te tengo una sorpresa" (se puede variar un poco la frase).
- En pantalla aparece la franja "QUÉDATE HASTA EL FINAL".
- La sorpresa del final tiene que ser REAL: un dato extra, un giro o un truco que nadie espera, distinto del número principal. Si no, la gente se siente engañada y el video pierde alcance.
- Esto prima sobre la regla de "sin relleno". En los videos ya hechos no se aplica, porque habría que rehacer la voz.

**"Quédate hasta el final" también en Fe Animada (pedido del usuario, 12 dic 2026), videos nuevos:**
- Entre los segundos 10 y 15, la voz dice "Quédate hasta el final, porque te tengo una sorpresa" (o una variante).
- En pantalla aparece la franja "QUÉDATE HASTA EL FINAL".
- La sorpresa del final es REAL: un dato bíblico poco conocido o un detalle de la historia que casi nadie nota. Va antes del adelanto del siguiente video y del llamado "Suscríbete y comenta".
- Empieza con el próximo video nuevo (José, Navidad parte 2). Los videos ya hechos no cambian.

**Canal de novelas "Segunda Oportunidad" (elegido por el usuario el 13 dic 2026):**
- **Estilo:** dramas por capítulos, inspirados en el formato de La Rosa de Guadalupe pero con estilo propio (sin rosa, sin virgen, sin nombres ni personajes de Televisa).
- **Símbolo:** una mariposa dorada que aparece cuando alguien elige cambiar.
- **Imagen:** cine realista, con personas creadas por IA (nunca actores ni personas reales).
- **Formato:** capítulos horizontales de 10–12 min para YouTube, más 3 partes verticales para Facebook y TikTok.
- **Marca:** `CANAL_NOVELAS/marca/make_marca.py`; las salidas son `salida/portada_segunda.jpg` y `perfil_segunda.png`.
- **Capítulo 1:** `CANAL_NOVELAS/capitulos/01_el_dinero_de_mama/GUION.md`.
- **Costo estimado:** unos 290 créditos de Higgsfield por capítulo (70 imágenes y 30 clips de Seedance mini), más la voz. Preguntar antes de gastar.

**Fe Animada: memes en vez de momentos clave (pedido del usuario, 13 dic 2026):**
- Ya NO se hacen ni se publican "momentos clave" de 60 s (se borraron los programados del 13, 15, 17 y 21 dic).
- Cada video lleva su meme: `CANAL_BIBLIA/memes/make_meme.py` (8 s, 2 escenas de la historia, caja blanca con texto arriba).
- Los memes NO llevan música: solo efectos bonitos que llaman la atención (whoosh, brillitos, campana).
- El meme sale 2 horas antes del video: 5 PM Lima (22:00Z), en YouTube, Facebook reel, TikTok e Instagram reel. El video sigue a las 7 PM.
- Programados (13 dic): agua 13 (adelantado), panes 15, zaqueo 16, jairo 17, anunciación 20, José 22 dic. El video de José (22 dic 7 PM) quedó en `publicar/pendientes.json` porque Blotato estaba en 200.
- Desde el 13 dic 2026 los 3 datos curiosos ("¿SABÍAS QUE…?") salen también en Instagram (93795, carrusel con las imágenes `_fb` 4:5), además de Facebook y TikTok.
- **Horario Fe Animada (pedido del usuario, 13 dic 2026):** cada día a las 5 PM Lima (22:00Z) el meme + los 3 datos curiosos (Facebook, TikTok, Instagram), y a las 7 PM (00:00Z) el video siguiente en las 4 redes. Sin historias "Nuevo video" (el usuario las quitó). Semana del 13 dic: agua 13, Zaqueo 14, Anunciación 15, José 16 (se adelantaron).
- **Sin memes en Fe Animada (pedido del usuario, 13 dic 2026, reemplaza lo anterior):** ya no se publican memes. Cada día: 5 PM los 3 datos curiosos (Facebook, TikTok, Instagram) y 7 PM el video (YouTube, Facebook, TikTok, Instagram). Nada más.
- **Horario Fe Animada (13 dic 2026, último pedido; reemplaza lo anterior):** 2 videos por día, a las 7 AM (12:00Z) y 7 PM (00:00Z) Lima, en YouTube, Facebook, TikTok e Instagram. Cada video sale a la MISMA hora con sus 3 datos curiosos (Facebook, TikTok, Instagram; imágenes con pie "MIRA EL VIDEO COMPLETO · FE ANIMADA", texto "El video completo ya está en mi página/perfil"). Sin memes ni historias. El usuario aprobó escribir guiones de historias nuevas para seguir (cada guion se aprueba antes de gastar ~180 créditos).

**Permisos automáticos (pedido del usuario, 13 dic 2026):** `.claude/settings.json` aprueba solas las herramientas de producción (Higgsfield imágenes/clips, ElevenLabs voz, Blotato crear/ver/cambiar posts, ffmpeg, python, curl, git add/commit/push). Borrar publicaciones de Blotato sigue preguntando.
**Próximos 7 videos Fe Animada (13 dic 2026):** guiones en `CANAL_BIBLIA/GUIONES_PROXIMOS.md` (Bartimeo, Lázaro, Magos, Tormenta, Hijo pródigo, Samaritana, Diez leprosos), del mié 16 7 AM al sáb 19 7 AM. Créditos Higgsfield: 1.234 → alcanzan para 7. Esperan aprobación del usuario.
**Gancho de retención (pedido del usuario, 13 dic 2026; reemplaza la frase literal "Quédate hasta el final"):** en los videos nuevos de Fe Animada, entre los segundos 10 y 15 la voz deja una intriga CONCRETA sobre la sorpresa del final sin revelarla (ej.: "casi todo lo que te enseñaron de los magos… no está en la Biblia. Al final te digo qué"). La franja roja de pantalla cambia por video (`<n>-anim/gancho.json` → "franja"; en make_video.py, qbanner usa ese texto en vez de "QUÉDATE HASTA EL FINAL").
**Horario Fe Animada (pedido del usuario, 14 dic 2026; reemplaza los 2 videos diarios):** 1 video por día a las 7 PM Lima (00:00Z del día siguiente), en YouTube, Facebook, TikTok e Instagram, con sus 3 datos curiosos a la misma hora (Facebook, TikTok, Instagram). Orden desde el lun 14: Zaqueo, Anunciación, José, Nacimiento, Bartimeo, Lázaro, Magos, Tormenta, Pródigo, Samaritana, Leprosos (jue 24).
**Frases de Jesús (pedido del usuario, 14 dic 2026):** cada día a las 12 PM Lima (17:00Z), 1 sola imagen (nunca carrusel) con frase inspiradora, gancho rojo arriba y llamado a la acción amarillo, SIN música (TikTok autoAddMusic false), en Facebook, Instagram y TikTok de Fe Animada. Se hacen con `CANAL_BIBLIA/frases/make_frases.py` usando imágenes ya generadas de los videos (sin créditos); frases con palabras propias + "Inspirado en <cita>". Programadas del 15 al 28 dic (cola `frase_*`).

**Fe Animada: SOLO VIDEOS COMPLETOS (pedido del usuario, 15 dic 2026, tras el análisis de vidIQ):** las historias de ~2:30 dieron 44 de 45 suscriptores; los clips de 60 s ("momentos", m7) y los memes no rinden. NUNCA más publicar clips de 60 s ni memes en Fe Animada. Se borraron de Blotato los m7 del 15–18 dic (16 posts) y se cancelaron en la cola los del 19–24 dic. Siguen: el video completo de las 7 PM, sus 3 datos curiosos y las frases de las 12 PM (imágenes).

**Fe Animada: 4 VIDEOS POR SEMANA (decidido por el usuario el 15 dic 2026; reemplaza "1 video por día"):** hasta el jue 24 dic sigue lo ya programado (1 diario, termina con Leprosos). Desde el vie 25 dic: lunes, miércoles, viernes y domingo a las 7 PM Lima (00:00Z del día siguiente), video completo en las 4 redes + 3 datos curiosos. Fechas: vie 25, dom 27, lun 28, mié 30 dic; vie 1, dom 3, lun 4, mié 6 ene (Reyes). Las frases de las 12 PM siguen diarias. Revisar con vidIQ a las 3 semanas (~15 ene 2027).

**Dinero en 1 Minuto: plan vidIQ (pedido del usuario, 15 dic 2026; REEMPLAZA la frecuencia "1 short + 1 meme"):**
- **1 solo formato:** short explicativo de 60–65 s con una "cuenta que duele" (cifra concreta que impacta, como "Rentas 30 años y le pagas al dueño MÁS de 5 MILLONES"). **Sin memes como videos aparte** (se borraron todos; si un meme sirve, va como gancho dentro del short).
- **1 short al día, siempre a la 1 PM Lima (18:00Z)**; foto 11 AM (16:00Z) e historia 1:20 PM (18:20Z) del mismo día.
- **Serie numerada "Cuenta que duele #N"**: en el título de YouTube (al final, " | Cuenta que duele #N") y como primera línea de los textos. Numeración: #1 casa (15 dic) … #23 colchón (6 ene). **El próximo short nuevo es el #24 y sale el vie 8 ene 2027 (se corrió un día el 21 dic).**
- **Cada video cierra con una pregunta concreta** que se responde con un número o con A/B ("¿Cuánto pagas tú de renta? Coméntalo 👇"): la DICE LA VOZ al final y sale en pantalla, y es la línea 👇 de la descripción.
- Calendario actual: 15–23 dic (#1–9, ya en Blotato), 24–30 dic los 7 nuevos (#10–16, en cola), 31 dic–3 ene (#17–20, en Blotato), 4–6 ene mbappe, vender, colchón (#21–23, en cola).
- A futuro (vidIQ): un video largo horizontal para que aterrice quien se interesó; 100 % Shorts no monetiza rápido.

**Fe Animada: SOLO VIDEOS (pedido del usuario, 18 dic 2026; reemplaza "Frases de Jesús" y los 3 datos curiosos):** en Fe Animada se publican únicamente videos, en Facebook, YouTube, TikTok e Instagram. Nada de fotos: ni frases de las 12 PM ni carruseles "¿Sabías esto?". El 18 dic se borraron de Blotato las 54 fotos programadas (18–28 dic; respaldo en `CANAL_BIBLIA/publicar/fotos_borradas_18dic.json`).

**Dinero en 1 Minuto: SOLO VIDEOS (pedido del usuario, 18 dic 2026; reemplaza la foto de las 11 AM y la historia de la 1:20 PM):** en todas las marcas se publican únicamente videos, sin fotos, historias ni carruseles. El 18 dic se borraron de Blotato las 58 fotos e historias programadas de Dinero en 1 Minuto (18 dic – 3 ene) y se cancelaron las que esperaban en `pendientes.json`. Copia de respaldo en `oficina/fotos_borradas_18dic.json`.

**MONEDA: SOLES (pedido urgente del usuario, 21 dic 2026; reemplaza pesos y dólares):** el usuario es de Perú. TODOS los videos nuevos de finanzas (y cualquier cifra de dinero en cualquier marca) van en **soles**: la voz dice "soles" con letras ("veinte soles") y en pantalla se escribe **S/ 20**, **S/ 4.160**. Nunca más pesos ni dólares, ni "$". Montos realistas para Perú.

**Piloto de comedia y corrimiento (pedido del usuario, 21 dic 2026):** "Mi billetera renunció" (ESPANOL/renuncio-short, en soles) se programó el lun 21 dic a las 7 PM Lima (2026-12-22T00:00Z) en YouTube, Facebook, TikTok e Instagram de Dinero en 1 Minuto. Todos los shorts de Dinero que estaban programados del 21 dic al 6 ene (68 posts, 17 shorts) se corrieron UN día después (siguen a la 1 PM Lima). **El próximo short nuevo (#24) ahora sale el vie 8 ene 2027.**

**Voz "Jesús te habla" (elegida por el usuario el 21 dic 2026):** voz diseñada K, guardada en ElevenLabs como "Fe Animada - Jesús te habla", voice_id **`imfQ2bRG19Q0w8RAcc04`** (masculina, tono medio-bajo, cálida, aireada, muy pausada). Música de fondo original: `CANAL_BIBLIA/_motor/musica_paz.py` (piano + cuerdas, Fa mayor, sin batería; nunca copiar música ajena).

**"Jesús te habla" (cambio del usuario, 21 dic 2026; reemplaza la voz K y musica_paz.py):** al usuario no le gustó el video 1 (voz muy separada, música simple). Eligió la voz de biblioteca **Manuel - Narrador Reflexivo** (voice_id `SYJGdd62L3imfzgTqyem`, `eleven_v4`, 1 toma) y la música B de ElevenLabs Music (piano suave + violín y chelo, Fa mayor, sin batería, 100 s): `CANAL_BIBLIA/_motor/musica/jesus_te_habla_B.mp3`. Guiones SIN puntos suspensivos (que hable seguido) y cortar en la edición los silencios de más de 0,5 s.

**Rostro de Jesús (pedido del usuario, 21 dic 2026):** en los mensajes de Jesús y en cualquier video, usar SIEMPRE la imagen ORIGINAL de "Jesús te habla" (`CANAL_BIBLIA/jesus-te-habla/01-tu-nombre/v2/img/intro.png`, job de Higgsfield `1effb290-6dc8-43cd-96bc-cb2bf1eff263`, y sus rostros `cara_oscura`, `cara_azul`, `palmas`). No generar imágenes nuevas de Jesús.

**Dinero en 1 Minuto: HORARIO 7 PM (pedido del usuario, 21 dic 2026; reemplaza la 1 PM):** todos los shorts de Dinero en 1 Minuto salen a las **7 PM Lima (00:00Z del día siguiente)** en YouTube, Facebook, TikTok e Instagram. El 21 dic se movieron los 68 posts programados (#7 del mar 22 dic … #23 del jue 7 ene) de la 1 PM a las 7 PM del mismo día, y en las descripciones de YouTube "1 short nuevo cada día a la 1 PM" pasó a "a las 7 PM". El próximo short nuevo (#24) sale el vie 8 ene 2027 a las 7 PM Lima (2027-01-09T00:00Z).

**Jesús realista FUERA de Fe Animada (pedido del usuario, 24 dic 2026; reemplaza "Rostro de Jesús" del 21 dic):** la imagen realista de "Jesús te habla" (`jesus-te-habla/01-tu-nombre/v2/img/intro.png` y sus rostros) NO se usa en ningún video de Fe Animada, porque no combina con los dibujos. Queda guardada para otro canal (por decidir), junto con el video "Jesús te habla #1": no programarlo en Fe Animada. En Fe Animada, Jesús es siempre el dibujo animado: adulto = lámina `6048388b-3148-482f-b4d3-9c5fa1f4eab7`; de 12 años = `7b3260c3-ba65-4232-8654-364872dcbc1f` (José parte 2, plano 85).

**Serie "La vida de Jesús" en 2.5D (aprobada por el usuario, 24 dic 2026):** mismos personajes dibujados, en un mundo con profundidad 3D (capas, luces, sombras, cámara que se mueve). Una voz distinta por personaje (Mark narra, Manuel es Jesús adulto). Gancho en los primeros 3 s y pregunta dramática al final. Capítulos verticales de 2:00–2:50. Guiones en `CANAL_BIBLIA/vida-jesus/`.

**Bocas que hablan y música según el tema (pedido del usuario, 24 dic 2026), serie "La vida de Jesús":** todo personaje que habla tiene que mover la boca con su propia voz, y la música de fondo cambia con cada momento de la historia (río, desierto, tensión, victoria). Método en `CANAL_BIBLIA/desierto-anim/` (clips.py, labios.py, efectos.py).

**Ganchos e intriga (pedido del usuario, 24 dic 2026), en TODOS los videos y capítulos:** los primeros segundos llevan el mejor gancho del video (imagen fuerte + pregunta grande en pantalla). Durante la historia se siembra curiosidad cada 15–25 s con preguntas cortas en pantalla (`cfg.json` → "intrigas": [[inicio, fin, texto]]) y la respuesta llega al final, con una pregunta A/B para comentar.

**Movimiento 3D (pedido del usuario, 24 dic 2026), serie "La vida de Jesús":** personajes 2.5D en un mundo 3D, con cámaras de ángulos distintos y movimiento real en cada plano (órbita, dron, ángulo bajo, seguimiento; `cams.py`). No quiere "puras fotos": no mandarle borradores con imágenes fijas como si fueran el video, y calcular desde el inicio el costo de animar TODOS los planos.

**Duración (pedido del usuario, 24 dic 2026), Fe Animada / "La vida de Jesús":** nunca menos de 2:00. Variar de un capítulo a otro entre 2:00 y 2:55 (por ejemplo 2:50, 2:55, 2:30). Medir la voz antes de pedir imágenes; si queda corta, alargar el guion con datos bíblicos reales, no con pausas.

**Avance del siguiente capítulo (pedido del usuario, 24 dic 2026), en TODOS los videos:** al terminar se muestran partes del capítulo que sigue (2–4 escenas en movimiento, con el letrero "PRÓXIMO CAPÍTULO"), la voz lo anuncia por su nombre y cierra con "Suscríbete y sígueme para que no te pierdas más videos". Reemplaza a "Suscríbete para no perdértelo".

**Cada personaje habla (pedido del usuario, 24 dic 2026), en TODOS los capítulos:** los personajes importantes dicen sus propias frases, cada uno con su voz y según su personalidad (Judas nervioso, Caifás frío, Jesús sereno), con la boca en movimiento. El narrador solo une las escenas. Las frases salen de lo que la Biblia cuenta, con palabras propias.

**Sonidos reales que se oyen (pedido del usuario, 24 dic 2026):** cuando un animal u objeto importante sale en pantalla (el gallo de Pedro), se oye su sonido REAL, solo y sin voz encima, a la vez que su movimiento (canto + aleteo). Se buscan en `mcp__Higgsfield__search_sound_effects` (sin créditos; bajar uno nuevo para cada video y no subirlo al repositorio) y se dejan 1,5 s de pausa en `guion.json`. Ejemplo: final de `cena-anim/efectos.py`.

**Video seguido, sin pausas ni cortes (pedido del usuario, 24 dic 2026), en TODOS los capítulos:** no se deben notar silencios entre frases ni los cambios de escena.
- `guion.json`: `max_pausa` 0.15, `max_pausa_dialogo` 0.24 y pausas entre líneas de 0,16–0,2 s. Medir la duración ya sin pausas (sigue el mínimo de 2:00): el guion tiene que ser más largo.
- `cfg.json`: `"suave": 0.34` (los dos planos se mueven durante la transición) y render con `_motor/serie/armar_seguido.sh` (24 cuadros/s). `labios.py` quita las pausas del clip pasando rápido por el movimiento real: poner TODOS los clips hablados con pausa en `cfg.json` → `"sin_transformar"` (la transformación deja sombras). Clips acelerados o con cuadros repetidos: `_motor/serie/suaviza.py`.
- Sin soplidos (`M.paso`) en los cambios de escena, ambientes con `Mezcla.suave = 1.4`, música continua y planos de más de 1,3 s.
- Única pausa permitida: un sonido protagonista, como el canto del gallo.
- **Nada congelado ni voces cortadas (pedido del usuario, 24 dic 2026):** antes de armar, dentro de la carpeta del capítulo, pasar `_motor/serie/revisa_voz.py` (ninguna palabra cortada en seco, ningún silencio de más de 0,3 s salvo el sonido protagonista) y `_motor/serie/quietos.py` (ningún personaje quieto más de 0,4 s). Transcribir la voz final para confirmar que no sobran ni faltan palabras.
- **Cortes escondidos dentro de un clip:** los clips generados a veces traen un corte de fábrica. Pasar `_motor/serie/cortes.py` a todos antes de armar; se borran con `_motor/serie/empalma.py` (acercamiento + fundido de medio segundo). Para rehacer solo un trozo del video ya armado: `_motor/serie/parche.sh`.

**Capítulos nuevos de "La vida de Jesús" (pedido del usuario, 24 dic 2026):** siempre menos de 3:00 (tope 2:55) para que YouTube los tome como Short. El final lleva una sorpresa en forma de pregunta ("¿cuánto pesaba la cruz?"), sembrada a mitad del video para que la gente adivine en los comentarios. Las cifras, siempre comprobadas. Dolor de la Pasión: marcas rosado suave en vez de sangre roja, sin que se vea el golpe ni el clavo entrando.

**Dolor y terremoto que se oyen (pedido del usuario, 24 dic 2026), capítulo 7 "La cruz":** los azotes y los martillazos suenan con golpes reales, y se oyen los quejidos y el grito de Jesús llorando y el llanto de María (voces de ElevenLabs con sus mismas voces, sin palabras). Después de la oscuridad se ve y se oye el terremoto que sacude la ciudad. Ejemplo: `CANAL_BIBLIA/cruz-anim/efectos.py`.
- **Clips parejos (24 dic 2026):** los clips generados avanzan a saltitos (ciclos de 4 cuadros) y se sienten como pausas. Antes de armar, después de `labios.py`, pasar `_motor/serie/empareja.py entrada salida` a TODOS los clips del capítulo (no gasta créditos). Ejemplo: `mesas-anim`.

**"Jesús te habla" para el perfil personal de Facebook (pedido del usuario, 27 dic 2026):** Jesús (rostro realista original) habla a la cámara con la boca en movimiento, desde ángulos distintos, con paisajes, cámara con profundidad 3D y música de fondo; ovejas blancas pastando cuando el mensaje lo permita; llora con serenidad en la frase más fuerte. El llamado es "Sígueme para más" y comentar, NUNCA "suscríbete". El usuario lo sube a mano. Método: `CANAL_BIBLIA/jesus-te-habla/perfil-facebook/` (`boca.py`, y en `02-pajarito/`: plan.py, prep.py, armar.py, sonido.py), unos 110 créditos de Higgsfield por mensaje.

**"Sígueme" en Facebook, "Suscríbete" en YouTube (pedido del usuario, 27 dic 2026):** cada video nuevo lleva dos finales: el de YouTube dice y muestra "SUSCRÍBETE" (botón rojo); el de Facebook dice "Sígueme y comenta, para no perdértelo" y muestra el botón azul "+ SÍGUEME" (nunca el rojo de YouTube). Grabar las dos frases desde el inicio, en la misma toma de voz. En `cfg.json`: `"btn": ["SÍGUEME", "SIGUIENDO"]`. Ejemplo: `CANAL_HISTORIA/ep13_diamantes_amberes/fb/` (`une.sh`).

**"Sígueme" / "Suscríbete" en TODOS los videos (reforzado por el usuario, 27 dic 2026: "no te vuelvas a olvidar, todos los videos"):** vale para todas las marcas (Dinero en 1 Minuto, Fe Animada, Historia Chueca) y también para los ya programados. Facebook dice y muestra "Sígueme" (botón azul +); YouTube, "Suscríbete" (botón rojo). Sin gastar créditos: Dinero en 1 Minuto con `python3 oficina/cierre_redes.py <nombre>` (saca `publicados/<n>_youtube.mp4` y `_facebook.mp4`); Fe Animada e Historia Chueca con `python3 CANAL_BIBLIA/_motor/serie/final_facebook.py <carpeta> <Nombre>` (saca `fb/out/<Nombre>_sigueme.mp4`). Pasarlo SIEMPRE antes de programar.

**TikTok e Instagram también "Sígueme" (pedido del usuario, 27 dic 2026), en TODAS las marcas:** Facebook, TikTok e Instagram dicen y muestran "Sígueme" (botón azul +); solo YouTube dice "Suscríbete". Dinero en 1 Minuto: `python3 oficina/cierre_redes.py <n>` ya saca las 4 versiones (`publicados/<n>_youtube|facebook|tiktok|instagram.mp4`; no usar después `portada_en_video.sh`, porque borraría el final de TikTok). Fe Animada e Historia Chueca: el mismo `<Nombre>_sigueme.mp4` va a Facebook, TikTok e Instagram.

**Llamados para que la gente interactúe (pedido del usuario, 28 dic 2026: "guardar todo eso para todos los videos que salgan de ahí en adelante"), en TODOS los videos nuevos de TODAS las marcas:** la voz los dice y salen como letreros en pantalla.
1. **Inicio (seg 0–3):** gancho fuerte. En "Jesús te habla" empieza con "Espera…", con el rostro muy cerca, de frente y con fondo oscuro. Sin amenazas del tipo "no volverás a ver mis mensajes".
2. **Seg 10–15:** se avisa que al final hay algo para la gente ("al final vas a abrir tu WhatsApp, y vas a saber por qué") y sale el letrero SÍGUEME (en YouTube, SUSCRÍBETE).
3. **Final, en este orden:** "Abre tu WhatsApp y envíale este video a…" (una persona concreta según el tema: tu mamá, un amigo que se rindió) · "Compártelo en tu Facebook, porque…" · pregunta para comentar con 2 o 3 opciones · "Sígueme para más" con botón azul.
4. **Según la red:** Facebook, TikTok e Instagram dicen y muestran "Sígueme" (botón azul +); solo YouTube dice "Suscríbete" (botón rojo). "Compártelo en tu Facebook" va solo en la versión de Facebook; en las demás, "Compártelo". El perfil personal de Facebook ("Jesús te habla") nunca dice "suscríbete". Grabar todas las frases desde el inicio, en la misma toma de voz.
5. **Descripción:** lleva los mismos llamados (👇 comentar, 🔁 enviar por WhatsApp y compartir, ➕ seguir) y máximo 5 hashtags. No se dibujan logos reales.
- En clips de Seedance, la frase del WhatsApp va con voz encima de otra imagen (el filtro bloquea esos clips si la dice la boca). Ejemplo completo: `CANAL_BIBLIA/jesus-te-habla/perfil-facebook/07-te-cuida/` (letreros en `armar.py`, textos en `TEXTOS.md`).
- En Fe Animada e Historia Chueca van después del avance del próximo capítulo; que el video no pase de 2:55.

**El llamado del WhatsApp tiene que variar (pedido del usuario, 28 dic 2026), "Jesús te habla":** el primer párrafo engancha con una prueba o pregunta distinta en cada mensaje, no siempre "al final vas a abrir tu WhatsApp". Ejemplo: "¿Tienes un amigo de verdad? Toca compartir, abre tu WhatsApp y fíjate quién sale primero o segundo", y al final se le pide enviárselo. Mensajes cortos: 1:10 a 1:20. No afirmar que el orden de los contactos es una señal.

**CUENTACASOS | HISTORIAS REALES (pedido del usuario, 28 dic 2026, "para siempre"): nombre y estilo nuevos del canal Historia Chueca.** Desde el episodio 14 en adelante. Marca y textos: `CANAL_HISTORIA/marca/CUENTACASOS.md`.
- **Temas:** casos REALES comprobados de parejas (infidelidad, doble vida, divorcios), pleitos de familia, herencias, dinero escondido, robos y misterios. Mezclar los de pareja con los de misterio.
- **Como una novela, SIN NARRADOR:** la historia la cuentan solo los personajes hablando, cada uno con su voz y la boca en movimiento. Fechas y lugares van en letreros. (Aquí reemplaza a "Erick narra".)
- **Morbo y polémica:** peleas, reclamos, secretos y traiciones, con mucho drama. Un giro o pregunta nueva cada 15–25 s. Sin sangre, sin escenas íntimas y sin burlarse de las víctimas.
- **Primer segundo:** empieza en plena pelea o en el momento más fuerte, con la pregunta grande en pantalla. Nada de presentaciones.
- **Final:** giro real, dos bandos para comentar (A o B), llamados de siempre y avance del siguiente caso.
- **Duración:** 2:30–2:50 (tope 2:55), vertical, 2.5D en mundo 3D, todo animado.
- **Frecuencia recomendada (falta su visto bueno):** 1 caso por semana, martes 7 PM Lima; un video largo horizontal al mes uniendo 4 casos.
- **Miniatura:** 2 opciones por video para que elija. Una cara muy asustada o sorprendida, un secreto a la vista y máximo 4 palabras. Tiene que mostrar algo que sí pasa en el video.
- **Personas reales:** nombres cambiados y dibujos sin parecido, sobre todo si son personas privadas. En la descripción: "Basado en un caso real. Nombres cambiados y diálogos recreados".

**Llamado a mitad del video (pedido del usuario, 28 dic 2026), en TODOS los videos nuevos, además del llamado del final:** hacia la mitad, justo antes del momento más fuerte, la voz dice "Si este video te está gustando, suscríbete aquí arriba" y la historia continúa enseguida con una intriga ("y ahora mira lo que pasó"). Dura unos 5 s, sin cortar la música ni dejar pausa.
- El botón aparece animado en la parte de arriba, una mano lo toca y suena la campanita (`CANAL_HISTORIA/caso_premio_escondido/boton.py`: `capa(t, red)` y `campana()`, sin créditos).
- YouTube: "Suscríbete" (botón rojo + campana). Facebook, TikTok e Instagram: "Sígueme" (botón azul +). Grabar las dos frases en la misma toma de voz.
- En Cuentacasos lo dice un personaje, no un narrador (por ejemplo, Rosa la chismosa). Ejemplo: `CANAL_HISTORIA/caso_premio_escondido/GUION.md`, escena 3B.

**RECETA FIJA DE CUENTACASOS (pedido del usuario, 28 dic 2026: "guárdalo para que los otros videos también salgan tan similar como esto"):** todos los casos siguen el modelo de "El premio escondido" (`CANAL_HISTORIA/caso_premio_escondido/`). Revisar esta lista antes de escribir el guion y otra vez antes de entregar:
1. **Tema:** algo que la gente vive o comenta en su día a día: parejas, celos, infidelidad, plata escondida, suegras, herencias, pleitos de familia, o un caso real que salió en las noticias. Siempre comprobado con fuentes; lo recreado se anota.
2. **Segundo 0:** ya están peleando. Pregunta grande en pantalla y un secreto que se promete contar.
3. **Sin narrador:** 5 o 6 personajes, cada uno con su voz, su carácter y su boca en movimiento. Uno es chismoso y gracioso (como Rosa).
4. **Morbo y polémica:** una mentira en la cara, alguien que descubre todo, un reclamo a gritos y un castigo o giro final. Un letrero de intriga cada 15–25 s. Sin sangre, sin escenas íntimas y sin burlarse de las víctimas.
5. **Llamado a mitad del video:** lo dice el chismoso ("Si esta novela te está gustando…"), con el botón animado arriba y la campanita (`boton.py`), y la historia sigue enseguida.
6. **Final:** dos bandos (A o B), envíalo por WhatsApp a tu pareja, escena del próximo caso y botón. "Suscríbete" solo en YouTube; "Sígueme" en Facebook, TikTok e Instagram.
7. **Imagen:** dibujo 2.5D en mundo 3D, todo animado, cámaras de ángulos distintos, lugares y luces que cambian con cada escena.
8. **Sonido:** música distinta por momento, efectos reales que se oyen (lluvia, taza rota, martillo del juez), sin pausas ni cortes.
9. **Medidas:** 2:30–2:50 (tope 2:55), dinero en soles, nombres cambiados, 2 miniaturas para elegir.
10. **Antes de gastar y antes de publicar:** pedir el "sí" del usuario.

**Dinero en 1 Minuto: cambio de nicho SIN DECIDIR, guardado aparte (pedido del usuario, 28 dic 2026):** todo lo de este canal va en `CANAL_DINERO/`; empezar por `PARA_MANANA.md`. No mezclarlo con los demás canales. Opciones: serie de Toño (recomendada), animales o parejas. Reglas que el usuario dio si elige animales (`CANAL_DINERO/opcion_animales/`):
- **Imagen:** animales con aspecto REAL en un mundo 3D con profundidad, como documental de cine; nunca dibujos. La pelea se ve.
- **Sangre:** casi nada, el mismo nivel de Facebook en todas las redes. Sin heridas abiertas ni el momento de la muerte.
- **Duración:** 2:50 a 2:55. Narrador intenso; los animales no hablan y se oyen sus sonidos reales.
- Marcar siempre la casilla de contenido hecho con IA y no decir nunca que es una grabación.
- **Cámaras y enganche (pedido del usuario, 28 dic 2026):** ángulos siempre distintos y en movimiento (a ras del agua, bajo el agua, dron, ojos del animal, órbita, muy cerca, cámara lenta). Las 3 primeras escenas llevan cada una su propio enganche (pelea ya empezada, algo escondido, un giro).

**Películas bíblicas largas para Fe Animada (en prueba, 29 dic 2026):** el usuario las quiere cinematográficas y realistas, "que se vea un video real, como pasó" (personas creadas por IA, nunca actores ni personas reales; marcar siempre la casilla de IA y no decir que es una grabación). Horizontales, un plano nuevo cada 4–5 s, color de cine y grano. No reemplazan los dibujos de "La vida de Jesús" ni cambian la regla de Jesús dibujado. Estudio de la competencia: `CANAL_BIBLIA/peliculas/ESTUDIO_ARCHIVO_SANTO.md`; guion y prueba: `CANAL_BIBLIA/peliculas/01_sanson/`. El 29 dic 2026 el usuario aprobó el guion de Sansón y autorizó hasta 920 créditos de Higgsfield y 10.000 de ElevenLabs para esa película (no para otras). Publicar: pedir su "sí".

**Avisos en las películas largas (pedido del usuario, 29 dic 2026):** cada película lleva 4 avisos dichos por el narrador ("Si esta película te está gustando, suscríbete…"): tres repartidos en la historia y uno al final. Cada uno sale con su botón animado y sigue enseguida con un gancho de lo que viene. YouTube: "Suscríbete" (rojo). Facebook, TikTok e Instagram: "Sígueme" (azul). Narrador de Sansón: El Faraón 4 (`8mBRP99B2Ng2QwsJMFQl`). Método completo: `CANAL_BIBLIA/peliculas/01_sanson/` (planos.py, pedidos.py, dtw.py, mapa.py, monta.py, son.py, efectos.py, render.sh).

**Que se vea natural y real (pedido del usuario, 29 dic 2026), películas largas:** antes de entregar, mirar la película segundo a segundo (`anat.py` y `lupa.py`), no solo saltos y labios. Buscar: brazos o manos que no corresponden al cuerpo (de espaldas con las manos hacia adelante), gente que corre sin avanzar, objetos que cambian o desaparecen, cosas flotando, y que la imagen cuente lo mismo que la voz.
- Revisar cada imagen ANTES de animarla: si nace mal, el clip también.
- Movimientos de clip: una sola acción sencilla, pies en el suelo, cámara casi quieta. Nada de órbitas, giros ni gente volando.
- Escenas crueles (los ojos de Sansón): el hierro al rojo se acerca a la cámara, luz, oscuridad y el grito. Nunca la herida.
- Para añadir una escena a una película ya armada: `01_sanson/ojos.py` (la inserta y corre todo lo demás).

**Fe Animada pasa a llamarse "Fe de Película" en YouTube (decidido por el usuario, 29 dic 2026):** mismo canal (Blotato 61878; usuario nuevo **@fedepelicula**, en minúsculas, que reemplaza a @FeAnimada.Oficial), con películas bíblicas largas Y los dibujos de "La vida de Jesús". Marca en `CANAL_BIBLIA/marca/pelicula/` (logo, portadas, marca de agua). Facebook, TikTok e Instagram siguen como Fe Animada hasta que el usuario lo decida. Primera película: Sansón, 29 dic 2026, 7 PM Lima.

**TODO a las 7 PM EN PUNTO, nunca a la 1 PM (pedido del usuario, 29 dic 2026: "siempre tiene que ser a las 7 de la noche en punto"; "a la 1 no hay gente, de las 7 para adelante sí"), en TODAS las marcas:** cada video sale a las 7 PM Lima (00:00Z del día siguiente). Si esa noche ya hay otro video en el mismo canal, no moverlo a la tarde: correr los siguientes un día.

**Fe de Película: SOLO CINE REALISTA (pedido del usuario, 29 dic 2026; reemplaza "Y los dibujos de La vida de Jesús"):** de aquí en adelante se hacen películas bíblicas largas y realistas como Sansón, más shorts verticales sacados de ellas. Ya NO se hacen capítulos animados nuevos (el cap. 10 "El perseguidor" queda cancelado). Los caps. 3 a 9, ya hechos, salen del jue 31 dic al mié 6 ene. Short vertical sacado de una película: `CANAL_BIBLIA/peliculas/01_sanson/corto/` (tramos.py, imagen.py, rotulos.py, sonido.py, arma.sh, entrega.sh, mini.py): 2:40, sin revelar la respuesta, y al final "la película completa está en mi perfil" (en YouTube, "en el canal"). Próxima película anunciada: José, el soñador.

**El canal vuelve a llamarse "Fe Animada" (decidido por el usuario, 30 dic 2026; reemplaza "Fe de Película"):** YouTube "Fe Animada", usuario @FeAnimada.Oficial, con la foto, portada y marca de agua de `CANAL_BIBLIA/marca/salida/` y la descripción de `marca/DESCRIPCION_YOUTUBE.txt`. No volver a cambiarlo antes del 13 ene 2027 (YouTube permite 2 cambios en 14 días). Facebook: página "Fe Animada", usuario **facebook.com/historiafeanimada** (visto en su captura; bloquea cambios de nombre por 60 días).

**Dinero en 1 Minuto cambia a los muñequitos (decidido por el usuario, 31 dic 2026):** el canal empieza de cero con historias de los muñequitos blancos de bufanda naranja (3D hecho con código, 0 créditos de imagen; ejemplo: `CANAL_JOVENES/adios-avion/`). El usuario quiere quitar los 44 videos de finanzas de YouTube: lo hace a mano (se le recomendó ponerlos en privado, no borrarlos). Los shorts de finanzas #16–#23 siguen programados hasta que él diga que se cancelen. No poner nunca canciones ajenas extraídas de otros videos.

**Dinero en 1 Minuto deja de ser de finanzas y CAMBIA DE NOMBRE (decidido por el usuario, 31 dic 2026):** se aprovecha el mismo canal (31 suscriptores) para un canal solo de muñequitos: disciplina, miedo, esfuerzo, vida. NADA de temas de dinero. Modelo: @SimplyAnimatedVisuals (`CANAL_DINERO/ESTUDIO_SIMPLY_ANIMATED.md`): sin voz, 1 palabra sobre cada muñeco, acción desde el segundo 0, final en bucle. Personaje e historias propios. Falta elegir el nombre nuevo.

**Canal de muñequitos: "Bravely Animated" (31 dic 2026; antes Dinero en 1 Minuto):** solo Shorts, SIN voz: movimiento, música fuerte, sonidos y una palabra en inglés sobre cada cabeza (YOU, FEAR, DOUBT, HOPE). Títulos en inglés. Héroe fijo: camiseta azul, pantalón oscuro, zapatos rojos, bufanda verde y un farol; los demás grises, y ganan color cuando él los ayuda (sello del canal). Imágenes con código, 0 créditos. Marca y textos en `CANAL_JOVENES/bravely/marca/`; primera prueba en `CANAL_JOVENES/protege-tu-luz/`. No copiar historias ni castillos de Simply Animated.

**Bravely Animated: reglas de imagen (pedido del usuario, 31 dic 2026):** los muñecos hablan SIN voz: mueven la boca y su palabra en inglés sale encima de su cabeza cuando les toca. Solo el héroe lleva colores; los demás, blanco y negro con un único acento (por ejemplo, bufanda dorada). Los abrazos tienen que verse de verdad: de perfil, con el brazo completo del hombro a la mano sobre la espalda; si un adulto abraza a un niño, se arrodilla. Mirar los cuadros en grande y corregir los errores pequeños ANTES de mandar nada. Duración 33–43 s. Receta: `CANAL_JOVENES/bravely/RECETA.md`.
- **Manos naturales (31 dic 2026):** palma, 4 dedos de largo distinto y pulgar (`prueba-escalera/mundo.js`, función `hand`). En los abrazos, la mano abierta queda acostada sobre la espalda; al cargar algo, los dedos lo rodean sin atravesarlo. Dibujar a 1080 (`W=1080 ./dibuja.sh …`).

**Bravely Animated: VOZ + MÚSICA en videos largos (decidido por el usuario, 31 dic 2026; reemplaza "solo Shorts, SIN voz"):** un video largo horizontal por semana, con voz en inglés y música, más 1 o 2 Shorts solo con música sacados de él. Nicho: historias "What If… YOU" como TOI, siempre con un giro propio que casi nadie haya hecho (buscar en YouTube antes de escribir). Estudio: `CANAL_JOVENES/bravely/ESTUDIO_NICHO_DIC2026.md`. Primer guion: `CANAL_JOVENES/abuelo-bombero/GUION.md` (aprobado; voces grabadas el 31 dic 2026 con `eleven_v4`: narrador Aaron `nHNkELQbrfezWkoq8Q84`, abuelo Clauson `4wk84dtCQOFL9jgz5JM6`, Brad `B6uUx2p7cRgxseOUyP6P`, capitana Eryn `wa4sQVgbDDzUDEzJwch3`; se unen gratis con `alinea.py`, `monta_voz.py` y `revisa.py`).

**Bravely Animated ya reemplazó a Dinero en 1 Minuto (31 dic 2026):** el usuario cambió nombre, usuario (@BravelyAnimatedVisuals), foto, portada y descripción en YouTube. El 31 dic se cancelaron las 32 publicaciones de finanzas que quedaban (#16–#23; copia en `CANAL_DINERO/finanzas_cancelados_31dic.json`): no reprogramarlas. Muñeco oficial: gorra roja con la B y visera verde, curita en la mejilla, polera roja y mochila verde. Marca en `CANAL_JOVENES/bravely/marca/nueva/` (portada elegida: `portada_grande_oscuro_youtube.jpg` y `_facebook.jpg`; foto `perfil.png`, fondo amarillo) y textos en `CANAL_JOVENES/bravely/marca/TEXTOS.md`. Reemplaza al héroe de camiseta azul con farol.

**Con voces, sin letras encima (pedido del usuario, 31 dic 2026), Bravely Animated:** si los muñecos hablan con voz, sus diálogos NO se escriben en pantalla. Solo se quedan los títulos que ninguna voz dice (gancho del inicio y pregunta del final).

**Reflexiones 3D para Fe Animada (video aprobado por el usuario, 31 dic 2026):** formato igual al de los videos cristianos que mandó (el de la llanta, 24,5 M de vistas): dibujo 3D de película, 60–75 s, vertical, todo animado y con bocas que hablan. Jesús hace con sus propias manos algo que parece malo en el segundo 0 ("Hoy vas a llorar por mi culpa"), un objeto abre y cierra la historia (la cuerda), dos sorpresas, pregunta para comentar y botón sobre la última escena. Historias y personajes propios. Su Jesús en 3D: imagen `844603c7-4339-4efd-9393-72a84adccb2e` (solo para estas reflexiones). Primer video: `CANAL_BIBLIA/reflexiones3d/01_la_lluvia/` ("Jesús le arruinó el día"; pedidos.py, dtw.py, arma.py, suena.py, une.sh, mini.py), unos 117 créditos de Higgsfield y 1.000 de ElevenLabs. Estudio: `reflexiones3d/ESTUDIO.md`. Cada video nuevo: pedir el sí para el guion, los créditos y publicar.

**Reflexiones 3D: primero el PELIGRO y la REFLEXIÓN (pedido del usuario, 31 dic 2026):** antes de escribir el guion se llenan y se le muestran 4 líneas: (1) qué hace Jesús que parece malo; (2) de qué PELIGRO real salva a la persona, y se tiene que VER en pantalla; (3) la frase donde Jesús se lo explica a esa persona, cara a cara ("yo hice esto para que…"), no solo a la cámara; (4) la reflexión en una frase. Si falta una, no se escribe ni se gasta. Además: reclamo llorando a Jesús, respuesta y abrazo de Jesús. Comparación con la llanta en `CANAL_BIBLIA/reflexiones3d/ESTUDIO.md`.
- **Réplica de la llanta (pedido del usuario, 31 dic 2026: "extraigas todo… mejorar, no empeorar"):** toda reflexión 3D sigue plano por plano `CANAL_BIBLIA/reflexiones3d/FICHA_LLANTA.md` (tiempos, encuadres, silencios, luz, música, subtítulos de 1 palabra) con historia, personajes y frases propias. Ejemplo: `reflexiones3d/02_la_caida/GUION.md`.
- **Acabado de las reflexiones 3D (pedido del usuario, 1 ene 2027):** "La caída" (Mateo) le pareció rara y poco profesional; quiere el acabado del video del auto y el tren. Protagonista ADULTO, colores apagados y naturales, tela, pelo y piel con textura, luz nublada de cine, catástrofe enorme que parezca real, tomas largas y cercanas. Nada de naranja y azul saturados, plástico ni caídas cómicas. No mandar escenas sueltas fuera de orden. Modelo de acabado: `CANAL_BIBLIA/reflexiones3d/03_el_bote/img/prueba_acabado.jpg` (job `1fa6ff45-e712-4232-aa9c-bcb3bc774615`, `gpt_image_2_6`, 1 crédito) y su `GUION.md`.

**Fe Animada: UN DÍA SÍ Y UN DÍA NO (pedido del usuario, 31 dic 2026; reemplaza "1 diario" y "4 videos por semana"):** 1 video a las 7 PM Lima, intercalado: sáb 2 ene (cap. 4), lun 4 (5), mié 6 (6), vie 8 (7), dom 10 (8), mar 12 (9).
- El jue 14 ene sale la reflexión 3D "Jesús le arruinó el día" (vertical). El siguiente hueco es el sáb 16 ene 2027.

**Próximas reflexiones 3D: MÁS LARGAS y en HORIZONTAL (pedido del usuario, 31 dic 2026; reemplaza "60–75 s, vertical"):** desde la siguiente, dibujarlas a lo ancho (16:9) desde la primera imagen, sin franjas ni lados borrosos, y más bonitas. Medir el costo completo antes de pedir su sí.
