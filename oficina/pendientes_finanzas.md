# Finanzas: pendientes por el límite de 200 de Blotato

El 8 dic 2026 el usuario decidió que Fe Animada usa primero los espacios libres. Estos pendientes de finanzas se programan el **jueves 10 dic**. El punto 0 se hace el 8 dic a las 23:00Z porque es para el 9 dic.

(lista copiada del recordatorio trig_01D9xce25L6uLPF3ondK62Xn, 8 dic 2026)

Antes de cada uno, revisa con list_schedules (cursor base64('<ISO>_0')) que no exista ya. Si create_post devuelve 20010 (límite 200), para, registra lo que sí quedó, crea con send_later un recordatorio para el día siguiente a las 23:00Z con lo que falte y avísale al usuario.

0) FOTO gotagota IG+FB a 2026-12-09T17:00Z (commit 44523a34215442b4912911517511ce950157069b; publicados/fotos/foto_gotagota.jpg; textos de publicados/fotos/textos.json gotagota / gotagota_fb). Se hace el 8 dic.
1) MEME credito (commit c286274e6b85aa9e9a7689952124e3161a261b77) a 2026-12-13T22:00Z: faltan Instagram y Facebook; luego sus historias IG+FB a 2026-12-13T22:20Z.
2) MEMES semanal 2026-12-14T22:00Z y porhora 2026-12-15T22:00Z (mismo commit c286274e…), en las 4 redes, + historias "Nuevo meme" a las 22:20Z de su día.
   URL: https://raw.githubusercontent.com/levimeza824-cpu/ysi-animado/<commit>/entregas/memes/meme_N.mp4 y publicados/historias/historia_N.jpg. Textos de oficina/memes/textos.json[N] (title para YouTube; youtube/tiktok/instagram/facebook para cada red; Instagram máx. 5 hashtags). Ajustes: YouTube public, notify true, kids false, synthetic true; TikTok título, PUBLIC_TO_EVERYONE, disabled* false, branded/yourBrand false, isAiGenerated true, videoCoverTimestamp 500; Instagram reel shareToFeed true isAiGenerated true; Facebook reel pageId 1171848346011744 isAiGenerated true.
3) FOTO reto52 IG+FB a 2026-12-19T17:00Z e HISTORIAS reto52 IG+FB a 2026-12-19T18:20Z (commit 6d56526c1a5c82825fafdf70c88fb16d33f3a5a1; foto publicados/fotos/foto_reto52.jpg con textos de publicados/fotos/textos.json reto52 / reto52_fb; historia publicados/historias/historia_reto52.jpg texto "Nuevo video").
4) SHORT DÍA 29 (unoxciento) a 2026-12-20T01:00Z (commit a93355785d88d0c731a96dd1a78c6940fad7c131), su historia a 01:20Z y su foto a 2026-12-20T16:00Z.
5) SHORT DÍA 30 (mil30) a 2026-12-20T18:00Z (commit 7a6137466c08d85a2bcd243bcc6f566cef2e3321), su foto a 2026-12-20T17:00Z y su historia a 18:20Z.
6) SHORT 31 (aburridos) a 2026-12-21T01:00Z (commit 11b7e4952327bc0826a999ead5163277e56cd721), su historia a 01:20Z y su foto a 2026-12-21T16:00Z.
7) SHORT 32 (quiebra) a 2026-12-21T18:00Z (commit 21212aeca0e32d30003339c66e6192fe662df7ab), su foto a 2026-12-21T17:00Z y su historia a 18:20Z.
8) SHORT 33 (mbappe) a 2026-12-22T01:00Z (commit 39e003d79549aaf1cd8c7b5e5712f6c7d756ab9d), su historia a 01:20Z y su foto a 2026-12-22T16:00Z.
9) SHORT 34 (vender) a 2026-12-22T18:00Z (commit ba40b71af82133d0b974389b188f3671a4e0fbed), su foto a 2026-12-22T17:00Z y su historia a 18:20Z.
10) SHORT 35 (colchon) a 2026-12-23T01:00Z (commit d767230a522008fb39f10aba2b686241ad45e219), su historia a 01:20Z y su foto a 2026-12-23T16:00Z.
   Ajustes de cada short (N = nombre, textos de oficina/textos/copys.json[N]): YouTube 60949 con publicados/N.mp4 + title + public + notify + kids false + synthetic true + thumbnailUrl raw main publicados/miniaturas/youtube/N_youtube.jpg; TikTok 73107 con publicados/N_tiktok.mp4, title, PUBLIC_TO_EVERYONE, disabled* false, branded/yourBrand false, isAiGenerated true, videoCoverTimestamp 100; Instagram 91904 reel con publicados/N.mp4, shareToFeed true, coverImageUrl raw main publicados/miniaturas/N_vertical.jpg, isAiGenerated true; Facebook 70152 pageId 1171848346011744 reel con publicados/N_facebook.mp4, isAiGenerated true. Historias IG 91904 + FB 70152 mediaType story texto "Nuevo video". Fotos IG + FB con publicados/fotos/foto_N.jpg y textos.json (N para IG, N_fb para FB).

Después actualiza oficina/PUBLICACIONES.md (tabla Memes y filas 29 a 35), oficina/historias/programadas.md y publicados/fotos/programadas.md con los IDs; luego commit y push.

## Prueba de subida manual en YouTube (aprobada por el usuario el 9 dic 2026)
- Se borró de Blotato SOLO el post de YouTube del short "Aguinaldo" (schedule 8022071, 2026-12-10T18:00Z, canal Dinero en 1 Minuto 60949). Facebook, TikTok e Instagram siguen programados.
- El usuario lo sube A MANO desde la app de YouTube el jue 10 dic a la 1 PM Lima. NO volver a programarlo en Blotato.
- A las 24 h comparar vistas: >50 = el problema es la subida automática; ~0 = el problema es el estilo/canal.

## TikTok finanzas: advertencia por lotería (10 dic 2026)
- TikTok eliminó el video "Compras UN boleto de lotería cada semana…" (9 dic 8 PM) y dio la PRIMERA ADVERTENCIA a @dinero_en_1_minuto (juegos de azar). El usuario apeló el 9 dic 11:20 PM (respuesta en ~24 h).
- Con el sí del usuario se borró de Blotato solo la versión TikTok del meme "Yo comprando el boleto vs después del sorteo" (schedule 8206428, 11 dic 5 PM). YouTube/FB/IG siguen programados.
- Regla: en TikTok NO publicar temas de lotería, apuestas o casinos (otra infracción = aviso).
- 10 dic 11:00 AM: el usuario subió Aguinaldo a mano en YouTube Studio, programado público 10 dic 13:00 Lima. Link: https://youtube.com/shorts/BHLTXefLsy8 (1:01). Revisar vistas vie 11 dic 1 PM.

## Avance 11 dic 2026 (02:00Z)
- Hecho: punto 1 completo (credito IG 7c206f1a, FB b58c5dc2, historias IG ff27b930, FB 897a118d).
- Hecho: punto 2 casi completo (semanal YT 08b6f154, TT 68c41772, IG 06ef1d4d, FB 81cabc13, historias 7b66a97f / a104c404; porhora YT 4290ce21, TT 7fdf207f, IG c950937c, FB e1d37b0b, historia IG 14f49555).
- Falta: historia porhora en FACEBOOK a 2026-12-15T22:20Z (dio 20010), y los puntos 3 a 10.

## 11) MEMES NUEVOS (pedido del usuario 11 dic 2026: "arma la tanda de memes y prográmalo")
Commit a60398de7713368a888839fcfea3db21cc25c8b4, videos entregas/memes/meme_<n>.mp4, textos en oficina/memes/textos.json (<n>: title/youtube/facebook).
Solo YouTube (60949) y Facebook (70152, pageId 1171848346011744, reel), SIN historias (para ahorrar espacios), a las 22:00Z (5 PM Lima):
- prestamo 2026-12-16 · aumento 12-17 · casa 12-18 · lunes 12-19 · colchon 12-20 · pagoluego 12-21 · billete20 12-22 · diciembre 12-23
Se mezclan con los puntos 3–10 por orden de fecha (los memes del 16, 17 y 18 van antes que el punto 3).

## Avance 12 dic 2026 (01:30Z)
- Hecho: historia porhora FB 7e15a334.
- Memes punto 11: prestamo YT f9e83c6e FB 454585be · aumento YT b4f9b882 FB bf0cbb74 · casa YT f8564ca9 FB 838f47d7 · lunes YT bfec8dcd FB b09c305d.
- Punto 3 completo: foto reto52 IG 9710ccd5 FB aa2a9004; historias reto52 IG 51e7bc9b FB 3237131f.
- Punto 4 completo: unoxciento YT b7ada04c TT f25c52e7 IG 2aa6e034 FB ac91aa97; historias IG 98ab03b9 FB b8f7be25; fotos IG cda1ad39 FB fa30ca6f.
- Punto 5: foto mil30 IG 6186c8bd FB b7891699 HECHAS. FALTA el short mil30 (4 redes, 2026-12-20T18:00Z) + historias 18:20Z (dio 20010).
- FALTA además: memes colchon (12-20), pagoluego (12-21), billete20 (12-22), diciembre (12-23) y puntos 6 a 10.

## Avance 12 dic 2026 (02:20Z): YouTube solo memes
- Decisión del usuario: en YouTube Dinero (60949) solo memes; los shorts largos solo en TikTok, Instagram y Facebook.
- Borradas 16 programaciones de YouTube (shorts 14–29): 8030958 8031900 8043074 8044681 8061070 8061927 8071304 8073490 8075271 8076718 8077976 8125083 8130311 8131838 8133770 8434465.
- Lo pendiente (short mil30 y shorts 31–35) se programa SIN YouTube. Memes pendientes (colchon, pagoluego, billete20, diciembre) sí van a YouTube + Facebook.
- HECHO 12 dic 02:30Z: short mil30 (TT 87cd873f, IG eb1f81f0, FB f19607b4, 2026-12-20T18:00Z) + historias IG e0a8a1ed / FB 4e88af4e (18:20Z). Memes YT+FB 22:00Z: colchon 12-20 (d4cca7df/05c314dc), pagoluego 12-21 (4a3e958b/491dc5b5), billete20 12-22 (b88e0b54/afed8e16), diciembre 12-23 (38f5a7b4/e3d18bbe).
- FALTA: puntos 6 a 10 (shorts 31–35) en TT, IG, FB + historias + fotos, SIN YouTube. Blotato queda en 197/200: se programan cuando se publiquen cosas y se liberen espacios.

## Avance 12 dic 2026 (03:15Z): SE REVIERTE "YouTube solo memes"
- El usuario mostró que los shorts largos nuevos tienen 561–1.000 vistas en YouTube, y pidió volver a programarlos.
- Re-programados en YouTube: auto 12-12T18:00Z (31f8276c), banco 12-13T01:00Z (4df83783), cajetilla 12-13T18:00Z (da4701e4).
- FALTAN 13 en YouTube, en su hora original (ver `oficina/yt_restaurar.json`, items 4 a 16: renta, despido, deuda, hipoteca, billetes, sueldo, libertad, deudas2, cien, reto365, regla503020, reto52, unoxciento). Video: raw GitHub `publicados/<n>.mp4` fijado a un commit. Miniatura: thumbnailUrl de ese json. Texto y título: los del json.
- mil30 y shorts 31–35 también llevan YouTube (además de TT/IG/FB).
- Blotato está en 200/200: programar a medida que se liberen espacios, primero el YouTube que esté más cerca de su fecha.

## Blotato, plan (12 dic 2026)
- El usuario sigue en el plan Starter/Solo: 200 publicaciones programadas, 8 cuentas.
- Según el chat de Blotato: Team cuesta $97/mes y permite 1.000 programadas y 50 cuentas; Agency permite 10.000.
- Decisión: no subir de plan hasta que algún canal genere ingresos o falten cuentas.

## Prueba "escenarios detallados" (12 dic 2026, 19:40Z): short #3 regalos
- Pedido del usuario: 1 solo video de prueba, escenarios detallados a colores como Weird Little Facts.
- Voz: FALLÓ, ElevenLabs dice "subscription has a failed or incomplete payment" (no cobró). Reintentar cuando el usuario pague. Texto en `oficina/ideas/GUIONES_HISTORIA_1.md` (#3), voz Fernando, eleven_v4, 1 toma (~476 créditos con el descuento del conector).
- Escenarios Higgsfield (gpt_image_2_6 3:2 2k high, 2 créditos c/u), en cola: calle 28756c23-eaf1-4f9e-a5c6-e1c6eff73f6e, tienda 4d893186-64c6-478c-92a3-d66102c3fb9f, sala 3981dde5-c3e9-449f-8f60-675e39fd9d61, parque 6239f107-2b2d-4055-ace2-7aafcdce24d5 → guardar como canal/regalos/set_<lugar>.jpg.
- Hecho: globos, etiquetas con flecha, tarjeta y calendarios (`ESPANOL/regalos-short/cards.py`), escena `ESPANOL/regalos-short/build.py` (21 planos, uno por frase), Papá Noel narrador con boca y ojos (`_kit/herramientas/hablar.py santa:0-FIN`).
- Falta: voz → transcribir → build.py → hablar.py → stills → render → música suave (`_kit/motor_sonido/fondo_suave.py`) → kit.py final (config.py con HOOK, TEASER, STICKERS con la franja "QUÉDATE HASTA EL FINAL") → 2 portadas.

## HECHO 12 dic 2026 (23:05Z), tarea programada
- Los 13 YouTube restaurados (filas 17–29) y el YouTube de mil30 (fila 30, 60ed8f8d, 2026-12-20T18:00Z). IDs en PUBLICACIONES.md.
- Blotato queda en 198/200. FALTA: shorts 31–35 en las 4 redes + historias + fotos (8 espacios cada uno = 40). Se programan cuando se liberen espacios (cada día se publican ~8–10).

## HECHO 13 dic 2026 (~13:40Z), tarea programada
- Short 31 aburridos COMPLETO: YT 31fe693a, TT 1b02412a, IG 73547045, FB 05642bb3 (2026-12-21T01:00Z); historias IG 90e153ef / FB ebbc2bee (01:20Z); fotos IG 8123915a / FB 7cb51393 (12-21T16:00Z). En los textos se corrigió el adelanto: "próximo video: contrato millonario… quiebra" (decía "máquina de peluches").
- Short 32 quiebra: YT 2aca70d7, TT 25b95cd3, IG d48c8276, FB 73c788e8 (2026-12-21T18:00Z); historias IG 90224e9c / FB d7b5f6fe (18:20Z).
- Blotato 200/200. FALTA: foto de quiebra (12-21T17:00Z, texto "🎬 El video completo sale hoy a la 1 PM en mi perfil/página", no "ya está"), y shorts 33 mbappe (12-22T01:00Z), 34 vender (12-22T18:00Z), 35 colchon (12-23T01:00Z) en 4 redes + historias + fotos.

## Mbappé, Vender y Colchón (pedido del usuario, 14 dic 2026)
- Mbappé: mar 22 dic 1 PM Lima (22T18:00Z), foto 11 AM, historias 1:20 PM.
- Vender: mar 22 dic 8 PM Lima (23T01:00Z), historias 8:20 PM, foto mié 23 11 AM.
- Colchón: mié 23 dic 8 PM Lima (24T01:00Z), historias 8:20 PM, foto jue 24 11 AM. Sin adelanto de "próximo video" (no hay otro hecho).
- Las 24 publicaciones están en `CANAL_BIBLIA/publicar/pendientes.json` (claves din_*). Blotato estaba en 200: las programa la tarea trig_01195PfMCviaH9bm7FjtvzVp (8:37 AM y 8:37 PM Lima) a medida que se liberan espacios, en orden de fecha.
