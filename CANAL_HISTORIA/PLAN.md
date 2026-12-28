# Canal nuevo: historia curiosa con muñecos 2.5D (español)

Decidido por el usuario el 17 dic 2026: canal NUEVO desde cero, en español, de historia curiosa.
Estilo inspirado en el formato de WinkLore: muñecos 2D planos dentro de mundos 3D detallados.
De ese canal tomamos solo la estructura y el ritmo. Personajes, historias y diseño son nuestros.
Prompts: `oficina/ESTILO_25D_PROMPTS.md`.

## Nombre (por elegir)
1. **Historia Chueca** (recomendado): corto, gracioso, se recuerda fácil.
2. Pasó de Verdad
3. Historia en 1 Minuto

## Formato
- Vertical 9:16, de 45 a 60 s, con una historia real por video.
- El título es una pregunta o una paradoja: "¿Por qué…?" o "El hombre que…".
- Se cuenta como mini historia con personajes, diálogo corto y un remate gracioso.
- Subtítulos de 1 palabra en el centro, blancos, en Montserrat ExtraBold.
- La imagen cambia cada 1 o 2 s; los clips animados duran de 4 a 6 s.
- Al final, una pregunta para comentar.
- Datos reales con fuentes anotadas en cada GUION.md.

## Diseño propio de los muñecos (para no parecer copia)
- Cabeza ovalada color crema (no círculo blanco perfecto).
- Mejillas rosadas, ojos de punto y cejas gruesas.
- Nariz pequeña en forma de botón.

## Costo estimado por video
- Higgsfield: unos 25 a 35 créditos (12 imágenes y 10 clips seedance mini de 4–5 s).
- ElevenLabs: la voz.
- Hay que preguntar antes de cada gasto.

## Prueba de estilo (17 dic 2026, 5 créditos de Higgsfield, gpt_image_2_6)
Las imágenes están en `ep01_torre_eiffel/prueba/`. IDs para usar como referencia (image_references):
- Lustig, hoja de personaje: `529b3ad3-d814-46d6-905f-eee63665acda`
- Poisson, hoja de personaje: `ea9b8b7b-b732-44a5-8aaf-8966bb873fd7`
- París 1925, escenario: `3bbd8c46-43d3-4701-990e-43e5852670f6`
- Escena 1 (Lustig y la torre): `02ede0b2-158a-45f9-9023-56f4213b297f`
- Escena 2 (el susurro en el hotel): `c7cf7d7e-b7fd-4b4e-8cb8-eed27a68f39a`

## Episodio 1 terminado (17 dic 2026)
- Video: `ep01_torre_eiffel/historia_chueca_ep01_torre_eiffel.mp4` (52,4 s, 9:16, −16 LUFS, sin negros ni congelados).
- Voz: ElevenLabs **Ernesto - Mischievous and Witty** (`MS8Qo3Hvu9TAfl6zv8lS`, latino, pícaro), eleven_v4, 1 toma, 393 créditos. Voz propuesta para todo el canal.
- Imágenes: 12 escenas (gpt_image_2_6, 1 crédito c/u) en `img/`; 6 clips seedance_2_0_mini 4 s 720p en `clips/` (escenas 1, 6, 8, 9, 10, 12).
- Gasto total: ~15 imágenes + ~24 de clips ≈ 39 créditos Higgsfield + 393 ElevenLabs.
- Montaje: `make_sound.py` (pizzicato sigiloso + efectos) y `make_video.py` (fotos con zoom, clips, 1 palabra centrada Montserrat Black, palabras clave en amarillo, gancho arriba, cierre en loop con la escena 1).

## Regla fija (pedido del usuario, 17 dic 2026): PURA ANIMACIÓN + narrador de siempre
- Cada escena es un clip animado (seedance_2_0_mini 720p 9:16, 4–7 s). **Nada de fotos fijas con zoom.**
- Narrador: **Orozco** (`MFczlrjgpEos5t8Rwlto`, eleven_v4), el de siempre. La voz Ernesto se descartó.
- El ep01 se rehízo así (13 tramos, todos clips). Costo por episodio ≈ 12 imágenes + ~13 clips ≈ 70 créditos Higgsfield + ~380 ElevenLabs.
- Aplica desde la parte 2 en adelante.

## Cuentas en Blotato (conectadas por el usuario el 17–18 dic 2026)
- YouTube Historia Chueca: accountId **63287** (canal @HistoriaChuecaOficial)
- Facebook página Historia Chueca: accountId **70152** + pageId **882925881580954** (facebook.com/HistoriaChuecaOficial)
- TikTok @historiachuecaoficial: accountId **75922**
- Instagram: todavía no tiene cuenta propia.

## Publicado
- 18 dic 2026: ep01 Torre Eiffel, publicado al momento con portada como primer cuadro (`ep01_torre_eiffel/mini/`).
  - YouTube: https://www.youtube.com/watch?v=JDkX09dt7FM
  - Facebook: https://facebook.com/reel/2418364382327998/
  - TikTok: https://www.tiktok.com/@historiachuecaoficial/video/7720527504523513108
- Programados en Blotato (18 dic 2026), 7 PM Lima, YouTube + Facebook + TikTok con portada como primer cuadro:
  - ep02 Lustig y Capone: sáb 19 dic 00:00Z (YT a409549e, FB 47683988, TT 19e641e0).
  - ep03 Yamaguchi: dom 20 dic 00:00Z (YT db3342d6, FB 59227cc7, TT 91a88add).
  - ep04 Alcatraz: lun 22 dic 00:00Z = dom 21 dic 7 PM Lima (YT 06c764d0, FB d957c834, TT 68b04e01).
  - ep05 D. B. Cooper: mar 23 dic 00:00Z = lun 22 dic 7 PM Lima (YT ffdd8f89, FB 70941875, TT 79f0a073).
  - ep06 Los 4 hermanitos de Colombia: mié 24 dic 00:00Z = mar 23 dic 7 PM Lima (YT 837b1074, FB de0ea247, TT 0b82c455).
  - ep07 La cueva de Tailandia: sáb 27 dic 00:00Z = vie 26 dic 7 PM Lima (YT abc97850, FB 2364a9e8, TT c618249c).
  - ep08 Los 33 mineros de Chile: dom 28 dic 00:00Z = sáb 27 dic 7 PM Lima (YT e74e98c1, FB 95d26c88, TT aa003b4a).
  - ep09 El avión en el río Hudson: lun 29 dic 00:00Z = dom 28 dic 7 PM Lima (YT 7dc0ff6e, FB 8cedcfed, TT 49654d84).
  - ep10 Antártida (muro de hielo): lun 21 dic 00:00Z = dom 20 dic 7 PM Lima (YT 527f38d5, TT 9ec86c0d, FB 7502521e; FB se programó después de que el usuario reconectó Facebook el 20 dic 2026; esta vez no se borró ninguna publicación de Facebook).

## Nueva línea (pedido del usuario, 18 dic 2026)
Seguir con Historia Chueca, pero con **historias de países** (EE. UU., Panamá, Brasil, Perú, Italia y otros): historias muy hermosas, llamativas e interesantes. Mismo formato (2:30–3:00, animado, voz de Erick, pregunta abierta con respuesta al final, llamados a la acción). Cada guion se aprueba antes de gastar.
Ideas propuestas (18 dic): Perú, el niño que guio al explorador a Machu Picchu · Perú, los chasquis que llevaban pescado fresco del mar al Inca · Brasil, el día que Río fue la capital de un imperio europeo (1808) · Brasil, los mensajes escondidos dentro del Cristo Redentor · Panamá, los barcos que suben una montaña de agua (el Canal) · Italia, Venecia construida sobre un bosque bajo el agua · EE. UU., la Estatua de la Libertad pagada con monedas de 120.000 personas · Colombia, la balsa de oro de El Dorado que encontraron unos campesinos · Chile, los 33 mineros · Bolivia y Perú, las islas flotantes de los Uros.
**Ajuste (18 dic 2026, pedido del usuario):** historias RECIENTES de los países más conocidos del mundo, que impacten y generen apego (la gente pegada a la pantalla). Lista propuesta: Colombia 2023 los 4 hermanitos 40 días en la selva · Tailandia 2018 los 12 niños de la cueva · Chile 2010 los 33 mineros · EE. UU. 2009 el avión que aterrizó en el río Hudson · Canadá 2001 el pueblo de Gander que recibió a 6.700 pasajeros · Brasil el pingüino Dindim que vuelve cada año con el hombre que lo salvó · Francia 2018 el "Spiderman de París" · Japón 2011/2012 el balón que cruzó el océano tras el tsunami · México 2017 la perrita rescatista Frida · India el hombre que plantó un bosque solo.

## Cierre de los videos (pedido del usuario, 20 dic 2026)
Ya NO se anuncia ni se revela el tema del próximo video. Al final la voz pide: "Escribe en los comentarios qué historia te gustaría ver en el próximo video" + suscríbete. Empieza en el ep10 (Antártida).

## Pausa para medir (pedido del usuario, 21 dic 2026)
No se hacen episodios nuevos por ahora. El domingo 27 dic 2026 se revisan las vistas y resultados de los episodios publicados y, según eso, se decide el siguiente video.

## Cambio de fechas (pedido del usuario, 24 dic 2026, 11:40 PM Lima)
- ep07 Cueva de Tailandia: adelantado al jue 24 dic 11:45 PM Lima (2026-12-25T04:45Z) en YouTube, Facebook y TikTok (schedules 8807543, 8807545, 8807546).
- ep08 Mineros de Chile: adelantado al vie 25 dic 7 PM Lima (2026-12-26T00:00Z) (schedules 8809079, 8809084, 8809089).
- ep09 Avión del Hudson: sin cambios, lun 28 dic 7 PM Lima (2026-12-29T00:00Z).
- ep07 PUBLICADO (24 dic, 11:45 PM Lima): https://www.youtube.com/watch?v=lfy2Fev3ebE · https://facebook.com/reel/2066525144015884/ · https://www.tiktok.com/@historiachuecaoficial/video/7723098065065872660
- Miniatura siempre (pedido del usuario): portada como primer cuadro en las 3 redes + thumbnailUrl en YouTube. Comprobado en ep07 y ep08.
- ep09 Avión del Hudson: adelantado (sí del usuario) al sáb 26 dic 7 PM Lima (2026-12-27T00:00Z). Después no queda ningún episodio programado.

## Episodio 11 (pedido del usuario, 25 dic 2026)
"Hagamos el capítulo siguiente": Gander, guion en `ep11_gander/GUION.md`, en espera de aprobación.
- ep11 El pueblo que recibió a 6.700 desconocidos (Gander): APROBADO por el usuario el 25 dic 2026 y programado para el dom 27 dic 7 PM Lima (2026-12-28T00:00Z) en YouTube, Facebook y TikTok con su miniatura (schedules YT 9162331, FB 9162327, TT 9162328). Título de YouTube: máximo 100 caracteres.

## Resultados en Facebook (27 dic 2026) y episodio 12
Vistas: D. B. Cooper 4.965 · Alcatraz 4.794 · mineros 388 · Lustig/Capone 358 · Torre Eiffel 249 · cueva 234 · hermanitos 231 · Yamaguchi 212 · Antártida 198 (Hudson todavía sin datos). **Funcionan los robos y fugas SIN RESOLVER** con pregunta "¿tú qué crees?". YouTube y TikTok no se midieron.
- ep12: el robo del Museo Gardner (Boston, 1990). Guion aprobado el 27 dic 2026 (`ep12_museo_gardner/GUION.md`). Video APROBADO por el usuario el 27 dic 2026 y programado para el lun 28 dic 7 PM Lima (2026-12-29T00:00Z) en YouTube, Facebook y TikTok con su miniatura (envíos YT a49c1fcf-b9f8-4072-9f9d-6dbc52df5f15, FB 3afa4294-23d7-4944-aadb-f2b3be02125f, TT 19b1a03b-b386-4eb3-8999-e9daead12d4e).

## Resultados en YouTube (26 dic 2026, noche de Lima; vidIQ)
53 suscriptores (10 el 19 dic) y unas 8.900 vistas. Vistas: #1 2.141 · #2 1.320 · #4 1.224 · #3 1.154 · #8 1.126 (1 día) · #5 1.066 · #9 772 (en 3 h) · #7 28 · #6 19 · #10 6.
- **#10 dura 3:02 y YouTube lo cuenta como video largo, no Short.** Tope del canal: 2:55.
- En YouTube el tema pesa menos que en Facebook: los rescates #8 y #9 también van bien. Causa de #6 y #7: sin saber.
- El canal no está conectado a vidIQ: no se ve retención ni de dónde llegan las vistas.

## Episodio 13 (pedido del usuario, 27 dic 2026)
El sándwich de los 340 millones (robo de diamantes de Amberes, 2003): `ep13_diamantes_amberes/`. Video terminado el 27 dic 2026 (229,25 créditos de Higgsfield y unos 1.500 de ElevenLabs), APROBADO y programado para el mar 29 dic 7 PM Lima (2026-12-30T00:00Z) en YouTube, Facebook (versión "Sígueme", `fb/out/Diamantes_sigueme.mp4`) y TikTok. Truco nuevo: los personajes que se cuelan en las imágenes se quitan con `flux_3_1_image` modo fast (0,5 créditos, `limpia.py`). Idea de reserva: el túnel del Banco Central de Fortaleza (Brasil, 2005).

Episodio 14 (Los ladrones que desaparecieron rodeados, Acassuso 2006): guion en `ep14_banco_rio/GUION.md`, APROBADO, EN PAUSA con las voces hechas (ver `AVANCE.md`; tope 95.000 de ElevenLabs). Primer hueco libre: mié 30 dic 7 PM Lima.

**Cuentacasos, caso 1: "El premio escondido"** (`caso_premio_escondido/`): terminado (2:35) y APROBADO el 28 dic 2026. Programado para el mar 5 ene 2027, 7 PM Lima (2027-01-06T00:00Z) en YouTube (63287, "Suscríbete"), Facebook (70152 / página 882925881580954) y TikTok (75922), las dos con la versión "Sígueme". Instagram: NO programado, porque el canal no tiene cuenta propia conectada en Blotato. Envíos: 09b79f35…, 5267cc1d…, edc3e033…. Próximo caso anunciado: la mujer que llegó a su propio funeral (martes 12 ene).
