# Run from the repository root:  python3 art/isle_houses.py
# Islander houses (lore.md, "Houses"): a tileset made from Exterior with the Islanders' own building materials.
#   img/tilesets/Isle-A3.png   Ext-A3 with six slots (snow ones) recoloured:
#        roofs  A3 row 1, col 3: palm thatch (brown)    row 1, col 7: reed thatch (grey-gold)    row 1, col 8: dry palm leaf
#        walls  A3 row 2, col 3: basalt dry-stone (dark, dark joints)   row 2, col 7: tuff (soft, pale)
#               A3 row 2, col 8: pine, varnished with dragon's blood (red-brown)
#   img/tilesets/Isle-E.png    tab E:
#        0-15   a low dry-stone wall (yard walls, field walls), one tile per join (4 bits: N 1, E 2, S 4, W 8)
#        columns 0-3 of rows 2-5 (16-19, 24-27, 32-35, 40-43): the rounded ends of a hare paenga, top to bottom.
#               Paint the house in A3 as usual (palm thatch, 3 rows; basalt wall, 1 row, the kerb). Then in E:
#               left cap (col 0) just outside the house, left joint (col 1) over its first column,
#               right joint (col 2) over its last column, right cap (col 3) just outside it. The joints hide the
#               roof's square ends.
# and tileset 4 "Islander Town" (Exterior, with Isle-A3 and Isle-E). Existing maps keep their own tileset.
import json, random, re
from PIL import Image, ImageDraw

T = 'Smoking Isle/img/tilesets/'
SRC = Image.open(T + 'Ext-A3.png').convert('RGBA')

def kind_box(k): return ((k % 8) * 96, (k // 8) * 96, (k % 8) * 96 + 96, (k // 8) * 96 + 96)
def lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
def ramp(stops):
    """stops: [(luminance, (r, g, b)), ...] ascending -> a function mapping a colour by its luminance."""
    def f(c):
        L = lum(c)
        for (l0, c0), (l1, c1) in zip(stops, stops[1:]):
            if L <= l1:
                t = 0 if l1 == l0 else max(0, min(1, (L - l0) / (l1 - l0)))
                return tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
        return stops[-1][1]
    return f
def recolour(src_kind, f):
    tile = SRC.crop(kind_box(src_kind)); px = tile.load()
    for y in range(96):
        for x in range(96):
            c = px[x, y]
            if c[3]: px[x, y] = f(c) + (c[3],)
    return tile

PALM = ramp([(0, (26, 16, 10)), (70, (78, 50, 26)), (140, (128, 88, 46)), (200, (170, 128, 74)), (255, (204, 168, 112))])
REED = ramp([(0, (24, 22, 18)), (70, (76, 70, 54)), (140, (126, 116, 86)), (200, (168, 156, 116)), (255, (206, 196, 156))])
LEAF = ramp([(0, (22, 16, 8)), (60, (70, 48, 22)), (110, (120, 84, 40)), (170, (160, 118, 60)), (255, (198, 160, 96))])
BASALT = ramp([(0, (12, 11, 14)), (110, (22, 21, 26)), (150, (58, 56, 64)), (200, (88, 86, 96)), (255, (124, 122, 132))])
TUFF = ramp([(0, (40, 34, 28)), (90, (110, 98, 82)), (160, (168, 154, 128)), (220, (200, 188, 160)), (255, (222, 212, 188))])
PINE = ramp([(0, (22, 8, 8)), (60, (70, 20, 16)), (120, (118, 40, 28)), (180, (152, 66, 44)), (255, (196, 112, 80))])
SLOTS = {2: (17, PALM), 6: (17, REED), 7: (22, LEAF), 10: (8, BASALT), 14: (29, TUFF), 15: (24, PINE)}

def make_a3():
    sheet = SRC.copy()
    for k, (src, f) in SLOTS.items(): sheet.paste(recolour(src, f), kind_box(k)[:2])
    return sheet

# ---- composing A3 tiles (for the roof ends) ---------------------------------------------------------------------
core = open('Smoking Isle/js/rpg_core.js').read()
WALL_T = json.loads('[' + re.search(r'Tilemap\.WALL_AUTOTILE_TABLE = \[(.*?)\n\];', core, re.S).group(1).strip().rstrip(',') + ']')
def a3_tile(sheet, k, shape):
    bx, by = kind_box(k)[:2]; out = Image.new('RGBA', (48, 48))
    for i, (qx, qy) in enumerate(WALL_T[shape]):
        out.paste(sheet.crop((bx + qx * 24, by + qy * 24, bx + qx * 24 + 24, by + qy * 24 + 24)), ((i % 2) * 24, (i // 2) * 24))
    return out

def paenga_ends(sheet):
    """The rounded ends of a hare paenga: 3 rows of palm thatch over a basalt kerb, cut to a half-oval."""
    col = Image.new('RGBA', (96, 192))
    for x in (0, 48):
        for row, shape in enumerate((2, 0, 8)): col.paste(a3_tile(sheet, 2, shape), (x, row * 48))
        col.paste(a3_tile(sheet, 10, 10), (x, 144))
    out = {}
    for side in ('left', 'right'):
        im = Image.new('RGBA', (48, 192)); src = col.load(); dst = im.load()
        edge = [None] * 192
        for y in range(192):
            for x in range(48):
                gx = x if side == 'right' else 47 - x                  # distance out from the roof's last full column
                if y < 150: inside = (gx / 40.0) ** 2 + ((y - 84) / 84.0) ** 2 <= 1
                else: inside = (gx / 26.0) ** 2 + ((y - 168) / 24.0) ** 2 <= 1
                if inside: dst[x, y] = src[(48 + x) if side == 'right' else x, y]
        px = im.load()                                                  # a dark outline round the cut
        for y in range(192):
            for x in range(48):
                if px[x, y][3] and any(not (0 <= x + dx < 48 and 0 <= y + dy < 192) and False or
                                       (0 <= x + dx < 48 and 0 <= y + dy < 192 and px[x + dx, y + dy][3] == 0)
                                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    px[x, y] = (20, 14, 10, 255)
        out[side] = [im.crop((0, r * 48, 48, r * 48 + 48)) for r in range(4)]
    joint = col.crop((48, 0, 96, 192))
    out['joint'] = [joint.crop((0, r * 48, 48, r * 48 + 48)) for r in range(4)]
    return out

# ---- the low dry-stone wall (16 x 16 pixels, scaled 3x like Lava-E) ---------------------------------------------
N = 16
def drystone(mask):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); p = im.load()
    n, e, s, w = mask & 1, mask & 2, mask & 4, mask & 8
    region = set()
    for y in range(4, 14):
        for x in range(3, 13): region.add((x, y))                     # the post / join in the middle
    if w: region |= {(x, y) for x in range(0, 3) for y in range(4, 14)}
    if e: region |= {(x, y) for x in range(13, 16) for y in range(4, 14)}
    if n: region |= {(x, y) for x in range(3, 13) for y in range(0, 4)}
    if s: region |= {(x, y) for x in range(3, 13) for y in range(14, 16)}
    r = random.Random(mask * 31 + 7)
    shade = {}
    def stone(x, y):
        k = (x + (y // 2) * 2) // 3, y // 2
        if k not in shade: shade[k] = r.randint(-14, 14)
        return shade[k]
    for (x, y) in region:
        joint = (x + (y // 2) * 2) % 3 == 0 or y % 2 == 0
        face = y >= 10 and not (n or s) or (y >= 10 and (x < 3 or x >= 13))   # the side you see, below the top
        base = 58 if not face else 40
        v = base + stone(x, y) - (22 if joint else 0)
        v = max(14, v)
        p[x, y] = (v, v - 2, v + 4, 255)
    for (x, y) in region:                                               # outline
        if any((x + dx, y + dy) not in region and 0 <= x + dx < N and 0 <= y + dy < N for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            p[x, y] = (16, 14, 20, 255)
    for (x, y) in list(region):                                         # its shadow on the ground
        if (x, y + 1) not in region and y + 1 < N: p[x, y + 1] = (0, 0, 0, 70)
    return im

UP, BLOCK, WALK = 0x10, 0x0F, 0x00
def make_e(a3):
    sheet = Image.new('RGBA', (768, 768), (0, 0, 0, 0)); flags = {}
    def put(i, im48, flag):
        col = (i // 128) * 8 + i % 8; row = (i % 128) // 8
        sheet.paste(im48, (col * 48, row * 48)); flags[i] = flag
    for m in range(16): put(m, drystone(m).resize((48, 48), Image.NEAREST), BLOCK)
    ends = paenga_ends(a3)
    for r in range(4):
        put(16 + r * 8, ends['left'][r], BLOCK); put(17 + r * 8, ends['joint'][r], BLOCK)
        put(18 + r * 8, ends['joint'][r], BLOCK); put(19 + r * 8, ends['right'][r], BLOCK)
    return sheet, flags

if __name__ == '__main__':
    a3 = make_a3(); a3.save(T + 'Isle-A3.png')
    e, eflags = make_e(a3); e.save(T + 'Isle-E.png')
    p = 'Smoking Isle/data/Tilesets.json'; lines = open(p).read().split('\n')
    data = json.loads('\n'.join(lines)); ext = data[1]
    flags = list(ext['flags'])
    for i in range(256): flags[768 + i] = eflags.get(i, 0x10)
    ts = {"id": 4, "flags": flags, "mode": 1, "name": "Islander Town",
          "note": "Exterior with the Islanders' building materials (art/isle_houses.py): Isle-A3 (palm and reed thatch, palm leaf, basalt dry-stone, tuff, red pine) and Isle-E (low dry-stone walls, hare paenga ends).",
          "tilesetNames": ["Ext-A1", "Ext-A2", "Isle-A3", "Ext-A4", "Ext-A5", "Ext-B", "Ext-C", "Int-B", "Isle-E"]}
    for k, l in enumerate(lines):
        if l.startswith('{"id":4,'):
            assert not json.loads(l.rstrip(','))['name'] or json.loads(l.rstrip(','))['name'] == 'Islander Town'
            lines[k] = json.dumps(ts, ensure_ascii=False, separators=(',', ':')) + (',' if l.rstrip().endswith(',') else '')
    s = '\n'.join(lines); json.loads(s); open(p, 'w').write(s)
    print('Isle-A3.png, Isle-E.png, tileset 4 "Islander Town"')
