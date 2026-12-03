"""Alternativa sin créditos: transcribe con faster-whisper (si el modelo se puede descargar)
y guarda words.json con el mismo formato que ElevenLabs Scribe.

Uso: python whisper_a_words.py audio.mp3 words.json [idioma] [modelo]
     idioma: es, en... (por defecto lo detecta); modelo: small (por defecto), base, medium
Necesita: pip install faster-whisper, y acceso de red a huggingface.co la primera vez.
"""
import json, sys
from faster_whisper import WhisperModel


def main(audio, out, lang=None, model="small"):
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, info = m.transcribe(audio, language=lang, word_timestamps=True, vad_filter=True)
    words = []
    for s in segs:
        for w in s.words:
            words.append({"text": w.word.strip(), "type": "word", "start": round(w.start, 3), "end": round(w.end, 3)})
    json.dump({"words": words, "language_code": info.language}, open(out, "w"), ensure_ascii=False, indent=1)
    print(len(words), "palabras,", info.language)


if __name__ == "__main__":
    main(*sys.argv[1:5])
