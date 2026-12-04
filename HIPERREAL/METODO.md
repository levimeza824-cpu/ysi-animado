# Método "Hiperreal" (piloto aprobado por el usuario el 4 dic 2026: "Me encantó")

Referencia: `tsunami-lima/` (58,6 s). Copiar la carpeta y cambiar guion, prompts y tiempos.

1. **Guion** `guion.txt`: unas 165–175 palabras (para pasar de 60 s), gancho en 2.ª persona, datos con fuentes, cierre útil.
2. **Voz**: ElevenLabs, Fernando `dlGxemPxFMTY7iXagmOj`, `eleven_v4`, 1 toma (~900 créditos). Tiempos con `creative_transcribe_audio` (scribe, gratis) → `voice/words_scribe.json`. `preparar_voz.py` da `voice_sr.wav` (48 kHz).
3. **Imágenes**: Higgsfield `gpt_image_2_6`, quality high, 1k, 9:16 (752×1344, 1,25 créditos), unas 13. Gente anónima, sin caras de famosos, sin sangre. Máx. 8 trabajos a la vez.
4. **Clips**: `magi_2`, 6 s, 9:16, sin audio, `start_image` = job_id de una imagen (15 créditos c/u), 3 por video. Poner el clip justo después de su foto de inicio (empalme invisible).
5. **Sonido** `make_sound.py`: mar, drones, latidos, golpes en las frases fuertes, rugidos; −14 LUFS.
6. **Montaje** `make_video.py`: lista SHOTS (inicio, fin, fuente, movimiento), gancho, stickers de datos, subtítulos (`kit.es_events` + tabla FIX para números mal unidos, p. ej. "quince y veinte" → 35), etiqueta "RECREACIÓN CON IA". CRF 20 + maxrate 9M (~36 MB).
7. **QC**: `kit.qc` + mirar 8 cuadros. Revisar todos los subtítulos.

Costo por video: ~61 créditos Higgsfield + ~900 ElevenLabs. Red: el dominio `d8j0ntlcm91z4.cloudfront.net` ya está permitido en el entorno.
