"""Wordmark + descriptor as outlined paths.

bruised.reed  — Cormorant Garamond (OFL) at weight 560, lowercase, the period drawn as an engraver's lozenge.
ART & HERITAGE — EB Garamond (OFL) caps, weight 520, tracked +0.30 em; the ampersand from EB Garamond Italic.
"""
from textpath import text_path, shape, load

WM_FONT, WM_W = "cormorant", 560
DS_FONT, DS_W = "eb", 520


def wordmark(size, x=0, y=0, anchor="start"):
    """Return (word_d, dot_d, width, bounds) for 'bruised.reed'. y is baseline."""
    tt, _ = load(WM_FONT, WM_W)
    upm = tt["head"].unitsPerEm
    s = size / upm
    _, w1, _ = shape(WM_FONT, WM_W, "bruised")
    _, w2, _ = shape(WM_FONT, WM_W, "reed")
    dot_gap = 0.058 * upm  # side bearings around the lozenge
    dot_w = 0.11 * upm
    total = (w1 + 2 * dot_gap + dot_w + w2) * s
    if anchor == "middle":
        x -= total / 2
    elif anchor == "end":
        x -= total
    d1, _, b1 = text_path(WM_FONT, WM_W, "bruised", size, x, y)
    dx = x + (w1 + dot_gap) * s
    d2, _, b2 = text_path(WM_FONT, WM_W, "reed", size, dx + (dot_w + dot_gap) * s, y)
    # lozenge sits on the baseline like a period, slightly taller than wide
    lw, lh = dot_w * s, dot_w * s * 1.32
    cxd, cyd = dx + lw / 2, y - lh / 2
    dot = f"M{cxd:.2f} {cyd - lh/2:.2f} L{cxd + lw/2:.2f} {cyd:.2f} L{cxd:.2f} {cyd + lh/2:.2f} L{cxd - lw/2:.2f} {cyd:.2f} Z"
    bounds = (x, min(b1[1], b2[1]), x + total, max(b1[3], b2[3]))
    return d1 + " " + d2, dot, total, bounds


def descriptor(size, x=0, y=0, anchor="start", tracking=0.30):
    """'ART & HERITAGE' with italic ampersand. Returns (d, width, bounds)."""
    tt, _ = load(DS_FONT, DS_W)
    upm = tt["head"].unitsPerEm
    s = size / upm
    parts = [("ART", DS_FONT), ("&", "ebi"), ("HERITAGE", DS_FONT)]
    space = 0.62 * upm  # generous word space for tracked caps
    widths = []
    for t, f in parts:
        _, w, _ = shape(f, DS_W, t, tracking)
        widths.append(w * s)
    total = sum(widths) + 2 * space * s
    if anchor == "middle":
        x -= total / 2
    elif anchor == "end":
        x -= total
    out, cx = [], x
    lo, hi = 1e9, -1e9
    for (t, f), w in zip(parts, widths):
        sz = size * (1.12 if t == "&" else 1.0)
        d, _, b = text_path(f, DS_W, t, sz, cx, y, tracking=tracking)
        out.append(d)
        lo, hi = min(lo, b[1]), max(hi, b[3])
        cx += w + space * s
    return " ".join(out), total, (x, lo, x + total, hi)
