"""Build the bruised.reed logo system into assets/branding/.

Outputs (per lockup): stroke-based SVG masters (editable/animatable) in svg/ ; outlined copies are made
afterwards by outline.sh (Inkscape stroke-to-path) into svg/outlined/.
"""
import os, sys
import emblem as E
import hill as H
from wordmark import wordmark, descriptor

ROOT = sys.argv[1] if len(sys.argv) > 1 else "out"
SVG = os.path.join(ROOT, "svg")
os.makedirs(SVG, exist_ok=True)

PARCHMENT, CHARCOAL, GOLD, OLIVE, OXBLOOD = "#EAE4D7", "#292822", "#99815B", "#454B39", "#592E32"

# colourway: (ink, accent, stroke factor, background-for-preview)
WAYS = {
    "charcoal": (CHARCOAL, CHARCOAL, 1.0, PARCHMENT),     # one-colour, light backgrounds
    "color": (CHARCOAL, GOLD, 1.0, PARCHMENT),            # two-colour: charcoal + antique-gold accents
    "reversed": (PARCHMENT, GOLD, 0.9, CHARCOAL),         # dark backgrounds (thinned 10 %)
    "black": ("#000000", "#000000", 1.0, "#FFFFFF"),
    "white": ("#FFFFFF", "#FFFFFF", 0.9, "#000000"),
}


def doc(body, w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" '
            f'role="img" aria-labelledby="title"><title id="title">{title}</title>\n{body}\n</svg>\n')


def emblem_at(x, y, scale, ink, accent, k, small=False):
    inner = H.small_mark_groups(ink, accent) if small else H.emblem_groups(ink, accent, k / 1.0 if scale >= 1 else k / scale ** 0.25)
    return f'<g id="emblem" transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})">\n{inner}\n</g>'


def wordmark_group(size, x, y, ink, accent, anchor):
    d, dot, w, b = wordmark(size, x, y, anchor)
    return (f'<g id="wordmark" fill="{ink}"><path id="wordmark-letters" d="{d}"/>'
            f'<path id="wordmark-point" fill="{accent}" d="{dot}"/></g>'), w, b


def descriptor_group(size, x, y, ink, anchor, rules=0, rule_color=None):
    d, w, b = descriptor(size, x, y, anchor)
    extra = ""
    if rules:
        mid = (b[1] + b[3]) / 2
        gap = size * 0.9
        x0, x1 = b[0] - gap, b[2] + gap
        extra = (f'<path d="M{x0 - rules:.1f} {mid:.1f} H{x0:.1f} M{x1:.1f} {mid:.1f} H{x1 + rules:.1f}" '
                 f'fill="none" stroke="{rule_color or ink}" stroke-width="{size*0.07:.2f}" stroke-linecap="round"/>')
    return f'<g id="brand-descriptor" fill="{ink}"><path d="{d}"/>{extra}</g>', w, b


def primary(way):
    ink, acc, k, _ = WAYS[way]
    W = 420
    em_s = 1.0
    parts = [emblem_at((W - 200) / 2, 10, em_s, ink, acc, k)]
    wm, ww, wb = wordmark_group(66, W / 2, 342, ink, acc, "middle")
    ds, dw, db = descriptor_group(15.5, W / 2, 382, ink, "middle", rules=34, rule_color=acc)
    parts += [wm, ds]
    return doc("\n".join(parts), W, 400, "bruised.reed — Art &amp; Heritage (primary logo)")


def secondary(way):
    ink, acc, k, _ = WAYS[way]
    W = 360
    parts = [f"<g id=\"emblem\" transform=\"translate({(W-120)/2:.1f} 8) scale(0.6)\">" + H.small_mark_groups(ink, acc, frame_sw=8.5) + "</g>"]
    wm, ww, wb = wordmark_group(58, W / 2, 222, ink, acc, "middle")
    ds, dw, db = descriptor_group(13.5, W / 2, 256, ink, "middle")
    parts += [wm, ds]
    return doc("\n".join(parts), W, 272, "bruised.reed — Art &amp; Heritage (secondary stacked logo)")


def horizontal(way):
    ink, acc, k, _ = WAYS[way]
    H = 190
    sc = 170 / 260
    ex = 10
    parts = [emblem_at(ex, 10, sc, ink, acc, k)]
    x0 = ex + 200 * sc + 30
    wm, ww, wb = wordmark_group(74, x0, 108, ink, acc, "start")
    ds, dw, db = descriptor_group(15.5, x0 + 3, 146, ink, "start")
    rule = (f'<path id="divider" d="M{x0 - 15:.1f} 38 V158" fill="none" stroke="{acc}" stroke-width="1.2"/>')
    parts += [rule, wm, ds]
    W = x0 + max(ww, dw) + 14
    return doc("\n".join(parts), W, H, "bruised.reed — Art &amp; Heritage (horizontal logo)")


def symbol(way):
    ink, acc, k, _ = WAYS[way]
    return doc(H.emblem_groups(ink, acc, k), 200, 260, "bruised.reed emblem")


def small(way):
    ink, acc, k, _ = WAYS[way]
    return doc(H.small_mark_groups(ink, acc), 200, 260, "bruised.reed small-size mark")


def word_only(way):
    ink, acc, k, _ = WAYS[way]
    wm, ww, wb = wordmark_group(80, 12, 74, ink, acc, "start")
    return doc(wm, ww + 24, 100, "bruised.reed wordmark")


def word_desc(way):
    ink, acc, k, _ = WAYS[way]
    wm, ww, wb = wordmark_group(80, 12 + 0, 74, ink, acc, "start")
    cx = 12 + ww / 2
    ds, dw, db = descriptor_group(17, cx, 118, ink, "middle")
    return doc(wm + "\n" + ds, ww + 24, 134, "bruised.reed — Art &amp; Heritage wordmark lockup")


def favicon():
    body = H.favicon_groups(CHARCOAL, PARCHMENT)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-36 -6 272 272" width="256" height="256" role="img" '
            f'aria-labelledby="title"><title id="title">bruised.reed favicon</title>\n{body}\n</svg>\n')


def avatar(bg=OXBLOOD):
    body = H.small_mark_groups(PARCHMENT, GOLD, frame_sw=9)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" '
            f'aria-labelledby="title"><title id="title">bruised.reed avatar</title>'
            f'<rect width="512" height="512" fill="{bg}"/>'
            f'<g transform="translate(256 262) scale(1.32) translate(-100 -130)">{body}</g></svg>\n')


LOCKUPS = {
    "primary": primary,
    "secondary-stacked": secondary,
    "horizontal": horizontal,
    "emblem": symbol,
    "mark-small": small,
    "wordmark": word_only,
    "wordmark-descriptor": word_desc,
}

if __name__ == "__main__":
    for name, fn in LOCKUPS.items():
        for way in WAYS:
            open(os.path.join(SVG, f"bruisedreed-{name}-{way}.svg"), "w").write(fn(way))
    open(os.path.join(SVG, "bruisedreed-favicon.svg"), "w").write(favicon())
    open(os.path.join(SVG, "bruisedreed-avatar-oxblood.svg"), "w").write(avatar(OXBLOOD))
    open(os.path.join(SVG, "bruisedreed-avatar-olive.svg"), "w").write(avatar(OLIVE))
    print("built", len(os.listdir(SVG)), "svgs")
