"""Planos de la película. L[línea] = lista de planos en orden; cada plano:
(clave, segundos, refs, imagen, movimiento)            plano nuevo
(clave, segundos, refs, imagen, movimiento, "habla", quién[, (palabra ini, fin)])   habla con la boca en movimiento
("=clave", segundos[, desde])                         repite un plano ya hecho (recuerdo) o un clip de la prueba (p1..p5) o "titulo"
El último plano de cada línea llena hasta la línea siguiente."""
REF=dict(S="031885d3-5614-42cc-82c6-589e6af432c4",D="d88a1ed9-41c1-47fc-9ef5-1bb94c63cb17",P="02b573de-4002-4d0f-9cc3-cdb2a129a344",
M="898df651-5114-4f55-baa9-a5096bcdfa26",O="81951ba7-916e-4c75-82c1-37be482df881",A="05c54103-f4b9-407b-8eb1-ad5d122dd36a",
V="c4951db6-8547-4466-8d7f-8dc6c42ffdb0",F="8558723b-03f0-4db6-9e30-f47311c57777",J="eda6c886-ed11-41e8-bf83-efdc8086bf07",
C="a6556796-0a4a-43b0-8e7b-0fd249ab5f53",B="cec2125e-8355-48f0-a86e-7d4ce0eab0a9",T="6cd0ef90-6977-4d23-bd5e-aa1ac6848add")
QUIEN=dict(S="Samson (the huge muscular man with seven long dark braids and thick beard)",D="Delilah (the woman in the dark red dress and red veil)",P="the Philistine prince (lean clean-shaven man with feathered bronze crown, dark blue robe and bronze scale collar)",
M="the Israelite mother (blue head covering)",O="Manoah (the older farmer with grey beard)",A="the luminous messenger in pale linen",V="the Philistine bride (red dress, bronze headband)",F="the nervous Philistine father (heavy, clean-shaven, ochre tunic)",
J="the leader of Judah (black beard, brown cloak, rope)",C="the blinded Samson (very short cropped hair, cloth over his eyes, bronze shackles)",B="blind Samson and the boy who guides him, and the great temple hall",T="the great temple hall with two enormous stone columns")
L={
"P1":[("a1",3.7,"P","Low angle close-up of {P} standing on the temple stairs at night, arm stretched toward the camera, calling to a huge laughing crowd, torches and smoke behind","He shouts to the crowd with cruel joy, sweeps his arm, feathers and robe moving, camera pushes in fast from below","habla","the prince"),("=p1",3)],
"N1":[("=p2",4.2),("=d3",2.6),("=k3",2.6),("=i2",1.8),("=m2",2)],
"S1":[("a2",4.6,"CT","Extreme close-up profile of {C} with his forehead against a cold stone column, breath visible, torch glow behind, crowd blurred far away","He whispers a prayer with trembling lips, slow camera drift around his face","habla","the blindfolded man")],
"N2":[("=o3",2.6),("=o4",2.4),("=m2",2.6),("=titulo",7.4)],
"N3":[("b1",4.6,"","Aerial wide shot of a column of Philistine soldiers with feathered helmets and round shields marching through golden wheat fields toward a small Israelite village at dawn","Drone flies forward over the marching column, dust rising, wheat waving"),
("b2",4.4,"","Philistine soldiers taking sacks of grain from frightened Israelite villagers at a mud-brick doorway, a child hides behind his grandmother, low handheld angle","Handheld camera moves sideways, a soldier lifts a sack, villagers step back"),
("b3",4.4,"M","{M} alone at a stone well at dawn, looking sadly at children playing far away, clay jar in her hands, side view, shallow focus","She lowers her eyes and lifts the jar, wind moves her veil, slow lateral dolly"),
("b4",4.6,"M","Over-the-shoulder view from behind {M} standing in tall wheat, a strong golden light appearing between the wheat ahead, her clay jar slipping from her hand","The light grows, the jar falls out of her hand, wheat bends in the wind, camera rises slowly behind her")],
"A1":[("b5",4.7,"A","Medium close-up of {A} in a wheat field, sun exactly behind his head, calm powerful eyes looking at the camera","He speaks slowly with a gentle hand gesture, robe and wheat moving, slow push-in","habla","the messenger",(0,9)),
("b6",3.4,"M","Close-up of {M} bathed in golden light, tears in her wide eyes, hand rising to her belly","A tear falls, she breathes in amazed and touches her belly, camera orbits slightly"),
("b7",3.6,"AM","Wide low angle from inside the wheat: {A} facing {M} kneeling, huge dawn sky, sun rays between them","Sun rays shift, the wheat moves like waves, camera glides low through the stalks toward them")],
"M1":[("b8",3,"M","{M} running toward the camera down a dirt path between olive trees, veil flying, overjoyed face","She runs toward the camera shouting with joy, handheld camera moving backwards in front of her","habla","the woman")],
"O1":[("=b8",1.6,3.1)],
"M2":[("c1",5.4,"MO","Two-shot inside a small mud-brick house, {M} facing the camera holding the hands of {O} who is seen from behind, light from a small window","She speaks in awe, eyes shining, then smiles softly, slow orbit around them","habla","the woman")],
"N4":[("c2",3.3,"O","{O} kneeling alone on a rocky hill at night under a sky full of stars, arms raised, seen from low behind","He lowers his head and raises his arms again, clouds pass over the stars, camera cranes up"),
("c3",3.2,"AMO","Wide shot: {A} walking through the wheat toward {M} and {O} who run to meet him, long shadows at sunrise","The messenger walks calmly, the couple hurries toward him, dolly forward")],
"O2":[("c4",4.1,"O","Close-up of {O} looking up with humility at someone brighter than the sun, golden light on his face, beside a rough stone altar","He asks respectfully, opening his hands, soft camera drift","habla","the farmer")],
"A2":[("c5",2.9,"A","Low angle portrait of {A}, wind in his hair, mysterious half smile, backlit by a blazing sun","He speaks softly, the light behind him pulses, slow tilt up","habla","the messenger"),
("c6",2.4,"","A rough stone altar on a hill, a tall column of golden fire shooting up to heaven with the faint luminous silhouette of a robed man rising inside the flame, a peasant couple falling to the ground, wide shot","The flame rises quickly to the sky, sparks fly, the silhouette ascends, camera tilts up")],
"O3":[("c7",2.9,"O","{O} on his knees on the ground, terrified, orange glow of fire on his face, looking up, dutch angle","He shouts in terror, hands to his head, sparks in the air, handheld shake","habla","the farmer")],
"M3":[("c8",4,"MO","Close-up of {M} kneeling, holding the shaking hand of {O}, calm wise face, warm glow","She speaks serenely and squeezes his hand, slow push-in","habla","the woman")],
"N5":[("c9",4,"M","{M} by lamplight holding a newborn baby wrapped in linen, tiny hand grasping her finger, close and tender","The baby moves his little hand, she smiles crying, lamp flickers, gentle orbit"),
("d0",5,"","A strong ten-year-old Israelite boy with seven dark braids running free through a golden wheat field at sunset, laughing, seen from the side, wide lens","The boy runs, braids flying, tracking shot beside him, sun flares")],
"N5B":[("d1",3.4,"S","Seen from behind at shoulder level: {S} as a young adult walking along a dusty road at sunrise, seven long braids swinging on his broad back","He walks with power, braids swinging, steadicam follows close behind"),
("d1b",3.2,"S","Extreme close-up of the dark intense eyes of {S}, one braid crossing his face, hard sunlight","His eyes turn slowly to the side and narrow, wind moves the braid, slow push-in")],
"N6":[("d2",3.6,"S","High angle: {S} walking down a hillside of vineyards toward a walled Philistine town with flat roofs, harsh sun","He strides down the path, birds fly up, drone descends behind him"),
("d2b",3.6,"SV","Market street of a Philistine town: {V} walking past colorful cloths looks back at {S}, who stands still in the crowd staring at her","She glances back and smiles shyly, he stands still while people cross, camera slides behind hanging cloths")],
"S2":[("d4",3.6,"S","Medium close-up of {S} at a rough wooden table in a peasant house, eager smile, window light","He speaks with excitement, leaning forward, slow orbit","habla","the man with braids")],
"O4":[("d5",3.6,"O","{O} standing up from the table indignant, one hand open, dark interior with window light, low angle","He protests, upset, moving his hand, handheld","habla","the old farmer")],
"S3":[("d6",3,"S","Side profile close-up of {S} in a doorway, stubborn, bright exterior behind him","He answers calm and stubborn, then turns to leave, camera slides with him","habla","the man with braids")],
"N7":[("d7",2.9,"S","Point of view of a predator hidden low among vine leaves, watching {S} walking alone on a dusty path, blurred leaves in the foreground","The low view creeps forward behind the leaves following the walking man"),
("d8",2.2,"","Extreme close-up of a real wild lion face snarling among vine leaves, golden eyes, dust in sunlight","The lion opens its mouth and roars at the camera, mane shaking, dust flying"),
("d9",3.4,"S","A real lion leaping through the air toward {S}, who braces with bare open hands, vineyards and flying dust, dramatic low side angle, moment before contact","The lion leaps and collides with the man in a cloud of dust, slow-motion feeling, camera circles")],
"N8":[("d3",3.8,"S","Silhouettes of {S} and a real lion wrestling inside a thick golden dust cloud at sunset, only shapes visible, epic wide low angle","The silhouettes struggle and turn inside the dust, sun rays cut through, camera orbits fast"),
("e1",3.4,"S","{S} kneeling exhausted in settling dust, looking at his own empty dusty open hands in amazement, close-up from above","He breathes hard, turns his hands over slowly, dust settles, camera descends"),
("e2",3.4,"S","{S} walking again on the same vineyard path days later, stopping to look at something off-screen on the ground, bees flying in the sunlight","He stops and leans in, bees cross the frame, rack focus"),
("e3",3.8,"","Macro shot of a glowing golden honeycomb inside dry weathered bones among vine leaves, bees crawling, honey shining in the sun","Bees crawl and fly, honey drips slowly, macro push-in"),
("e4",4,"S","{S} walking away eating a piece of honeycomb from his hands, honey on his fingers, private smile, vineyards at golden hour, front view","He bites the honeycomb and looks back over his shoulder, camera moves back in front of him")],
"K1yt":[("e5",3.9,"","Aerial view of a Philistine village at night prepared for a wedding, hundreds of torches and lamps, long tables in a stone courtyard, people dancing","Drone descends toward the courtyard, torches flicker, people dance in a circle"),
("e6",4,"V","{V} smiling in her wedding headdress of bronze discs among women with lamps, night, shallow focus","She smiles and lowers her eyes, lamps pass in front of the camera, slow orbit")],
"S4":[("e7",7.1,"S","{S} standing on a bench at a night wedding banquet, cup raised, laughing at thirty young Philistine men around the table, torchlight, low angle medium close-up","He speaks loudly and playfully, points at the guests, laughs, camera orbits around the table","habla","the man with braids",(0,20)),
("e8",5.2,"S","Close-up of {S} leaning over the banquet table toward the camera, torch flames in the foreground, mischievous eyes","He tells a riddle in a low playful voice, eyebrows raised, slow push-in","habla","the man with braids",(20,31))],
"N9":[("f1",2.7,"PV","{P} and two soldiers walking down a dark stone corridor toward {V} who backs against the wall, long shadows","The men advance, she steps back, torch shadows grow, dolly forward behind them")],
"P2":[("f2",5,"PV","{P} speaking from behind close to the ear of {V}, her terrified face in the foreground, single torch, tight two-shot","He whispers a threat slowly, she shivers and a tear falls, very slow push-in","habla","the prince with feathers")],
"V1":[("f3",5.5,"VS","Close-up of {V} crying in a lamplit bedroom doorway, hands pressed to her chest, the blurred shoulder of {S} in the foreground","She pleads crying, shaking her head, handheld closeness","habla","the crying woman")],
"S5":[("f4",2.1,"S","{S} sitting by a small window at night, uncomfortable, looking away, blue moonlight and warm lamp","He answers seriously and looks down, camera drifts","habla","the man with braids")],
"N10":[("f5",4.9,"SV","{S} seated, defeated, whispering into the ear of {V} at dawn, her eyes open wide over his shoulder toward the camera","He whispers in her ear, her eyes fill with tears and fear, slow orbit to her face")],
"P3":[("f6",4.3,"P","{P} smiling triumphantly at the banquet table, holding a piece of honeycomb in front of his face, torchlight, young men laughing behind","He asks mockingly, turning the honeycomb in his fingers, smiles, slow push-in","habla","the prince with feathers")],
"S6":[("f7",2,"SV","Close-up of {S} turning his head toward {V} blurred behind him, his smile dying, torchlight on half of his face","He turns slowly and speaks coldly with hurt eyes, tiny push-in","habla","the man with braids")],
"N11":[("f8",3,"S","{S} walking furious through the night gate of a coastal walled city, only a powerful silhouette against torch smoke, soldiers turning in fear","He walks straight to the camera out of the smoke, soldiers step back, low tracking shot"),
("f9",3.4,"S","A heap of fine colored robes thrown onto a banquet table knocking over cups, {S} standing behind it, faces of stunned young men, low table-level angle","The robes land and slide, cups fall and roll, men jump back"),

("g2",3.8,"V","{V} alone in a doorway at dawn in her wedding dress looking at an empty road, seen from behind","She steps forward and stops, wind moves her dress, camera slowly pulls back into the dark house")],
"N12":[("=f3",2.6,1),("=f5",2.6,1.5),("g3",5.3,"","Dreamlike dark shot: the silhouette of a veiled woman in red behind a thin curtain, one oil lamp, in front of her a huge man with long braids sits with his head bowed","The curtain moves in the wind, the woman's silhouette turns her head, camera pushes slowly through the curtain")],
"N13":[("g4",4.3,"S","{S} seen from behind walking up a village street in bright midday sun toward a wooden door, carrying a small white baby goat in his arms, the goat looks at the camera over his shoulder","He walks smiling and strokes the baby goat, which moves its ears, then stops at the door and waits, camera follows behind him")],
"S7":[("=g4",1.7,4.3)],
"F1":[("g6",5.7,"F","{F} blocking the wooden door with his body, sweating, both palms up, midday sun","He explains nervously, eyes darting to the side, handheld","habla","the heavy man")],
"S8":[("g7",4.2,"S","Low angle close-up of {S}, face hardening with contained rage, white sky behind, wind in his braids","He speaks slowly between his teeth, wind rises, slow dramatic push-in","habla","the man with braids")],
"N14":[("g8",3.6,"","Dozens of foxes running at night through dry wheat fields carrying small burning torches on ropes trailing behind them, lines of fire spreading, low wide angle","The foxes run past the camera trailing fire, sparks, wheat catches fire"),
("g9",3.4,"","Aerial view of vast wheat fields burning at night in long lines of fire, smoke, distant Philistine towns","Drone flies over the lines of fire, smoke rolls, embers rise"),
("h1",3.2,"P","{P} on horseback at night with soldiers holding torches in front of a stone house, orange light on his cold face","The prince lowers his hand as an order, soldiers walk forward with torches, horse steps, low angle"),
("h2",3.6,"S","Back silhouette of {S} running up a hill and stopping, far below a single house burning in the night, no people visible","He runs, stops, falls to his knees, flames flicker far away, camera moves toward his back")],
"S9":[("h3",2.8,"S","{S} kneeling before grey ashes at dawn, ash falling like snow, face down then up to the camera, a burned bronze headband in his hand","He lifts his eyes and speaks low with fury and grief, ash falling, slow push-in","habla","the man with braids")],
"N15":[("h5",3,"","Aerial shot of thousands of Israelite men with spears climbing a rocky gorge toward a cave, dusty light","Drone sweeps over the climbing crowd, dust, spears moving")],
"J1":[("h6",4.7,"J","{J} at the mouth of a cave with armed men behind him, holding thick new rope, ashamed, medium close-up","He speaks tense and ashamed, lifts the rope, handheld","habla","the bearded man with the rope")],
"S10":[("h7",4,"S","{S} standing at the cave mouth stretching both wrists forward to the camera, calm, resigned, spears around him","He speaks calmly and offers his wrists, slow push-in to the hands","habla","the man with braids")],
"N16":[("i1",2.8,"","A huge wave of Philistine warriors with feathered helmets and round shields running and shouting toward the camera across a dusty plain, low angle","The army charges to the camera, dust, shields, ground-level shaking camera"),
("i2",3,"S","Extreme close-up of thick ropes around the powerful forearms of {S} snapping apart, fibers and dust exploding, backlit","The muscles tense, the ropes burst and fly apart in slow motion"),
("i3",3.8,"S","{S} in the center of a circle of charging warriors, a ring of dust bursting outward, round shields flying in the air, high wide angle, no wounds","He spins and pushes, warriors are thrown back, shields fly, camera orbits 180 degrees around him")],
"N17":[("i4",3.2,"S","Low ground-level close-up: the hand of {S} grabbing a dry white donkey jawbone from the dust, warriors blurred behind","The hand closes on the bone and lifts it, dust falls, camera follows it up"),
("i5",3.9,"S","Epic silhouette of {S} raising a jawbone against a huge red sun, dust clouds, silhouettes of an army fleeing in the distance","He swings the arm once and stands breathing, the army runs away, dust moves, slow crane up")],
"S11":[("i6",3.6,"S","{S} on his knees in an empty dusty valley at sunset, cracked lips, dusty face looking at the sky, close-up from above","He speaks exhausted, breathing hard, looking up, camera descends to his face","habla","the man with braids"),
("i7",3.6,"S","Clear water bursting out of a cracked rock hollow, {S} catching it with both hands and drinking, drops sparkling in the last sun, close low angle","Water gushes, he drinks and wets his face laughing with relief, splashes toward the camera")],
"L1yt":[("i8",3.6,"D","{D} seen from behind walking through hanging red cloths toward the sunset over a green valley, mysterious","She walks slowly touching the cloths, they move in the wind, camera follows through the fabrics"),
("i9",3.8,"D","{D} turning her face over her shoulder toward the camera, red veil in the wind, sunset light, deep eyes, close-up","She turns slowly and looks straight at the camera with an enigmatic look, veil flies")],
"N18":[("j1",3.4,"S","{S}, older with some grey in his beard, seated on a stone under a big tree judging a dispute, Israelite people around listening","He speaks and gestures, people nod, leaves move, slow orbit"),
("j2",3.3,"S","{S} with a hood entering through enormous wooden city gates of Gaza at night, guards with torches looking at him","He walks through the gate, a guard turns to look, camera follows from behind"),

("j4",3.6,"","Soldiers with feathered helmets silently closing huge wooden city gates and lowering a heavy bar at night, low angle","The great gates close with dust, the bar falls into place, slow push-in")],
"P4":[("j5",3.3,"P","{P} crouching in the shadow of the city wall with soldiers, finger on his lips, moonlight","He whispers to his soldiers, eyes on the gate, slow lateral slide","habla","the prince with feathers")],
"N19":[("j6",3.2,"S","{S} at midnight pressing his chest and wide open arms against gigantic wooden city gates, moonlight, seen from the side","He pushes, muscles tense, dust falls from the hinges, wood trembles, slow push-in"),
("j7",3.3,"S","Gigantic wooden gates being torn out of the stone wall with their posts by {S}, stones and dust exploding, low angle","The gates rip out of the wall, stones fall, dust bursts, camera shakes"),
("k3",3.4,"S","{S} carrying two gigantic wooden city gates with posts on his shoulders up a steep hill at night, huge full moon behind him, epic wide shot","He climbs step by step under the enormous gates, clouds pass over the moon, crane up"),
("j8",3.4,"P","{P} and his soldiers standing open-mouthed at a broken city gateway, looking up at a far hill, moonlight, frontal shot","They stare without moving forward, dust falls, the prince clenches his fist, slow pull back")],
"N20":[("j9",3.5,"SD","{S} and {D} sitting on a hill above a green valley at red sunset, fully dressed, looking at each other and smiling, side view","The wind moves her veil and his braids, she laughs softly, slow orbit"),
("k1",3.5,"","Heavy leather bags of silver dropped one after another onto a dark wooden table by lamplight, coins spilling, hands with bronze rings, table-level close-up","Bags fall, silver coins spill and roll toward the camera")],
"P5":[("k2",5.6,"P","{P} leaning over a table with bags of silver in a lamplit room, seductive and cold, looking at someone across the table","He speaks slowly and persuasively, pushes a bag of silver forward, slow push-in","habla","the prince with feathers")],
"D1":[("k4",1.9,"D","{D} by lamplight touching a silver coin on the table with one finger, uneasy eyes looking up","She asks uneasily, touching the coin, camera slides over the coins","habla","the woman in red")],
"P6":[("k6",1.7,"D","{D} alone looking at the silver on the table, then toward a door with light, conflicted, side close-up","She looks from the silver to the door, lamp flickers, slow drift")],
"D2":[("k7",4.6,"DS","{D} sitting beside {S} by lamplight, fully dressed, holding one of his braids between her fingers, charming smile","She asks softly and sweetly, playing with the braid, slow orbit","habla","the woman in red")],
"S12":[("k8",2.7,"SD","{S} reclining on cushions by lamplight with a playful smile, looking at the blurred {D}","He answers playfully and laughs, camera drifts","habla","the man with braids")],
"D3":[("m1",2.4,"S","{S} standing up in a dark room as seven fresh cords snap from his arms and chest, lamp light, dust, low angle","He stands and the cords burst and fly, he smiles, camera swings up")],
"D4":[("l1",2.6,"D","Close-up of {D} hurt and angry, turned three quarters, lamplight on her tears","She reproaches him, shaking her head, slow push-in","habla","the woman in red")],
"S13":[("l2",3.4,"S","{S} eating grapes by a window at night, amused, looking sideways","He answers amused, shrugging, camera slides","habla","the man with braids")],
"D5":[("l3",4.4,"S","{S} breaking thick new ropes with one pull in a lamplit room while soldiers hidden in the shadows of a doorway step back in fear, wide dramatic angle","He pulls his arms apart, the ropes burst, soldiers retreat into darkness, camera whips toward them")],
"S14":[("l4",3,"SD","{S} lying sleepy, his long braids spread over a wooden weaving loom, {D} seated behind the loom","He speaks sleepily with a smile, she moves threads, slow overhead drift","habla","the man with braids")],
"D6":[("l5",4.4,"S","{S} standing up violently tearing a whole wooden weaving loom out of the floor with his braids woven in the cloth, wood splinters, low angle","He rises, the loom breaks and flies, threads and splinters in the air, camera pulls back fast")],
"N21":[("l7",3,"S","{S} standing at an open door at night with the road and freedom outside, looking back into the warm room, seen from outside","He looks at the road, hesitates, and slowly closes the door from inside, camera pulls back"),
("l8",3,"SD","{S} sitting down again beside {D}, placing his head on her shoulder, sad beautiful lamplight, seen through a doorway","He sits and leans his head, she stares at the camera without smiling, slow push-in")],
"D7":[("l9",4.5,"DS","{D} crying with her back to {S}, her face toward the camera in the foreground, he blurred behind, single lamp","She speaks crying without looking at him, a tear falls, slow push-in","habla","the woman in red")],
"N22":[("m3",3.2,"DS","{D} pleading and pulling the arm of {S} who covers his ears with his hands, daylight through shutters","She insists, he shakes his head tired, light moves across the wall, handheld"),
("m4",3.1,"S","Close-up of {S} exhausted at night, eyes closed, rain behind the window, then opening his eyes defeated","He opens his eyes slowly and lifts his face, rain falls behind, slow push-in")],
"S15":[("m5",7.9,"S","Intimate close-up of {S} by one lamp, holding one of his seven braids in his hand and looking at it, honest tired eyes","He confesses slowly, looks at the braid, then up, very slow push-in","habla","the man with braids"),
("m2",2.6,"D","Extreme close-up of {D}'s face half in shadow, she understands the truth, one tear, lamp reflected in her eyes","Her eyes widen slightly, she stops breathing, lamp light trembles, very slow push-in")],
"D8":[("m6",4.4,"D","{D} at a half-open door at night whispering to a feathered shadow outside, one side of her face lit","She whispers coldly through the door gap, looks back over her shoulder, slow slide","habla","the woman in red"),
("m7",3,"SD","{S} deeply asleep with his head on the knees of {D}, fully dressed, his seven braids spread over her red dress, overhead shot","He breathes asleep, she strokes a braid and lifts her eyes, camera descends slowly"),
("o3",2.6,"","The big shadow of an unknown man holding a bronze razor cast on a stone wall by lamplight, the blade glinting in the foreground","The shadow grows on the wall, the razor lifts and glints, slow push-in"),
("o4",2.6,"","A single long dark braid falling in slow motion through lamplight toward a stone floor, dust particles, black background","The braid falls slowly and lands on the floor, dust rises, macro slow motion")],
"D9":[("o1",3.2,"DC","Close-up of {D} leaning down to whisper to a sleeping man with very short cropped hair, lamplight, guilty eyes","She whispers sadly and slowly, eyes wet, slow drift","habla","the woman in red")],
"S16":[("o2",2.6,"C","The strong bearded man of the reference but WITHOUT blindfold and WITHOUT shackles, eyes open, very short cropped hair, sitting up confident on a bed of cushions, lamplight, ropes around his arms","He speaks confidently, rising up, small push-in","habla","the bearded man")],
"N23":[("o5",3.6,"C","The strong bearded man of the reference WITHOUT blindfold, eyes open, very short cropped hair, arms tied with rope, straining with all his strength, shocked face, lamplight, low angle","He pulls and pulls but the ropes do not break, his face changes from confidence to fear, camera pushes in"),

("o7",3.6,"D","{D} turning her face away to the wall, clutching a bag of silver, soldiers' torchlight and shadows moving behind her","She closes her eyes and turns away, shadows struggle on the wall, slow push-in"),
("o8",3.4,"","A single oil lamp on a stone table going out, smoke rising in blue darkness, silver coins and a cut braid beside it","The flame trembles and dies, smoke curls up, slow pull back")],
"N24":[("p01",4,"C","{C} led in heavy bronze chains through the ruined gateway of Gaza between a mocking crowd at dusk, seen from the front, dusty","He walks slowly, the crowd points and laughs, chains swing, camera moves back in front"),
("p02",3.6,"","Heavy bronze prison door with bars closing in a dark stone corridor, a beam of light narrowing on the floor","The door swings shut, the light beam disappears, slow push-in"),
("p03",4.2,"C","{C} pushing the wooden beam of a huge stone mill in a dark underground prison, blue light from above, dust of flour in the air, wide high angle","He walks in circles pushing the heavy mill, the stone turns, flour dust floats, camera orbits above"),
("p04",4.3,"","Extreme close-up of a rough millstone grinding wheat, flour falling, bare feet and chains passing behind in blue light","The stone turns heavily, grain breaks, chained feet pass, low macro slide")],
"P7":[("p05",2.9,"P","{P} laughing behind the iron bars of a prison, torch in his hand, looking down, face crossed by shadows of the bars","He mocks him laughing cruelly, torch flame moves, slow push-in through the bars","habla","the prince with feathers")],
"S17":[("p07",3.2,"C","{C} sitting alone against a wet stone wall, head down then lifted toward a ray of light, blue darkness, close-up","He whispers with a broken voice, head shaking, slow push-in","habla","the blindfolded man")],
"N25":[("p08",3.2,"","A dark stone prison cell with a sunbeam from a high window moving across the wall like passing days, scratched marks, a sleeping guard","The sunbeam sweeps across the wall time-lapse style, dust glows, slow dolly"),
("p09",3.6,"C","Macro shot from behind of the short dark hair of {C} growing, rim-lit by a golden ray of light, dust particles","The golden light grows brighter over the short hair, he breathes, macro slide"),
("p10",3.6,"C","{C} slowly touching his own short hair with his chained hand and lifting his face into a ray of golden light, medium close-up","He touches his hair, stops, lifts his face with a hint of hope, slow crane up")],
"P8":[("q1",3.7,"PT","{P} with both arms raised on a platform before a giant stone idol, huge crowd below, fire bowls, low angle","He proclaims triumphantly to the crowd, arms rising, camera orbits from below","habla","the prince with feathers")],
"N26":[("q2",4,"","Exterior at night of a massive Iron Age Philistine temple, low wide building of stone and cedar beams with a flat roof packed with people holding torches, crowds entering, sea behind, aerial view. Not Greek, no marble, no pediment","Drone glides toward the temple, torches move on the flat roof, the crowd flows in"),
("q3",3.6,"T","Giant stone idol of Dagon with fire bowls and thick smoke, dancers and people raising cups in front of it, view from the ground","Fire flares, smoke rises around the idol, people raise cups, tilt up"),

("q5",3.6,"","View from below of hundreds of people leaning over the edge of a roof opening in a dark temple, laughing and pointing down, torches, night sky behind","The people lean over, laugh and point, sparks rise past them, slow rotation"),
("=p2",3.5,.3)],
"K2yt":[("q6",3.2,"","Laughing Philistine nobles with cups and feathered headdresses pointing at someone off-screen, distorted by heat haze, handheld close shots","They laugh and point at the camera, wine splashes, camera pans across the faces"),
("=p4",3.3),("q7",3.8,"C","Frontal close-up of {C} standing calm among blurred laughing people, a slight determined change in his mouth, hot light","He breathes in slowly and lifts his chin, sparks cross the frame, very slow push-in")],
"S18":[("q8",3.9,"B","{B}: close two-shot, the big blindfolded man with short hair leaning down toward the ear of the boy, noisy temple blurred behind","He speaks weakly to the boy, who listens, slow orbit","habla","the blindfolded man")],
"C1":[("q9",2.4,"BT","{B}: the boy looking up and placing the big hand of the blindfolded man on an enormous stone column, close-up on the boy","The boy speaks shyly and puts the man's hand on the stone, camera tilts","habla","the boy")],
"S19":[("r1",2.9,"C","{C} bending his face down with a tender expression, stone column beside him, torch glow, close-up","He whispers gently, urgent, and nods, small push-in","habla","the blindfolded man"),
("r2",2.8,"BT","The boy of the reference running away between the legs of the laughing crowd toward a bright doorway, looking back once, low angle","The boy runs, looks back, and disappears into the light, handheld tracking")],
"S20":[("r3",4.9,"CT","{C} standing between two enormous stone columns, arms open, a palm on each one, face lifted, ray of light from above, medium close-up","He prays with growing strength, chest rising, dust falls in the light, slow push-in","habla","the blindfolded man"),

("r5",2.4,"T","A crack racing up an enormous stone column, dust pouring, looking straight up from the base","The crack climbs quickly to the ceiling, stones and dust fall, camera shakes")],
"S21":[("r6",2.2,"CT","Low angle close-up of {C} pushing two enormous cracking columns apart with all his strength, mouth open shouting, dust and light","He shouts with all his strength and pushes, stones fall around, camera shakes","habla","the blindfolded man"),

("=p4",1.9,2.3),
("r8",2.4,"T","The two giant columns breaking and the roof beams coming down in a huge cloud of dust inside the temple, fire bowls falling, wide shot, no people visible","The columns break, the roof collapses in a wave of dust toward the camera"),
("r9",2.6,"","Exterior night view of a massive low flat-roofed stone temple collapsing inward in an enormous cloud of dust above an ancient coastal city, sea and stormy sky. Not Greek, no marble, no pediment","The building collapses, a wave of dust spreads over the city, camera pulls back"),
("s1",2.4,"","Silent shot after the collapse: dust floating in a single ray of moonlight over broken stones and a broken bronze chain, no people","Dust settles slowly in the ray of light, slow push-in to the broken chain")],
"N27":[("s2",3.4,"","Dawn over the ruins of an ancient temple, six Israelite men walking with donkeys through the dust toward the stones, wide shot","They walk slowly through drifting dust, drone moves forward"),
("s3",3.4,"","Israelite men in mourning carrying a body fully wrapped in white linen on a wooden stretcher along a mountain road at golden light, dignified, seen from behind","They walk slowly, cloths moving in the wind, camera follows"),
("s4",3.4,"","An old hillside tomb with stones at sunset, Israelite family standing with heads bowed, wheat field below, peaceful wide shot","Wind moves the wheat and robes, sun goes down, slow crane up")],
"N28":[("=m7",3.6),("=m6",2),("=o3",3.2),("=o4",3),("=b5",3),("=b7",3.2),("=p10",2.6),("s6",3,"C","{C} kneeling alone in darkness with a powerful ray of golden light falling on him from above, chains on the floor, wide shot","The light grows brighter over him, dust glows, he lifts his head, crane up")],
"N29":[("s7",3.9,"D","Symmetrical dark portrait of {D} looking at the camera, silver coins falling in front of her on the left side, right side of the frame empty and black","Silver coins fall in slow motion in front of her, she looks at the camera"),
("s8",3.6,"S","Symmetrical dark portrait of {S} looking at the camera, serious, on the right side, left side of the frame empty and black","He looks at the camera, braids moving slightly, light passes over his face"),
("s9",3.8,"","A lone tired man sitting on the edge of a cliff before dawn, seen from behind, a small light growing on the horizon, epic landscape","He slowly stands up while the sun rises, wind moves his cloak, camera rises"),


("s12",4,"","Wide sunrise over a valley of golden wheat with a path leading to the light, birds flying","Birds fly, wheat waves, drone flies forward along the path")],
"N30":[("t1",3.8,"","View from the bottom of a dark dry well looking up: a circle of bright sky with the silhouettes of ten men leaning over the edge","The men lean over and then walk away one by one, dust falls into the well, slow rotation"),
("t2",3.6,"","A beautiful coat of many colors thrown onto the sand, silver coins falling on it, desert caravan with camels behind, low close-up","The coat lands, coins fall and bounce, wind moves the fabric, camels walk behind"),
("t3",5.2,"","A powerful young Egyptian governor in white linen and a gold collar, seen from behind on a throne platform, ten bearded men in dusty robes kneeling before him in a grand Egyptian hall, sunbeams","The kneeling men bow their heads to the floor, sunbeams move, camera rises behind the governor")],
"L2yt":[("t4",6.4,"","Close-up of a young Egyptian governor with tears in his eyes, gold collar, warm light, adult man about 30, invented face","A tear falls and he almost smiles, light moves on the gold, very slow push-in")],
}
ESTILO="Photorealistic cinematic film still, wide 16:9, shot on 35mm film with natural film grain, epic biblical drama, ancient Near East around 1100 BC, realistic skin and fabrics, dramatic natural light. {0}. {1}Fictional invented faces, only adults unless a child is mentioned, modest clothing. Correct anatomy, exactly two arms and two legs per person. No wounds, no blood, no text, no letters, no modern objects."
MOV="One continuous take, no cuts, no transitions. Keep exactly the same people, faces, clothes and place as the first frame. {0}. Realistic live-action film, natural motion at normal speed, everything stays in motion from the first to the last frame, real physics. No wounds, no blood, no text."
import re,json,math
def lineas(): return json.load(open("voice/lineas.json"))
def corta(q): return re.sub(r"\s*\(.*?\)","",q)
def plan():
    """[(clave, ini, fin, desde, habla o None)] en segundos de la película"""
    R=[];ls=[l for l in lineas()];tot=634.24;W=json.load(open("voice/words_scribe.json"))["words"]
    for i,(id,a,b) in enumerate(ls):
        ps=L[id];fin=ls[i+1][1] if i+1<len(ls) else tot;ini=0 if i==0 else a;t=ini;ws=[w for w in W if w["who"]==id];hab=[p for p in ps if len(p)>5]
        dur=[p[1] for p in ps];k=(fin-ini)/sum(dur)
        for n,p in enumerate(ps):
            f=fin if n==len(ps)-1 else t+p[1]*k
            h=None
            if len(p)>5:
                r=p[7] if len(p)>7 else (0,len(ws));h=[id,ws[r[0]]["start"],ws[min(r[1],len(ws))-1]["end"]]
                if n<len(ps)-1:f=max(f,h[2]+.25) if len(ps[n+1])<6 else ws[r[1]]["start"]-.12
                if n and len(ps[n-1])>5:t=min(t,h[1])
            R.append((p[0].lstrip("="),round(t,2),round(f,2),p[2] if p[0][0]=="=" and len(p)>2 else 0,h));t=f
    return R
EXTRA={"b8":1.6,"g4":1.75}
def segundos(r):
    """segundos de clip que se piden: los que no hablan se pueden alargar hasta 12 % (cámara un poco más lenta)"""
    d=r[2]-r[1]+EXTRA.get(r[0],0);return max(4,math.ceil(d+.15 if r[4] else d/1.12))
def nuevos(): return {p[0]:p for v in L.values() for p in v if p[0][0]!="="}
if __name__=="__main__":
    R=plan();N=nuevos();print(len(N),"nuevos",len(R),"planos; hablan",sum(1 for r in R if r[4]))
    s=0
    for r in R:
        if r[0] in N:
            d=segundos(r);s+=d
        if r[2]-r[1]<1.4 or r[2]-r[1]>6 or (r[4] and r[4][2]>r[2]+.05):print("OJO",r)
    for r in R:
        if r[0] not in N and not re.match(r"p\d$|titulo",r[0]):print("SIN CLAVE",r[0])
    print("clips",s,"imágenes",len(N)*1.25,"total",s+len(N)*1.25)
