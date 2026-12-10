"""bruised.reed emblem, revision 2: Christian climbing the Hill Difficulty (The Pilgrim's Progress).

Grid 200 x 260 (unchanged from revision 1 so every lockup keeps its proportions).
- Arch: outer r 88 centred (100,100), sill y 248; inner rule inset 7 (unchanged).
- Mountain: ridge rises from the lower left to a summit at upper right (148,50), framed by the arch head.
- Path: a winding band, tapering with height, from the foot of the arch to the summit.
- Christian: side profile facing right, leaning into the slope, capotain hat, long coat with belt,
  staff planted uphill, other hand pressing on his knee (exhaustion), small satchel for his Roll.
- Hope: a few antique-gold rays behind the summit.
Weights: frame 3.4 / rule 1.3 / figure 2.2 / landscape 1.5 / hatching 0.9-1.1.
"""
import math
from emblem import arch_closed, CX, R, SILL, INSET, INK

FRAME_OUTER = arch_closed(R, SILL)
FRAME_INNER = arch_closed(R - INSET, SILL - INSET)
SILL_LINE = f"M{CX-R-6} {SILL+5} H{CX+R+6}"


# ------------------------------------------------------------------ helpers
def catmull(points, closed=False):
    """Smooth cubic path through points (Catmull-Rom -> Bezier)."""
    p = points
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}"
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i > 0 else p[i]
        p1, p2 = p[i], p[i + 1]
        p3 = p[i + 2] if i + 2 < len(p) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


def offset_line(center, widths, side):
    pts = []
    for i, (x, y) in enumerate(center):
        a = center[max(i - 1, 0)]
        b = center[min(i + 1, len(center) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        n = math.hypot(tx, ty) or 1
        nx, ny = -ty / n, tx / n
        w = widths[i] / 2 * side
        pts.append((x + nx * w, y + ny * w))
    return pts


# ------------------------------------------------------------------ landscape
RIDGE = catmull([(19, 176), (34, 160), (52, 136), (74, 112), (96, 92), (118, 74), (136, 60), (148, 50),
                 (158, 56), (170, 66), (181, 76)])
# a lower shoulder of the hill on the left, giving depth
SHOULDER = catmull([(19, 206), (34, 196), (50, 188), (62, 184)])

# path centre line: from the foot of the arch, past Christian, switchback, to the summit
PATH_C = [(58, 241), (64, 222), (78, 204), (104, 194), (132, 184), (156, 172), (168, 158), (162, 144),
          (150, 134), (148, 118), (152, 100), (148, 84), (148, 68), (149, 56)]
PATH_W = [34, 30, 26, 22, 19, 16, 13, 11, 9.5, 8, 6.5, 5, 3.6, 2.2]


def _bez(p0, c1, c2, p1, t):
    u = 1 - t
    return (u**3*p0[0] + 3*u*u*t*c1[0] + 3*u*t*t*c2[0] + t**3*p1[0],
            u**3*p0[1] + 3*u*u*t*c1[1] + 3*u*t*t*c2[1] + t**3*p1[1])


def sample(points, n=14):
    out = []
    p = points
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i > 0 else p[i]
        p1, p2 = p[i], p[i + 1]
        p3 = p[i + 2] if i + 2 < len(p) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        for j in range(n):
            out.append(_bez(p1, c1, c2, p2, j / n))
    out.append(p[-1])
    return out


def inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def cut(points, polys, step=3):
    """Sample a smooth line, drop the parts hidden behind the figure, re-smooth each visible run."""
    pts = sample(points)
    runs, cur = [], []
    for p in pts:
        if any(inside(p, q) for q in polys):
            if len(cur) > 1:
                runs.append(cur)
            cur = []
        else:
            cur.append(p)
    if len(cur) > 1:
        runs.append(cur)
    out = []
    for r in runs:
        sub = r[::step]
        if sub[-1] != r[-1]:
            sub.append(r[-1])
        out.append(catmull(sub) if len(sub) > 2 else f"M{sub[0][0]:.1f} {sub[0][1]:.1f} L{sub[-1][0]:.1f} {sub[-1][1]:.1f}")
    return " ".join(out)

ROCKS = [
    # faceted boulders beside the lower path
    "M24 238 L27 228 L35 221 L45 220 L52 226 L55 238", "M35 221 L38 230 L37 238",
    "M120 238 L123 231 L131 227 L139 229 L143 238", "M131 227 L132 238",
    "M160 238 L162 228 L170 221 L181 220", "M170 221 L171 238",
    # crag beside the switchback
    "M172 186 L174 176 L179 168 L181 167",
    "M112 154 L115 148 L121 146 L126 149 L127 155",
    # crag below the summit, right flank
    "M160 128 L164 120 L170 117 L176 119",
]
def _flank():
    """Engraved shading hanging from the ridge: short parallel strokes on the hill's shadowed left flank."""
    pts = sample([(19, 176), (34, 160), (52, 136), (74, 112), (96, 92), (118, 74), (136, 60), (148, 50)], 10)
    out = []
    for i in range(4, len(pts) - 3, 3):
        x, y = pts[i]
        L = 7 + 3 * ((i // 3) % 2)
        out.append(f"M{x + 1.4:.1f} {y + 2.4:.1f} l{-L * 0.34:.1f} {L * 0.94:.1f}")
    return out


FLANK = _flank()

ROCK_HATCH = [
    "M47 223 L50 236", "M50.5 225 L52.5 236", "M43.5 222.5 L46.5 236",
    "M136 230 L138.5 237", "M139 231.5 L141 237", "M133 229 L135.5 237",
    "M174 223 L174.5 237", "M177.5 221.5 L178 237",
    "M176 174 L177 184", "M179 170 L179.5 182",
    "M122 149 L123.5 154",
]
VEGETATION = [
    # bruised reed tuft at lower left (the brand's root image), one stem bent at a node
    "M60 238 C60.5 226 61.5 216 63 206", "M63.2 201.6 C65.5 194 69 188 73.5 184", "M61 203.8 L65.4 202.6",
    "M58 238 C56 230 55.8 224 56.5 218", "M62 238 C66 231 69 227 73 224",
    # sparse grass tufts on the slope
    "M150 204 l2 -6 M153 204 l0.5 -7 M156 204 l-1 -6",
    "M40 190 l1.6 -5 M43 190 l0 -6 M46 190 l-1.4 -5",
]
SKY = [  # engraved sky hatching, upper left
    "M44 70 C52 68.6 62 68.6 70 70", "M34 78 C46 76.4 62 76.4 74 78", "M30 86 C40 84.6 52 84.6 62 86",
    "M32 94 C38 93 46 93 52 94",
]
SUMMIT = (148, 50)


def _ray(angle_deg, r0, r1, c=SUMMIT):
    a = math.radians(angle_deg)
    return (f"M{c[0] + r0*math.cos(a):.1f} {c[1] - r0*math.sin(a):.1f} "
            f"L{c[0] + r1*math.cos(a):.1f} {c[1] - r1*math.sin(a):.1f}")


LIGHT = [_ray(a, 9, 9 + L) for a, L in [(30, 11), (60, 15), (90, 17), (120, 15), (150, 11)]]

# ------------------------------------------------------------------ Christian
# Costume after the classic engraved Christian: bare head with curly hair, short belted tunic with a ragged hem,
# bare legs and feet, a burden sack on his back with a strap across the chest, the Book in his near hand.
# Pose: climbing, ~28 degree lean; rear foot (80,201), front foot on the higher step (124,189); staff planted ahead.
P_HEAD = [
    # face in profile: forehead, brow, nose, lips, chin, jaw, throat
    "M128.2 114.8 C129.4 116.2 130 117.8 130 119.2 L132.8 122.6 L130.6 123.4 "
    "C131 124.2 130.8 124.8 130.2 125.2 C130.6 126.4 130.2 127.6 129.2 128.2 C127.6 129 126 129.2 124.6 129",
    "M124.6 129 C125 130.6 125.4 132 126 133.4",
    # ear
    "M122.6 119.6 C121 119.8 120.6 122.4 122.2 123.4",
]
P_HAIR = [
    # curly hair: scalloped crown from the forehead round to the nape
    "M128.2 114.8 C127.6 112.6 125.6 111.6 123.8 112.4 C122.8 110.8 120.2 110.8 119.2 112.6 "
    "C117.4 112.4 116 114.2 116.8 116 C115.2 117 115 119.2 116.4 120.2 C115.4 121.6 115.8 123.6 117.4 124.2 "
    "C117 125.6 117.6 127 118.8 127.4",
    "M121 114.8 C122.4 114 124.2 114.2 125.2 115.4 M118.6 117.8 C119.8 117 121.2 117.2 121.8 118.4",
]
P_COAT = [
    # tunic front: throat, chest, waist; skirt over the raised thigh
    "M126 133.4 C125.4 138.4 123.4 144 120.4 149 C118.6 152 116.8 154.8 115.4 157",
    "M115.4 157 C118 159.6 120.4 162.6 122 166.2",
    # tunic back under the burden, down to the hip and skirt
    "M104.4 156.4 C101.6 158.6 99.2 161 97.6 163.6 C95.8 166.6 94.4 170.4 92.8 174.6",
    # ragged hem
    "M92.8 174.6 L95 173.4 L96.2 176.2 L98.6 173.6 L101.4 174.8 L103.2 172.4 L104.6 175.2 L107.8 172.6 "
    "L109.4 173.2 L111.4 170.8 L113 172.6 L115.6 170.2 L118.6 170.4 L120 167.8 L122 166.2",
    # rope belt with a hanging knot
    "M99.8 160.8 C104.6 160.4 110.4 158.8 115.4 157",
    "M110.4 158.8 C110.8 161.6 110.6 164.4 109.8 167",
    # neckline
    "M121.2 132.2 C122.6 134 124.2 134.6 126 133.4",
]
P_COAT_HATCH = [
    # tunic folds and shading
    "M106.8 160.8 L103.4 172.4", "M103 162.2 L100.2 172", "M113.6 160.2 L111.6 169.4",
    "M118.6 140.8 L116.4 148.6",
]
P_SATCHEL = [
    # the burden: a heavy, lumpy sack slung on his back, gathered and tied near the shoulder
    "M118.4 131.4 C117.4 128 116.4 125.6 115 124 C111.4 119.8 105.4 118.2 100.4 120 C97.4 121 95.8 123.4 94.6 125.6 "
    "C91.4 127.6 89.6 131.8 89.8 136.6 C90 140 89.2 143.4 90.6 147 C92.4 151.6 96.6 155.6 101.4 156.4 "
    "C104.4 156.8 107.4 155.6 109.6 153.4 C111.2 151.8 112.4 149.6 113.4 147",
    # tied mouth of the sack
    "M113.2 121.6 C114.8 120.8 116.4 121.4 117 122.8 M115 124 C116.6 123.2 117.8 123.6 118.4 124.6",
    # engraved folds and shading on the shadowed side of the sack
    "M92.8 137.6 C93 143.4 95.6 149 100.4 152.6", "M95.4 130.4 C94.8 137 96.4 143.8 101 148.6",
    "M99 125.6 C98.2 131.6 99.2 137.8 102.8 142.8",
    # strap across the chest
    "M121.4 133.2 C119 140.6 116.6 148 113.4 155.6",
]
P_ARMS = [
    # forward arm: short sleeve, bare forearm reaching to the staff
    "M121.4 135.6 C123.4 139.4 125.4 142.6 127.8 145.2",
    "M127.8 145.2 C130.8 145.6 134 145 137 143.8",
    "M126 148.6 C129.6 149.4 133.4 148.8 137.2 147.4",
    "M125.4 143.6 L127 149",  # sleeve edge
    "M137 143.8 C138 141.8 140.4 141.6 141.4 143.2 C142.4 145 141.4 147.2 139.4 147.6 C138.6 147.8 137.8 147.6 137.2 147.4",
    # near arm: short sleeve, forearm down to the Book held at his side
    "M113.4 147 C113.6 151.4 114.6 155.4 116.6 159",
    "M116.6 159 L119.4 163.2",
]
P_BOOK = [
    # the Book, held under the near hand against the thigh
    "M114.6 161.4 L124.4 157.4 L127.6 164.4 L117.8 168.4 Z",
    "M116 164.4 L125.8 160.4",  # page edge
    "M119.4 163.2 C120.6 161.4 122.6 161 123.6 162.4",  # fingers over the cover
]
P_LEGS = [
    # rear leg, bare, stretched down the slope: back of the thigh, knee, swelling calf, ankle
    "M94.2 175.4 C93 178.4 91.6 181 90.2 183.4 C88.4 185.6 86.6 188.4 86.2 191.2 C85.8 193.4 85.2 195.4 84.4 197",
    # front of the leg: thigh, knee, straight shin
    "M99.4 175.4 C98.4 178.4 97 181.2 95.6 183.6 C94.2 187.4 92.4 192.4 90.8 197",
    "M89.6 184.6 C90.4 185.4 91.4 185.6 92.4 185.4",  # knee
    # rear bare foot: heel, sole, toes, instep
    "M84.4 197 C82.4 197.8 80.8 199 81 200.8 C85 201.6 90 201.8 94.6 201.4 C95 200.4 93.6 199.6 92.4 199.2 "
    "C91.8 198.6 91.2 197.8 90.8 197",
    # front leg: thigh to the raised knee, shin down to the higher step
    "M118.4 169.6 C121.2 168 124 167 126.8 167.2",
    "M126.8 167.2 C127.6 172.6 127 178.6 125.6 186",
    "M118.6 172.6 C120.8 175.6 121.4 180.4 120.6 186.2",
    # front bare foot
    "M120.6 186.2 C119.2 186.8 118.6 188.2 119 189.6 C123.2 190.2 128 190 132.2 189.4 C132.4 188.4 131 187.8 129.8 187.4 "
    "C128.2 187 126.8 186.6 125.6 186",
]
P_STAFF = ["M146.4 187.4 L134 110.6"]

# ---- place Christian: scale the drawing about his feet so he reads as the focal point
FIG_S, FIG_O, FIG_D = 1.0, (0, 0), (0, 0)


def _tf(d):
    import re
    nums = re.findall(r"-?\d+\.?\d*", d)
    cmds = re.split(r"-?\d+\.?\d*", d)
    out, xy = [], []
    for i, n in enumerate(nums):
        v = float(n)
        if i % 2 == 0:
            v = FIG_O[0] + (v - FIG_O[0]) * FIG_S + FIG_D[0]
        else:
            v = FIG_O[1] + (v - FIG_O[1]) * FIG_S + FIG_D[1]
        out.append(cmds[i] + f"{v:.2f}")
    return "".join(out) + cmds[-1]


def _tp(pt):
    return (FIG_O[0] + (pt[0] - FIG_O[0]) * FIG_S + FIG_D[0], FIG_O[1] + (pt[1] - FIG_O[1]) * FIG_S + FIG_D[1])


for _name in ["P_HEAD", "P_HAIR", "P_BOOK", "P_COAT", "P_COAT_HATCH", "P_SATCHEL", "P_ARMS", "P_LEGS", "P_STAFF"]:
    globals()[_name] = [_tf(p) for p in globals()[_name]]

# silhouette of the figure (base coordinates) — landscape lines are broken where he stands in front of them
_OCC = [_tp(p) for p in [(79.6, 202.4), (82.4, 198), (85, 191), (89, 182), (92.4, 175), (91, 165), (89.4, 150),
                          (88.4, 136), (91.4, 125), (99.6, 117.8), (108, 117), (114.6, 120.6), (115.4, 114),
                          (118.6, 110.6), (124, 110.6), (128.6, 113.6), (130.6, 118.6), (133.6, 122.6),
                          (131.6, 125.4), (130, 128.8), (126.6, 133.6), (124.4, 140.4), (128, 144.6),
                          (137, 143), (142.4, 143.2), (141.4, 148.2), (127, 149.6), (122, 155), (124.4, 157),
                          (127.4, 163.6), (128, 172), (126.4, 186), (132.2, 189), (131.4, 190.6), (118.4, 190.4),
                          (119.6, 184), (118.2, 173.4), (100.4, 175.8), (95.4, 186), (91.8, 197.6), (94.4, 201.4),
                          (94.2, 202.6)]]
_STAFF_OCC = [_tp(p) for p in [(132.8, 110), (135.2, 110), (147.8, 188), (145, 188)]]
OCCLUDERS = [_OCC, _STAFF_OCC]

PATH_L = cut(offset_line(PATH_C, PATH_W, 1), OCCLUDERS)
PATH_R = cut(offset_line(PATH_C, PATH_W, -1), OCCLUDERS)
RIDGE = cut([(19, 176), (34, 160), (52, 136), (74, 112), (96, 92), (118, 74), (136, 60), (148, 50),
             (158, 56), (170, 66), (181, 76)], OCCLUDERS)


def _split(paths):
    out = []
    for p in paths:
        parts = p.split(" M")
        out += [parts[0]] + ["M" + q for q in parts[1:]]
    return out


def _g(gid, paths, sw, ink, k):
    paths = _split(paths)
    body = "".join(f'<path d="{p}"/>' for p in paths)
    return (f'<g id="{gid}" fill="none" stroke="{ink}" stroke-width="{round(sw*k, 2)}" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def emblem_groups(ink=INK, accent=None, k=1.0):
    accent = accent or ink
    g = []
    g.append('<g id="arch-frame">' + _g("arch-outer", [FRAME_OUTER], 3.4, ink, k)
             + _g("arch-inner", [FRAME_INNER, SILL_LINE], 1.3, ink, k) + "</g>")
    g.append('<g id="landscape-details">' + _g("summit-light", LIGHT, 1.2, accent, k)
             + _g("sky-hatching", SKY, 1.0, ink, k) + _g("vegetation", VEGETATION, 1.2, ink, k) + "</g>")
    g.append('<g id="mountain-rocks">' + _g("mountain-ridge", [RIDGE, SHOULDER], 1.7, ink, k)
             + _g("rocks", ROCKS, 1.4, ink, k) + _g("rock-hatching", ROCK_HATCH, 0.9, ink, k) + _g("flank-hatching", FLANK, 0.8, ink, k) + "</g>")
    g.append(_g("mountain-path", [PATH_L, PATH_R], 1.4, ink, k))
    g.append('<g id="pilgrim">'
             + _g("pilgrim-staff", P_STAFF, 1.8, ink, k)
             + _g("pilgrim-body", P_ARMS + P_LEGS, 1.6, ink, k)
             + '<g id="pilgrim-clothing">' + _g("pilgrim-tunic", P_COAT, 1.6, ink, k) + _g("pilgrim-burden", P_SATCHEL[:2] + P_SATCHEL[5:], 1.6, ink, k) + _g("pilgrim-burden-shading", P_SATCHEL[2:5], 0.8, ink, k)
             + _g("pilgrim-book", P_BOOK, 1.4, ink, k) + _g("pilgrim-shading", P_COAT_HATCH, 0.75, ink, k) + "</g>"
             + '<g id="pilgrim-head">' + _g("pilgrim-face", P_HEAD, 1.4, ink, k)
             + _g("pilgrim-hair", P_HAIR, 1.2, ink, k) + "</g>"
             + "</g>")
    return "\n".join(g)


if __name__ == "__main__":
    import sys
    from emblem import svg
    open(sys.argv[1], "w").write(svg(emblem_groups(INK, "#99815B")))


# ------------------------------------------------------------------ small-size mark & favicon
_SMS, _SMO, _SMD = 1.32, (106, 196), (-6, 10)


def _sm(p):
    return (_SMO[0] + (p[0] - _SMO[0]) * _SMS + _SMD[0], _SMO[1] + (p[1] - _SMO[1]) * _SMS + _SMD[1])


SM_FIGURE = catmull([_sm(p) for p in _OCC[:-1]]) + " Z"
_s0, _s1 = _sm((146.4, 187.4)), _sm((134, 110.6))
SM_STAFF = f"M{_s0[0]:.1f} {_s0[1]:.1f} L{_s1[0]:.1f} {_s1[1]:.1f}"
SM_RIDGE = cut([(22, 168), (44, 144), (70, 117), (98, 94), (120, 76), (140, 60), (158, 72), (178, 90)], [[_sm(p) for p in _OCC]] + [[_sm(p) for p in _STAFF_OCC]], step=2)
SM_PATH = "M40 236 C52 222 64 214 80 210 C104 204 128 198 150 190 C164 184 174 178 180 172"
SM_LIGHT = [_ray(a, 8, 8 + L, (140, 58)) for a, L in [(45, 10), (90, 12), (135, 10)]]


def small_mark_groups(ink=INK, accent=None, rays=True, frame_sw=11):
    accent = accent or ink
    g = [_g("arch-frame", [arch_closed(R - 2, SILL)], frame_sw, ink, 1)]
    inner = [_g("landscape-details", SM_LIGHT, 4.4, accent, 1)] if rays else []
    inner += [_g("mountain-rocks", [SM_RIDGE], 4.6, ink, 1),
              _g("mountain-path", [SM_PATH], 4.0, ink, 1),
              _g("pilgrim-staff", [SM_STAFF], 3.6, ink, 1),
              f'<g id="pilgrim-body" fill="{ink}"><path d="{SM_FIGURE}"/></g>']
    g.append('<g id="scene">' + "".join(inner) + "</g>")
    return "\n".join(g)


def favicon_groups(bg=INK, fg="#EAE4D7"):
    return "\n".join([
        f'<g id="arch-frame" fill="{bg}"><path d="{arch_closed(R + 2, SILL + 4)}"/></g>',
        '<g id="scene">',
        _g("mountain-rocks", [SM_RIDGE], 5.4, fg, 1),
        _g("pilgrim-staff", [SM_STAFF], 4.4, fg, 1),
        f'<g id="pilgrim-body" fill="{fg}"><path d="{SM_FIGURE}"/></g>',
        "</g>",
    ])
