# Momentos de las tarjetas en pantalla (atados a palabras de la voz final), compartidos por video y sonido.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "voice", "words_final.json")))
VOICE_END = W[-1]["e"]
TOTAL = round(VOICE_END + 5.0, 2)          # 5 s de cierre con SUSCRÍBETE + COMENTA AMÉN
norm = lambda w: re.sub(r"[^\wáéíóúñü]", "", w.lower())
_ws = [norm(w["w"]) for w in W]


def at(phrase, after=0.0, end=False):
    k = phrase.split()
    for i in range(len(_ws)):
        if W[i]["s"] >= after and _ws[i:i + len(k)] == [norm(x) for x in k]:
            return W[i + len(k) - 1]["e"] if end else W[i]["s"]
    raise KeyError(phrase)


# franjas rojas de intriga (texto, inicio, fin)
FRANJAS = [
    ("AL FINAL: LO ÚLTIMO QUE LA BIBLIA DICE DE JOSÉ", at("Y quédate hasta"), at("Antes de empezar") - 0.2),
    ("LO QUE PASÓ DESPUÉS ASUSTÓ A JOSÉ MÁS QUE HERODES", at("Pero espera"), at("En Nazaret José volvió") - 0.2),
]
# tarjeta de comentario: país
PAIS = (at("Antes de empezar"), at("Si viste la primera") - 0.2)
# "¿SABÍAS QUE…?" (título, texto, inicio, fin)
SABIAS = [
    ("DATO HISTÓRICO", "Herodes era tan celoso de su trono que mandó matar a miembros de su propia familia",
     at("Y aquí viene algo"), at("Imagínate lo que sintió") - 0.2),
    ("¿SABÍAS QUE…?", "En Alejandría (Egipto) vivían miles de judíos en tiempos de José",
     at("Y aquí otro dato"), at("Quizás tú sabes") - 0.2),
    ("LA PROMESA", "Oseas 11:1 — \"De Egipto llamé a mi hijo\" (citado en Mateo 2:15)",
     at("Cientos de años antes"), at("Hasta que una noche") - 0.2),
]
# encuesta A/B
AB = (at("Si tú fueras José"), at("Porque lo que hizo José") + 1.0)
AB_B = at("Eligió la B")                 # se marca la B
AB_B_END = AB_B + 3.2
# capítulos (texto, inicio)
CAPS = [
    ("1. La visita inesperada", at("Pasó un tiempo")),
    ("2. El plan de Herodes", at("Pero había algo")),
    ("3. Huida a medianoche", at("Y esa misma noche mientras")),
    ("4. Extranjeros en Egipto", at("En Egipto José")),
    ("5. El regreso", at("Hasta que una noche")),
    ("6. El hijo del carpintero", at("En Nazaret José volvió")),
    ("7. Perdido en Jerusalén", at("Cuando Jesús tenía doce")),
    ("8. El último rastro de José", at("Y ahora lo que te prometí")),
]
REVELA = ("LA ÚLTIMA VEZ QUE LA BIBLIA NOMBRA A JOSÉ", "Lucas 2:41-52", at("Esa escena en el templo"), at("Después de eso") - 0.2)
PROXIMO = ("PRÓXIMO VIDEO", "Rut y Noemí", at("En el próximo video"), at("Suscríbete") - 0.1)
CTA = at("Suscríbete")
POPS = [f[1] for f in FRANJAS] + [PAIS[0]] + [s[2] for s in SABIAS] + [AB[0], AB_B] + [c[1] for c in CAPS] + [REVELA[2], PROXIMO[2], CTA]

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    for n in ["FRANJAS", "PAIS", "SABIAS", "AB", "AB_B", "CAPS", "REVELA", "PROXIMO", "CTA"]:
        print(n, globals()[n])
