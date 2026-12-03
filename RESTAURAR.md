# Cómo recuperar la fábrica en una sesión nueva de Claude Code (en la nube)

Pídele a Claude: "Restaura mi canal desde este repositorio". Claude hará:

1. Copiar las skills: `cp -r skills/* ~/.claude/skills/`
2. Escenario 3D: `cd ~/.claude/skills/ricksclips-short-style/scripts/stage && PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install`
3. Python de la fábrica: `python3.12 -m venv ~/shorts-env && ~/shorts-env/bin/python -m pip install -r skills/shorts-animados-claude/herramientas/requirements.txt`
4. Regenerar los wav de cada short: `~/shorts-env/bin/python _kit/herramientas/preparar_voz.py ESPANOL/<short>/voice/original.mp3 ESPANOL/<short>/voice`
5. Rehacer el sonido de un short: `~/shorts-env/bin/python ESPANOL/<short>/make_sound.py`

Notas de esta fábrica en la nube:
- Render sin `--chrome` (usa el Chromium de la nube).
- Tiempos de palabras sin internet: `_kit/herramientas/alinear.py <guion.txt> voice16k.wav words_raw.json` (Whisper necesita huggingface.co, que la red no permite).
- Voz: ElevenLabs, voz Orozco (`MFczlrjgpEos5t8Rwlto`), modelo `eleven_v4`. Preguntar siempre antes de gastar créditos.
