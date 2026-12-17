# Estilo 2.5D: muñecos planos en un mundo 3D

Inspirado en el formato de shorts de curiosidades históricas ("¿Por qué...?") que está creciendo en YouTube.
El canal de referencia tiene ~7 millones de vistas con 30 shorts en 3 meses.
**No copiamos sus personajes:** hacemos los nuestros con la misma idea.

## Qué hace que funcione (lo que se ve en el video)

1. **Título-pregunta de historia curiosa:** "¿Por qué los emperadores usaban palillos de plata?", "¿Por qué un balde de agua detenía un cañón?".
   Promete un dato que casi nadie sabe.
2. **Se cuenta como mini-historia con personajes**, no como explicación:
   - un cocinero, un ministro asustado, un sheriff, un ladrón;
   - hay conflicto y un remate gracioso.
3. **Muñecos 2D simples:**
   - cabeza redonda blanca, contorno negro grueso, ojos de punto, cejas muy expresivas;
   - cuerpo pequeño con ropa de época.
4. **Escenarios 3D realistas y bonitos:** palacio chino, pueblo nevado de noche, luz cálida, niebla.
   El contraste entre muñeco simple y mundo detallado es lo que llama la atención.
5. **Subtítulos de UNA palabra** en el centro: blanco, letra gruesa, contorno negro, palabra por palabra.
6. **Vertical 9:16, 35–60 s**, voz narrador + voces de personajes, cortes rápidos cada 1–2 s.

---

## PROMPT 1: Personaje (hoja de personaje)

Úsalo primero para crear cada personaje y luego pásalo como referencia en las escenas.

```
2.5D cartoon character, flat 2D doodle style: perfectly round white head with thick black outline,
small black dot eyes, thick expressive eyebrows, tiny simple mouth, no nose, no ears.
Small short body with simple rounded clothing in flat colors with soft cel shading,
tiny mitten hands, thin stick legs with small shoes.
Character: [DESCRIPCIÓN: an ancient Chinese imperial chef with a tall white chef hat and white uniform, grumpy face].
Character sheet: front view, 3/4 view, side view, plus 4 facial expressions (happy, angry, scared with sweat drops, smug).
Plain light gray background, clean lines, consistent proportions, high resolution, no text.
```

## PROMPT 2: Escenario 3D (sin personajes)

```
Highly detailed 3D environment render, Unreal Engine / Blender cinematic style,
[LUGAR: interior of an ancient Chinese imperial palace dining hall, red carpet with golden patterns,
lacquered wooden table, paper lanterns, painted folding screens],
warm volumetric lighting, soft depth of field, atmospheric haze, rich saturated colors,
vertical 9:16 composition, empty scene with space in the center for characters, no people, no text.
```

Otros lugares de ejemplo:

- `snowy wild-west frontier town at night, full moon, falling snow, campfire glow, log cabins`
- `old 1800s naval ship deck at sunset, cannons, wooden barrels, ocean spray`

## PROMPT 3: Escena completa (personaje dentro del mundo 3D)

Pasa la hoja del personaje como imagen de referencia.

```
Vertical 9:16 frame. The flat 2D cartoon character from the reference image
(round white head, thick black outline, dot eyes, expressive eyebrows) standing inside a highly
detailed realistic 3D environment: [LUGAR].
The character stays flat and hand-drawn while the world is fully 3D with cinematic lighting,
volumetric light, depth of field. Character action: [ACCIÓN: nervously holding silver chopsticks
over a bowl of soup, sweat drops on forehead]. Camera: [medium shot / close-up / low angle].
Mixed-media 2.5D look, like a 2D doodle composited into an Unreal Engine scene. No text, no captions.
```

## PROMPT 4: Animación (imagen → video, 4–6 s por toma)

```
The flat 2D cartoon character moves with simple limited animation: [ACCIÓN: turns head to camera,
eyebrows rise in shock, small bounce]. Subtle slow camera push-in. Background 3D world stays stable
with gentle ambient motion (snow falling / lantern flicker / fire glow). Keep the character flat 2D
with thick outlines, do not make it 3D. No text, no lip-sync distortion, no extra characters.
```

## Subtítulos (al editar)

- Una palabra a la vez, centradas a ~60 % del alto.
- Montserrat ExtraBold, blanco, contorno negro de 6 px y sombra suave.
- Las palabras clave en amarillo.

## Estructura del guion (35–60 s)

1. **Gancho (0–3 s):** una pregunta o situación rara.
   *"En la China antigua, un cocinero podía morir… por una sopa."*
2. **Mini-historia (3–35 s):** personajes con un conflicto y diálogo corto.
3. **El dato (35–50 s):** la explicación real y sorprendente.
4. **Remate gracioso (50–60 s):** una línea de un personaje, más una pregunta para comentar.
