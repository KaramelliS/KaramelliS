"""Palette and type for every profile asset.

Greens taken from the header's landscape: meadow, pine, leaf, and the sky
blue as the one secondary colour. No glow, no grain, no gradients on text.
"""

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, "
        "Arial, sans-serif")

THEMES = {
    "light": dict(
        bg="#fafbf7",
        surface="#f1f4ec",
        line="#dfe5d6",
        line2="#e9ede2",
        ink="#1c2a1e",
        ink2="#455543",
        ink3="#7a8676",
        accent="#3d7f3a",
        sky="#4f8fc4",
        heat=["#e9eee2", "#c3e0b0", "#8bc777", "#4c9b43", "#26692b"],
        # Languages: forest, sky, leaf, wheat, slate, bark.
        ramp=["#3d7f3a", "#4f8fc4", "#8cbf56", "#c9a45a", "#7d8fa3", "#8a6a4a"],
        tail="#c9cfc1",
    ),
    "dark": dict(
        bg="#0f1512",
        surface="#151d18",
        line="#26302a",
        line2="#1c2520",
        ink="#e7eee4",
        ink2="#b3c0ae",
        ink3="#7d8b79",
        accent="#7cc46a",
        sky="#79b2e0",
        heat=["#19221c", "#1f4a26", "#2e7a33", "#4fae48", "#93dc7c"],
        ramp=["#6cb95c", "#6aa7d8", "#a9d46e", "#d8b56c", "#93a5b9", "#b08a66"],
        tail="#3a4540",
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
    return theme["ink"] if contrast(theme["ink"], bg_hex) >= contrast(theme["bg"], bg_hex) else theme["bg"]
