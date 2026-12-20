# Escenas del ep10 (Antártida). Uso: python escenas.py -> escenas.json
import json
M = "a8881787-d14c-426a-9352-952d0d8967d3"   # ficha modernos: explorador parka roja, youtuber (pelo castaño claro, barba, sudadera azul, chaqueta negra), streamer
Y = "dabd44ad-4531-4687-8fc5-70346f54026a"   # ficha 1946: almirante, aviador, científica naranja
S = "294782e3-a365-47d0-a046-9424a31db98a"   # estilo (ep09)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: Antarctica, endless ice and snow, cold blue and white tones, mysterious and slightly eerie trailer mood. "
       "Respectful tone, no blood, no injuries, no dead bodies, no monsters. Generic cartoon people, not real faces. "
       "No text, no letters, no logos, no numbers, no flags. Scene: ")
E = [
 ("A group of curious cartoon believers lean over an old parchment world map on a candle-lit table; on the map the oceans are surrounded by a white ring of ice at the edge; mysterious.", [M, S]),  #1
 ("An endless towering white ice wall rising out of a dark foggy sea, stretching to both horizons; a tiny explorer in a red parka stands at its base looking up; epic scale.", [M, S]),  #2
 ("Beyond a curtain of fog over the ice, faint silhouettes of mysterious tall towers and a hidden city glow softly, dreamlike and imagined, the explorer in the red parka seen from behind watching.", [M, S]),  #3
 ("The explorer in the red parka stands in front of a huge vertical ice wall that blocks the way, hands on the ice, looking up worried; blowing snow.", [M, S]),  #4
 ("Night on the ice, a green aurora dances in the sky, the explorer in the red parka looks at the camera with curiosity, a hand on his chin; inviting the viewer to answer.", [M, S]),  #5
 ("The explorer in the red parka walks toward the camera through a howling blizzard, lantern in hand, dramatic backlight, trailer mood.", [M, S]),  #6
 ("A small expedition ship sails toward a gigantic white ice cliff that towers over it, chunks of ice floating in dark water, the crew on deck look up amazed.", [M, S]),  #7
 ("Aerial wide view of a flat white ice cliff wall stretching endlessly to the horizon along the dark ocean, tiny ship for scale, golden low sun.", [S]),  #8
 ("A friendly cartoon inspector in a blue parka raises his hand politely to stop the explorer in the red parka at a small checkpoint hut by the ice, a clipboard in his other hand.", [M, S]),  #9
 ("1959: a long conference table in an elegant hall, twelve generic cartoon diplomats in suits sign a big document together, warm lamp light, serious and historic; no flags.", [S]),  #10
 ("Soldiers in cold-weather coats leave their rifles in a wooden crate at the edge of the ice while cartoon scientists with backpacks arrive smiling; peaceful.", [S]),  #11
 ("Inside a cozy research base, an inspector with a clipboard checks papers and stamps a permit for the explorer in the red parka; scientific equipment around.", [M, S]),  #12
 ("Cartoon diplomats gather around a big globe and stare at the white bottom of it with puzzled suspicious faces, one scratches his head, dim dramatic light.", [S]),  #13
 ("Dark silhouettes of a mysterious navy fleet emerge slowly from thick fog among icebergs, searchlights cutting through the mist; ominous.", [Y, S]),  #14
 ("1946: a large navy fleet of grey ships and an icebreaker push through floating ice, propeller airplanes on a carrier deck, many sailors on deck; no insignia, no flags.", [Y, S]),  #15
 ("Hundreds of cartoon sailors and aviators in 1940s cold-weather gear set up tents and unload crates on the ice next to propeller planes on skis.", [Y, S]),  #16
 ("Propeller airplanes on skis take off from the white ice into a pale sky, snow blowing behind, the aviator in leather cap waving from a cockpit.", [Y, S]),  #17
 ("The grey fleet sails away from the Antarctic coast in a hurry, smoke from the chimneys, the ice wall behind them getting smaller; mysterious.", [Y, S]),  #18
 ("Close-up of the white-haired admiral in a 1940s navy coat holding binoculars, staring into the fog with an intense mysterious expression; no insignia.", [Y, S]),  #19
 ("The white-haired admiral looks out of a 1940s airplane window at an endless white mist with faint strange shapes of mountains far away; mysterious glow.", [Y, S]),  #20
 ("The big-smiling youtuber with short light-brown hair, short beard, blue hoodie and black polar jacket and his cartoon team set up tents on the Antarctic ice, cameras on tripods; adventurous. No brand logos.", [M, S]),  #21
 ("A cartoon streamer with curly dark hair, red headphones and grey hoodie laughs into a podcast microphone in a dark studio with colorful lights.", [M, S]),  #22
 ("At a podcast table, the youtuber with light-brown hair, short beard and blue hoodie sits hesitant, looking away and rubbing his neck, the streamer leans toward him; tense.", [M, S]),  #23
 ("The youtuber with light-brown hair, short beard, blue hoodie and black polar jacket stands alone on the ice at dusk, staring toward a misty horizon with a serious mysterious face.", [M, S]),  #24
 ("Golden sunlight breaks through the clouds over the Antarctic ice, the fog clears, a bright hopeful reveal, the explorer in the red parka lifts his goggles.", [M, S]),  #25
 ("1929: a vintage three-engine propeller airplane flies over a vast white plateau of ice under a bright blue sky, the admiral visible in the window.", [Y, S]),  #26
 ("A modern research station on stilts at the South Pole under a green aurora, cartoon scientists in orange suits walk between buildings with lights on.", [Y, S]),  #27
 ("View from space: planet Earth with Antarctica as a white continent at the bottom completely surrounded by blue ocean; clear and simple.", [S]),  #28
 ("The explorer in the red parka on a small boat sails away from the ice coast into the open dark-blue ocean, sunrise ahead.", [M, S]),  #29
 ("Winter arrives: dark sky, sea ice freezing and closing in around the grey 1940s ships, sailors hurry, snowstorm; dramatic.", [Y, S]),  #30
 ("The youtuber with light-brown hair and black polar jacket and his team walk in a line tied together with a safety rope across the ice near a crack.", [M, S]),  #31
 ("Looking down into a very deep narrow blue ice crevasse that disappears into darkness, the team peering over the edge holding the rope; vertigo.", [M, S]),  #32
 ("The explorer in the red parka kneels on the ice with an ear to the surface, a thin crack glows faintly blue beneath him, his eyes wide; eerie silence.", [M, S]),  #33
 ("Cross-section cutaway: a tiny explorer on top of a gigantic thick layer of blue ice, and far below at the bottom a huge dark hidden lake glows faintly; scale and mystery.", [M, S]),  #34
 ("A vast dark underground lake beneath an ice ceiling, black still water glowing faintly blue, total darkness around, ancient and eerie.", [S]),  #35
 ("A dark hole in the ice with a faint blue glow deep below, snow falling into it, ominous teaser.", [S]),  #36
 ("At night a drilling rig with lights stands on the ice, scientists in orange suits operate it, a long ice core comes out; steam and cold.", [Y, S]),  #37
 ("The scientist woman in an orange suit with glasses looks through a microscope in a lab, faint glowing tiny microbes on the screen, amazed face; no text.", [Y, S]),  #38
 ("Aerial view of the Antarctic ice sheet with dozens of hidden lakes glowing faintly blue beneath the transparent-looking ice, like a map of secrets.", [S]),  #39
 ("The explorer in the red parka stands at a fork in the snow: one path leads to a giant ice wall in fog, the other to a dark hole glowing below; choice.", [M, S]),  #40
 ("The explorer in the red parka sits by a warm glowing tent at night under the aurora, smiling and waving at the camera, friendly ending.", [M, S]),  #41
]
out = [{"index": i + 1, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16", "use_case": "film_story",
        "medias": [{"value": m, "role": "image_references"} for m in refs], "prompt": PRE + p}} for i, (p, refs) in enumerate(E)]
json.dump(out, open("escenas.json", "w"), ensure_ascii=False, indent=0)
print(len(out))
