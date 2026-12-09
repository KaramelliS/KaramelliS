#!/usr/bin/env python3
"""The five profile assets, drawn twice — once on paper, once in ink.

Every figure here is a real reading of the GitHub API rather than an ornament:
the language map's offsets are the actual byte counts the API reports, the
calendar's hex digits are that day's commit count, and the segment map's bars
start and end on the days a repository was created and last pushed.

Design rule inherited from the first version of this profile and worth keeping:
the *static* frame must already be correct. Animation is decoration only. A bar
whose width animates from zero renders as an empty bar wherever animation does
not run, which is worse than no animation.

The figures are served through <img>, so gradients, patterns, filters and SMIL
all render — GitHub's sanitiser only touches inline SVG. Every id below lives
inside its own file, so the same names can be reused across figures.
"""

from datetime import date, datetime

from theme import MONO, THEMES, esc, on
from wordmark import wordmark

W = 1200
M = 56                      # page margin
CONTENT = W - 2 * M         # 1088
R = 18                      # corner radius of the plate


# --------------------------------------------------------------------------- chrome

def head(w, h, label):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" '
            'height="%d" role="img" aria-label="%s">' % (w, h, w, h, esc(label))]


def defs(t, extra=""):
    """Shared paint: the plate gradient, a dot-grid texture, the accent ramp, a
    glass sheen, a hatch for elided space and a soft glow for the dark theme."""
    halo = 0.10 + 0.10 * t["glow"]
    return ['<defs>'
            '<linearGradient id="bgG" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">'
            '<circle cx="2" cy="2" r="1" fill="%s"/></pattern>'
            '<linearGradient id="accG" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%s" stop-opacity="0.26"/>'
            '<stop offset="0.5" stop-color="%s" stop-opacity="0.05"/>'
            '<stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>'
            '<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" '
            'patternTransform="rotate(45)"><rect width="1.6" height="9" fill="%s"/></pattern>'
            '<radialGradient id="halo"><stop offset="0" stop-color="%s" stop-opacity="%.2f"/>'
            '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
            '<filter id="glow" x="-60%%" y="-60%%" width="220%%" height="220%%">'
            '<feGaussianBlur stdDeviation="%.1f" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            '%s</defs>'
            % (t["bg_top"], t["bg_bot"], t["dot"], t["accent"], t["accent_hi"],
               t["sheen"], t["sheen"], t["sheen"], t["rule"],
               t["accent"], halo, t["accent"], 1.0 + 3.0 * t["glow"], extra)]


def plate(t, w, h, extra_defs=""):
    """The page itself: a rounded card of warm stock with a faint dot grid, so
    each figure sits on GitHub as an object rather than a slab."""
    return defs(t, extra_defs) + [
        '<rect width="%d" height="%d" rx="%d" fill="url(#bgG)"/>' % (w, h, R),
        '<rect width="%d" height="%d" rx="%d" fill="url(#dots)" opacity="0.6"/>' % (w, h, R),
        '<rect x="0.75" y="0.75" width="%.1f" height="%.1f" rx="%.1f" fill="none" '
        'stroke="%s" stroke-width="1.5"/>' % (w - 1.5, h - 1.5, R - 0.75, t["rule"]),
    ]


def panel(t, x, y, w, h, rx=12, fill=None, stroke=None):
    return ['<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" '
            'stroke="%s"/>' % (x, y, w, h, rx, fill or t["inset"], stroke or t["rule2"])]


def caption(t, y, left, right=None, w=W):
    """The small mono line that names a figure. Left is the figure's own name,
    set in the accent behind a marker; right is the one fact worth reading first."""
    out = ['<rect x="%d" y="%d" width="9" height="9" rx="2.5" fill="url(#accG)"/>'
           % (M, y - 9),
           '<text x="%d" y="%d" font-family="%s" font-size="11.5" font-weight="600" '
           'fill="%s" letter-spacing="1.4">%s</text>' % (M + 18, y, MONO, t["accent"], esc(left))]
    if right:
        out.append('<text x="%d" y="%d" font-family="%s" font-size="11" fill="%s" '
                   'letter-spacing="0.6" text-anchor="end">%s</text>'
                   % (w - M, y, MONO, t["ink3"], esc(right)))
    return out


def rule(t, y, x=M, w=CONTENT, colour=None):
    return ['<rect x="%.1f" y="%.1f" width="%.1f" height="1" fill="%s"/>'
            % (x, y, w, colour or t["rule"])]


def pill(t, x, y, label, dot=None, size=11.5):
    """A rounded tag. Returns (svg, width)."""
    cw = size * 0.6
    w = len(label) * cw + (32 if dot else 20)
    out = ['<rect x="%.1f" y="%.1f" width="%.1f" height="22" rx="11" fill="%s" stroke="%s"/>'
           % (x, y, w, t["inset"], t["rule"])]
    tx = x + 10
    if dot:
        out.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s"/>' % (x + 13, y + 11, dot))
        tx = x + 22
    out.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="%.1f" fill="%s">%s</text>'
               % (tx, y + 15, MONO, size, t["ink2"], esc(label)))
    return out, w


def bit_ruler(t, y, x=M, w=CONTENT, bits=32):
    """A 0..31 bit scale. Ticks every bit, tall ticks and a number on every
    byte boundary — the one piece of chrome that appears on every figure and
    ties them into one document."""
    step = w / bits
    out = []
    for b in range(bits + 1):
        bx = x + b * step
        byte_edge = b % 8 == 0
        out.append('<rect x="%.2f" y="%.1f" width="%s" height="%d" rx="0.5" fill="%s"/>'
                   % (bx, y - (11 if byte_edge else 5), "1.5" if byte_edge else "1",
                      11 if byte_edge else 5,
                      t["accent"] if byte_edge else t["rule"]))
    for b in range(0, bits, 8):
        out.append('<text x="%.2f" y="%.1f" font-family="%s" font-size="10" fill="%s">%d</text>'
                   % (x + b * step + 5, y - 15, MONO, t["ink3"], b))
    out.append('<text x="%.2f" y="%.1f" font-family="%s" font-size="10" fill="%s" '
               'text-anchor="end">%d</text>' % (x + w - 3, y - 15, MONO, t["ink3"], bits - 1))
    out += rule(t, y, x, w)
    return out


# --------------------------------------------------------------------------- 0. header

THESIS = ("I'd rather speak the protocol than drive a browser.\n"
          "No Selenium, no Puppeteer. Just sockets.\n")
DUMP_COLS = 8
DUMP_ROWS = 12          # 96 bytes: the sentence is 93, so three of padding
STACK = (("Rust", "#dea584"), ("Node.js", "#68a063"), ("Python", "#4b8bbe"))


def build_header(theme_name, u, projects):
    t = THEMES[theme_name]
    H = 440
    since = datetime.strptime(u["createdAt"][:10], "%Y-%m-%d").strftime("%b %Y")

    p = head(W, H, "Berkay, @KaramelliS — 18, Tokat, Türkiye. "
             + THESIS.replace("\n", " ").strip())
    p += plate(t, W, H)

    # A warm halo behind the name: the one soft thing on a page of hard edges.
    p.append('<ellipse cx="%d" cy="190" rx="380" ry="190" fill="url(#halo)"/>' % (M + 260))
    p += bit_ruler(t, 74, M, 560)

    # --- left: the name, printed twice — once in the accent, a few units off
    # register, once in ink on top. A risograph misprint rather than a drop
    # shadow, which keeps the figure flat.
    shadow, _, _ = wordmark("BERKAY", M + 5, 123, 0.79, t["accent"], 0.55 + 0.15 * t["glow"])
    mark, mw, mh = wordmark("BERKAY", M, 118, 0.79, t["wordmark"])
    p.append(shadow)
    p.append(mark)

    p.append('<text x="%d" y="%d" font-family="%s" font-size="12.5" fill="%s" '
             'letter-spacing="0.6">@KaramelliS · 18 · Tokat, Türkiye · since %s</text>'
             % (M, 262, MONO, t["ink3"], esc(since)))

    lines = ("I'd rather speak the protocol", "than drive a browser.")
    for i, line in enumerate(lines):
        p.append('<text x="%d" y="%d" font-family="%s" font-size="21" fill="%s" '
                 'letter-spacing="-0.3">%s</text>'
                 % (M, 312 + i * 30, MONO, t["ink"], esc(line)))
    # A terminal cursor at the end of the thesis. Static frame: it is on.
    cx = M + len(lines[1]) * 12.3 + 6
    p.append('<rect x="%.1f" y="%d" width="11" height="22" rx="1.5" fill="url(#accG)">'
             '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
             'dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect>'
             % (cx, 342 - 18))

    p += rule(t, 372, M, 560, t["rule2"])
    label = "%d public projects" % projects
    p.append('<text x="%d" y="%d" font-family="%s" font-size="13.5" fill="%s">%s</text>'
             % (M, 400, MONO, t["ink2"], esc(label)))
    px = M + len(label) * 8.1 + 18
    for name, colour in STACK:
        svg, w = pill(t, px, 385, name, colour)
        p += svg
        px += w + 8

    # --- right: the same sentence, as the bytes it actually is, in a window
    dx, dy, rh = 660, 104, 22
    wx, wy = dx - 20, dy - 44
    ww, wh = W - M - wx, DUMP_ROWS * rh + 64
    p += panel(t, wx, wy, ww, wh, rx=12, stroke=t["rule"])
    p.append('<path d="M%.1f %.1f h%.1f" stroke="%s"/>' % (wx, wy + 30.5, ww, t["rule2"]))
    for k, c in enumerate((t["accent"], t["heat"][2], t["accent2"])):
        p.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (wx + 18 + k * 15, wy + 15, c))
    p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="10.5" fill="%s" '
             'letter-spacing="1.2" text-anchor="middle">thesis.txt — xxd · 0x%02X bytes</text>'
             % (wx + ww / 2, wy + 19, MONO, t["ink3"], DUMP_COLS * DUMP_ROWS))

    raw = THESIS.encode("utf-8")
    raw = raw + b" " * (DUMP_COLS * DUMP_ROWS - len(raw))
    hexw, asciiw = 21.5, 7.35
    ascii_x = dx + 62 + DUMP_COLS * hexw + 18
    p.append('<rect x="%.1f" y="%d" width="1" height="%d" fill="%s"/>'
             % (ascii_x - 10, dy - 2, DUMP_ROWS * rh - 4, t["rule2"]))

    # The read head goes underneath the bytes so it tints them rather than
    # washing them out. The only motion on the page besides the cursor: once
    # every nine seconds. Everything under it is already legible without it.
    p.append('<rect x="%d" y="%.1f" width="%.1f" height="%d" rx="5" fill="url(#accG)" '
             'opacity="%.2f"><animate attributeName="y" values="%.1f;%.1f;%.1f" '
             'keyTimes="0;0.55;1" dur="9s" repeatCount="indefinite"/></rect>'
             % (dx - 10, dy - 2, ww - 20, rh - 2, 0.16 + 0.06 * t["glow"],
                dy - 2, dy - 2 + (DUMP_ROWS - 1) * rh, dy - 2))

    for r in range(DUMP_ROWS):
        y = dy + 14 + r * rh
        chunk = raw[r * DUMP_COLS:(r + 1) * DUMP_COLS]
        p.append('<text x="%d" y="%.1f" font-family="%s" font-size="12" fill="%s">%04x</text>'
                 % (dx, y, MONO, t["ink3"], r * DUMP_COLS))
        for c, b in enumerate(chunk):
            # A printable byte is ink; whitespace and the newlines are not, and
            # showing them at the same weight would flatten the thing that makes
            # a hexdump readable at a glance.
            printable = 0x21 <= b <= 0x7e
            p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="12" fill="%s">%02x</text>'
                     % (dx + 62 + c * hexw, y, MONO, t["ink"] if printable else t["ink3"], b))
            ch = chr(b) if printable else "."
            p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="12" fill="%s">%s</text>'
                     % (ascii_x + c * asciiw, y, MONO,
                        t["accent"] if printable else t["rule"], esc(ch)))

    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 1. fields

def build_fields(theme_name, cc, repo_count, peak, opened, private):
    t = THEMES[theme_name]
    H = 306
    cal = cc["contributionCalendar"]
    span = "last 12 months" if private else "public only — private work not counted"
    rows = [
        ("contributions", "0x0000", "u16", "%d" % cal["totalContributions"], span),
        ("commits", "0x0002", "u16", "%d" % cc["totalCommitContributions"], "authored, not merged"),
        ("repositories", "0x0004", "u8", "%d" % repo_count, "owner, no forks"),
        ("peak_day", "0x0005", "u8", "%d" % peak, "commits inside 24 hours"),
        ("opened", "0x0006", "date", opened, "the account's first day"),
    ]

    p = head(W, H, "Activity: %d contributions, %d commits, %d repositories"
             % (cal["totalContributions"], cc["totalCommitContributions"], repo_count))
    p += plate(t, W, H)
    p += caption(t, 52, "struct activity", "sizeof = 8 bytes")

    # The table sits in a recessed panel with a header band, like a struct
    # printed by a debugger.
    p += panel(t, M - 16, 68, CONTENT + 32, 214, rx=12)
    p.append('<path d="M%d 100.5 h%d" stroke="%s"/>' % (M - 16, CONTENT + 32, t["rule"]))

    cols = [M, M + 250, M + 360, M + 470, M + 640]
    p.append('<g font-family="%s" font-size="10" fill="%s" letter-spacing="1.3">' % (MONO, t["ink3"]))
    for x, lab in zip(cols, ("FIELD", "OFFSET", "TYPE", "VALUE", "MEANING")):
        p.append('<text x="%d" y="89">%s</text>' % (x, lab))
    p.append("</g>")

    for i, (name, off, typ, val, note) in enumerate(rows):
        y = 130 + i * 34
        if i:
            p += rule(t, y - 23, M, CONTENT, t["rule2"])
        p.append('<circle cx="%d" cy="%d" r="3" fill="%s"/>'
                 % (M - 2, y - 4, t["accent"] if i == 0 else t["rule"]))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>'
                 % (cols[0] + 10, y, MONO, t["ink2"], esc(name)))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (cols[1], y, MONO, t["ink3"], off))
        tw = len(typ) * 7.2 + 16
        p.append('<rect x="%d" y="%d" width="%.1f" height="20" rx="10" fill="none" '
                 'stroke="%s" stroke-opacity="0.55"/>' % (cols[2] - 8, y - 14, tw, t["accent2"]))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (cols[2], y, MONO, t["accent2"], typ))
        # Tabular figures matter here: five values in a column that do not line
        # up on the digit read as five unrelated numbers.
        p.append('<text x="%d" y="%d" font-family="%s" font-size="19" font-weight="700" '
                 'fill="%s" style="font-variant-numeric:tabular-nums">%s</text>'
                 % (cols[3], y + 2, MONO, t["accent"] if i == 0 else t["ink"], esc(val)))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (cols[4], y, MONO, t["ink3"], esc(note)))

    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 2. calendar

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]


def build_calendar(theme_name, u):
    """The contribution year as a hexdump: one byte per day, the value is that
    day's commit count, and the cell colour is the same number again. It reads
    as a heat map from across the room and as data up close.

    The weeks that predate the account are broken out of the axis the way a
    drawing breaks a long member: compressed into one hatched band, marked with
    a break, and labelled with exactly how much was taken out. Nothing is
    hidden. It is stated once instead of tiled four hundred times.
    """
    t = THEMES[theme_name]
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    opened = datetime.strptime(u["createdAt"][:10], "%Y-%m-%d").date()
    peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=1)

    def is_live(wk):
        return any(datetime.strptime(d["date"], "%Y-%m-%d").date() >= opened
                   for d in wk["contributionDays"])

    dead = [w for w in weeks if not is_live(w)]
    live = [w for w in weeks if is_live(w)] or weeks

    lab_w, gap = 44, 4
    ch = 42
    top = 104
    gx = M + lab_w + 8
    # The elided band only needs room for its label. Every pixel it gives back
    # goes to the live cells, which are the ones with something printed in them.
    void_w = 250 if dead else 0
    brk = 30 if dead else 0
    lx = gx + void_w + brk
    cw = (M + CONTENT - lx) / len(live)
    grid_h = 7 * ch - gap
    H = int(top + grid_h + 88)

    total = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    p = head(W, H, "Contribution calendar: %d contributions, peak %d in one day. "
             "%d weeks before the account existed are compressed out of the axis."
             % (total, peak, len(dead)))
    p += plate(t, W, H)
    p += caption(t, 52, "hexdump contributions.cal",
                 "one byte per day · value = commits · peak 0x%02x" % peak)

    # --- the elided stretch
    if dead:
        p += panel(t, gx, top, void_w, grid_h, rx=8)
        p.append('<rect x="%.1f" y="%d" width="%d" height="%d" rx="8" fill="url(#hatch)" '
                 'opacity="0.55"/>' % (gx, top, void_w, grid_h))
        bw, bh = void_w - 36, 60
        p += panel(t, gx + 18, top + grid_h / 2 - bh / 2, bw, bh, rx=10,
                   fill=t["bg"], stroke=t["rule"])
        p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="14" font-weight="600" '
                 'fill="%s" text-anchor="middle">%d weeks elided</text>'
                 % (gx + void_w / 2, top + grid_h / 2 - 4, MONO, t["ink2"], len(dead)))
        p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="10.5" fill="%s" '
                 'text-anchor="middle">the account did not exist yet</text>'
                 % (gx + void_w / 2, top + grid_h / 2 + 16, MONO, t["ink3"]))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="10" fill="%s" '
                 'letter-spacing="1">%s</text>'
                 % (gx, top - 12, MONO, t["ink3"],
                    datetime.strptime(weeks[0]["contributionDays"][0]["date"],
                                      "%Y-%m-%d").strftime("%b %Y")))
        # The pair of slashes a drawing uses to say a length was taken out, so
        # the axis is never mistaken for a continuous one.
        for k in (0, 1):
            bx = gx + void_w + 8 + k * 8
            p.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="1.75" '
                     'stroke-linecap="round" fill="none"/>'
                     % (bx - 5, top + grid_h + 6, bx + 5, top - 6, t["ink3"]))

    for r in range(7):
        p.append('<text x="%d" y="%.1f" font-family="%s" font-size="11" fill="%s">%s</text>'
                 % (M, top + r * ch + 25, MONO, t["ink3"], DAYS[r]))

    # --- month ruler over the live stretch only
    #
    # The "account opens" label shares this row and is far wider than a month
    # name, so it claims its own span first and any month tick landing inside
    # that span is dropped rather than printed through it.
    opens_label = "account opens · " + opened.strftime("%d %b %Y")
    opens_x = lx - gap + 7
    opens_end = opens_x + len(opens_label) * 6.9

    seen = set()
    for i, wk in enumerate(live):
        d = datetime.strptime(wk["contributionDays"][0]["date"], "%Y-%m-%d").date()
        if d.month in seen:
            continue
        seen.add(d.month)
        mx = lx + i * cw
        if mx < opens_end:
            continue
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="10" fill="%s" '
                 'letter-spacing="1">%s</text>'
                 % (mx, top - 12, MONO, t["ink3"], MONTHS[d.month - 1]))

    peak_cell = None
    for i, wk in enumerate(live):
        by_day = {d["weekday"]: d for d in wk["contributionDays"]}
        for r in range(7):
            d = by_day.get(r)
            if d is None:
                continue
            x, y = lx + i * cw, top + r * ch
            day = datetime.strptime(d["date"], "%Y-%m-%d").date()
            cnt = d["contributionCount"]
            if day < opened:
                # A few days of the first live week still predate the account.
                # They get the hairline, not a filled zero: a filled cell would
                # be a claim about a day that has none.
                p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="4" fill="none" '
                         'stroke="%s" stroke-width="0.75" stroke-dasharray="2 2"/>'
                         % (x + 0.4, y + 0.4, cw - gap - 0.8, ch - gap - 1, t["rule"]))
                continue
            lvl = 0 if cnt == 0 else 1 + min(3, int(3 * (cnt - 1) / max(1, peak - 1)))
            fill = t["heat"][lvl]
            p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="4" fill="%s"/>'
                     % (x, y, cw - gap, ch - gap, fill))
            if lvl >= 2:
                # A sheen on the brighter cells only; on the dimmest ones it
                # reads as grey rather than light.
                p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="4" '
                         'fill="url(#sheen)" opacity="0.6"/>' % (x, y, cw - gap, ch - gap))
            if cnt:
                p.append('<text x="%.2f" y="%.1f" font-family="%s" font-size="15" '
                         'font-weight="600" fill="%s" text-anchor="middle">%02x</text>'
                         % (x + (cw - gap) / 2, y + (ch - gap) / 2 + 5, MONO,
                            on(fill, t), min(cnt, 255)))
            if cnt == peak and peak_cell is None:
                peak_cell = (x, y)

    # The busiest day gets a ring, so the number in the caption has a place.
    if peak_cell:
        x, y = peak_cell
        p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="6" fill="none" '
                 'stroke="%s" stroke-width="2"%s/>'
                 % (x - 3, y - 3, cw - gap + 6, ch - gap + 6, t["accent_hi"],
                    ' filter="url(#glow)"' if t["glow"] else ""))

    # Where the elided stretch ends and the record begins.
    p.append('<rect x="%.1f" y="%d" width="2" height="%d" rx="1" fill="url(#accG)"/>'
             % (lx - gap - 0.5, top - 4, grid_h + 8))
    p.append('<text x="%.1f" y="%d" font-family="%s" font-size="10" font-weight="600" '
             'fill="%s" letter-spacing="0.8">%s</text>'
             % (opens_x, top - 12, MONO, t["accent"], esc(opens_label)))

    # legend
    ly = top + grid_h + 32
    p.append('<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">0x00</text>'
             % (M, ly + 12, MONO, t["ink3"]))
    for i, c in enumerate(t["heat"]):
        p.append('<rect x="%d" y="%d" width="22" height="16" rx="4" fill="%s"/>'
                 % (M + 40 + i * 26, ly, c))
    p.append('<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">0x%02x</text>'
             % (M + 40 + 5 * 26 + 4, ly + 12, MONO, t["ink3"], peak))
    p.append('<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s" text-anchor="end">'
             'a dashed cell is a day with no byte · a blank cell is a day with no commit</text>'
             % (W - M, ly + 12, MONO, t["ink3"]))
    p.append("</svg>")
    return "\n".join(p) + "\n"

# --------------------------------------------------------------------------- 3. segments

def build_segments(theme_name, projects, lang_colour):
    """Every project as a segment on one time axis: it starts the day the
    repository was created and ends on its last push. How long a bar is says
    something a star count does not."""
    t = THEMES[theme_name]
    items = sorted(projects, key=lambda r: r["createdAt"])
    rh = 26
    lab_w = 210
    top = 108
    H = int(top + len(items) * rh + 66)

    lo = min(datetime.strptime(r["createdAt"][:10], "%Y-%m-%d").date() for r in items)
    hi = max(datetime.strptime(r["pushedAt"][:10], "%Y-%m-%d").date() for r in items)
    span = max(1, (hi - lo).days)
    ax, aw = M + lab_w, CONTENT - lab_w - 96

    def px(d):
        return ax + aw * (d - lo).days / span

    p = head(W, H, "Segment map: %d projects between %s and %s" % (len(items), lo, hi))
    p += plate(t, W, H)
    p += caption(t, 52, "segment map", "%s → %s · %d days"
                 % (lo.strftime("%d %b"), hi.strftime("%d %b"), span))

    # zebra rows, drawn first so the grid and the bars sit on top of them
    for i in range(0, len(items), 2):
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="%s" opacity="0.75"/>'
                 % (M - 12, top + i * rh - 1, CONTENT + 24, rh, t["inset"]))

    # month grid, dashed so it reads as a guide and not as data
    cur = date(lo.year, lo.month, 1)
    while cur <= hi:
        if cur >= lo:
            x = px(cur)
            p.append('<path d="M%.1f %d v%d" stroke="%s" stroke-dasharray="2 4"/>'
                     % (x + 0.5, top - 18, len(items) * rh + 20, t["rule"]))
            p.append('<text x="%.1f" y="%d" font-family="%s" font-size="10" fill="%s" '
                     'letter-spacing="1">%s</text>' % (x + 5, top - 26, MONO, t["ink3"],
                                                       MONTHS[cur.month - 1]))
        cur = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1)

    for i, r in enumerate(items):
        y = top + i * rh
        a = datetime.strptime(r["createdAt"][:10], "%Y-%m-%d").date()
        b = datetime.strptime(r["pushedAt"][:10], "%Y-%m-%d").date()
        x0, x1 = px(a), px(b)
        lang = (r["primaryLanguage"] or {}).get("name")
        colour = lang_colour.get(lang, t["tail"])
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (M, y + 16, MONO, t["ink2"], esc(r["name"])))
        cy = y + 12
        if x1 - x0 < 10:
            # A repository created and last pushed within a few days is a real
            # event, not a zero-width bar: it is drawn as a point.
            p.append('<circle cx="%.1f" cy="%d" r="5" fill="%s"/>' % (x0 + 2, cy, colour))
        else:
            p.append('<rect x="%.1f" y="%d" width="%.1f" height="12" rx="6" fill="%s"/>'
                     % (x0, cy - 6, x1 - x0, colour))
            p.append('<rect x="%.1f" y="%d" width="%.1f" height="12" rx="6" fill="url(#sheen)"/>'
                     % (x0, cy - 6, x1 - x0))
            # last push: a ring at the head of the bar
            p.append('<circle cx="%.1f" cy="%d" r="4" fill="%s" stroke="%s" stroke-width="2"/>'
                     % (x1 - 6, cy, t["bg"], colour))
        days = (b - a).days
        p.append('<text x="%d" y="%d" font-family="%s" font-size="10.5" fill="%s" '
                 'text-anchor="end" style="font-variant-numeric:tabular-nums">%s</text>'
                 % (W - M, y + 16, MONO, t["ink3"],
                    "%d d" % days if days else "same day"))

    p += rule(t, top + len(items) * rh + 4, ax, aw, t["rule"])
    p.append('<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">'
             'bar length is how long the repository stayed open, not effort inside it · '
             'colour is the primary language, matching the map below</text>'
             % (M, H - 26, MONO, t["ink3"]))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 4. language map

def kb(n):
    if n >= 1 << 20:
        return "%.1f MB" % (n / (1 << 20))
    if n >= 1 << 10:
        return "%.0f KB" % (n / (1 << 10))
    return "%d B" % n


def language_colours(theme_name, repos):
    """The colour each language is given in the language map. Returned on its
    own so the segment map can use the same one: two figures colouring Rust
    differently would be two figures, not one document."""
    t = THEMES[theme_name]
    agg = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            agg[e["node"]["name"]] = agg.get(e["node"]["name"], 0) + e["size"]
    order = sorted(agg, key=lambda k: -agg[k])
    return {n: (t["ramp"][i] if i < len(t["ramp"]) else t["tail"])
            for i, n in enumerate(order)}


def build_langs(theme_name, repos):
    """Languages laid out as a memory map. The offsets are real: GitHub reports
    each language in bytes, so the map's start and end addresses are the actual
    byte ranges, not a pie chart wearing a costume."""
    t = THEMES[theme_name]
    agg = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            agg[e["node"]["name"]] = agg.get(e["node"]["name"], 0) + e["size"]
    items = sorted(agg.items(), key=lambda kv: -kv[1])
    total = sum(agg.values()) or 1

    bar_y, bar_h = 108, 56
    rows = items[:6]
    H = 108 + bar_h + 44 + len(rows) * 30 + 64

    clip = ('<clipPath id="barClip"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/>'
            '</clipPath>' % (M, bar_y, CONTENT, bar_h))
    p = head(W, H, "Language map: %s of source across %d languages" % (kb(total), len(items)))
    p += plate(t, W, H, clip)
    p += caption(t, 52, "language map", "%s of source · %d languages" % (kb(total), len(items)))

    p.append('<text x="%d" y="%d" font-family="%s" font-size="10.5" fill="%s">0x000000</text>'
             % (M, bar_y - 12, MONO, t["ink3"]))
    p.append('<text x="%d" y="%d" font-family="%s" font-size="10.5" fill="%s" '
             'text-anchor="end">0x%06X</text>' % (W - M, bar_y - 12, MONO, t["ink3"], total))

    x = float(M)
    ramp, offsets = t["ramp"], []
    p.append('<g clip-path="url(#barClip)">')
    labels = []
    for i, (name, size) in enumerate(items):
        w = CONTENT * size / total
        colour = ramp[i] if i < len(ramp) else t["tail"]
        offsets.append((name, size, int((x - M) * total / CONTENT), colour))
        p.append('<rect x="%.2f" y="%d" width="%.2f" height="%d" fill="%s"/>'
                 % (x, bar_y, w + 0.5, bar_h, colour))
        # A hairline in the page colour, not a gap: the map is contiguous
        # memory and a gap would imply unallocated space between languages.
        if i:
            p.append('<rect x="%.2f" y="%d" width="1.5" height="%d" fill="%s"/>'
                     % (x, bar_y, bar_h, t["bg"]))
        if w > 96:
            labels.append('<text x="%.2f" y="%d" font-family="%s" font-size="12.5" '
                          'font-weight="600" fill="%s" letter-spacing="0.4">%s</text>'
                          % (x + 14, bar_y + 25, MONO, on(colour, t), esc(name)))
            labels.append('<text x="%.2f" y="%d" font-family="%s" font-size="11" fill="%s" '
                          'opacity="0.8">%.1f%%</text>'
                          % (x + 14, bar_y + 43, MONO, on(colour, t), 100 * size / total))
        x += w
    p.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#sheen)"/>'
             % (M, bar_y, CONTENT, bar_h))
    p.append("</g>")
    p += labels
    p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="none" stroke="%s"/>'
             % (M, bar_y, CONTENT, bar_h, t["rule"]))

    ty = bar_y + bar_h + 44
    cols = [M, M + 200, M + 330, M + 460, M + 590]
    track_x, track_w = M + 660, CONTENT - 660
    p.append('<g font-family="%s" font-size="10" fill="%s" letter-spacing="1.3">' % (MONO, t["ink3"]))
    for cx, lab in zip(cols, ("LANGUAGE", "START", "SIZE", "BYTES", "SHARE")):
        p.append('<text x="%d" y="%d">%s</text>' % (cx, ty, lab))
    p.append("</g>")
    p += rule(t, ty + 10)

    top_share = offsets[0][1] / total if offsets else 1
    for i, (name, size, start, colour) in enumerate(offsets[:len(rows)]):
        y = ty + 38 + i * 30
        share = size / total
        p.append('<rect x="%d" y="%d" width="12" height="12" rx="3.5" fill="%s"/>'
                 % (M, y - 10, colour))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                 % (M + 22, y, MONO, t["ink"], esc(name)))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="%s">0x%06X</text>'
                 % (cols[1], y, MONO, t["ink3"], start))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="%s">%s</text>'
                 % (cols[2], y, MONO, t["ink"], kb(size)))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="%s" '
                 'style="font-variant-numeric:tabular-nums">%d</text>'
                 % (cols[3], y, MONO, t["ink3"], size))
        p.append('<text x="%d" y="%d" font-family="%s" font-size="11.5" fill="%s">%.1f%%</text>'
                 % (cols[4], y, MONO, t["ink2"], 100 * share))
        # Share as a bar too, scaled to the largest language so the ranking
        # is visible without reading the digits.
        p.append('<rect x="%d" y="%d" width="%d" height="8" rx="4" fill="%s"/>'
                 % (track_x, y - 8, track_w, t["rule2"]))
        p.append('<rect x="%d" y="%d" width="%.1f" height="8" rx="4" fill="%s"/>'
                 % (track_x, y - 8, max(8.0, track_w * share / top_share), colour))

    rest = items[len(rows):]
    if rest:
        p.append('<text x="%d" y="%d" font-family="%s" font-size="10.5" fill="%s">'
                 '+ %s</text>' % (M, H - 30, MONO, t["ink3"],
                                  esc(", ".join("%s %s" % (n, kb(s)) for n, s in rest))))
    p.append("</svg>")
    return "\n".join(p) + "\n"
