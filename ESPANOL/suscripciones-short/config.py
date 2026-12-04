# Short 12: suscripciones olvidadas  (voz: Fernando Martínez)
NAME = "suscripciones"
TITLE = "Tus suscripciones de $200 te cuestan $120,000 📺💸"
OUTFILE = "Suscripciones.mp4"
HOOK = ["¿CUÁNTO PAGAS EN", "SUSCRIPCIONES?"]
TEASER = ("MAÑANA:", "EL TRUCO PARA SABER CUÁNDO\nSE DUPLICA TU DINERO")
MARKS = (6, 20, 27)
SEED = 121
MINOR = False
GREEN, BLUE = (40, 170, 90, 255), (70, 150, 230, 255)
ICONS = [("telefono", "SUSCRIP-\nCIONES", "$200"), "tarjeta", "alcancia", ("billetes", "fajo.png", 12, 600, 280, 3)]
BOARDS = {
    "b_lista": ("MÚSICA · PELÍCULAS", "EJERCICIO\nNUBE\nPRUEBA GRATIS"),
    "b_mes": ("5 × $200 =", "$1.000\nAL MES"),
    "b_ano": ("AL AÑO", "$12.000"),
    "b_10": ("EN 10 AÑOS", "$120.000"),
    "b_inv": ("INVERTIDOS AL 8%", "$183.000", GREEN),
    "b_truco": ("EL TRUCO", "CANCELA LO\nQUE NO USASTE\nEN 30 DÍAS", GREEN),
    "b_coment": ("COMENTA", "¿CUÁNTAS\nPAGAS TÚ?", BLUE),
}
CHARTS = {"chart_sus": ([120, 183], ["GASTADO", "INVERTIDO"], GREEN, "MILES DE PESOS")}
WALL = ["b_lista.png", "b_mes.png", "b_ano.png", "b_10.png", "b_inv.png", "b_truco.png", "chart_sus.png", "b_coment.png"]
STICKERS_IMG = [("s200", "$200"), ("s1000", "$1.000 / MES", (255, 140, 120, 255), "x"), ("s120", "$120.000", (255, 140, 120, 255), "x"),
                ("s183", "$183.000", (140, 240, 160, 255), "up")]
STICKERS = [("p0", "s200", 1.6), ("p6", "s1000", 2.0), ("p17", "s120", 2.0), ("p20", "s183", 2.0)]
STATIONS = {
    "cel": {"props": [("telefono_sobrado.png", 1.0, 1.5, -0.6, "rosa")], "face": "happy"},
    "lista": {"props": [("telefono_sobrado.png", 2.4, 0.0, -1.2, False)], "who": None},
    "tarjeta": {"props": [("tarjeta_sobrado.png", 0.7, 1.5, -0.6, "azul")], "face": "confused"},
    "duele": {"props": [("tarjeta_feliz.png", 0.7, 1.5, -0.6, "rosa")], "face": "happy"},
    "ahorra": {"props": [("alcancia_feliz.png", 0.8, 1.5, -0.6, "azul")], "face": "happy"},
    "manana": {"props": [("fajo.png", 0.5, 1.5, -0.6, "rosa")], "face": "confused"},
}
SHOTS = [
    ("st", "cel", {"dist": 7.6, "dx": 0.4, "zoom": 4, "acts": [(0, "cel", {"face": "happy", "pose": {"armR": -60}, "hop": 0.12})]}),
    ("st", "lista", {"dist": 6.4, "ay": 1.3, "zoom": 5}),
    ("=",),
    ("=",),
    ("=",),
    ("wall", "b_lista", {}),
    ("wall", "b_mes", {"zoom": 3}),
    ("wall", "b_ano", {}),
    ("=",),
    ("st", "tarjeta", {"acts": [(0, "tarjeta", {"face": "confused", "pose": {"head": 12}})]}),
    ("prop", "tarjeta", {"dx": 1.5, "ay": 1.75, "dist": 2.4}),
    ("face", "tarjeta", {"acts": [(0, "tarjeta", {"face": "happy"})]}),
    ("=",),
    ("st", "duele", {"acts": [(0, "duele", {"face": "happy", "pose": {"armL": 150, "armR": -150}, "hop": 0.12})]}),
    ("face", "duele", {"acts": [(0, "duele", {"face": "shocked", "shake": 0.4})]}),
    ("prop", "cel", {"dx": 1.5, "ay": 1.9, "dist": 2.8}),
    ("wall", "b_10", {}),
    ("=",),
    ("st", "ahorra", {"acts": [(0, "ahorra", {"face": "happy", "pose": {"armR": -70}, "hop": 0.1})]}),
    ("wall", "b_inv", {}),
    ("=",),
    ("face", "ahorra", {"acts": [(0, "ahorra", {"face": "happy"})]}),
    ("wall", "b_truco", {}),
    ("=",),
    ("=",),
    ("wall", "chart_sus", {}),
    ("=",),
    ("wall", "b_coment", {}),
    ("st", "manana", {"dist": 7.2, "zoom": 2, "acts": [(0, "manana", {"face": "confused", "pose": {"head": 12}}), (1.5, "manana", {"face": "shocked", "hop": 0.1})]}),
    ("=",),
]
EN = [
    "You have five two-hundred-peso subscriptions|and think it's nothing.",
    "Music,",
    "movies,",
    "a workout app you opened twice,",
    "cloud storage,",
    "and that free trial that turned into a paid plan.",
    "Five times two hundred is a thousand pesos a month.",
    "A year,",
    "twelve thousand.",
    "And since they charge themselves,",
    "you never see them go.",
    "You don't take out your wallet.",
    "There's no receipt.",
    "Nothing hurts.",
    "And look:",
    "many people pay for at least one they no longer use.",
    "In ten years,",
    "those five subscriptions add up to|a hundred twenty thousand pesos.",
    "Now imagine you invest that thousand pesos a month|at eight percent a year.",
    "In ten years you wouldn't have a hundred twenty thousand.",
    "You'd have almost a hundred eighty-three thousand.",
    "The trick is easy:",
    "open your bank statement,",
    "find everything that charges itself every month,",
    "and cancel what you haven't used in thirty days.",
    "A hundred twenty thousand pesos in ten years,",
    "and almost a hundred eighty-three thousand if you invested it.",
    "Comment how many subscriptions you pay for.",
    "And tomorrow:",
    "the one-division trick to know|when your money doubles.",
]
