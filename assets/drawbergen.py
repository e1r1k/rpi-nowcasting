COLORS = {
    "G": (0x46, 0x46, 0x46),  # grey
    "D": (0x99, 0x00, 0x30),  # dark red
    "R": (0xED, 0x1C, 0x24),  # red
    "P": (0xFF, 0xA3, 0xB1),  # pink
    "O": (0xFF, 0x7E, 0x00),  # orange
    "Y": (0xFF, 0xC2, 0x0E),  # yellow
    "W": (0xFF, 0xFF, 0xFF),  # white
}
 
TOP = 16  
 
BERGEN = [
    "...G................",
    "..GGG...............",
    "...G................",
    "...G................",
    "..GGG...............",
    "...G................",
    "..GGG...............",
    "..GGG...............",
    ".GGGGG..............",
    "GG...GGG............",
    "G......GG...........",
    "........GGGG........",
    "...........G........",
    "...........GG.......",
    "............G.......",
    "............G.......",
    "............GG......",
    ".............GGG....",
    "...............GGG..",
    ".DD...DD.DD......GG.",
    "DDDD..RRDDDD.DDDD.G.",
    "PPOODDRRWWWW.RRYY.GG",
    "PPOORRRRWWWW.RRYY..G",
    "PPOORRRRWWWW.RRYY..G",
]
 

PIXELS = [
    (x, TOP + y, COLORS[char])
    for y, row in enumerate(BERGEN)
    for x, char in enumerate(row)
    if char != "."
]
 
 
def draw(canvas):
    for x, y, (r, g, b) in PIXELS:
        canvas.SetPixel(x, y, r, g, b)