COLORS = {
    "G": (0x46, 0x46, 0x46),
    "D": (0x99, 0x00, 0x30),
    "R": (0xED, 0x1C, 0x24),
    "P": (0xFF, 0xA3, 0xB1),
    "O": (0xFF, 0x7E, 0x00),
    "Y": (0xFF, 0xC2, 0x0E),
    "W": (0xFF, 0xFF, 0xFF),
    "B": (0x66, 0x66, 0xFF),
}

LEFT = 0
TOP = 16

BERGEN = [
    "....................",
    "....................",
    "..........GGGGG.....",
    "..........GGGGGGG...",
    "........GGGGGGGGG...",
    "........GGGGGGGGGG..",
    "..GGG..GGGGGGGGGGG..",
    ".GGGGGGGGGGGGGGGGG..",
    "GGGGGGGGGGGGGGGGGG..",
    "GGGGGGGGGGGGGGGGGG..",
    "GGGGGGGGGGGGGGGGGG..",
    "GGGGGGGGGGGGGGGGG...",
    ".GGGGGGGGGGGG.......",
    "..GGGGGGGGG...B.....",
    ".............B......",
    "......B.....B.......",
    ".....B..........B...",
    "...............B....",
    ".......B......B.....",
    "..B...B.............",
    ".B...B...B..B....B..",
    "........B..B....B...",
    "...............B....",
    "....................",
    "......B.....B.......",
    "..B..B.....B........",
    ".B......B...........",
    ".......B.......B....",
    "..............B.....",
    "...B.....B...B......",
    "..B.....B...........",
    "....................",
    "....................",
    "........B....B......",
    ".......B....B.......",
    "....................",
    "....................",
    "....................",
    "....................",
    "....................",
]

PIXELS = [
    (x, y, COLORS[char])
    for y, row in enumerate(BERGEN)
    for x, char in enumerate(row)
    if char != "."
]


def draw(canvas, x=LEFT, y=TOP):
    for px, py, (r, g, b) in PIXELS:
        canvas.SetPixel(x + px, y + py, r, g, b)
