"""Palette and type for every profile asset.

The colours are taken from the profile photo: a car at night, a sodium
streetlight, a dark olive parka. The dark theme is that photo; the light theme
is the same palette on warm paper, so the pair still reads as one thing.
"""

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, "
        "Arial, sans-serif")

THEMES = {
    "dark": dict(
        bg="#110e0b",
        bg_top="#1a1510",
        bg_bot="#0b0907",
        surface="#1c1712",
        line="#2e261d",
        line2="#231d17",
        ink="#f3e9da",
        ink2="#c2b29c",
        ink3="#8b7a65",
        amber="#f2a24e",      # the streetlight
        amber_hi="#ffd393",
        olive="#7c7a52",      # the parka
        heat=["#231d17", "#4d3621", "#8d5c2c", "#d68d40", "#ffc77d"],
        ramp=["#ffb866", "#e0883a", "#b98650", "#948058", "#757049", "#5e554a"],
        tail="#4a4239",
        wm_top="#fff3e0",
        wm_bot="#f2a24e",
        glow=1.0,
        grain=0.09,
    ),
    "light": dict(
        bg="#f6efe4",
        bg_top="#faf5ec",
        bg_bot="#efe5d5",
        surface="#efe6d7",
        line="#ddd0bc",
        line2="#e8dece",
        ink="#1e1813",
        ink2="#5b4b3b",
        ink3="#8a7661",
        amber="#c0661c",
        amber_hi="#e39a4a",
        olive="#6b6a45",
        heat=["#e9dfcf", "#efcd9e", "#e0a364", "#c47432", "#8e4a14"],
        ramp=["#b5601b", "#d68a42", "#a57c51", "#887752", "#6d6b48", "#a09282"],
        tail="#bfb2a0",
        wm_top="#2a211a",
        wm_bot="#9a4f14",
        glow=0.0,
        grain=0.05,
    ),
}


def rel_lum(hexstr):
    c = [int(hexstr[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def on(bg_hex, theme):
    """Text colour for something sitting on `bg_hex`: the theme's ink or its
    page colour, whichever reads better."""
    return theme["ink"] if contrast(theme["ink"], bg_hex) >= contrast(theme["bg"], bg_hex) else theme["bg"]
