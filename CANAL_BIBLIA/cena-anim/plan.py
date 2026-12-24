# Planos de "La última cena y el arresto" (La vida de Jesús, cap. 5)
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../_motor/serie")
from base import *  # noqa
C = "clip"; F = "foto"; TK = "Medium close shot, looking at someone just beside the camera, face and mouth clearly visible: "
SALA = "a large stone upper room at night with a long low table, bread, candles and oil lamps"
JAR = "a garden of old olive trees at night with moonlight and mist"
SV = "Malchus, an adult servant with a shaved head, thin grey tunic and blue sash"
S = [
 (1, "Imagina", f"Very dramatic: Jesus on his knees with a towel and a clay basin raises his eyes with love and sadness to Judas, who sits in front of him and cannot look at him, {SALA}.", "Jesus on his knees slowly raises his eyes to Judas, Judas turns his face away with shame and swallows, candles flicker, water shines, camera pushes in.", "SU", C),
 (2, "¿Qué", f"Close shot of Judas at the table hiding a leather bag of coins under his cloak, guilty sweating face, {SALA}. " + NOJ, "", "U", F),
 (3, "Jesús", f"Jesus standing up at the table in {SALA}, wrapping a white towel around his waist, disciples Peter and Matthew surprised.", "Jesus stands up and ties a white towel around his waist, the disciples look at each other surprised, candles flicker, camera pushes in.", "SPM", C),
 (4, "Y", f"Mysterious wide shot: a line of many burning torches approaching far away through {JAR}, dark silhouettes of soldiers. " + NOJ, "The line of torches moves closer between the dark trees, smoke and mist move, camera slides sideways.", "R", C),
 (5, "Al", "Mysterious close-up: the open hand of Jesus glowing with soft golden light reaching forward in the dark, dust sparkling, dark red sleeve.", "", "S", F),
 (6, "Jesús", f"Wide shot of the last supper: Jesus in the center of a long low table with several disciples, bread and candles, {SALA}.", "Jesus slowly stands up from the table, all the disciples turn to look at him, candles flicker, camera glides forward.", "SPM", C),
 (7, "Toma", "Close shot of the hands of Jesus pouring clear water from a clay jug into a clay basin, white towel on his arm, candle light sparkling in the water.", "", "S", F),
 (8, "Y", f"Jesus on his knees washing the feet of a disciple in a clay basin, humble and gentle, the other disciples watch amazed, {SALA}.", "Jesus gently washes the feet with water and dries them with the towel, the disciples watch amazed and moved, camera moves around slowly.", "SM", C),
 (9, "P1", TK+f"Peter sitting in {SALA}, shocked and embarrassed, hands open in front of him to stop it. " + NOJ, "", "P", "P1"),
 (10, "S1", TK+f"Jesus on his knees with a towel on his shoulder in {SALA}, warm and tender smile, seen from the front.", "", "S", "S1"),
 (11, "Uno", f"Row of disciples sitting barefoot with a clay basin in front, Peter wiping a tear, {SALA}. " + NOJ, "", "PM", F),
 (12, "Y", f"Close emotional shot: Jesus on his knees drying the feet of Judas with a white towel, Judas looks at the ceiling with wet guilty eyes, {SALA}.", "Jesus dries the feet of Judas with tenderness, Judas trembles and a tear falls, he looks away, slow push-in.", "SU", C),
 (13, "Después", "Close shot of Jesus at the table breaking a round loaf of bread with both hands, sad eyes, crumbs and steam in the candle light, disciples blurred.", "Jesus slowly breaks the loaf of bread in two, crumbs fall in the light, his eyes fill with tears, camera pushes in.", "S", C),
 (14, "S2", TK+f"Jesus at the table in {SALA}, very sad serious face, a piece of bread in his hand.", "", "S", "S2"),
 (15, "Todos", f"The disciples Peter and Matthew and others around the table shocked, looking at each other with fear, {SALA}. " + NOJ, "The disciples look at each other shocked, hands on their chests, shaking their heads, camera pans fast across the faces.", "PM", C),
 (16, "Judas", f"Judas opening the door of {SALA}, dark blue night outside, warm room behind him, his long shadow. " + NOJ, "Judas opens the door, cold wind moves his cloak, he looks back one second and walks out into the dark night, the door closes.", "U", C),
 (17, "Más", f"Jesus praying on his knees beside a big rock in {JAR}, a beam of moonlight on him, wide shot.", "Jesus on his knees raises his face to the moonlight, his hands tremble, mist moves between the trees, slow push-in.", "S", C),
 (18, "Tiene", f"Very close shot of the face of Jesus with anguish and sweat, wet eyes, moonlight, {JAR}.", "", "S", F),
 (19, "Sus", f"Peter and Matthew sleeping deeply against the trunk of an old olive tree, a small lamp almost out, {JAR}. " + NOJ, "", "PM", F),
 (20, "S3", f"Medium close shot: Jesus praying in {JAR}, hands together, face raised a little to the light, three-quarter view, face and mouth clearly visible, anguish and trust.", "", "S", "S3"),
 (21, "Entonces", f"Many burning torches and temple guards with spears appear between the trees in {JAR}, orange light, tense. " + NOJ, "Guards with torches walk out between the trees toward the camera, sparks fly, long shadows move, camera shakes slightly.", "R", C),
 (22, "Y", f"Judas walking in front of the guards, holding a torch, half of his face in shadow, {JAR}. " + NOJ, "", "U", F),
 (23, "Se", f"Side view: Judas greets Jesus with a kiss on the cheek, the ancient greeting between friends, one hand on his shoulder, torches behind, {JAR}, very sad mood.", "Judas slowly comes close and gives Jesus a greeting kiss on the cheek, Jesus closes his eyes with sadness, torches flicker behind.", "SU", C),
 (24, "S4", TK+f"Jesus in {JAR} with torches behind, hurt and sad, looking at Judas out of frame.", "", "S", "S4"),
 (25, "Pedro", f"Peter furious drawing a short sword, seen from far away as a silhouette against the torches, guards step back, {JAR}. " + NOJ, "Peter draws his short sword with a big movement and steps forward, the guards jump back, torches swing, camera shakes.", "P", C),
 (26, "y", f"{SV}, on his knees covering his ear with his hand, scared face, torch light, {JAR}; nothing else visible, clean. " + NOJ, "", "V", F),
 (27, "S5", TK+f"Jesus in {JAR} with torches behind, firm, one open palm raised to say stop.", "", "S", "S5"),
 (28, "¿Y", f"{SV}, sitting on the ground covering his ear, looking up surprised at someone, torch light, {JAR}. " + NOJ, "", "V", F),
 (29, "Le", f"Jesus kneeling in front of {SV}, gently touching his ear with a hand full of soft golden light, torches and amazed guards around, {JAR}.", "Jesus gently touches the ear of the servant, golden light glows, the servant opens his eyes wide and breathes relieved, camera pushes in.", "S", C),
 (30, "Con", f"{SV}, amazed, touching his own healthy ear and smiling with tears, golden sparkles. " + NOJ, "", "V", F),
 (31, "Y", "Close shot of the two hands of Jesus tied together with a rough rope, calm open hands, torch light, dark red mantle.", "Rough rope is tightened around the calm hands of Jesus, torch light flickers, camera slowly rises to his serene face.", "S", C),
 (32, "Ahora", f"Jesus looking straight into the camera with a warm deep questioning gaze, close shot, {JAR}, warm lamp light.", "Jesus looks into the camera with a warm deep gaze and tilts his head slightly, without speaking, wind in his hair, camera pushes in.", "S", C),
 (33, "Si", "An angry man in a red turban pushes a potter in an ancient street, a clay pot breaks on the floor. " + NOJ, "", "V", F),
 (34, "y", "On a lonely road the same angry man with a red turban has fallen with his broken cart, and the potter he hurt offers him his hand to stand up, golden light. " + NOJ, "", "V", F),
 (35, "En", "Peter by a bonfire at night in a stone courtyard, frightened, several fingers pointing at him from the shadows. " + NOJ, "Fingers point at Peter from every side, he steps back and shakes his head frightened, fire sparks rise, camera pushes in.", "P", C),
 (36, "Suscríbete", f"Jesus with tied hands walking calmly among guards with torches, looking back at us with peace and love, {JAR}.", "Jesus walks among the torches, turns his face to the camera with a peaceful look, sparks float, camera moves back.", "S", C),
]
TALK = {"P1": "Peter, shocked and embarrassed", "S1": "Jesus, warm and tender", "S2": "Jesus, very sad, voice trembling", "S3": "Jesus, praying with anguish and trust, face slightly raised", "S4": "Jesus, hurt and sad", "S5": "Jesus, firm and loud, palm raised"}
if __name__ == "__main__": main(H, S, TALK)
