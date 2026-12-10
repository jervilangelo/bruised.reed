"""Convert text to SVG path outlines using OFL fonts (shaped with HarfBuzz)."""
import io
from functools import lru_cache
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

import os
_FD = os.environ.get("BR_FONT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"))
FONTS = {
    "cormorant": os.path.join(_FD, "CormorantGaramond[wght].ttf"),
    "eb": os.path.join(_FD, "EBGaramond[wght].ttf"),
    "ebi": os.path.join(_FD, "EBGaramond-Italic[wght].ttf"),
}


@lru_cache(None)
def load(name, wght):
    f = TTFont(FONTS[name])
    inst = instancer.instantiateVariableFont(f, {"wght": wght})
    buf = io.BytesIO()
    inst.save(buf)
    data = buf.getvalue()
    return TTFont(io.BytesIO(data)), data


def shape(name, wght, text, tracking=0.0, features=None):
    """Return list of (glyphname, x_offset_units, y_offset_units) and total advance (units)."""
    tt, data = load(name, wght)
    face = hb.Face(data)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, features or {"kern": True, "liga": True})
    order = tt.getGlyphOrder()
    upm = tt["head"].unitsPerEm
    x = 0
    out = []
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        out.append((order[info.codepoint], x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
        if i < n - 1:
            x += tracking * upm
    return out, x, upm


def text_path(name, wght, text, size, x=0, y=0, tracking=0.0, anchor="start", features=None):
    """Return (d, width, bbox) for text with baseline at y. size is px per em."""
    tt, _ = load(name, wght)
    glyphs, adv, upm = shape(name, wght, text, tracking, features)
    s = size / upm
    width = adv * s
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    gs = tt.getGlyphSet()
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    bp = BoundsPen(gs)
    for g, gx, gy in glyphs:
        t = (s, 0, 0, -s, x + gx * s, y - gy * s)
        gs[g].draw(TransformPen(pen, t))
        gs[g].draw(TransformPen(bp, t))
    return pen.getCommands(), width, bp.bounds


def glyph_path(name, wght, glyph_char, size, x, y):
    return text_path(name, wght, glyph_char, size, x, y)
