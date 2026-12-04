# Short 15: corrida bancaria  (voz: Fernando Martínez)
NAME = "banco"
TITLE = "¿Qué pasa si TODOS sacan su dinero del banco el mismo día? 🏦😱"
OUTFILE = "Corrida_bancaria.mp4"
HOOK = ["¿Y SI TODOS VAN", "AL BANCO HOY?"]
TEASER = ("MAÑANA:", "CUÁNTO CUESTA DE VERDAD\nUNA CAJETILLA AL DÍA")
MARKS = (11, 17, 26)
SEED = 151
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["banco", "boveda", "casa", "auto", "alcancia", ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_presta": ("EL BANCO PRESTA", "LA MAYOR\nPARTE"),
    "b_corrida": ("ESO SE LLAMA", "CORRIDA\nBANCARIA"),
    "b_2023": ("MARZO 2023 · EN UN DÍA", "US$42.000\nMILLONES"),
    "b_cerro": ("AL DÍA SIGUIENTE", "CERRÓ"),
    "b_seguro": ("SEGURO DE DEPÓSITO", "PROTEGE TUS\nAHORROS", GREEN),
    "b_busca": ("BUSCA", "¿CUÁNTO\nPROTEGE EN\nTU PAÍS?", GREEN),
    "b_coment": ("COMENTA", "¿SABÍAS\nESTO?", BLUE),
}
WALL = ["b_presta.png", "b_corrida.png", "b_2023.png", "b_cerro.png", "b_seguro.png", "b_busca.png", "b_coment.png"]
STICKERS_IMG = [("s42", "US$42.000 MILLONES", (255, 140, 120, 255), "x"), ("scerro", "CERRÓ", (255, 140, 120, 255), "x")]
STICKERS = [("p17", "s42", 2.6), ("p19", "scerro", 1.6)]
STATIONS = {
    "fila": {"props": [("banco_sobrado.png", 2.0, 2.4, -1.0, False)], "face": "shocked", "hx": -0.6,
             "extra": [("fila2", "x_town0", -1.8, "shocked"), ("fila3", "x_mum", 0.6, "shocked")]},
    "poco": {"props": [("banco_feliz.png", 2.0, 2.2, -1.0, False)], "face": "happy"},
    "presta": {"props": [("casa.png", 1.6, 2.0, -1.0, False), ("auto_feliz.png", 1.0, -1.9, -0.6, False)], "face": "happy"},
    "boveda": {"props": [("boveda.png", 1.6, 1.9, -0.8, False), ("fajo_s.png", 0.3, 1.2, -0.2, False)], "face": "confused"},
    "alcanza": {"props": [("boveda.png", 1.6, 2.2, -0.8, False)], "face": "shocked", "hx": -0.4,
                "extra": [("alc2", "x_town0", -1.6, "shocked"), ("alc3", "x_nurse", 0.8, "shocked")]},
    "seguro": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "cig": {"props": [("fajo_s.png", 0.3, 1.3, -0.3, False), ("sueno/cards/calendar.png", 1.0, -1.6, -0.8, False, 0.0)], "face": "confused"},
}
SHOTS = [
    ("st", "fila", {"dist": 9.4, "dx": 0.3, "zoom": 4, "acts": [(0, "fila", {"face": "shocked", "pose": {"armL": 150, "armR": -150}, "shake": 0.4})]}),
    ("face", "fila", {"acts": [(0, "fila", {"face": "shocked"})]}),
    ("face", "fila", {"acts": [(0, "fila", {"face": "confused", "pose": {"head": 12}})]}),
    ("prop", "fila", {"dx": 2.4, "ay": 1.0, "az": -1.0, "dist": 4.2}),
    ("st", "poco", {"dist": 8.6, "dx": 0.6, "acts": [(0, "poco", {"face": "happy", "pose": {"armR": -60}, "hop": 0.1})]}),
    ("wall", "b_presta", {}),
    ("st", "presta", {"dist": 9.0, "dx": 0.1, "acts": [(0, "presta", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),
    ("=",),
    ("st", "boveda", {"dist": 8.2, "dx": 0.5, "acts": [(0, "boveda", {"face": "confused", "pose": {"head": 12}})]}),
    ("st", "poco", {"dist": 8.6, "dx": 0.6, "acts": [(0, "poco", {"face": "happy", "hop": 0.1})]}),
    ("face", "poco", {"acts": [(0, "poco", {"face": "happy"})]}),
    ("st", "alcanza", {"dist": 9.0, "dx": 0.3, "acts": [(0, "alcanza", {"face": "shocked", "shake": 0.5})]}),
    ("prop", "alcanza", {"dx": 2.2, "ay": 0.8, "az": -0.8, "dist": 3.6}),
    ("wall", "b_corrida", {}),
    ("face", "alcanza", {"acts": [(0, "alcanza", {"face": "shocked", "shake": 0.4})]}),
    ("=",),
    ("wall", "b_2023", {}),
    ("=",),
    ("wall", "b_cerro", {"zoom": 3}),
    ("=",),
    ("st", "seguro", {"acts": [(0, "seguro", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_seguro", {}),
    ("=",),
    ("wall", "b_busca", {}),
    ("wall", "b_2023", {}),
    ("wall", "b_cerro", {}),
    ("wall", "b_coment", {}),
    ("st", "cig", {"dist": 7.4, "zoom": 2, "acts": [(0, "cig", {"face": "confused", "pose": {"head": 12}}), (1.2, "cig", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "If tomorrow everyone went to the bank|to take out their money at the same time,",
    "your money wouldn't be there.",
    "Not because they steal it.",
    "Because the bank doesn't keep it.",
    "When you deposit,",
    "the bank lends most of that money to other people:",
    "for homes,",
    "cars and businesses.",
    "Only a small part stays in the vault.",
    "As long as people withdraw little by little,",
    "everything works.",
    "But if everyone shows up the same day,",
    "there isn't enough money.",
    "That's called a bank run.",
    "And look:",
    "it's not just theory.",
    "In March twenty twenty-three,",
    "customers of a U.S. bank withdrew|forty-two billion dollars in a single day.",
    "The next day,",
    "the bank closed.",
    "That's why deposit insurance exists:",
    "in many countries,",
    "the government protects your savings up to a limit|if your bank fails.",
    "Look up how much deposit insurance covers in your country.",
    "Forty-two billion dollars in a single day,",
    "and it closed.",
    "Comment if you knew this.",
    "And tomorrow:",
    "how much a pack of cigarettes a day really costs.",
]
