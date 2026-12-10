"""bruised.reed emblem geometry (line art). All coordinates on a 200 x 260 grid.

Construction
- Arch: outer frame x 12..188, spring line y 100, semicircular head r 88 centred (100,100); sill at y 248.
- Inner rule inset 7 units (r 81). Weight contrast: frame 3.4 / inner rule 1.3 / figure 2.6 / engraved detail 1.5.
- Scene: river lines, skiff heading right with a scroll prow, kneeling pilgrim with raised clasped hands,
  rays of light from upper right, and a bent-but-unbroken reed rising on the left (Matthew 12:20).
"""

INK = "#292822"

W, H = 200, 260
CX, SPRING, R, SILL = 100, 100, 88, 248
INSET = 7


def arch_d(r, bottom, cx=CX, spring=SPRING):
    x0, x1 = cx - r, cx + r
    return f"M{x0} {bottom} V{spring} A{r} {r} 0 0 1 {x1} {spring} V{bottom}"


def arch_closed(r, bottom):
    return arch_d(r, bottom) + " Z"


# ---------------------------------------------------------------- scene parts
FRAME_OUTER = arch_closed(R, SILL)
FRAME_INNER = arch_closed(R - INSET, SILL - INSET)
SILL_LINE = f"M{CX-R-6} {SILL+5} H{CX+R+6}"

# Pilgrim, facing right, kneeling upright in the skiff: hooded cloak, face lifted, hands clasped and raised.
PILGRIM_HEAD = (
    # face in profile, chin lifted: brow, nose, lips, chin, throat
    "M117.2 101.6 C120.4 102.2 122.6 104.2 123.2 107.2 L126 110.6 L123.4 111.6 "
    "C123.9 112.6 123.6 113.4 122.6 113.8 C123.6 116.4 123 119.6 120.4 121.4 C119.6 120 118.8 119.2 117.6 118.6"
)
PILGRIM_CLOAK = (
    # hood over the head, down the back to a trailing hem on the deck
    "M117.2 101.6 C114.5 97.2 108.2 95.8 103.6 99 C98.2 102.8 97 110 98.4 116.4 "
    "C99.4 121 97.6 128 95.2 136 C91.6 148 87 164 79 178 C77 181.6 74.5 185 72 188"
)
PILGRIM_HOOD_EDGE = (
    # inner edge of the hood framing the face, falling onto the shoulder
    "M117.2 101.6 C114.4 104.6 113.6 109.6 114.8 114 C115.8 117.6 117 120 117.8 121.6"
)
PILGRIM_HANDS = (
    # clasped hands held up before the face, fingertips toward the light
    "M127.4 129.6 C127.2 123.4 129 117.4 133.2 112.6 C134.6 118.4 134 124.6 131 130"
)
PILGRIM_ARM = (
    # sleeve: shoulder -> elbow -> wrist, with the hanging cuff
    "M110.5 124 C109.5 132 111 141 116.5 146.5 C121 142.5 125 136.5 127.4 129.6 "
    "M131 130 C130.8 136.5 128.8 142 124.6 146.8"
)
PILGRIM_FRONT = (
    # chest under the arms, then the robe over the knee down to the deck
    "M117.8 121.6 C118.6 124 119.4 126.5 120.6 128.6 "
    "M116.5 146.5 C116.8 154 118.5 160 123 166 C128 172 135 176 139.5 181 C140.6 183 140.6 186 140 188"
)
PILGRIM_HATCH = [
    # engraved shading along the shadowed back of the cloak
    "M101.5 122 C100 138 97 154 91 170",
    "M106 121 C105.5 138 103.5 156 98.5 174",
]

# Skiff heading right; scroll prow at right, low stern at left.
BOAT_HULL = (
    "M56 188 H150 "
    "M50 182.5 C55 196 72 204 99 204 C128 204 148 198 160 185"
)
BOAT_PROW = (
    # prow post rising and curling back (scroll)
    "M160 185 C165.5 177 167.5 167 164.5 159.5 C162 154 155.5 155 155.8 160.5 C156 164.5 160.5 165.5 162 162"
)
BOAT_STERN = "M50 182.5 C48.5 179 46.5 176.5 43.5 175.5"
BOAT_STRAKE = "M60 195.5 C80 199.5 122 199.5 146 192.5"

# River lines: broken around the hull. Rough water ahead (right), calmer astern.
WATER = [
    "M19 202 C25 199.5 31 199.5 36 202 C40 204 44 204 47 202.5",
    "M162 198 C166 195 170 195 174 198 C177 200 179.5 200 181 199",
    "M19 216 C30 212 40 212 52 216 C62 219 70 219 80 215 C92 210 104 211 114 216 C124 220 134 219 144 214 "
    "C152 210 160 209 168 213 C172 215 176 216 181 215",
    "M24 229 C34 225.5 44 225.5 56 229 C66 232 76 232 88 228",
    "M106 229 C118 225.5 128 225.5 140 229 C150 232 160 232 172 228",
    "M48 240 C60 237.5 72 237.5 84 240 M116 240 C128 237.5 140 237.5 152 240",
]
RAPIDS = [
    "M165 207 C168.5 202.5 174 202.5 175.5 206.5 C173.5 205 170.5 205.5 169.5 208",
    "M150 208 C153 205 157 205 158.5 208",
]

# Light from upper right: short engraved rays aimed at the lifted face; storm lines upper left.
_FX, _FY = 124, 106  # focal point (the face)
def _ray(angle_deg, r0, r1):
    import math
    a = math.radians(angle_deg)
    x0, y0 = _FX + r0 * math.cos(a), _FY - r0 * math.sin(a)
    x1, y1 = _FX + r1 * math.cos(a), _FY - r1 * math.sin(a)
    return f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}"
RAYS = [_ray(a, 30, 30 + L) for a, L in [(15, 16), (30, 26), (45, 34), (60, 34), (75, 26)]]
CLOUDS = [  # engraved sky hatching, upper left (the storm the light breaks through)
    "M38 66 C44 64.6 52 64.6 58 66", "M30 74 C40 72.4 54 72.4 64 74", "M27 82 C36 80.6 48 80.6 58 82",
    "M28 90 C34 89 42 89 48 90",
]

# The bruised reed: rises from the water astern, cracked at a node and bowed, not broken.
REED = [
    "M34 202 C34.5 184 35.5 164 37 146",                 # lower stalk
    "M37.6 141.5 C40 128 44.5 117 51 108.5",             # upper stalk, leaning after the bend
    # plume bowing forward
    "M51 108.5 C54 104.5 58.5 102.5 63 103 M51 108.5 C55 106.5 59.5 106.5 63.5 108.5 M51 108.5 C53.5 103 57.5 99 62 98",
    # long leaves
    "M35.2 178 C30.5 166 27 152 26 134 C29.5 150 32.5 163 36 174",
    "M36.2 160 C41 150 46.5 143 53 139 C47.5 145 42.5 152 37 163",
]
REED_NODE = "M34 144.6 L40.8 142.6"

STROKES = {
    "frame": 3.4,
    "rule": 1.3,
    "figure": 2.6,
    "boat": 2.6,
    "detail": 1.5,
    "reed": 2.0,
}


def group(gid, paths, sw, ink=INK, extra=""):
    if isinstance(paths, str):
        paths = [paths]
    body = "".join(f'<path d="{p}"/>' for p in paths)
    return (
        f'<g id="{gid}" fill="none" stroke="{ink}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"{extra}>{body}</g>'
    )


_base_group = group


def emblem_groups(ink=INK, accent=None, k=1.0):
    """Return the grouped SVG body for the full-detail emblem. k scales stroke weights (reversed versions)."""
    accent = accent or ink
    g = []
    def group(gid, paths, sw, ink=ink, extra=""):
        return _base_group(gid, paths, round(sw * k, 2), ink, extra)
    g.append(group("arch-frame", [FRAME_OUTER], STROKES["frame"], ink))
    g.append(group("arch-rule", [FRAME_INNER, SILL_LINE], STROKES["rule"], ink))
    g.append(group("light-rays", RAYS, 1.2, accent))
    g.append(group("storm-lines", CLOUDS, 1.1, ink))
    g.append(group("river", WATER + RAPIDS, STROKES["detail"], ink))
    g.append(group("reed", REED + [REED_NODE], STROKES["reed"], ink))
    g.append(group("boat", [BOAT_HULL, BOAT_PROW, BOAT_STERN, BOAT_STRAKE], STROKES["boat"], ink))
    g.append(
        '<g id="pilgrim-figure">'
        + group("pilgrim-cloak", [PILGRIM_CLOAK], STROKES["figure"], ink)
        + group("pilgrim-head", [PILGRIM_HEAD, PILGRIM_HOOD_EDGE], STROKES["figure"], ink)
        + group("pilgrim-hands", [PILGRIM_ARM, PILGRIM_HANDS], STROKES["figure"], ink)
        + group("pilgrim-body", [PILGRIM_FRONT], STROKES["figure"], ink)
        + group("pilgrim-shading", PILGRIM_HATCH, 1.2, ink)
        + "</g>"
    )
    return "\n".join(g)


def svg(body, w=W, h=H, title="bruised.reed emblem", vb=None):
    vb = vb or f"0 0 {w} {h}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" '
        f'aria-labelledby="t"><title id="t">{title}</title>\n{body}\n</svg>\n'
    )


if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(svg(emblem_groups()))


# ---------------------------------------------------------------- small-size mark (filled silhouette)
SM_FIGURE = (
    "M72 188 C74.5 185 77 181.6 79 178 C87 164 91.6 148 95.2 136 C97.6 128 99.4 121 98.4 116.4 "
    "C97 110 98.2 102.8 103.6 99 C108.2 95.8 114.5 97.2 117.2 101.6 C120.4 102.2 122.6 104.2 123.2 107.2 "
    "L126 110.6 L123.4 111.6 C123.9 112.6 123.6 113.4 122.6 113.8 C123.6 116.4 123 119.6 120.4 121.4 "
    "L127.4 129.6 C127.2 123.4 129 117.4 133.2 112.6 C134.6 118.4 134 124.6 131 130 "
    "C130.8 136.5 128.8 142 124.6 146.8 L119 150 C119.5 156 120.5 161 124 166 "
    "C128.5 172 135 176 139.5 181 C140.6 183 140.6 186 140 188 Z"
)
SM_HULL = "M46 181 H160 C150 197 128 205 99 205 C72 205 54 197 46 181 Z"
SM_PROW = "M158 184 C164 176 166.5 167 164 160 C162 154.5 155.8 155.5 156 160.5"
SM_WATER = "M38 220 C50 215 62 215 74 220 C88 226 102 226 116 220 C130 214 146 214 162 220"
SM_T = "translate(100 180) scale(1.18) translate(-100 -180)"
SM_RAYS = [_ray(a, 29, 29 + L) for a, L in [(30, 12), (45, 16), (60, 16), (75, 12)]]


def small_mark_groups(ink=INK, accent=None, rays=True, frame_sw=11):
    accent = accent or ink
    g = [group("arch-frame", [arch_closed(R - 2, SILL)], frame_sw, ink)]
    inner = [group("light-rays", SM_RAYS, 4.4, accent)] if rays else []
    inner += [group("river", [SM_WATER], 5.2, ink),
             f'<g id="boat" fill="{ink}"><path d="{SM_HULL}"/></g>',
             group("boat-prow", [SM_PROW], 5.2, ink),
             f'<g id="pilgrim-figure" fill="{ink}"><path d="{SM_FIGURE}"/></g>']
    g.append(f'<g id="scene" transform="{SM_T}">' + "".join(inner) + "</g>")
    return "\n".join(g)


def favicon_groups(bg=INK, fg="#EAE4D7"):
    """Solid arch with the pilgrim and skiff knocked out — for 16-48 px."""
    return "\n".join([
        f'<g id="arch-frame" fill="{bg}"><path d="{arch_closed(R + 2, SILL + 4)}"/></g>',
        f'<g id="scene" transform="{SM_T}">',
        f'<g id="pilgrim-figure" fill="{fg}"><path d="{SM_FIGURE}"/></g>',
        f'<g id="boat" fill="{fg}"><path d="{SM_HULL}"/></g>',
        group("boat-prow", [SM_PROW], 6, fg),
        group("river", [SM_WATER], 6, fg),
        "</g>",
    ])
