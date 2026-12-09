#!/usr/bin/env python3
"""The five profile figures, drawn twice — once for GitHub's dark theme, once
for its light one.

The look comes from the profile photo: night, a streetlight, out-of-focus
lights behind glass. Every number is still read live from the GitHub API; the
figures just stop dressing it up as anything else.

Rule kept from the first version: the *static* frame must already be correct.
Nothing here relies on animation to show its data.

The SVGs are served through <img>, so gradients, filters, embedded images and
patterns all render (GitHub's sanitiser only touches inline SVG).
"""

from datetime import date, datetime

from theme import MONO, SANS, THEMES, esc
from wordmark import wordmark

W = 1200
M = 56
CONTENT = W - 2 * M         # 1088
R = 20


# --------------------------------------------------------------------------- chrome

def head(w, h, label):
    return ['<svg xmlns="http://www.w3.org/2000/svg" '
            'xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 %d %d" width="%d" '
            'height="%d" role="img" aria-label="%s">' % (w, h, w, h, esc(label))]


def defs(t, extra=""):
    return ['<defs>'
            '<linearGradient id="bgG" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<linearGradient id="amberG" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
            '<filter id="grain" x="0" y="0" width="100%%" height="100%%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" '
            'stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
            '<filter id="soft" x="-100%%" y="-100%%" width="300%%" height="300%%">'
            '<feGaussianBlur stdDeviation="14"/></filter>'
            '<filter id="glow" x="-60%%" y="-60%%" width="220%%" height="220%%">'
            '<feGaussianBlur stdDeviation="%.1f" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" '
            'patternTransform="rotate(45)"><rect width="1.4" height="8" fill="%s"/></pattern>'
            '%s</defs>'
            % (t["bg_top"], t["bg_bot"], t["amber"], t["amber_hi"],
               1.0 + 3.0 * t["glow"], t["line"], extra)]


def plate(t, w, h, extra_defs=""):
    """A rounded card with a little film grain, so the figures feel like part
    of the same photograph rather than flat panels."""
    return defs(t, extra_defs) + [
        '<rect width="%d" height="%d" rx="%d" fill="url(#bgG)"/>' % (w, h, R),
        '<rect width="%d" height="%d" rx="%d" filter="url(#grain)" opacity="%.2f"/>'
        % (w, h, R, t["grain"]),
        '<rect x="0.75" y="0.75" width="%.1f" height="%.1f" rx="%.1f" fill="none" '
        'stroke="%s" stroke-width="1.5"/>' % (w - 1.5, h - 1.5, R - 0.75, t["line"]),
    ]


def title(t, text, right=None, y=48):
    out = ['<circle cx="%d" cy="%d" r="4" fill="%s"%s/>'
           % (M + 4, y - 5, t["amber"], ' filter="url(#glow)"' if t["glow"] else ""),
           '<text x="%d" y="%d" font-family="%s" font-size="16" font-weight="600" '
           'fill="%s">%s</text>' % (M + 18, y, SANS, t["ink"], esc(text))]
    if right:
        out.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="%s" '
                   'text-anchor="end">%s</text>' % (W - M, y, SANS, t["ink3"], esc(right)))
    return out


def pill(t, x, y, label, dot=None):
    w = len(label) * 7.4 + (34 if dot else 22)
    out = ['<rect x="%.1f" y="%.1f" width="%.1f" height="28" rx="14" fill="%s" '
           'fill-opacity="0.7" stroke="%s"/>' % (x, y, w, t["surface"], t["line"])]
    tx = x + 12
    if dot:
        out.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (x + 15, y + 14, dot))
        tx = x + 26
    out.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="13" fill="%s">%s</text>'
               % (tx, y + 18.5, SANS, t["ink2"], esc(label)))
    return out, w


# --------------------------------------------------------------------------- 0. header

# Out-of-focus streetlights, as in the photo. Fixed positions: the figure must
# be byte-identical between runs or the workflow would commit forever.
BOKEH = [(1040, 86, 46, "amber", .42), (1124, 168, 28, "amber_hi", .50),
         (952, 316, 62, "amber", .20), (1138, 330, 20, "amber_hi", .38),
         (872, 112, 16, "amber_hi", .32), (1060, 262, 12, "ink", .16),
         (790, 352, 26, "olive", .30), (980, 190, 9, "amber_hi", .45)]


def build_header(theme_name, u, projects):
    t = THEMES[theme_name]
    H = 400
    since = datetime.strptime(u["createdAt"][:10], "%Y-%m-%d").strftime("%b %Y")
    avatar = u.get("avatarData")

    ax, ay, ar = 200, 200, 118
    extra = ('<linearGradient id="wmG" gradientUnits="userSpaceOnUse" x1="0" y1="0" '
             'x2="0" y2="140"><stop offset="0.15" stop-color="%s"/>'
             '<stop offset="1" stop-color="%s"/></linearGradient>'
             '<linearGradient id="ringG" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="%s"/><stop offset="0.5" stop-color="%s" '
             'stop-opacity="0.25"/><stop offset="1" stop-color="%s"/></linearGradient>'
             '<clipPath id="face"><circle cx="%d" cy="%d" r="%d"/></clipPath>'
             % (t["wm_top"], t["wm_bot"], t["amber_hi"], t["amber"], t["amber"], ax, ay, ar))

    p = head(W, H, "Berkay, @KaramelliS — 18, Tokat, Türkiye. "
             "I'd rather speak the protocol than drive a browser.")
    p += plate(t, W, H, extra)

    for x, y, r, key, op in BOKEH:
        p.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="%.2f" filter="url(#soft)"/>'
                 % (x, y, r, t[key], op * (1 if t["glow"] else 0.55)))

    # --- the photo
    p.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="%.2f" filter="url(#soft)"/>'
             % (ax, ay, ar + 10, t["amber"], 0.35 if t["glow"] else 0.18))
    p.append('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (ax, ay, ar, t["surface"]))
    if avatar:
        p.append('<image x="%d" y="%d" width="%d" height="%d" clip-path="url(#face)" '
                 'preserveAspectRatio="xMidYMid slice" href="%s" xlink:href="%s"/>'
                 % (ax - ar, ay - ar, 2 * ar, 2 * ar, avatar, avatar))
    p.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="url(#ringG)" '
             'stroke-width="3"/>' % (ax, ay, ar + 7))

    # --- the words
    tx = 384
    p.append('<text x="%d" y="104" font-family="%s" font-size="13" font-weight="600" '
             'fill="%s" letter-spacing="3">HEY, I\'M</text>' % (tx, SANS, t["amber"]))
    mark, _, _ = wordmark("BERKAY", tx, 122, 0.6, "url(#wmG)")
    p.append(mark)
    p.append('<text x="%d" y="246" font-family="%s" font-size="16" fill="%s">'
             '@KaramelliS  ·  18  ·  Tokat, Türkiye  ·  on GitHub since %s</text>'
             % (tx, SANS, t["ink3"], esc(since)))
    p.append('<text x="%d" y="290" font-family="%s" font-size="23" fill="%s">'
             'I\'d rather speak the protocol than drive a browser.</text>' % (tx, SANS, t["ink"]))

    px = tx
    for label, dot in (("Rust", t["amber"]), ("Node.js", t["olive"]),
                       ("Python", t["amber_hi"]), ("%d public projects" % projects, None)):
        svg, w = pill(t, px, 318, label, dot)
        p += svg
        px += w + 10

    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 1. stats

def build_fields(theme_name, cc, repo_count, peak, opened, private):
    t = THEMES[theme_name]
    H = 222
    cal = cc["contributionCalendar"]
    since = datetime.strptime(opened, "%Y-%m-%d").strftime("%d %b %Y")
    cards = [
        ("contributions", cal["totalContributions"],
         "last 12 months" if private else "public repositories"),
        ("commits", cc["totalCommitContributions"], "authored by me"),
        ("repositories", repo_count, "public, no forks"),
        ("best day", peak, "contributions in 24 hours"),
    ]

    p = head(W, H, "Activity: %d contributions, %d commits, %d repositories, best day %d"
             % (cal["totalContributions"], cc["totalCommitContributions"], repo_count, peak))
    p += plate(t, W, H)
    p += title(t, "activity", "on GitHub since %s" % since)

    gap = 16
    cw = (CONTENT - 3 * gap) / 4
    for i, (label, value, sub) in enumerate(cards):
        x, y = M + i * (cw + gap), 72
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="122" rx="14" fill="%s" '
                 'stroke="%s"/>' % (x, y, cw, t["surface"], t["line"]))
        p.append('<rect x="%.1f" y="%d" width="36" height="3" rx="1.5" fill="url(#amberG)"/>'
                 % (x + 20, y + 18))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>'
                 % (x + 20, y + 44, SANS, t["ink3"], esc(label)))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="40" font-weight="700" '
                 'fill="%s" letter-spacing="-1" style="font-variant-numeric:tabular-nums">'
                 '%s</text>' % (x + 18, y + 88, SANS, t["ink"], format(value, ",")))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                 % (x + 20, y + 110, SANS, t["ink3"], esc(sub)))

    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 2. calendar

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS = ["", "Mon", "", "Wed", "", "Fri", ""]


def build_calendar(theme_name, u):
    """The contribution year. The weeks before the account existed are folded
    into one narrow band that says how many there were, rather than cropped
    away or tiled as hundreds of empty squares."""
    t = THEMES[theme_name]
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    opened = datetime.strptime(u["createdAt"][:10], "%Y-%m-%d").date()
    peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=1)

    def is_live(wk):
        return any(datetime.strptime(d["date"], "%Y-%m-%d").date() >= opened
                   for d in wk["contributionDays"])

    dead = [w for w in weeks if not is_live(w)]
    live = [w for w in weeks if is_live(w)] or weeks

    gap, ch, top = 5, 38, 96
    gx = M + 40
    void_w = 116 if dead else 0
    lx = gx + void_w + (14 if dead else 0)
    cw = (M + CONTENT - lx + gap) / len(live)
    grid_h = 7 * ch - gap
    H = int(top + grid_h + 70)

    total = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    p = head(W, H, "Contribution calendar: %d contributions, best day %d. "
             "%d weeks before the account existed are folded into one band."
             % (total, peak, len(dead)))
    p += plate(t, W, H)
    p += title(t, "contributions", "%s in the last year  ·  best day %d" % (format(total, ","), peak))

    if dead:
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s"/>'
                 % (gx, top, void_w, grid_h, t["surface"]))
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="url(#hatch)" '
                 'opacity="0.6"/>' % (gx, top, void_w, grid_h))
        cy = top + grid_h / 2
        p.append('<rect x="%d" y="%.1f" width="%d" height="64" rx="10" fill="%s" stroke="%s"/>'
                 % (gx + 10, cy - 32, void_w - 20, t["bg"], t["line"]))
        p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="18" font-weight="700" '
                 'fill="%s" text-anchor="middle">%d weeks</text>'
                 % (gx + void_w / 2, cy - 4, SANS, t["ink2"], len(dead)))
        p.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="11" fill="%s" '
                 'text-anchor="middle">before I joined</text>'
                 % (gx + void_w / 2, cy + 16, SANS, t["ink3"]))

    for r in range(7):
        if DAYS[r]:
            p.append('<text x="%d" y="%.1f" font-family="%s" font-size="11" fill="%s">%s</text>'
                     % (M, top + r * ch + 23, SANS, t["ink3"], DAYS[r]))

    seen = set()
    for i, wk in enumerate(live):
        d = datetime.strptime(wk["contributionDays"][0]["date"], "%Y-%m-%d").date()
        if d.month in seen:
            continue
        seen.add(d.month)
        if i == 0 and d.day > 20:
            continue                # a month that starts mid-week; its label would collide
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                 % (lx + i * cw, top - 12, SANS, t["ink3"], MONTHS[d.month - 1]))

    peak_cell = None
    for i, wk in enumerate(live):
        for d in wk["contributionDays"]:
            r = d["weekday"]
            x, y = lx + i * cw, top + r * ch
            day = datetime.strptime(d["date"], "%Y-%m-%d").date()
            cnt = d["contributionCount"]
            if day < opened:
                p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="6" fill="none" '
                         'stroke="%s" stroke-dasharray="3 3"/>'
                         % (x + 0.5, y + 0.5, cw - gap - 1, ch - gap - 1, t["line"]))
                continue
            lvl = 0 if cnt == 0 else 1 + min(3, int(3 * (cnt - 1) / max(1, peak - 1)))
            p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="6" fill="%s"/>'
                     % (x, y, cw - gap, ch - gap, t["heat"][lvl]))
            if cnt == peak and peak_cell is None:
                peak_cell = (x, y)

    if peak_cell:
        x, y = peak_cell
        p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="8" fill="none" '
                 'stroke="%s" stroke-width="2"%s/>'
                 % (x - 3, y - 3, cw - gap + 6, ch - gap + 6, t["amber_hi"],
                    ' filter="url(#glow)"' if t["glow"] else ""))

    ly = top + grid_h + 30
    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">'
             'joined %s</text>' % (M, ly + 12, SANS, t["ink3"], opened.strftime("%d %b %Y")))
    lx0 = W - M - 5 * 22 - 40
    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s" '
             'text-anchor="end">less</text>' % (lx0 - 8, ly + 12, SANS, t["ink3"]))
    for i, c in enumerate(t["heat"]):
        p.append('<rect x="%d" y="%d" width="17" height="17" rx="4" fill="%s"/>'
                 % (lx0 + i * 22, ly - 1, c))
    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">more</text>'
             % (lx0 + 5 * 22 + 4, ly + 12, SANS, t["ink3"]))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 3. timeline

def build_segments(theme_name, projects, lang_colour):
    """Every project on one time axis, from the day its repository was created
    to its last push."""
    t = THEMES[theme_name]
    items = sorted(projects, key=lambda r: r["createdAt"])
    rh = 28
    lab_w = 220
    top = 100
    H = int(top + len(items) * rh + 58)

    lo = min(datetime.strptime(r["createdAt"][:10], "%Y-%m-%d").date() for r in items)
    hi = max(datetime.strptime(r["pushedAt"][:10], "%Y-%m-%d").date() for r in items)
    span = max(1, (hi - lo).days)
    ax, aw = M + lab_w, CONTENT - lab_w - 90

    def px(d):
        return ax + aw * (d - lo).days / span

    p = head(W, H, "Timeline: %d projects between %s and %s" % (len(items), lo, hi))
    p += plate(t, W, H)
    p += title(t, "projects over time",
               "%s → %s" % (lo.strftime("%d %b"), hi.strftime("%d %b %Y")))

    for i in range(0, len(items), 2):
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s" opacity="0.6"/>'
                 % (M - 12, top + i * rh, CONTENT + 24, rh, t["surface"]))

    cur = date(lo.year, lo.month, 1)
    while cur <= hi:
        if cur >= lo:
            x = px(cur)
            p.append('<path d="M%.1f %d v%d" stroke="%s" stroke-dasharray="2 5"/>'
                     % (x + 0.5, top - 6, len(items) * rh + 6, t["line"]))
            p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12" fill="%s">%s</text>'
                     % (x + 6, top - 14, SANS, t["ink3"], MONTHS[cur.month - 1]))
        cur = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1)

    for i, r in enumerate(items):
        y = top + i * rh
        cy = y + rh / 2
        a = datetime.strptime(r["createdAt"][:10], "%Y-%m-%d").date()
        b = datetime.strptime(r["pushedAt"][:10], "%Y-%m-%d").date()
        x0, x1 = px(a), px(b)
        lang = (r["primaryLanguage"] or {}).get("name")
        colour = lang_colour.get(lang, t["tail"])
        p.append('<text x="%d" y="%.1f" font-family="%s" font-size="13.5" fill="%s">%s</text>'
                 % (M, cy + 5, SANS, t["ink2"], esc(r["name"])))
        if x1 - x0 < 12:
            p.append('<circle cx="%.1f" cy="%.1f" r="5.5" fill="%s"/>' % (x0 + 3, cy, colour))
        else:
            p.append('<rect x="%.1f" y="%.1f" width="%.1f" height="10" rx="5" fill="%s"/>'
                     % (x0, cy - 5, x1 - x0, colour))
            p.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"%s/>'
                     % (x1 - 5, cy, colour, ' filter="url(#glow)"' if t["glow"] else ""))
        days = (b - a).days
        p.append('<text x="%d" y="%.1f" font-family="%s" font-size="12.5" fill="%s" '
                 'text-anchor="end">%s</text>'
                 % (W - M, cy + 4.5, SANS, t["ink3"],
                    "%d days" % days if days > 1 else ("1 day" if days else "one day")))

    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">'
             'from the day a repository was created to its last push  ·  '
             'colour is the main language</text>' % (M, H - 22, SANS, t["ink3"]))
    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 4. languages

def kb(n):
    if n >= 1 << 20:
        return "%.1f MB" % (n / (1 << 20))
    if n >= 1 << 10:
        return "%.0f KB" % (n / (1 << 10))
    return "%d B" % n


def _agg(repos):
    agg = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            agg[e["node"]["name"]] = agg.get(e["node"]["name"], 0) + e["size"]
    return agg


def language_colours(theme_name, repos):
    """One colour per language, shared by the timeline and the language chart."""
    t = THEMES[theme_name]
    agg = _agg(repos)
    order = sorted(agg, key=lambda k: -agg[k])
    return {n: (t["ramp"][i] if i < len(t["ramp"]) else t["tail"])
            for i, n in enumerate(order)}


def build_langs(theme_name, repos):
    t = THEMES[theme_name]
    agg = _agg(repos)
    items = sorted(agg.items(), key=lambda kv: -kv[1])
    total = sum(agg.values()) or 1
    colours = language_colours(theme_name, repos)

    bar_y, bar_h = 78, 18
    rows = items[:6]
    per_col = (len(rows) + 1) // 2
    H = bar_y + bar_h + 40 + per_col * 40 + 50

    clip = ('<clipPath id="barClip"><rect x="%d" y="%d" width="%d" height="%d" rx="9"/>'
            '</clipPath>' % (M, bar_y, CONTENT, bar_h))
    p = head(W, H, "Languages: %s of source across %d languages" % (kb(total), len(items)))
    p += plate(t, W, H, clip)
    p += title(t, "languages", "%s of code  ·  %d languages" % (kb(total), len(items)))

    p.append('<g clip-path="url(#barClip)">')
    x = float(M)
    for i, (name, size) in enumerate(items):
        w = CONTENT * size / total
        p.append('<rect x="%.2f" y="%d" width="%.2f" height="%d" fill="%s"/>'
                 % (x, bar_y, w + 0.5, bar_h, colours[name]))
        if i:
            p.append('<rect x="%.2f" y="%d" width="2" height="%d" fill="%s"/>'
                     % (x - 1, bar_y, bar_h, t["bg"]))
        x += w
    p.append("</g>")

    colw = (CONTENT - 48) / 2
    top_share = rows[0][1] / total if rows else 1
    for i, (name, size) in enumerate(rows):
        col, row = divmod(i, per_col)
        x0 = M + col * (colw + 48)
        y = bar_y + bar_h + 48 + row * 40
        share = size / total
        p.append('<circle cx="%.1f" cy="%d" r="6" fill="%s"/>' % (x0 + 6, y - 5, colours[name]))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="15" font-weight="600" '
                 'fill="%s">%s</text>' % (x0 + 22, y, SANS, t["ink"], esc(name)))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                 % (x0 + 150, y, SANS, t["ink3"], kb(size)))
        bx, bw = x0 + 220, colw - 290
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="6" rx="3" fill="%s"/>'
                 % (bx, y - 8, bw, t["line2"]))
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="6" rx="3" fill="%s"/>'
                 % (bx, y - 8, max(6.0, bw * share / top_share), colours[name]))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="14" fill="%s" '
                 'text-anchor="end" style="font-variant-numeric:tabular-nums">%.1f%%</text>'
                 % (x0 + colw, y, SANS, t["ink2"], 100 * share))

    rest = items[len(rows):]
    if rest:
        p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">'
                 'also  %s</text>' % (M, H - 24, SANS, t["ink3"],
                                      esc("  ·  ".join("%s %s" % (n, kb(s)) for n, s in rest))))
    p.append("</svg>")
    return "\n".join(p) + "\n"
