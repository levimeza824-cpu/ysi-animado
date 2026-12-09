# Fe Animada: publicaciones (Blotato)

Regla fija: cada video de Fe Animada sale a las 7 PM Lima (00:00Z del día siguiente) en YouTube, Facebook (reel) y TikTok, con:
- historia en Facebook 20 min después (`salida/historia_<n>.jpg`). TikTok no admite historias por Blotato: el usuario las sube a mano;
- carrusel "¿SABÍAS QUE…?" (3 imágenes) a las 12 PM Lima, en Facebook (`_fb`, 1080x1350) y TikTok (`_tt`, 1080x1920).

Material: `make_publi.py`. Los archivos se pasan a Blotato como URL de GitHub raw fijada al commit `a90aacb` (la subida directa a database.blotato.io está bloqueada por el proxy).

| Video | Fecha (Lima) | YouTube | Facebook reel | TikTok | Historia FB | Carrusel FB | Carrusel TT |
|---|---|---|---|---|---|---|---|
| La mujer que tocó el manto | lun 8 dic 7 PM | 58220834 | 0813c0ab | MANUAL (usuario) | 3ce30c9e | 3e02bcf0 (5 PM) | — |
| La hija de Jairo | mié 10 dic 7 PM | 1389b37a | 69114397 | ff380678 | 1bbeb17e | PENDIENTE (límite 200) | PENDIENTE (límite 200) |
| Los panes y los peces | vie 12 dic 7 PM | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
| Jesús camina sobre el agua | dom 14 dic 7 PM | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |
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
| La hija de Jairo (mié 10 dic) | cola | cola |
| Momento Jairo (vie 11 dic) | cola | — |
| Los panes y los peces (vie 12 dic) | cola | cola |
| Momento Panes (dom 13 dic) | cola | — |
| Jesús camina sobre el agua (dom 14 dic) | cola | cola |
| Momento Agua (mar 15 dic) | cola | — |
| Zaqueo (mié 16 dic) | cola | cola |
| Momento Zaqueo (jue 17 dic) | cola | — |

## La Anunciación (Navidad, parte 1) — aprobado por el usuario el 8 dic 2026
| Qué | Cuándo (Lima) | Redes | Estado |
|---|---|---|---|
| Carrusel "¿Sabías que…?" | dom 20 dic 12 PM | Facebook, TikTok | en cola (pendientes.json) |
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
