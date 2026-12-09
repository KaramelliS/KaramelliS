"""A pixel-art landscape for the header: a clear day, snow on the far
mountains, a pine forest, a couple of leafy trees, a pond and a meadow.

Everything is painted onto a 150 x 50 grid and written out as horizontal runs,
so the picture costs a few hundred rects rather than 7,500. Randomness is
seeded: the figure has to be byte-identical between runs or the refresh
workflow would commit forever.
"""

import math
import random

COLS, ROWS, P = 150, 50, 8          # 1200 x 400 at 8 px a pixel

C = dict(
    sky=["#78b0de", "#86b9e2", "#95c3e7", "#a5cdeb", "#b6d7ef", "#c7e1f2", "#d9ebf4"],
    cloud="#ffffff", cloud_s="#dce9f4",
    mtn="#a3bdd2", mtn_s="#8eaac2", snow="#f4f8fb",
    hill_far="#98c48d", hill_far_s="#8ab97f",
    pine_back="#5a8f66", pine_back_hi="#6a9e73",
    hill_mid="#75ad63",
    pine="#2f6a3a", pine_hi="#46894c", pine_sh="#245530",
    leaf="#4f9a3f", leaf_hi="#76bb56", leaf_sh="#3b7c33",
    trunk="#6b4a2f", trunk_sh="#523822",
    meadow="#5b9b4c", meadow2="#67a856", meadow_d="#4d8b41",
    water="#6aa7d6", water_hi="#d4e8f5", water_d="#5a96c6",
    flower=["#ffffff", "#f6d55c"],
)

# Colours for the words laid over the sky: the same in both themes, because
# the picture is the same in both themes.
TEXT = dict(name="#1d3b25", sub="#2f4d37", body="#15301c", meta="#3d5a45")

# 5 x 7 pixel letters for the name.
FONT = {
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
}


class Canvas:
    def __init__(self):
        self.g = [[None] * COLS for _ in range(ROWS)]

    def put(self, c, r, colour):
        c, r = int(c), int(r)
        if colour and 0 <= c < COLS and 0 <= r < ROWS:
            self.g[r][c] = colour

    def runs(self):
        out = []
        for r, row in enumerate(self.g):
            c = 0
            while c < COLS:
                col = row[c]
                start = c
                while c < COLS and row[c] == col:
                    c += 1
                if col:
                    out.append('<rect x="%d" y="%d" width="%d" height="1" fill="%s"/>'
                               % (start, r, c - start, col))
        return out


def sky_rows():
    """Flat bands, dithered only across each seam, as whole-row rects with
    2 x 2 pattern fills."""
    sky = C["sky"]
    seams = [round(k * ROWS / len(sky)) for k in range(1, len(sky))]
    pats, rows = [], []
    for r in range(ROWS):
        fill = sky[sum(1 for b in seams if b <= r)]
        for j, b in enumerate(seams):
            if r in (b - 1, b, b + 1):
                lo, hi = sky[j], sky[j + 1]
                mode = r - b + 1
                pid = "sk%d_%d" % (j, mode)
                if mode == 0:
                    base, cells = lo, [(0, 0, hi)]
                elif mode == 1:
                    base, cells = lo, [(0, 0, hi), (1, 1, hi)]
                else:
                    base, cells = hi, [(1, 0, lo)]
                pats.append('<pattern id="%s" width="2" height="2" patternUnits="userSpaceOnUse">'
                            '<rect width="2" height="2" fill="%s"/>%s</pattern>'
                            % (pid, base, "".join('<rect x="%d" y="%d" width="1" height="1" '
                                                  'fill="%s"/>' % c for c in cells)))
                fill = "url(#%s)" % pid
        rows.append('<rect x="0" y="%d" width="%d" height="1" fill="%s"/>' % (r, COLS, fill))
    return "<defs>%s</defs>%s" % ("".join(pats), "".join(rows))


def cloud(cv, c0, r0, w):
    """A flat-bottomed cumulus: three stacked rows of bumps, shaded underneath."""
    for c in range(c0, c0 + w):
        cv.put(c, r0 + 2, C["cloud_s"])
    for c in range(c0 + 1, c0 + w - 1):
        cv.put(c, r0 + 1, C["cloud"])
    a, b = c0 + w // 4, c0 + w // 4 + max(3, w // 3)
    for c in range(a, b):
        cv.put(c, r0, C["cloud"])
    for c in range(a + 1, b - 1):
        cv.put(c, r0 - 1, C["cloud"])
    for c in range(b, min(c0 + w - 2, b + max(2, w // 4))):
        cv.put(c, r0, C["cloud"])


def pine(cv, cx, base, h, body, hi, sh=None, trunk=True):
    """A tiered pine, lit from the left."""
    for i in range(h):
        r = base - 2 - i
        left = h - i
        half = int(left * 0.36) + (1 if i % 4 < 2 else 0)
        if i == h - 1:
            half = 0
        for c in range(cx - half, cx + half + 1):
            cv.put(c, r, body)
        if half:
            cv.put(cx - half, r, hi)
            if sh and half > 1:
                cv.put(cx + half, r, sh)
                cv.put(cx + half - 1, r, sh)
    if trunk:
        cv.put(cx, base - 1, C["trunk"])
        cv.put(cx, base, C["trunk"])


def leafy(cv, cx, base, rad, rnd):
    """A round deciduous tree: a bumpy canopy, light on the upper left,
    shade on the lower right, a two-pixel trunk."""
    top_c = base - 3 - rad
    for r in range(base - 3, base + 1):
        cv.put(cx, r, C["trunk"])
        cv.put(cx + 1, r, C["trunk_sh"])
    for r in range(int(top_c - rad) - 1, int(top_c + rad) + 2):
        for c in range(int(cx - rad) - 1, int(cx + rad) + 3):
            dx, dy = c - cx - 0.5, r - top_c
            edge = rad + 0.6 * math.sin(math.atan2(dy, dx) * 5)
            if dx * dx + dy * dy <= edge * edge:
                d = (dx + dy) / rad
                col = C["leaf_hi"] if d < -0.55 else (C["leaf_sh"] if d > 0.45 else C["leaf"])
                cv.put(c, r, col)
    for _ in range(int(rad * 1.5)):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0, rad * 0.8)
        c, r = cx + rr * math.cos(a), top_c + rr * math.sin(a)
        if (c - cx) + (r - top_c) < 0:
            cv.put(c, r, C["leaf_hi"])


def scene():
    rnd = random.Random(2026)
    cv = Canvas()

    # --- clouds, kept clear of the words on the left
    cloud(cv, 64, 3, 14)
    cloud(cv, 96, 8, 20)
    cloud(cv, 132, 4, 12)
    cloud(cv, 18, 2, 10)

    # --- far mountains, rising on the right, snow on the tall ones
    peaks = [(74, 9), (96, 20), (119, 27), (141, 18)]
    for c in range(COLS):
        best, pc, ph = -1, None, 0
        for x, h in peaks:
            v = h - abs(c - x) * 0.95
            if v > best:
                best, pc, ph = v, x, h
        if best <= 0:
            continue
        top = int(round(42 - best))
        for r in range(top, ROWS):
            depth = r - top
            if ph > 15 and depth < (ph - 15) * 0.55 + (1 if c % 3 == 0 else 0):
                col = C["snow"]
            else:
                col = C["mtn_s"] if c > pc else C["mtn"]
            cv.put(c, r, col)

    # --- far hill with a line of distant pines on its right half
    for c in range(COLS):
        top = 40.5 + 1.5 * math.sin(c / 8.0) - 2.5 * max(0, (c - 85) / 65)
        t = int(round(top))
        for r in range(t, ROWS):
            cv.put(c, r, C["hill_far"] if (r + c // 5) % 7 else C["hill_far_s"])
    for cx in range(92, 150, 4):
        top = 40.5 + 1.5 * math.sin(cx / 8.0) - 2.5 * max(0, (cx - 85) / 65)
        pine(cv, cx + rnd.randint(-1, 1), int(round(top)) + 1, rnd.randint(7, 12),
             C["pine_back"], C["pine_back_hi"], trunk=False)

    # --- nearer hill
    for c in range(COLS):
        top = int(round(43.2 + 1.0 * math.sin(c / 6.0 + 2)))
        for r in range(top, ROWS):
            cv.put(c, r, C["hill_mid"])

    # --- the forest, back to front
    leafy(cv, 84, 46, 4.5, rnd)
    leafy(cv, 93, 47, 5.5, rnd)
    for cx, h in ((103, 17), (111, 24), (119, 15), (128, 22), (137, 27), (146, 19)):
        pine(cv, cx, 46 + (cx % 2), h, C["pine"], C["pine_hi"], C["pine_sh"])
    leafy(cv, 124, 48, 3.5, rnd)

    # --- meadow
    for r in range(45, ROWS):
        for c in range(COLS):
            col = C["meadow"]
            if r == 45:
                col = C["meadow2"]
            elif (c * 7 + r * 3) % 11 == 0:
                col = C["meadow_d"]
            elif (c * 5 + r) % 13 == 0:
                col = C["meadow2"]
            cv.put(c, r, col)
    for c in range(COLS):
        if rnd.random() < 0.35:
            cv.put(c, 44, C["meadow2"])

    # --- a pond
    pc, pr, rx, ry = 62, 47.6, 11, 1.9
    for r in range(45, ROWS):
        for c in range(pc - rx - 1, pc + rx + 2):
            if ((c - pc) / rx) ** 2 + ((r - pr) / ry) ** 2 <= 1:
                cv.put(c, r, C["water_d"] if r == int(pr) + 1 else C["water"])
    for c, r, w in ((56, 47, 4), (64, 48, 3), (60, 46, 2)):
        for k in range(w):
            cv.put(c + k, r, C["water_hi"])

    # --- flowers, away from the pond
    for _ in range(40):
        c, r = rnd.randrange(COLS), rnd.randrange(46, ROWS)
        if abs(c - pc) <= rx + 1:
            continue
        cv.put(c, r, C["flower"][rnd.random() < 0.4])

    return ('<g transform="scale(%d)" shape-rendering="crispEdges">%s%s</g>'
            % (P, sky_rows(), "".join(cv.runs())))


def pixel_word(text, x, y, px, fill):
    """The name in the 5 x 7 pixel font."""
    out = []
    pen = x
    for ch in text:
        for r, row in enumerate(FONT[ch]):
            c = 0
            while c < 5:
                if row[c] == "1":
                    s = c
                    while c < 5 and row[c] == "1":
                        c += 1
                    out.append('<rect x="%d" y="%d" width="%d" height="%d"/>'
                               % (pen + s * px, y + r * px, (c - s) * px, px))
                else:
                    c += 1
        pen += 6 * px
    return '<g fill="%s" shape-rendering="crispEdges">%s</g>' % (fill, "".join(out))
