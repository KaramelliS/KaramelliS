"""A pixel-art landscape for the header: pines, a cabin with its light on, a
streetlight, and a sky — night with stars and a moon on the dark theme, a low
sun on the light one.

Everything is painted onto a small grid and then written out as horizontal
runs, so a 150 x 50 picture costs a few hundred rects rather than 7,500. The
randomness is seeded: the figure has to be byte-identical between runs or the
refresh workflow would commit forever.
"""

import math
import random

COLS, ROWS, P = 150, 50, 8          # 1200 x 400 at 8 px a pixel

PALETTES = {
    "dark": dict(
        sky=["#0b0a12", "#100e19", "#161321", "#1e1827", "#2a1f2b", "#3d2a2c", "#5b3a2c"],
        star="#f3e9da", star2="#ffd393",
        orb="#f6ead2", orb_d="#d8c7a6", orb_glow="#f6ead2",
        mtn="#231b25", hill="#18151b",
        tree="#1f2b1c", tree_hi="#3a4a2a", trunk="#2a1c12",
        ground="#120f0b", grass="#222a18",
        pole="#3a322b", lamp="#ffd393", glow="#f2a24e",
        cabin="#3a271b", cabin_d="#2a1c14", roof="#4a2a1a", window="#ffc56b", door="#1c130d",
        cloud=None, bird=None, smoke="#3a3436",
        glow_op=0.55, cone_op=0.10, night=True,
    ),
    "light": dict(
        sky=["#fbf4e6", "#f9edd8", "#f7e3c4", "#f4d5ab", "#f0c492", "#eab07b", "#e39d66"],
        star=None, star2=None,
        orb="#fff3d6", orb_d="#ffe2a8", orb_glow="#ffcf87",
        mtn="#d6b48b", hill="#b59c72",
        tree="#5f6140", tree_hi="#7d7d52", trunk="#6a4a30",
        ground="#7d6e49", grass="#8f8758",
        pole="#5b4b3b", lamp="#fff0cc", glow="#e39a4a",
        cabin="#9a6a44", cabin_d="#7d5434", roof="#6a3a22", window="#ffd98a", door="#4a2e1c",
        cloud="#fffaf0", bird="#8a7661", smoke="#e8dccb",
        glow_op=0.30, cone_op=0.06, night=False,
    ),
}

BAYER = [[0, 2], [3, 1]]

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


def pine(cv, cx, base, h, pal):
    """A tiered pine: the outline steps in every four rows, and its left edge
    catches the light."""
    for i in range(h):
        r = base - 2 - i
        left = h - i
        half = int(left * 0.38) + (1 if i % 4 < 2 else 0)
        half = max(0, half if i < h - 1 else 0)
        for c in range(cx - half, cx + half + 1):
            cv.put(c, r, pal["tree"])
        if half:
            cv.put(cx - half, r, pal["tree_hi"])
    cv.put(cx, base - 1, pal["trunk"])
    cv.put(cx, base, pal["trunk"])


def scene(theme_name):
    """Returns the SVG fragment for the whole 1200 x 400 picture."""
    pal = PALETTES[theme_name]
    rnd = random.Random(1907)
    cv = Canvas()
    extra = []                       # translucent and animated bits, drawn on top

    # --- sky: flat bands, dithered only across each seam. Drawn as whole-row
    # rects with 2x2 pattern fills, so the dither costs a few patterns rather
    # than thousands of single pixels.
    sky = pal["sky"]
    n = len(sky)
    seams = [round(k * ROWS / n) for k in range(1, n)]
    pats, sky_rows = [], []
    for r in range(ROWS):
        k = sum(1 for b in seams if b <= r)
        fill = sky[k]
        for j, b in enumerate(seams):
            # 25% of the next colour one row above a seam, 50% on it,
            # 25% of the previous colour one row below it.
            if r in (b - 1, b, b + 1):
                lo, hi = sky[j], sky[j + 1]
                mode = r - b + 1
                pid = "sk%d_%d" % (j, mode)
                if mode == 0:
                    cells = [(0, 0, hi)]; base = lo
                elif mode == 1:
                    cells = [(0, 0, hi), (1, 1, hi)]; base = lo
                else:
                    cells = [(1, 0, lo)]; base = hi
                pats.append('<pattern id="%s" width="2" height="2" patternUnits="userSpaceOnUse">'
                            '<rect width="2" height="2" fill="%s"/>%s</pattern>'
                            % (pid, base, "".join('<rect x="%d" y="%d" width="1" height="1" '
                                                  'fill="%s"/>' % c for c in cells)))
                fill = "url(#%s)" % pid
        sky_rows.append('<rect x="0" y="%d" width="%d" height="1" fill="%s"/>' % (r, COLS, fill))
    sky_svg = "<defs>%s</defs>%s" % ("".join(pats), "".join(sky_rows))

    # --- stars or clouds
    if pal["night"]:
        for _ in range(95):
            c, r = rnd.randrange(COLS), rnd.randrange(0, 32)
            in_text = c < 84 and 9 < r < 43
            if in_text:
                continue
            cv.put(c, r, pal["star"] if rnd.random() < 0.7 else pal["star2"])
        for c, r in ((96, 6), (138, 22), (104, 24), (30, 4)):
            for dc, dr in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                cv.put(c + dc, r + dr, pal["star"])
        for c, r, d in ((88, 14, 2.3), (132, 4, 3.1), (60, 5, 2.7), (144, 13, 1.9)):
            extra.append('<rect x="%d" y="%d" width="1" height="1" fill="%s" opacity="0.9">'
                         '<animate attributeName="opacity" values="0.9;0.15;0.9" dur="%.1fs" '
                         'repeatCount="indefinite"/></rect>' % (c, r, pal["star2"], d))
    else:
        for c0, r0, w in ((90, 7, 14), (128, 12, 10), (40, 5, 12)):
            for c in range(c0, c0 + w):
                cv.put(c, r0 + 1, pal["cloud"])
            for c in range(c0 + 2, c0 + w - 3):
                cv.put(c, r0, pal["cloud"])
            for c in range(c0 + 4, c0 + w - 6):
                cv.put(c, r0 - 1, pal["cloud"])
        for c, r in ((100, 17), (106, 15), (112, 19)):
            for dc, dr in ((-1, -1), (0, 0), (1, -1)):
                cv.put(c + dc, r + dr, pal["bird"])

    # --- moon, or a low sun that the ridge will half hide
    oc, orow, orad = (122, 9, 4.6) if pal["night"] else (118, 30, 6.5)
    extra.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f" '
                 'filter="url(#pxsoft)"/>' % (oc + 0.5, orow + 0.5, orad * 2.4,
                                               pal["orb_glow"], 0.22 if pal["night"] else 0.5))
    for r in range(int(orow - orad) - 1, int(orow + orad) + 2):
        for c in range(int(oc - orad) - 1, int(oc + orad) + 2):
            if (c - oc) ** 2 + (r - orow) ** 2 <= orad ** 2:
                cv.put(c, r, pal["orb"])
    if pal["night"]:
        for c, r in ((120, 8), (121, 8), (124, 11), (123, 7)):
            cv.put(c, r, pal["orb_d"])
    else:
        for c in range(int(oc - orad), int(oc + orad) + 1, 2):
            cv.put(c, int(orow + 2), pal["orb_d"])

    # --- far ridge: flat under the text, rising on the right
    for c in range(COLS):
        rise = max(0.0, (c - 70) / 80) ** 1.3 * 17
        top = 44 - rise - 2.2 * math.sin(c / 6.0) * (rise / 17) - 1.2 * math.sin(c / 2.3 + 1) * (rise / 17)
        for r in range(int(round(top)), ROWS):
            cv.put(c, r, pal["mtn"])
    # --- nearer hill with a line of small far pines
    for c in range(COLS):
        rise = max(0.0, (c - 80) / 70) * 7
        top = 45 - rise - 1.0 * math.sin(c / 4.0) * (rise / 7)
        for r in range(int(round(top)), ROWS):
            cv.put(c, r, pal["hill"])
        if c > 84 and rnd.random() < 0.35:
            h = rnd.randint(2, 4)
            for i in range(h):
                cv.put(c, int(round(top)) - 1 - i, pal["hill"])

    # --- the cabin
    for r in range(39, 46):
        for c in range(97, 107):
            cv.put(c, r, pal["cabin"] if r % 2 else pal["cabin_d"])
    for i, r in enumerate(range(38, 33, -1)):
        for c in range(96 + i, 108 - i):
            cv.put(c, r, pal["roof"])
    for r in range(32, 36):
        cv.put(104, r, pal["cabin_d"])
    for c, r in ((99, 41), (100, 41), (99, 42), (100, 42)):
        cv.put(c, r, pal["window"])
    for r in range(42, 46):
        for c in (103, 104):
            cv.put(c, r, pal["door"])
    for c, r in ((105, 30), (104, 28), (106, 26), (105, 24)):
        cv.put(c, r, pal["smoke"])
    extra.append('<circle cx="100" cy="42" r="4" fill="%s" opacity="%.2f" filter="url(#pxsoft)"/>'
                 % (pal["window"], 0.45 if pal["night"] else 0.25))

    # --- pines
    for cx, h in ((111, 20), (118, 14), (126, 23), (133, 13), (140, 19), (147, 15),
                  (88, 7), (92, 9)):
        pine(cv, cx, 45, h, pal)

    # --- streetlight
    L = 80
    for r in range(28, 46):
        cv.put(L, r, pal["pole"])
    for c in range(L, L + 4):
        cv.put(c, 28, pal["pole"])
    cv.put(L + 2, 29, pal["lamp"])
    cv.put(L + 3, 29, pal["lamp"])
    extra.append('<circle cx="%d" cy="30" r="5" fill="%s" opacity="%.2f" filter="url(#pxsoft)"/>'
                 % (L + 3, pal["glow"], pal["glow_op"]))
    for r in range(30, 46):
        half = (r - 29) * 0.45
        extra.append('<rect x="%d" y="%d" width="%d" height="1" fill="%s" opacity="%.2f"/>'
                     % (int(L + 3 - half), r, int(2 * half) + 1, pal["glow"], pal["cone_op"]))

    # --- ground
    for r in range(46, ROWS):
        for c in range(COLS):
            cv.put(c, r, pal["ground"])
    for c in range(COLS):
        if rnd.random() < 0.3:
            cv.put(c, 46, pal["grass"])
            if rnd.random() < 0.4:
                cv.put(c, 45, pal["grass"])
    for c in range(L - 3, L + 10):                # the lamp lights the ground under it
        cv.put(c, 46, pal["lamp"] if pal["night"] and abs(c - L - 3) < 2 else pal["grass"])

    # --- fireflies
    if pal["night"]:
        for c, r, d in ((88, 40, 2.1), (95, 36, 3.3), (109, 42, 2.6), (121, 38, 3.8),
                        (137, 41, 2.9), (82, 43, 3.5), (130, 33, 2.4)):
            extra.append('<rect x="%d" y="%d" width="1" height="1" fill="%s" opacity="0.85">'
                         '<animate attributeName="opacity" values="0.85;0.1;0.85" dur="%.1fs" '
                         'repeatCount="indefinite"/></rect>' % (c, r, pal["lamp"], d))

    return ('<g transform="scale(%d)" shape-rendering="crispEdges">%s%s</g>'
            '<g transform="scale(%d)">%s</g>'
            % (P, sky_svg, "".join(cv.runs()), P, "".join(extra)))


def pixel_word(text, x, y, px, fill, shadow=None):
    """The name in the 5 x 7 pixel font, with an optional one-pixel drop shadow."""
    out = []
    for layer, (dx, colour) in enumerate(((px * 0.5, shadow), (0, fill))):
        if not colour:
            continue
        pen = x
        for ch in text:
            for r, row in enumerate(FONT[ch]):
                c = 0
                while c < 5:
                    if row[c] == "1":
                        s = c
                        while c < 5 and row[c] == "1":
                            c += 1
                        out.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s"/>'
                                   % (pen + s * px + dx, y + r * px + dx, (c - s) * px, px, colour))
                    else:
                        c += 1
            pen += 6 * px
    return '<g shape-rendering="crispEdges">%s</g>' % "".join(out)
