# Capítulo 9 "Subió al cielo": avance (solo ElevenLabs, nada de Higgsfield)
- Tope autorizado: 210.000 créditos. Gastado hasta el clip de prueba: voces 1.321 + imagen 132 + clip 3.207 = 4.660.
- Voz armada: 2:31 (`guion.json`, `voz.py`). La frase "Sígueme" de Pedro está aparte (`voice/pedro_sigueme_w.txt`).
- Prueba (plano 1, línea P1): flow `kvIJzOjy1HRGq9wSchlP`; imagen sesión `RGDzSQI53N5hjvn9lm4V`; clip sesión `UluAI2NPyMHFhTXGdIAo`.
- Clip hablado: conectar la imagen al puerto `reference_images` (no `start_frame`) y la línea a `reference_audios`; si no, da error.
  El modelo metió una pausa de 1 s antes de "Y no me quemé": se aceleró al doble y se pasó `empareja.py`.
- Seguir con el resto SOLO si el usuario aprueba la prueba. No programar nada sin su "sí".
