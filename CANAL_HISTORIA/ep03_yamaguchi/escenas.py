# Prompts de las 32 escenas del ep03 (imagen 9:16 gpt_image_2_6 con fichas de referencia)
import json
Y="050d95e0-5609-4f53-9340-016da4a29ab4"; F="49e663b4-b4e1-4029-b992-b0d9df09593a"; V="5e9ec02b-daf9-480b-b843-df4dcf96ef44"; S="e614263c-c99a-45e3-805b-49835a813eec"
P="Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, atmospheric haze and rich colors. Respectful historical tone, no blood, no wounds, no corpses. No text, no letters, no logos. Scene: "
E=[
 (1,[Y,S],"Yamaguchi (white shirt, round glasses) seen from behind and slightly to the side, standing on a quiet 1940s Japanese street at dawn, looking toward a gigantic white flash glowing on the far horizon that lights up his silhouette; dramatic rim light."),
 (2,[S],"An old 1940s Japanese steam train racing through the night across countryside, smoke trailing, heading toward a faint eerie white glow on the far horizon; moody blue night, cinematic wide shot."),
 (3,[S],"Hiroshima 1945, summer morning: a lively street with traditional wooden houses, tiled roofs, an old streetcar (tram), bicycles, paper lanterns, chibi townspeople walking, clear blue sky; peaceful and warm."),
 (4,[Y,S],"Inside a small traditional Japanese boarding-house room with tatami and paper sliding doors, Yamaguchi happily closing a small brown suitcase, morning sunlight through the shoji."),
 (5,[Y,F,S],"Close-up on a low wooden table: a small framed black-and-white photo of his wife Hisako holding their baby, Yamaguchi's hand touching the frame, Yamaguchi smiling softly in the background, warm light."),
 (6,[Y,S],"Yamaguchi walking along a sunny road toward a shipyard with big cranes in the distance, carrying his briefcase, wiping sweat from his forehead with a handkerchief, hot summer haze, cicadas mood."),
 (7,[Y,S],"Low angle: Yamaguchi stops on the road and looks up, shading his eyes with his hand; high in the clear blue sky a tiny silver airplane glints in the sun."),
 (8,[S],"Clear blue summer sky over Hiroshima rooftops, two small white parachutes slowly drifting down, ominous calm, cinematic."),
 (9,[S],"Close-up of an old round street clock on a pole in 1945 Japan showing 8:15, blue sky behind, sharp focus, tension."),
 (10,[Y,S],"An immense pure white flash of light floods the whole frame, the street and houses barely visible as pale outlines, Yamaguchi's tiny dark silhouette shielding his eyes with his arm; overwhelming bright light, no fire, no injuries."),
 (11,[Y,S],"A powerful gust of wind and dust blows across a street, leaves and papers flying, Yamaguchi's cartoon figure lifted off his feet and tumbling in the air, eyes squeezed shut; dramatic motion, no injuries visible."),
 (12,[V,S],"Yamaguchi sitting dazed on dusty ground among scattered roof tiles, glasses crooked, white shirt dirty and scorched on the left sleeve, hands over his ears; the sky behind is orange-brown with dust; no blood."),
 (13,[S],"Epic wide shot: a gigantic mushroom-shaped cloud rising over a distant city, seen from far away across a river; the cloud is huge, billowing and lit orange and white; sad, solemn atmosphere; no people visible."),
 (14,[V,F,S],"Inside a dim underground air-raid shelter at night, a single oil lamp, chibi people sitting quietly against earthen walls; Yamaguchi with his head bandaged sits among them looking down; quiet and sad mood, no blood."),
 (15,[V,S],"Gray dawn; Yamaguchi with bandaged head and arm stands on a hill looking toward the horizon with a determined face, holding his briefcase; dusty orange haze."),
 (16,[V,S],"Yamaguchi with bandages carefully crossing a broken wooden bridge over a river at dawn, balancing on fallen beams, gray smoke in the distant sky; tense but hopeful."),
 (17,[V,S],"Inside a crowded old 1940s train carriage at night, wooden seats, dim lamps, many chibi passengers with clean white bandages sitting quietly, Yamaguchi by the window looking out at the dark; melancholic."),
 (18,[S],"An old 1940s Japanese train station platform at night, the steam train arriving with smoke and warm lamp light, a wooden station sign with blank board (no text), hills and harbor lights of Nagasaki behind."),
 (19,[V,F,S],"At the doorway of a traditional Japanese house at night, Yamaguchi wrapped in bandages like a chibi mummy, only his round glasses visible; his wife Hisako covers her mouth in shock, holding their baby; warm lamp light inside."),
 (20,[V,S],"Morning, August 9: Yamaguchi with bandaged head walks determinedly along a street toward a large brick company office building by the harbor in Nagasaki, shipyard cranes behind, blue sky."),
 (21,[F,S],"Interior of a 1940s Japanese company office: wooden desks, papers, a big window with harbor view, a wall clock; the stocky BOSS with gray hair and thick mustache in a dark suit sits behind a large desk, arms crossed."),
 (22,[V,F,S],"In the office, bandaged Yamaguchi stands in front of the boss's desk explaining with big hand gestures (drawing an airplane and an explosion in the air), the boss listens with a raised eyebrow."),
 (23,[V,F,S],"In the office, the mustached boss laughs loudly, slapping his own forehead, pointing at bandaged Yamaguchi as if he were crazy; Yamaguchi looks serious."),
 (24,[V,F,S],"In the office, the big window suddenly fills with blinding white light; both the boss and bandaged Yamaguchi turn toward it with wide shocked eyes; a wall clock shows 11:02; papers start to lift."),
 (25,[V,F,S],"Inside the office a violent gust: papers and documents flying everywhere, a loose white bandage strip unwinding in the air, Yamaguchi diving flat onto the wooden floor covering his head; dramatic motion, no injuries."),
 (26,[V,S],"Yamaguchi with torn loose bandages stands up slowly among dust and fallen papers outside the damaged office; a huge red sun glows through the brown haze behind him."),
 (27,[V,S],"Yamaguchi running down a ruined street of collapsed wooden houses and smoke (no bodies), calling out with his hands around his mouth, searching desperately."),
 (28,[V,F,S],"At the mouth of a hillside tunnel shelter, his wife Hisako and their baby step out into the light; Yamaguchi runs to them and the three hug tightly, tears of joy; emotional, warm sunbeam."),
 (29,[V,F,S],"A simple traditional room, Yamaguchi lies on a futon with a fever, pale and sweating, a few strands of hair on the pillow; Hisako kneels beside him placing a wet cloth on his forehead; soft sad light."),
 (30,[V,S],"Elderly Yamaguchi (white hair, round glasses, beige cardigan) in 2009, smiling gently and holding up an official Japanese certificate with a round red seal (no readable text), in a cozy modern living room with warm light."),
 (31,[V,S],"Elderly Yamaguchi with his cane speaking at a wooden podium in a large international hall, audience silhouettes, a white dove flying above in a beam of light; hopeful and dignified."),
 (32,[S],"Teaser: night at Alcatraz island prison in San Francisco Bay, fog, searchlight beams, a small homemade raft made of raincoats floating on dark choppy water toward the city lights; mysterious and tense; no people visible."),
]
reqs=[{"index":i,"params":{"model":"gpt_image_2_6","quality":"high","resolution":"1k","aspect_ratio":"9:16","use_case":"film_story","medias":[{"value":r,"role":"image_references"} for r in refs],"prompt":P+t}} for i,refs,t in E]
json.dump(reqs,open("escenas.json","w"),ensure_ascii=False,indent=1)
print(len(reqs))
