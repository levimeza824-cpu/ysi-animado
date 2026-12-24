# Planos de "La última cena y el arresto" (La vida de Jesús, cap. 5)
import os, sys, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+"/../_motor/serie"); sys.path.insert(0, H)
from base import *  # noqa
import base, json
J0 = json.load(open(H+"/img_jobs.json")) if os.path.exists(H+"/img_jobs.json") else {}
REF["K"] = J0.get("41", ""); WHO["K"] = "Keep exactly the same servant Malchus as in his reference image: adult man, shaved head, thin grey tunic, blue sash, clean face. "
REF["Z"] = J0.get("50", ""); WHO["Z"] = "Keep exactly the same two men as in the reference image: the angry man with a red turban, and the young potter with a brown apron. "
C = "clip"; F = "foto"; TK = "Medium close shot, looking at someone just beside the camera, face and mouth large and clearly visible: "
SALA = "a large stone upper room at night with a long low table, bread, candles and oil lamps, dramatic high-contrast candle light and deep warm shadows"
JAR = "a garden of old twisted olive trees at night with cold blue moonlight and mist"
ANT = "orange torch fire against cold blue night, dramatic high contrast"
SV = "Malchus, an adult servant with a shaved head, thin grey tunic and blue sash"
V = lambda n: ("v", f"vid/t{n}.mp4")
S = [
 (1, "Imagina", f"Extremely dramatic low angle: in the near foreground, very big, the hand of Judas behind his back squeezing a small leather bag full of silver coins, his body turned three-quarter, his tense guilty face looking over his shoulder; behind him, in the center, Jesus sitting at the long supper table looks straight at him, he knows everything; {SALA}.", "Judas squeezes the bag of coins behind his back, one coin slips and shines, he slowly turns his guilty face; Jesus behind him raises his eyes and looks straight at him, candles tremble.", "SU", C),
 (2, "y", f"Very dramatic close-up: Judas sitting at the supper table between other guests, sweating, his eyes slide sideways with guilt, half of his face in deep shadow, one candle flame in front of him. " + NOJ + SALA + ".", "A drop of sweat runs down, Judas slides his eyes to the side, then looks down and swallows hard, the candle flame bends as if a cold wind entered.", "U", C),
 (3, "¿Qué", V(3), "", "S", F),
 (4, "Jesús", V(4), "", "S", F),
 (5, "Y", V(5), "", "R", F),
 (6, "uno", V(6), "", "K", F),
 (7, "Al", "Mysterious extreme close-up: the open right hand of Jesus glowing with soft golden light reaching toward the lens in the dark, golden dust sparkling, dark red sleeve, blurred torches behind.", "The open hand moves slowly toward the lens, golden light grows between the fingers, golden dust spirals around it.", "S", C),
 (8, "Jesús", f"Jesus standing up at the center of the long supper table, taking off his dark red mantle and tying a white towel around his waist, disciples Peter and Matthew look up surprised, {SALA}.", "Jesus stands up and ties the white towel around his waist, the disciples turn to look at him, surprised, candles flicker.", "SPM", C),
 (9, "Toma", "Close shot from low angle: the hands of Jesus pouring clear water from a clay jug into a clay basin, white towel on his arm, candle light sparkling in the water drops.", "Water pours in slow motion into the basin, drops jump and shine like gold, ripples of light move on the walls.", "S", C),
 (10, "Y", f"Jesus on his knees like a servant washing the feet of a disciple in a clay basin, humble and gentle, a row of barefoot disciples watch amazed, {SALA}.", "Jesus gently washes the feet with water and dries them with the towel, then moves on his knees toward the next disciple, the others watch amazed and moved.", "SM", C),
 (11, "P1", TK+f"Peter sitting in {SALA}, shocked and embarrassed, both hands open in front of him to stop it, seen slightly from above. " + NOJ, "", "P", "P1"),
 (12, "S6", TK+f"Jesus on his knees with a white towel on his shoulder in {SALA}, tender and firm, seen slightly from above, basin of water in front.", "", "S", "S6"),
 (13, "P2", TK+f"Peter leaning forward in {SALA}, moved, impulsive, showing both open hands, wet eyes and a big anxious smile. " + NOJ, "", "P", "P2"),
 (14, "S1", "ref 12", "", "S", "S1"),
 (15, "Uno", V(15), "", "S", F),
 (16, "Y", f"Close emotional shot: Jesus on his knees drying the feet of Judas with a white towel and looking up at him with love and sadness, Judas looks away with wet guilty eyes, {SALA}.", "Jesus dries the feet of Judas with tenderness and raises his sad eyes to him, Judas trembles, a tear falls and he turns his face away.", "SU", C),
 (17, "Después", "Close shot of Jesus at the table breaking a round loaf of bread with both hands, very sad eyes, crumbs and steam in one beam of candle light, disciples blurred, deep shadows.", "Jesus slowly breaks the loaf of bread in two, crumbs fall in the light, his eyes fill with tears and his lips tremble.", "S", C),
 (18, "S2", TK+f"Jesus at the supper table in {SALA}, very sad and serious face, a piece of bread in his hand, one candle lighting his face from below.", "", "S", "S2"),
 (19, "Todos", f"Dramatic: the disciples Peter and Matthew and others around the table shocked, standing up, looking at each other with fear and suspicion, big shadows on the wall, {SALA}. " + NOJ, "The disciples stand up shocked and look at each other with fear; one by one they put a hand on their chest and shake their heads, a cup of water falls, big shadows move on the wall.", "PM", C),
 (20, "Y", V(20), "", "U", F),
 (61, "con", V(61), "", "U", F),
 (21, "J1", TK+f"Judas at the supper table in {SALA}, forcing a fake innocent smile, sweating, one hand on his chest, the other hand hidden under his cloak. " + NOJ, "", "U", "J1"),
 (22, "S7", "ref 18", "", "S", "S7"),
 (23, "Judas", f"Judas seen from behind opening the heavy wooden door of the supper room, cold dark blue night and wind outside, warm room behind him, his giant shadow on the wall. " + NOJ, "Judas pushes the heavy door open, cold wind blows out the candles and moves his cloak, he looks back one second and walks out into the dark night.", "U", C),
 (24, "y", V(24), "", "U", F),
 (25, "Más", f"Jesus alone praying on his knees beside a big rock in {JAR}, a beam of moonlight on him, anguished face, sweat, hands together.", "Jesus on his knees raises his anguished face to the moonlight, breathes deeply, his hands tremble, mist moves between the trees.", "S", C),
 (26, "Sus", f"Peter and Matthew sleeping deeply against the trunk of an old olive tree, a small lamp almost out, tiny torches far away in the dark behind them, {JAR}. " + NOJ, "Peter and Matthew sleep and breathe slowly, the small lamp goes out with a thread of smoke, far behind them little torches appear in the dark.", "PM", C),
 (27, "S3", f"Medium close shot: Jesus praying in {JAR}, hands together, face raised a little to the light, three-quarter view, face and mouth large and clearly visible, tears, anguish and trust.", "", "S", "S3"),
 (28, "Entonces", f"A crowd of temple guards with burning torches and spears comes out between the olive trees, long shadows, {JAR}, {ANT}, very tense. " + NOJ, "Guards with torches march fast between the trees toward the lens, sparks fly, spears shine, long shadows cross the ground.", "R", C),
 (29, "Y", f"Judas walking in front of the guards with a torch in his hand, half of his face in deep shadow, wet nervous eyes, {JAR}, {ANT}. " + NOJ, "Judas walks toward the lens holding the torch, the fire lights half of his face, he hesitates one instant and continues, guards follow him.", "U", C),
 (30, "Se", f"Side view: Judas greets Jesus with a kiss on the cheek, the ancient greeting between friends, one hand on his shoulder, torches behind, {JAR}, {ANT}, very sad mood.", "Judas slowly comes close and gives Jesus a greeting kiss on the cheek, Jesus closes his eyes with sadness, the torches flicker, sparks float.", "SU", C),
 (31, "S4", TK+f"Jesus in {JAR} with torches behind, hurt and sad, wet eyes, {ANT}.", "", "S", "S4"),
 (32, "Jesús", f"Low angle: Jesus standing alone, brave and calm, in front of a line of guards with torches and spears seen from behind in the foreground, {JAR}, {ANT}.", "Jesus takes one firm step forward toward the guards, his red mantle moves in the wind, the guards in the foreground tense and lower their spears.", "SR", C),
 (33, "S8", TK+f"Jesus in {JAR}, firm and brave face, torches of the guards shining on him from the front, wind in his hair.", "", "S", "S8"),
 (34, "R1", TK+f"the Roman centurion in {JAR}, hard face lit by a torch in his hand, soldiers behind, low angle, {ANT}. " + NOJ, "", "R", "R1"),
 (35, "S9", "ref 33", "", "S", "S9"),
 (36, "Y", f"Epic wide shot from behind the guards: Jesus stands calm in the center with a powerful wave of golden light expanding from him, guards with spears stumble backward covering their eyes, torches bend, {JAR}.", "A wave of golden light and wind expands from Jesus, who stays calm; the guards stumble backward covering their eyes, torches bend, leaves fly.", "SR", C),
 (37, "y", f"Ground level shot: many guards fallen on their backs on the grass, shields, helmets and torches rolling, amazed scared faces, golden light, dust and leaves in the air, {JAR}. " + NOJ, "A blast of wind and golden light hits the centurion in the center: he loses his balance, stumbles and falls hard on his back like all the other soldiers, nobody stays standing, a shield rolls toward the lens, leaves and dust fly.", "R", C),
 (38, "Pedro", f"Peter furious pulling out a short sword, seen from low angle against the torches, guards step back, {JAR}, {ANT}. " + NOJ, "Peter pulls out the short sword with a big movement and jumps forward shouting, the guards step back, sparks fly.", "P", C),
 (39, "hiere", f"{SV}, falls on his knees covering his right ear with both hands, scared pain face, his torch falls beside him, guards blurred behind, {JAR}, {ANT}; clean, nothing else visible. " + NOJ, "The servant falls on his knees covering his ear with both hands, closes his eyes with pain and trembles, his torch falls and rolls, sparks fly.", "K", C),
 (40, "S5", TK+f"Jesus in {JAR} with torches behind, firm, one open palm raised to say stop, {ANT}.", "", "S", "S5"),
 (42, "S10", "ref 40", "", "S", "S10"),
 (43, "miles", f"Epic sky: the dark night clouds open over the olive garden and a huge army of bright winged figures of golden light shines in the sky, far and majestic, tiny torches below, no people close. " + NOJ, "The dark clouds open like a gate, thousands of shining winged figures of light appear in the sky, golden rays fall over the garden.", "S", C),
 (44, "¿Y", V(44), "", "S", F),
 (41, "A", f"{SV}, sitting on the ground covering his right ear with one hand, looking up surprised and afraid at someone, torch light on his face, {JAR}, {ANT}. " + NOJ, "The servant sits on the ground covering his ear, breathes fast, slowly raises his eyes in surprise as golden light begins to touch his face.", "S", C),
 (45, "Le", f"Jesus kneeling in front of {SV}, gently touching his ear with a hand full of soft golden light, amazed guards with torches around, {JAR}, emotional.", "Jesus gently touches the ear of the servant, golden light glows and grows, the servant opens his eyes wide, breathes relieved and cries, Jesus smiles at him with compassion.", "SK", C),
 (46, "Se", f"Close shot: {SV}, amazed, touching his own healthy ear with his fingers, tears and a trembling smile, golden sparkles, {JAR}. " + NOJ, "The servant touches his healthy ear, laughs and cries at the same time, looks at his clean hand amazed.", "K", C),
 (47, "Y", "A very old open parchment book on a stone table, blurred unreadable lines, one line shining with golden light, a feather pen, dust and candle light, no people. " + NOJ, "One line of the old book lights up with golden fire, golden dust rises from the page, the page moves with a soft wind.", "S", C),
 (48, "Con", V(48), "", "S", F),
 (49, "Y", f"Close dramatic shot of the two calm hands of Jesus being tied together with a rough rope by the hands of a guard, torch light, dark red mantle, serene sad face of Jesus above, {JAR}.", "The rough rope is pulled tight around the calm hands of Jesus, he does not resist, torch light flickers on his serene sad face.", "S", C),
 (51, "¿Y", f"Peter and Matthew and other friends running away in panic between the olive trees, looking back with fear, cloaks flying, torches behind them, {JAR}. " + NOJ, "The friends run fast between the trees in every direction, one drops his lamp, they look back with fear and disappear in the mist.", "PM", C),
 (52, "Jesús", f"High angle wide shot: Jesus alone with tied hands in the middle of a circle of torches and guards, a big empty space around him, very lonely, {JAR}.", "Jesus stands alone in the circle of torches, lowers his head and closes his eyes, the shadows of the friends disappear far away, wind moves his mantle.", "SR", C),
 (53, "Ahora", f"Close shot: Jesus looking straight into the lens with a deep, warm and questioning gaze, wet eyes, {JAR}, warm torch light on one side of his face.", "Jesus looks into the lens with a deep warm gaze, tilts his head slightly, without speaking, wind in his hair, sparks float.", "S", C),
 (50, "Si", "Dramatic: an angry man with a red turban pushes a young potter with a brown apron in an ancient street, clay pots breaking on the ground, dust, stormy light. " + NOJ, "The angry man pushes the young potter, who falls back, the clay pots fall and break, dust rises, the angry man shouts.", "S", C),
 (54, "y", "On a lonely road at sunset the angry man with the red turban has fallen beside his broken cart, defeated, and the young potter with the brown apron offers him his hand to help him stand up, golden light. " + NOJ, "The potter stretches out his hand, the fallen man looks at it with shame and slowly takes it, dust shines in the sunset light.", "Z", C),
 (55, "¿lo", V(55), "", "S", F),
 (56, "En", "Peter warming his hands by a bonfire at night in a stone courtyard, very frightened, several people pointing at him from the shadows. " + NOJ, "Fingers point at Peter from every side, he steps back and shakes his head frightened, fire sparks rise.", "P", C),
 (57, "Tres", "A rooster on top of a dark stone wall just before dawn, silhouette against a deep blue and red sky, courtyard with a small bonfire below, dramatic. " + NOJ, "The rooster stretches its neck, spreads its wings and crows toward the red sky, feathers move, smoke rises.", "S", C),
 (58, "E1", TK+"the servant woman in a stone courtyard at night, suspicious, one finger pointing, bonfire light on her face. " + NOJ, "", "E", "E1"),
 (59, "P3", TK+"Peter in a stone courtyard at night, nervous, avoiding the eyes, bonfire light on his sweating face. " + NOJ, "", "P", "P3"),
 (60, "Suscríbete", f"Jesus with tied hands walking calmly among guards with torches on a stone path, looking at us with peace and love, Jerusalem walls behind, {ANT}.", "Jesus walks calmly among the torches, turns his face to the lens with a peaceful look full of love, sparks float around him.", "SR", C),
]
TALK = {"P1": "Peter, shocked and embarrassed", "S6": "Jesus, tender and firm", "P2": "Peter, impulsive and emotional", "S1": "Jesus, warm and tender", "S2": "Jesus, very sad, voice trembling",
 "J1": "Judas, nervous, pretending to be innocent", "S7": "Jesus, sad and serene", "S3": "Jesus, praying with anguish and trust, face slightly raised", "S4": "Jesus, hurt and sad", "S8": "Jesus, firm and brave",
 "R1": "The Roman centurion, harsh and loud", "S9": "Jesus, powerful and majestic, golden light growing on his face", "S5": "Jesus, firm and loud, palm raised", "S10": "Jesus, calm and serene, lowering his hand",
 "E1": "*The servant woman, suspicious", "P3": "Peter, nervous and evasive"}
from cams import CAM, HABLA
S = [(*s[:3], s[3]+" "+CAM[s[0]], *s[4:]) if s[0] in CAM else s for s in S]
if __name__ == "__main__": main(H, S, TALK)
