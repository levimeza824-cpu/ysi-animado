# Fe Animada: publicaciones (Blotato)

Regla fija: cada video de Fe Animada sale a las 7 PM Lima (00:00Z del día siguiente) en YouTube, Facebook (reel) y TikTok, con:
- historia en Facebook 20 min después (`salida/historia_<n>.jpg`). TikTok no admite historias por Blotato: el usuario las sube a mano;
- carrusel "¿SABÍAS QUE…?" (3 imágenes) a las 12 PM Lima, en Facebook (`_fb`, 1080x1350) y TikTok (`_tt`, 1080x1920).

Material: `make_publi.py`. Los archivos se pasan a Blotato como URL de GitHub raw fijada al commit `a90aacb` (la subida directa a database.blotato.io está bloqueada por el proxy).

| Video | Fecha (Lima) | YouTube | Facebook reel | TikTok | Historia FB | Carrusel FB | Carrusel TT |
|---|---|---|---|---|---|---|---|
| La mujer que tocó el manto | mar 8 dic 7 PM | 58220834 | 0813c0ab | MANUAL (usuario) | 3ce30c9e | 3e02bcf0 (5 PM) | — |
| La hija de Jairo | jue 10 dic 7 PM | 1389b37a | 69114397 | ff380678 | 1bbeb17e | PENDIENTE (límite 200) | PENDIENTE (límite 200) |
| Los panes y los peces | sáb 12 dic 7 PM | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
| Jesús camina sobre el agua | lun 14 dic 7 PM | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
| Zaqueo | mié 16 dic 7 PM | cola | cola | cola | cola | cola (12 PM) | cola (12 PM) |

8 dic 2026: Blotato llegó al límite de 200 publicaciones programadas (plan actual). Faltan 14 publicaciones de Fe Animada.

## Momentos clave de 60 s (`make_momentos.py`, gratis)
| Momento | Fecha (Lima) | YouTube | Facebook | TikTok |
|---|---|---|---|---|
| Manto: el segundo exacto en que Jesús sintió que lo tocaron | mié 9 dic 7 PM | cola | cola | MANUAL (usuario) |
| Jairo: «Talita cumi» | vie 11 dic 7 PM | cola | cola | cola |
| Panes: sobraron 12 canastas | dom 13 dic 7 PM | cola | cola | cola |
| Agua: Pedro empieza a hundirse | mar 15 dic 7 PM | cola | cola | cola |
| Zaqueo: Jesús lo llama por su nombre | jue 17 dic 7 PM | cola | cola | cola |
("cola" = en `pendientes.json`; la tarea diaria de 8:37 PM Lima lo programa cuando hay espacio.)

## Instagram @historiafeanimada (Blotato 93795, conectada 8 dic 2026)
Aprobado por el usuario el 8 dic 2026 ("Sí, agrégalos a Instagram"). Reel a las 7 PM Lima (con coverImageUrl = `<n>-anim/out/mini_instagram.jpg`, máx. 5 hashtags) + historia 20 min después; momentos clave también como reel. Todo en cola (`pendientes.json`, claves `*_instagram`, `*_historia_ig`).
| Video | Reel | Historia IG |
|---|---|---|
| Momento Manto (mié 9 dic) | cola | — |
| La hija de Jairo (jue 10 dic) | cola | cola |
| Momento Jairo (vie 11 dic) | cola | — |
| Los panes y los peces (sáb 12 dic) | cola | cola |
| Momento Panes (dom 13 dic) | cola | — |
| Jesús camina sobre el agua (lun 14 dic) | cola | cola |
| Momento Agua (mar 15 dic) | cola | — |
| Zaqueo (mié 16 dic) | cola | cola |
| Momento Zaqueo (jue 17 dic) | cola | — |

## La Anunciación (Navidad, parte 1) — aprobado por el usuario el 8 dic 2026
| Qué | Cuándo (Lima) | Redes | Estado |
|---|---|---|---|
| Carrusel "¿Sabías que…?" | dom 20 dic 12 PM | Facebook, TikTok | programado |
| Video | dom 20 dic 7 PM | YouTube, Facebook, TikTok, Instagram | en cola |
| Historias | dom 20 dic 7:20 PM | Facebook, Instagram | en cola |
| Momento clave (60 s) | lun 21 dic 7 PM | YouTube, Facebook, TikTok, Instagram | en cola |

## Programado por la tarea diaria (9 dic 2026, 01:40Z) — Blotato quedó en 200
| Clave | Fecha (UTC) | ID |
|---|---|---|
| momento_manto_youtube | 2026-12-10T00:00:00Z | 9ab81f2c |
| momento_manto_facebook | 2026-12-10T00:00:00Z | 45918c84 |
| momento_manto_instagram | 2026-12-10T00:00:00Z | 693efbd8 |
| jairo_carrusel_fb | 2026-12-10T17:00:00Z | 6f3a3c89 |
| jairo_carrusel_tt | 2026-12-10T17:00:00Z | 779f8168 |
| jairo_instagram | 2026-12-11T00:00:00Z | afcfcc76 |
| jairo_historia_ig | 2026-12-11T00:20:00Z | 2d184250 |
| momento_jairo_youtube | 2026-12-12T00:00:00Z | c655a60d |
| momento_jairo_facebook | 2026-12-12T00:00:00Z | 9661d7e5 |
| momento_jairo_tiktok | 2026-12-12T00:00:00Z | 102061ae |
| momento_jairo_instagram | 2026-12-12T00:00:00Z | c8b198ea |
| panes_carrusel_fb | 2026-12-12T17:00:00Z | 7a5f3a2b |
| panes_carrusel_tt | 2026-12-12T17:00:00Z | 8497b824 |
| panes_youtube | 2026-12-13T00:00:00Z | a396674b |
| panes_facebook | 2026-12-13T00:00:00Z | 0771b3c2 |
| panes_tiktok | 2026-12-13T00:00:00Z | a5bb3e84 |
| panes_instagram | 2026-12-13T00:00:00Z | 1a531c5c |
| panes_historia_fb | 2026-12-13T00:20:00Z | f2c76473 |
| panes_historia_ig | 2026-12-13T00:20:00Z | b722c982 |
| momento_panes_youtube | 2026-12-14T00:00:00Z | fdb535d6 |
| manto_instagram | 2026-12-10T17:00:00Z | 310bb925 |
| momento_manto_tiktok | 2026-12-10 (manual) | subido a mano por el usuario |
| momento_panes_facebook | 2026-12-14T00:00:00Z | 530da90a |
| momento_panes_tiktok | 2026-12-14T00:00:00Z | 77166239 |
| momento_panes_instagram | 2026-12-14T00:00:00Z | 087ed64d |
| agua_carrusel_fb | 2026-12-14T17:00:00Z | f544add8 |
| agua_carrusel_tt | 2026-12-14T17:00:00Z | 13a4ad44 |
| agua_youtube | 2026-12-15T00:00:00Z | ecaa8729 |
| agua_facebook | 2026-12-15T00:00:00Z | da48234f |
| agua_tiktok | 2026-12-15T00:00:00Z | a4a3bcf1 |
| agua_instagram | 2026-12-15T00:00:00Z | 77fe7a57 |
| agua_historia_fb | 2026-12-15T00:20:00Z | a1c3df68 |
| agua_historia_ig | 2026-12-15T00:20:00Z | 8d108898 |
| momento_agua_youtube | 2026-12-16T00:00:00Z | 3abf250f |
| momento_agua_facebook | 2026-12-16T00:00:00Z | 76497390 |
| momento_agua_tiktok | 2026-12-16T00:00:00Z | 17091fcc |
| momento_agua_instagram | 2026-12-16T00:00:00Z | ed9cad01 |
| zaqueo_carrusel_fb | 2026-12-16T17:00:00Z | 48742543 |
| zaqueo_carrusel_tt | 2026-12-16T17:00:00Z | cc1d9566 |
| zaqueo_youtube | 2026-12-17T00:00:00Z | 972f3dc8 |
| zaqueo_facebook | 2026-12-17T00:00:00Z | fff85cbd |
| zaqueo_tiktok | 2026-12-17T00:00:00Z | f4c5d3e4 |
| zaqueo_instagram | 2026-12-17T00:00:00Z | 12b0914f |
| zaqueo_historia_fb | 2026-12-17T00:20:00Z | d240e6d4 |
| zaqueo_historia_ig | 2026-12-17T00:20:00Z | 8bc823ff |
| momento_zaqueo_youtube | 2026-12-18T00:00:00Z | 493704fb |
| momento_zaqueo_facebook | 2026-12-18T00:00:00Z | 36e83e53 |
| momento_zaqueo_tiktok | 2026-12-18T00:00:00Z | 5b42f7c6 |
| momento_zaqueo_instagram | 2026-12-18T00:00:00Z | 999cdbf1 |
| anunciacion_carrusel_fb | 2026-12-20T17:00:00Z | 75640994 |
| anunciacion_carrusel_tt | 2026-12-20T17:00:00Z | 6d42a616 |
| anunciacion_youtube | 2026-12-21T00:00:00Z | 3e70df4d |
| anunciacion_facebook | 2026-12-21T00:00:00Z | 43692fed |
| anunciacion_tiktok | 2026-12-21T00:00:00Z | c3c80c3c |
| anunciacion_instagram | 2026-12-21T00:00:00Z | 35af07cf |
| anunciacion_historia_fb | 2026-12-21T00:20:00Z | 1f14ed8d |
| anunciacion_historia_ig | 2026-12-21T00:20:00Z | c6df4154 |
| momento_anunciacion_youtube | 2026-12-22T00:00:00Z | ca61e9be |
| momento_anunciacion_facebook | 2026-12-22T00:00:00Z | 31158a76 |
| momento_anunciacion_tiktok | 2026-12-22T00:00:00Z | 34b6ecd0 |
| momento_anunciacion_instagram | 2026-12-22T00:00:00Z | bab95ae3 |

## Miniatura como primer cuadro en YouTube (pedido del usuario, 12 dic 2026)
YouTube trata los videos verticales de menos de 3 min como Shorts e ignora la thumbnailUrl de Blotato. Por eso, en YouTube se usa el video con la miniatura en los primeros 0,2 s:
- Videos completos: `salida/<n>_portada.mp4` (mini_vertical). Cambiados: panes 8275469, agua 8328705, zaqueo 8328746, anunciacion 8382331.
- Momentos clave: `salida/momento_<n>_portada.mp4` (cuadro del segundo 1,5 con "MOMENTO CLAVE"). Cambiados: momento panes 8275491, agua 8328728, zaqueo 8328757, anunciacion 8382358.
Regla para los nuevos: en YouTube subir siempre la versión _portada. Aun así YouTube puede elegir otro cuadro; la forma segura es cambiarla a mano en la app de YouTube (Editar → miniatura).

## Pregunta para comentar (12 dic 2026)
Se cambió el texto de 28 publicaciones programadas (completos de YouTube, momentos en las 4 redes, carruseles de FB y TT) para agregar "Comenta AMÉN si…" o "¿Cuál no sabías: 1, 2 o 3?". Las de FB, TT e IG de los videos completos ya lo tenían.

## Memes (programados el 13 dic 2026, 5 PM Lima = 22:00Z, YT + FB + TT + IG)
| Día | Meme |
|---|---|
| 13 dic | meme_agua 5:02 PM + video agua 7 PM (adelantados del 14 a pedido del usuario; carrusel a las 6 PM, historias 7:20 PM) |
| 15 dic | meme_panes |
| 16 dic | meme_zaqueo (video zaqueo 7 PM) |
| 17 dic | meme_jairo |
| 20 dic | meme_anunciacion (video anunciación 7 PM) |
| 22 dic | meme_jose (video José 7 PM, en pendientes.json) |
Momentos clave borrados de Blotato: 13, 15, 17 y 21 dic.
- 13 dic 6 PM (23:00Z): carrusel de datos de José (pie "VIDEO COMPLETO EL 22 DIC", `salida/jose22_dato*`) en Facebook, TikTok e Instagram, a pedido del usuario. Se quitó el carrusel de José del 22 dic de pendientes.json. El carrusel de agua pasó a las 6:30 PM.
- 13 dic: el usuario pidió borrar el carrusel de José de las 6 PM (FB, TT, IG) y las historias de las 7:20 PM (FB, IG). Borrados. Queda el video de agua a las 7 PM y el carrusel de agua a las 6:30 PM.
- 13 dic 6:30 PM: carrusel de datos de agua también en Instagram.

## Semana del 13 dic 2026 (pedido del usuario): 5 PM meme + 3 datos curiosos (FB, TT, IG), 7 PM video
| Día | 5 PM | 7 PM |
|---|---|---|
| Dom 13 | meme agua (5:02) + datos agua (6:30) | Pedro sobre el agua |
| Lun 14 | meme zaqueo + datos zaqueo | Zaqueo |
| Mar 15 | meme anunciación + datos anunciación | La Anunciación |
| Mié 16 | meme José + datos José | José y el viaje a Belén |
| Jue 17 | meme panes | — |
| Vie 18 | meme jairo | — |
| Sáb 19 | — | — |
Historias "Nuevo video" quitadas (el usuario las borró el 13 dic). José ya no está en pendientes.json.
- 13 dic: el usuario ya NO quiere memes en Fe Animada. Borrados los memes de Zaqueo (14), Anunciación (15), José (16), panes (17) y Jairo (18). Solo queda: 5 PM datos curiosos + 7 PM video.
- 13 dic (cambio del usuario): 2 videos por día, 7 AM y 7 PM, cada uno con sus 3 datos curiosos a la MISMA hora (FB, TT, IG), sin memes ni historias. Lun 14 7 AM Zaqueo · Lun 14 7 PM Anunciación · Mar 15 7 AM José. Datos con pie "MIRA EL VIDEO COMPLETO" (`salida/<n>v_dato*`).

## La noche que nació Jesús (Navidad parte 3), mar 15 dic 7 PM Lima (16T00:00Z)
Video (YT/FB/TT con `salida/nacimiento_portada.mp4`, IG con el video normal + mini_instagram): YT 60541279, FB 2e9f1d56, TT fb4476ba, IG 583536a6.
3 datos curiosos a la misma hora (`salida/nacimiento_dato*`, pie "MIRA EL VIDEO COMPLETO"): FB a0b130c3, TT c154aadc, IG 5ed83435.
Siguiente hueco: mié 16 dic 7 AM (16T12:00Z), para Bartimeo si el usuario aprueba el guion.

## 7 videos nuevos (programados el 14 dic 2026, textos en `plan7.json`, IDs en `plan7_hecho.json`)
| Video | Hora Lima | Programado |
|---|---|---|
| Bartimeo | mié 16, 7 AM (16T12:00Z) | YT, FB, TT, IG + datos FB/TT/IG |
| Lázaro | mié 16, 7 PM (17T00:00Z) | YT, FB, TT, IG + datos FB/TT/IG |
| Magos | jue 17, 7 AM (17T12:00Z) | YT, FB, TT, IG + datos FB/TT/IG |
| Tormenta | jue 17, 7 PM (18T00:00Z) | YT, FB, TT, IG + datos FB/TT/IG |
| Hijo pródigo | vie 18, 7 AM (18T12:00Z) | YT, FB, IG (TikTok detenido por el usuario) |
Falta: TikTok y datos del pródigo; Samaritana (vie 18 7 PM) y Leprosos (sáb 19 7 AM) completos. Esperando instrucción del usuario.

## 1 video diario a las 7 PM Lima (pedido del usuario, 14 dic 2026; reemplaza los 2 por día)
Se movieron 59 publicaciones (video + 3 datos a la misma hora, 00:00Z del día siguiente):
| Día (7 PM Lima) | Video |
|---|---|
| lun 14 | Zaqueo |
| mar 15 | Anunciación |
| mié 16 | José |
| jue 17 | Nacimiento |
| vie 18 | Bartimeo |
| sáb 19 | Lázaro |
| dom 20 | Magos |
| lun 21 | Tormenta |
| mar 22 | Hijo pródigo (YT, FB, IG programados; TikTok + datos en pendientes.json) |
| mié 23 | Samaritana (en pendientes.json) |
| jue 24 | Diez leprosos (en pendientes.json) |
Blotato quedó en 199/200; los 18 pendientes los programa la tarea diaria de 8:37 PM Lima.

## Momentos de 60 s a las 7 AM Lima (pedido del usuario, 14 dic 2026)
1 por día a las 7 AM (12:00Z), del video que salió la noche anterior (`make_momentos.py`, textos en `plan_momentos.py`). YouTube/Facebook/TikTok con `momento_<n>_portada.mp4`, Instagram con `momento_<n>.mp4`.
lun 14 agua · mar 15 zaqueo · mié 16 anunciación · jue 17 josé · vie 18 nacimiento · sáb 19 bartimeo · dom 20 lázaro · lun 21 magos · mar 22 tormenta · mié 23 pródigo · jue 24 samaritana · vie 25 leprosos.
Blotato en 200: hoy solo cupo el YouTube de agua (21f5ba4a); FB/TT/IG de hoy se publican al momento a las 7 AM. El resto está en pendientes.json (claves m7_*), lo programa la tarea diaria de 8:37 PM.

### Cambio 14 dic 2026 (pedido del usuario): momentos de 7 AM
- Pedro sobre el agua ya se publicó antes; se quitó de la lista.
- Hoy lun 14, 7 AM: **Zaqueo** (YouTube schedule 8550813, el que era agua; Facebook/TikTok/Instagram se publican al momento a las 7:01 AM con la tarea trig_01THqYYaDfaWawinQsJnC14X porque Blotato está en 200).
- Cada mañana adelanta el video de esa noche: 15 Anunciación, 16 José, 17 Nacimiento, 18 Bartimeo, 19 Lázaro, 20 Magos, 21 Tormenta, 22 Pródigo, 23 Samaritana, 24 Leprosos (7 AM = 12:00Z).
- Los videos completos siguen a las 7 PM (hoy Zaqueo, 15T00Z).

## La marca de la bestia (dom 20 dic 2026, 7 PM Lima = 2026-12-21T00:00Z; misma hora que "Los magos", pedido del usuario)
| post | hora | id |
|---|---|---|
| marca_youtube (portada) | 2026-12-21T00:00:00Z | 5513f480-efc2-484f-b9cf-3d73ba7767ed |
| marca_facebook (portada) | 2026-12-21T00:00:00Z | 28855979-0c72-4abd-b9e1-f8b9dc1c784f |
| marca_tiktok (portada) | 2026-12-21T00:00:00Z | a78018bb-1c53-460f-8941-67c87ca8a318 |
| marca_instagram | 2026-12-21T00:00:00Z | a7c32e74-77c5-48a6-b839-39a01cc5b2a7 |

**Los magos movido (20 dic 2026, pedido del usuario):** YouTube 8537457, Facebook 8537460 y TikTok 8537464 pasan a vie 25 dic 7 PM (2026-12-26T00:00Z). Instagram 8537468 también movido al 25 dic 7 PM (confirmado por el usuario).

## PENDIENTE: Jesús te habla #1 v2 (21 dic 2026)
Video listo (`CANAL_BIBLIA/jesus-te-habla/01-tu-nombre/v2/`, textos en `TEXTOS.md`, YouTube con `_portada.mp4`). El usuario pidió dejarlo pendiente: se programa más adelante, cuando el usuario diga fecha y hora (hueco libre sugerido: sáb 26 dic 7 PM Lima = 2026-12-27T00:00Z, 4 redes de Fe Animada). NO programar sin su "sí".

## José, parte 2 (video largo horizontal 9:55), lun 21 dic 2026 7 PM Lima (2026-12-22T00:00Z)
Pedido del usuario el 21 dic. Miniatura nueva `jose2-anim/salida/mini_youtube2.jpg` (Herodes furioso + flecha al bebé, "¡HUYE ESTA NOCHE!").
| red | id |
|---|---|
| YouTube (61878, _portada) | 03cef850 |
| Facebook (70152) | f9e6f54f |
| TikTok (74276) | 3367c8b1 |
| Instagram (93795) | cb3d2d8d |

Corrimiento (elegido por el usuario): los videos de Fe Animada se corrieron UN día: Tormenta mar 22, Pródigo mié 23, Samaritana jue 24, Leprosos vie 25, Magos sáb 26 (todos 7 PM Lima).

## La vida de Jesús, cap. 1 "40 días en el desierto", dom 27 dic 2026 7 PM Lima (2026-12-28T00:00Z)
Aprobado por el usuario el 24 dic ("Sí, prográmalo para el 27"). Música actual (sintetizada); la de orquesta (2.121 créditos ElevenLabs) quedó ofrecida, sin respuesta.
| red | id |
|---|---|
| YouTube (61878, _portada) | 8bfe9a26-8a62-43d7-9535-72a237c7eb17 |
| Facebook (70152, _portada) | 26084060-65c4-4d23-b4d3-ffa2771b2e19 |
| TikTok (74276, _portada) | 46ecceb9-ef21-4eb6-bc04-8bafcf37c738 |
| Instagram (93795) | afe087a1-252c-4072-9712-a4649fc3cf3b |

## La vida de Jesús, caps. 2 a 8 (programados el 24 dic 2026, hora de Lima; pedido del usuario: "Hay que programar los vídeos que faltan")
Todos a las 7 PM Lima (00:00Z del día siguiente). YouTube, Facebook y TikTok con `_portada.mp4`; Instagram con portada aparte. Archivos: `publicar/serie_urls.json`.
| cap. | fecha Lima | YouTube 61878 | Facebook 70152 | TikTok 74276 | Instagram 93795 |
|---|---|---|---|---|---|
| 2 Los doce (nuevo, 2:00) | lun 28 dic | caff6229-9516-4b55-9959-02f45a639e1a | 94197eb6-80ca-4106-b9db-90816ed455e9 | 6045f3de-f72b-4651-b50c-181a83f3738e | 8b081674-1cbe-422d-a2d4-4e5a1384f326 |
| 3 Las mesas (nuevo, 2:52) | mar 29 dic | 56e2769f-b7f0-4065-80c0-8f58ccae62fb | ee371b87-68c8-4df6-8e61-cf6857142e65 | efaba76e-1665-488d-9028-acf6e1e1f9ea | 333a4f06-7854-4c1d-b2d4-151be510a107 |
| 4 Judas | mié 30 dic | d54b035d | 5eb76008 | 2088e01f | cf631a4b |
| 5 La cena | jue 31 dic | 053bb1ce | bb383db2 | 746ae23d | dd5a0837 |
| 6 Pedro y Pilato | vie 1 ene | 28cc06e5 | 96c33582 | 208c9585 | 58cb6d24 |
| 7 La cruz | sáb 2 ene | ccdff557 | 835fff16 | ea94efbc | 42f9d10c |
| 8 La tumba | dom 3 ene | a74bf018 | 46226e0b | a99cce49 | 0ba0bbf6 |

Cap. 3: rehecho el 24 dic 2026 (2:52, todo animado, dos escenas nuevas, clips emparejados con `_motor/serie/empareja.py`). Aprobado por el usuario y programado de nuevo para 2026-12-30T00:00Z.

Cap. 2: versión nueva (2:00, sin fotos fijas) aprobada y programada el 25 dic 2026 para 2026-12-29T00:00Z; se borraron las 4 publicaciones viejas (respaldo en `cap2_viejo_25dic.json`).

Cap. 9 "Subió al cielo" (2:30, sin narrador, solo ElevenLabs): aprobado por el usuario el 27 dic 2026 y programado para lun 4 ene 2027, 7 PM Lima (2027-01-05T00:00Z). YouTube con "Suscríbete" (`cielo-anim/out/Cielo_portada.mp4`); las otras 3 con "Sígueme" (`cielo-anim/fb/out/Cielo_sigueme.mp4`).
| red | id |
|---|---|
| YouTube (61878) | f5809446-9ba5-41e3-beb7-55101e0cfe68 |
| Facebook (70152) | bddc5e26-2963-4fd8-9231-8d28f896078a |
| TikTok (74276) | 63c2fe57-65b1-45e9-a7db-b26ccd83fc2d |
| Instagram (93795) | cb08b078-0be5-4bd0-a3fc-731da1db214d |

Siguiente: cap. 10 "El perseguidor" (Saulo), sin guion todavía. Primer hueco: mar 5 ene.

## Película 1: Sansón y Dalila (12:37)
YouTube 61878 (canal que el usuario renombra a "Fe de Película"), mar 29 dic 2026 7 PM Lima, id 92498ca4-28ba-453b-aae0-80d8036a48a4. Facebook (Fe Animada, versión "Sígueme"): mar 29 dic 7 PM Lima, id 6092bd72-a92a-4154-82ef-03affb06abba. Instagram y TikTok (2 partes) también el mar 29, 7 PM: ids en `peliculas/01_sanson/textos/PUBLICACION.md`. El cap. 3 "Las mesas" de YouTube (horario 9159071) y de las otras redes (9159072, 9159074, 9159075) se pasó al mié 30 dic, 7 PM Lima.

### Calendario vigente de "La vida de Jesús" (29 dic 2026; reemplaza las fechas de arriba)
La serie se corrió un día por el estreno de Sansón. Siempre 7 PM Lima, 4 redes: cap. 3 mié 30 dic · 4 jue 31 dic · 5 vie 1 ene · 6 sáb 2 ene · 7 dom 3 ene · 8 lun 4 ene · 9 mar 5 ene. Primer hueco para el cap. 10: mié 6 ene.

**Calendario vigente (corrido un día el 29 dic 2026, por pedido del usuario; 4 redes, 7 PM Lima):** mié 30 dic = short vertical de Sansón (programado en las 4 redes) · cap. 3 jue 31 dic · cap. 4 vie 1 ene · cap. 5 sáb 2 · cap. 6 dom 3 · cap. 7 lun 4 · cap. 8 mar 5 · cap. 9 mié 6 ene. El cap. 10 queda cancelado: desde ahí, solo películas realistas y sus shorts.

**Película de Sansón, publicada el mar 29 dic 2026, 7 PM Lima:** YouTube https://www.youtube.com/watch?v=FXhHxMmy0B0 · Instagram https://www.instagram.com/reel/DhjUV9Vh9UZ/ · TikTok parte 1 https://www.tiktok.com/@historiasfeanimada/video/7724880484013968692 y parte 2 https://www.tiktok.com/@historiasfeanimada/video/7724881352247594292 · Facebook https://facebook.com/reel/1139205365822373/ (la lista de Blotato la da como publicada a las 7:03 PM, aunque el estado del envío 6092bd72 seguía "en proceso" a las 8 PM; falta que el usuario confirme que se ve).

**Estadísticas de Fe de Película (YouTube Studio del usuario, 30 dic 2026, 2:22 PM, últimos 28 días):** 51,4 mil vistas, 51,3 mil de Shorts; +590 suscriptores, +585 por Shorts; en Shorts se quedan a ver 73,4 %. Público: 55,5 % de 55 años o más, 62,8 % mujeres; México 34,4 %, EE. UU. 22,3 %, Colombia 6,6 %, Argentina 4,8 %, España 4,6 %. 99,8 % usuarios nuevos.
**Película de Sansón a las 19 h:** 156 impresiones, 1,3 % de clics, 6 vistas, 2 usuarios únicos, 2:52 de promedio. La portada "SANSÓN" quedaba tapada por la duración: en portadas horizontales nunca poner texto en la esquina inferior derecha y usar letra gigante. Portadas nuevas: `peliculas/01_sanson/mini/D_navaja.jpg` y `C_nofue.jpg` (`mini2.py`).

- **31 dic 2026 (pedido del usuario): el capítulo del vie 1 ene pasa al sáb 2, y los siguientes se corren un día.** Todos a las 7 PM Lima, en las 4 redes: cap. 4 sáb 2, cap. 5 dom 3, cap. 6 lun 4, cap. 7 mar 5, cap. 8 mié 6, cap. 9 jue 7 ene. El vie 1 queda libre.

- **31 dic 2026, después (pedido del usuario): Fe Animada sale UN DÍA SÍ Y UN DÍA NO, 7 PM Lima.** Reemplaza la línea anterior: cap. 4 sáb 2, cap. 5 lun 4, cap. 6 mié 6, cap. 7 vie 8, cap. 8 dom 10, cap. 9 mar 12 ene 2027.

- **Reflexión 3D "Jesús le arruinó el día" (Rosa): jue 14 ene 2027, 7 PM Lima**, vertical, 4 redes. Siguiente hueco: sáb 16 ene.

- **Cap. 10 "El perseguidor" (31 dic 2026):** el usuario dijo "lo que falta, ya lo terminaremos otro día". Queda en pausa, no programado. La descripción del cap. 9 (mar 12 ene) se deja como está. Solo se programan videos terminados.
