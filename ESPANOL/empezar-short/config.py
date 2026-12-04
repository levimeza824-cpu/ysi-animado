# Short 8: ¿empezar a los 25 o a los 35?  (voz: Fernando Martínez)
NAME = "empezar"
TITLE = "Dos amigos ahorran lo mismo… uno termina con 4 MILLONES más ⏳"
OUTFILE = "Empezar_25_o_35.mp4"
HOOK = ["MISMO AHORRO,", "4 MILLONES DE DIFERENCIA"]
TEASER = ("MAÑANA:", "¿CUÁNTOS AÑOS TARDAS\nEN GANAR LA LOTERÍA?")
MARKS = (14, 18, 24)
SEED = 81
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = ["cama", "alcancia", "maletin", ("billetes", "fajo.png", 12, 600, 280, 3), ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_2000": ("LOS DOS AHORRAN CADA MES", "$2.000"),
    "b_10a": ("UNO EMPIEZA", "10 AÑOS\nANTES"),
    "b_8": ("LOS DOS INVIERTEN AL", "8% AL AÑO", GREEN),
    "b_240": ("ANA PONE DE MÁS", "$240.000"),
    "b_beto": ("BETO A LOS 65", "$3\nMILLONES"),
    "b_4m": ("10 AÑOS DE DIFERENCIA =", "$4\nMILLONES", GREEN),
    "b_etiqueta": ("ETIQUETA A TU AMIGO", "EL QUE\nEMPIEZA\nEL LUNES", BLUE),
}
CHARTS = {"chart_ana": ([2.98, 6.98], ["BETO (35)", "ANA (25)"], GREEN, "MILLONES A LOS 65")}
WALL = ["b_2000.png", "b_10a.png", "b_8.png", "b_240.png", "b_beto.png", "b_4m.png", "chart_ana.png", "b_etiqueta.png"]
STICKERS_IMG = [("s25", "ANA: 25 AÑOS"), ("s35", "BETO: 35 AÑOS"), ("s3m", "$3 MILLONES"), ("s7m", "$7 MILLONES", (140, 240, 160, 255), "up")]
STICKERS = [("p3", "s25", 1.8), ("p6", "s35", 1.6), ("p15", "s3m", 2.0), ("p16", "s7m", 2.4)]
STATIONS = {
    "dos": {"props": [("fajo.png", 0.45, 0.0, -0.4, False)], "hx": 1.2, "face": "happy", "flip": True, "extra": [("dos_ana", "x_mum", -1.2, "happy")]},
    "ana": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "rosa")], "who": "x_mum", "face": "happy"},
    "beto": {"props": [("cama.png", 1.1, 0.6, -0.8, False)], "hx": -1.0, "face": "happy"},
    "beto65": {"props": [("fajo_s.png", 0.3, 1.3, -0.3, False)], "face": "shocked"},
    "ana65": {"props": [("maletin_feliz.png", 0.8, 1.5, -0.6, "azul")], "who": "x_mum", "face": "happy"},
    "loteria": {"props": [("alcancia_susto.png", 0.8, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "dos", {"dist": 8.6, "dx": 0.0, "zoom": 3, "acts": [(0, "dos", {"face": "happy", "hop": 0.1}), (0.3, "dos_ana", {"face": "happy", "hop": 0.1})]}),
    ("wall", "b_2000", {}),
    ("wall", "b_10a", {}),
    ("st", "ana", {"dist": 7.4, "dx": 0.4, "acts": [(0, "ana", {"face": "happy", "hop": 0.12})]}),
    ("st", "beto", {"dist": 7.6, "dx": -0.4, "acts": [(0, "beto", {"face": "happy", "pose": {"armL": 150, "armR": -150}})]}),
    ("=",),
    ("=",),
    ("wall", "b_8", {}),
    ("=",),
    ("face", "beto", {"acts": [(0, "beto", {"face": "confused"})]}),
    ("prop", "ana", {"dx": 1.5, "ay": 1.6, "dist": 2.6}),
    ("=",),
    ("wall", "b_240", {}),
    ("=",),
    ("st", "beto65", {"acts": [(0, "beto65", {"face": "neutral", "pose": {"armR": -60}})]}),
    ("wall", "b_beto", {}),
    ("st", "ana65", {"dist": 7.4, "dx": 0.4, "acts": [(0, "ana65", {"face": "happy", "hop": 0.15}), (0.8, "ana65", {"hop": 0.15})]}),
    ("face", "ana65", {"acts": [(0, "ana65", {"face": "shocked"})]}),
    ("wall", "b_4m", {}),
    ("face", "beto65", {"acts": [(0, "beto65", {"face": "shocked", "shake": 0.5})]}),
    ("wall", "chart_ana", {}),
    ("=",),
    ("st", "dos", {"dist": 8.6, "dx": 0.0, "zoom": 3, "acts": [(0, "dos", {"face": "shocked", "shake": 0.4}), (0, "dos_ana", {"face": "happy", "hop": 0.12})]}),
    ("=",),
    ("wall", "b_etiqueta", {}),
    ("st", "loteria", {"dist": 7.2, "dx": 0.6, "zoom": 2, "acts": [(0, "loteria", {"face": "confused", "pose": {"head": 10}}), (2.5, "loteria", {"face": "shocked", "hop": 0.1})]}),
]
EN = [
    "Two friends save the same every month:",
    "two thousand pesos.",
    "The only difference is one starts ten years earlier.",
    "Ana starts at twenty-five.",
    "Beto says:",
    "I'm still young,",
    "I'll start at thirty-five.",
    "Both invest at eight percent a year,",
    "until sixty-five.",
    "Beto puts money in for thirty years.",
    "Ana,",
    "for forty.",
    "It looks like Ana puts in just a bit more:",
    "two hundred forty thousand pesos more.",
    "But at sixty-five,",
    "Beto has almost three million.",
    "And Ana has almost seven million.",
    "And look:",
    "those ten years are worth four million pesos.",
    "More than Beto saved in his whole life.",
    "The first years work the hardest,",
    "because they have more time to grow.",
    "Seven million versus three million,",
    "just for waiting ten years.",
    "Tag that friend who always says he'll start on Monday.",
    "And tomorrow I'll tell you how many years it would take|to win the lottery buying one ticket a week.",
]
