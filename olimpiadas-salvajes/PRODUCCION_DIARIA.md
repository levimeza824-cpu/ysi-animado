# Producción diaria automática: Olimpiadas Salvajes

Esta receta la sigue la tarea programada de cada día. Formato y reglas: `CANAL.md`. Editor: `editor.py`.

## 0. Antes de gastar nada
1. Revisa que el servidor de Higgsfield se pueda bajar:
   `curl -sS -o /dev/null -w "%{http_code}" https://d8j0ntlcm91z4.cloudfront.net/` debe responder algo distinto de `000`.
   Si responde `000` (bloqueado), **no generes nada**: termina y deja dicho que falta permitir `d8j0ntlcm91z4.cloudfront.net` en el entorno.
2. Revisa el saldo con la herramienta `balance` de Higgsfield. Si quedan menos de 45 créditos, no generes: avisa que se acabó el presupuesto.
3. Lee `EPISODIOS.md` para saber el número del siguiente episodio y las competencias ya usadas.

## 1. Idea
- Una competencia que **no esté en `EPISODIOS.md`** (lista de ideas en `CANAL.md`, o una nueva igual de visual).
- 6 animales de menos a más absurdo. El 5.º es el desastre (se usa también como gancho) y el 6.º es el giro final (gana el menos esperado).
- 2 reacciones: un juez suricata y un animal del público (un mono, un babuino o una cebra riendo, asustado o en shock).

## 2. Imágenes (gpt_image_2_6, quality low, 1k, 9:16)
- **Arena**: toma amplia fija con el aparato de la competencia al centro, gradas de madera llenas de animales, mesa con 3 jueces suricatas y el cartel de madera que diga exactamente "OLIMPIADAS SALVAJES". Igual que `ep02-limbo-salvaje` (ver su `plan.json`).
- **6 rondas** con `medias: [{role: "image_references", value: <job_id de la arena>}]` y el prompt empezando con "Same arena, same camera angle and framing as the reference image."
- **2 reacciones** en primer plano, sin referencia.
- Revisa las 9 imágenes (por ejemplo con `creative_attach_reference_file` de ElevenLabs y su `preview_url`). Rehaz solo las que estén mal (máximo 2 reintentos).

## 3. Clips (seedance_2_0_mini, 480p, sin audio, 9:16, `start_image` = imagen)
- Rondas: `duration: 10`, prompt que empiece con "Fixed static camera." y describa la acción completa con un final.
- Reacciones: `duration: 4`.
- Máximo 6 trabajos de video a la vez.
- Costo esperado: ≈41 créditos por episodio.

## 4. Edición
1. Carpeta `epNN-<nombre>/` con `plan.json` (copia la estructura de `ep02-limbo-salvaje/plan.json`: gancho de 2,2 s con el desastre, 6 rondas con etiqueta "RONDA N: ANIMAL", 2 reacciones intercaladas, texto final). Duración 60–65 s.
2. `clips.json` con el `result_url` de cada clip (llave = número de toma), y `python epNN-<nombre>/bajar_clips.py`.
3. `/root/shorts-env/bin/python editor.py epNN-<nombre>` → `epNN-<nombre>/episodio.mp4`.
4. Control: duración 60–65 s, volumen ≈ −14 LUFS (`ffmpeg -af ebur128`), mira 4 cuadros sueltos.

## 5. Publicación (autorizada por el usuario el 2026-12-03, con un día de aviso)
1. Haz commit y push a `main` (el mp4 final sí se sube en `publicados/epNN.mp4` para que Blotato lo tome desde GitHub; las carpetas `clips/` e `img/` no).
2. `blotato_upload_media` con la URL raw de GitHub del mp4.
3. Programa con `blotato_create_post` para **el día siguiente a las 19:00 hora del centro de México** (`scheduledTime` en UTC = 01:00 Z del día después del siguiente) en las 4 cuentas:
   - YouTube `60949`: title = título, privacyStatus public, shouldNotifySubscribers true, isMadeForKids false, containsSyntheticMedia true (sin thumbnailUrl: la cuenta no está verificada).
   - TikTok `73107`: privacyLevel PUBLIC_TO_EVERYONE, comentarios/dueto/stitch habilitados, isBrandedContent false, isYourBrand false, isAiGenerated true.
   - Instagram `91904`: mediaType reel, shareToFeed true.
   - Facebook `70152`: pageId `1171848346011744`, mediaType reel.
   - Texto: título + 1 frase + hashtags `#olimpiadassalvajes #animales #humor #animalesgraciosos #ia`.
4. Anota el episodio en `EPISODIOS.md` (número, competencia, animales, fecha programada, créditos gastados, ids de Blotato) y haz push.
5. Al final, deja un resumen corto: qué episodio se hizo, cuándo sale y cuánto saldo queda, para que el usuario pueda frenarlo antes de que se publique.
