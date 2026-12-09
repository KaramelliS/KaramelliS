#!/usr/bin/env python3
"""The five profile figures, drawn twice — once for GitHub's dark theme, once
for its light one.

The header is a pixel-art landscape (see pixelscene.py); the rest are plain
charts in the same greens. Every number is read live from the GitHub API.

Rule kept from the first version: the static frame must already be correct.
Nothing here relies on animation, and nothing is decoration for its own sake —
no glow, no grain, no gradient text.
"""

from datetime import date, datetime

import pixelscene
from theme import SANS, THEMES, esc

W = 1200
M = 56
CONTENT = W - 2 * M         # 1088
R = 16


# --------------------------------------------------------------------------- chrome

def head(w, h, label):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" '
            'height="%d" role="img" aria-label="%s">' % (w, h, w, h, esc(label))]


def plate(t, w, h, extra_defs=""):
    return ['<defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" '
            'patternTransform="rotate(45)"><rect width="1.4" height="8" fill="%s"/></pattern>'
            '%s</defs>' % (t["line"], extra_defs),
            '<rect x="0.75" y="0.75" width="%.1f" height="%.1f" rx="%.1f" fill="%s" '
            'stroke="%s" stroke-width="1.5"/>' % (w - 1.5, h - 1.5, R - 0.75, t["bg"], t["line"])]


def title(t, text, right=None, y=48):
    out = ['<rect x="%d" y="%d" width="8" height="8" fill="%s"/>' % (M, y - 9, t["accent"]),
           '<text x="%d" y="%d" font-family="%s" font-size="16" font-weight="600" '
           'fill="%s">%s</text>' % (M + 18, y, SANS, t["ink"], esc(text))]
    if right:
        out.append('<text x="%d" y="%d" font-family="%s" font-size="13" fill="%s" '
                   'text-anchor="end">%s</text>' % (W - M, y, SANS, t["ink3"], esc(right)))
    return out


# --------------------------------------------------------------------------- 0. header

def build_header(theme_name, u, projects):
    """The landscape, with the name in a pixel font over the sky. The picture
    is the same in both themes; only the card's edge follows the theme."""
    t = THEMES[theme_name]
    H = 400
    since = datetime.strptime(u["createdAt"][:10], "%Y-%m-%d").strftime("%b %Y")
    tx = pixelscene.TEXT

    p = head(W, H, "Berkay, @KaramelliS — 18, Tokat, Türkiye. "
             "I'd rather speak the protocol than drive a browser. "
             "A pixel-art landscape: mountains, a pine forest, a pond and a meadow.")
    p.append('<defs><clipPath id="card"><rect width="%d" height="%d" rx="%d"/></clipPath></defs>'
             % (W, H, R))
    p.append('<g clip-path="url(#card)">')
    p.append(pixelscene.scene())
    p.append("</g>")
    p.append('<rect x="0.75" y="0.75" width="%.1f" height="%.1f" rx="%.1f" fill="none" '
             'stroke="%s" stroke-width="1.5"/>' % (W - 1.5, H - 1.5, R - 0.75, t["line"]))

    p.append(pixelscene.pixel_word("BERKAY", M, 92, 12, tx["name"]))
    p.append('<text x="%d" y="214" font-family="%s" font-size="16" fill="%s">'
             '@KaramelliS  ·  18  ·  Tokat, Türkiye</text>' % (M, SANS, tx["sub"]))
    p.append('<text x="%d" y="256" font-family="%s" font-size="22" font-weight="500" '
             'fill="%s">I\'d rather speak the protocol than drive a browser.</text>'
             % (M, SANS, tx["body"]))
    p.append('<text x="%d" y="290" font-family="%s" font-size="14" fill="%s">'
             'Rust, Node.js and Python  ·  %d public projects  ·  on GitHub since %s</text>'
             % (M, SANS, tx["meta"], projects, esc(since)))

    p.append("</svg>")
    return "\n".join(p) + "\n"


# --------------------------------------------------------------------------- 1. stats

def build_fields(theme_name, cc, repo_count, peak, opened, private):
    t = THEMES[theme_name]
    H = 214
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
        x, y = M + i * (cw + gap), 70
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="112" rx="12" fill="%s" '
                 'stroke="%s"/>' % (x, y, cw, t["surface"], t["line"]))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="13" fill="%s">%s</text>'
                 % (x + 20, y + 30, SANS, t["ink3"], esc(label)))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="38" font-weight="700" '
                 'fill="%s" letter-spacing="-0.5" style="font-variant-numeric:tabular-nums">'
                 '%s</text>' % (x + 19, y + 74, SANS, t["ink"], format(value, ",")))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                 % (x + 20, y + 97, SANS, t["ink3"], esc(sub)))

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
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s"/>'
                 % (gx, top, void_w, grid_h, t["surface"]))
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="url(#hatch)"/>'
                 % (gx, top, void_w, grid_h))
        cy = top + grid_h / 2
        p.append('<rect x="%d" y="%.1f" width="%d" height="64" rx="8" fill="%s" stroke="%s"/>'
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
            continue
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
                p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="3" fill="none" '
                         'stroke="%s" stroke-dasharray="3 3"/>'
                         % (x + 0.5, y + 0.5, cw - gap - 1, ch - gap - 1, t["line"]))
                continue
            lvl = 0 if cnt == 0 else 1 + min(3, int(3 * (cnt - 1) / max(1, peak - 1)))
            p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="3" fill="%s"/>'
                     % (x, y, cw - gap, ch - gap, t["heat"][lvl]))
            if cnt == peak and peak_cell is None:
                peak_cell = (x, y)

    if peak_cell:
        x, y = peak_cell
        p.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%d" rx="5" fill="none" '
                 'stroke="%s" stroke-width="2"/>'
                 % (x - 3, y - 3, cw - gap + 6, ch - gap + 6, t["ink2"]))

    ly = top + grid_h + 30
    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s">'
             'joined %s</text>' % (M, ly + 12, SANS, t["ink3"], opened.strftime("%d %b %Y")))
    lx0 = W - M - 5 * 22 - 40
    p.append('<text x="%d" y="%d" font-family="%s" font-size="12" fill="%s" '
             'text-anchor="end">less</text>' % (lx0 - 8, ly + 12, SANS, t["ink3"]))
    for i, c in enumerate(t["heat"]):
        p.append('<rect x="%d" y="%d" width="17" height="17" rx="3" fill="%s"/>'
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
        p.append('<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s"/>'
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
            p.append('<rect x="%.1f" y="%.1f" width="10" height="10" rx="2" fill="%s"/>'
                     % (x0 - 2, cy - 5, colour))
        else:
            p.append('<rect x="%.1f" y="%.1f" width="%.1f" height="10" rx="2" fill="%s"/>'
                     % (x0, cy - 5, x1 - x0, colour))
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

    bar_y, bar_h = 78, 16
    rows = items[:6]
    per_col = (len(rows) + 1) // 2
    H = bar_y + bar_h + 40 + per_col * 40 + 50

    clip = ('<clipPath id="barClip"><rect x="%d" y="%d" width="%d" height="%d" rx="4"/>'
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
        p.append('<rect x="%.1f" y="%d" width="11" height="11" rx="2" fill="%s"/>'
                 % (x0, y - 10, colours[name]))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="15" font-weight="600" '
                 'fill="%s">%s</text>' % (x0 + 22, y, SANS, t["ink"], esc(name)))
        p.append('<text x="%.1f" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                 % (x0 + 150, y, SANS, t["ink3"], kb(size)))
        bx, bw = x0 + 220, colw - 290
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="6" rx="2" fill="%s"/>'
                 % (bx, y - 8, bw, t["line2"]))
        p.append('<rect x="%.1f" y="%d" width="%.1f" height="6" rx="2" fill="%s"/>'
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
