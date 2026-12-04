# Short 9: ¿cuándo te tocaría ganar la lotería?  (voz: Fernando Martínez)
NAME = "loteria"
TITLE = "Si compras UN boleto de lotería cada semana, ¿cuándo ganarías? 🎟️"
OUTFILE = "Loteria.mp4"
HOOK = ["¿CUÁNDO GANARÍAS", "LA LOTERÍA?"]
TEASER = ("MAÑANA:", "¿Y SI INVIERTES\nTU AGUINALDO?")
MARKS = (12, 18, 22)
SEED = 91
MINOR = True
GREEN, BLUE, ORANGE = (40, 170, 90, 255), (70, 150, 230, 255), (240, 140, 30, 255)
ICONS = ["cama", "alcancia", "maletin", ("billetes", "fajo_s.png", 4, 360, 160, 5)]
BOARDS = {
    "b_boleto": ("LOTERÍA", "6 DE 56", ORANGE),
    "b_combi": ("COMBINACIONES POSIBLES", "32\nMILLONES"),
    "b_una": ("Y GANA SOLO", "1"),
    "b_52": ("UN BOLETO POR SEMANA", "52\nAL AÑO"),
    "b_624": ("TARDARÍAS EN GANAR", "624 MIL\nAÑOS"),
    "b_rayo": ("ES MÁS FÁCIL QUE", "TE CAIGA\nUN RAYO"),
    "b_1560": ("$30 CADA SEMANA =", "$1.560\nAL AÑO"),
    "b_47": ("EN 30 AÑOS GASTAS", "$47.000"),
    "b_170": ("INVERTIDO AL 8%", "$170.000", GREEN),
    "b_ilusion": ("LA LOTERÍA ES", "UN GASTO\nCON ILUSIÓN"),
    "b_coment": ("COMENTA", "¿HAS GANADO\nALGO?", BLUE),
}
WALL = ["b_combi.png", "b_una.png", "b_52.png", "b_624.png", "b_rayo.png", "b_1560.png", "b_47.png", "b_170.png", "b_ilusion.png", "b_coment.png"]
STICKERS_IMG = [("s32", "1 EN 32 MILLONES", (255, 140, 120, 255), "x"), ("s624", "624.000 AÑOS", (255, 140, 120, 255), "x"),
                ("s47", "$47.000"), ("s170", "$170.000", (140, 240, 160, 255), "up")]
STICKERS = [("p4", "s32", 1.8), ("p9", "s624", 2.4), ("p17", "s47", 2.0), ("p19", "s170", 2.2)]
STATIONS = {
    "boleto": {"props": [("b_boleto.png", 0.9, 1.5, -0.6, "rosa")], "face": "happy"},
    "espera": {"props": [("cama.png", 1.1, 0.6, -0.8, False)], "hx": -1.0, "face": "ojeras"},
    "especie": {"props": [], "face": "confused"},
    "gasta": {"props": [("fajo_s.png", 0.3, 1.3, -0.3, False)], "face": "nervous"},
    "invierte": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "aguinaldo": {"props": [("maletin_sobrado.png", 0.8, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "boleto", {"dist": 7.6, "dx": 0.4, "zoom": 4, "acts": [(0, "boleto", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("prop", "boleto", {"dx": 1.5, "ay": 1.75, "dist": 2.6}),
    ("face", "boleto", {"acts": [(0, "boleto", {"face": "confused"})]}),
    ("wall", "b_combi", {}),
    ("wall", "b_una", {}),
    ("wall", "b_52", {}),
    ("=",),
    ("st", "espera", {"dist": 7.6, "dx": -0.4, "acts": [(0, "espera", {"face": "ojeras", "pose": {"head": 12}})]}),
    ("=",),
    ("wall", "b_624", {}),
    ("st", "especie", {"dist": 6.0, "zoom": 3, "acts": [(0, "especie", {"face": "confused", "pose": {"armL": 40, "armR": -40}})]}),
    ("=",),
    ("face", "especie", {"acts": [(0, "especie", {"face": "shocked", "shake": 0.4})]}),
    ("wall", "b_rayo", {}),
    ("st", "gasta", {"acts": [(0, "gasta", {"face": "nervous", "pose": {"armR": -70}})]}),
    ("wall", "b_1560", {}),
    ("wall", "b_47", {}),
    ("=",),
    ("st", "invierte", {"acts": [(0, "invierte", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_170", {}),
    ("wall", "b_ilusion", {}),
    ("=",),
    ("wall", "b_coment", {}),
    ("=",),
    ("st", "aguinaldo", {"dist": 7.2, "dx": 0.6, "zoom": 2, "acts": [(0, "aguinaldo", {"face": "confused", "pose": {"head": 10}}), (2.5, "aguinaldo", {"face": "happy", "hop": 0.1})]}),
]
EN = [
    "If you buy a lottery ticket every week,",
    "when would you win the jackpot?",
    "Say it's a lottery where you pick six numbers out of fifty-six.",
    "There are more than thirty-two million possible combinations.",
    "Only one wins.",
    "If you buy one ticket a week,",
    "that's fifty-two a year.",
    "So,",
    "on average,",
    "it would take you six hundred twenty-four thousand years to win.",
    "To give you an idea:",
    "six hundred thousand years ago|our species didn't even exist.",
    "And look:",
    "you're more likely to be struck by lightning|than to hit all six numbers.",
    "If each ticket costs thirty pesos,",
    "you spend fifteen hundred sixty a year.",
    "In thirty years,",
    "almost forty-seven thousand pesos.",
    "Invested at eight percent,",
    "it would be more than a hundred seventy thousand.",
    "The lottery isn't a plan.",
    "It's an expense with hope.",
    "Comment:",
    "have you ever won anything in the lottery?",
    "And tomorrow I'll tell you what happens|if you invest your Christmas bonus instead of spending it.",
]
