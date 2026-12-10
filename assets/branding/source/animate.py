"""Build the animation-ready intro SVG from the primary (stroke) master.

Sequence (total ~4.2 s, ease-out, plays once):
 1  0.0-1.4 s  arch frame draws itself (stroke-dashoffset)
 2  0.6-2.0 s  mountain path and ridge draw upward toward the summit
 3  1.4-2.2 s  landscape details + rocks fade in
 4  1.9-2.8 s  Christian appears on the path (fade + 3 px rise)
 5  2.6-3.2 s  summit light warms in
 6  2.9-3.7 s  wordmark fades in
 7  3.4-4.2 s  ART & HERITAGE appears
prefers-reduced-motion: the final still frame is shown immediately.
"""
import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
# pathLength=1 on every stroked path inside draw-on groups so dash maths is size-independent
def add_len(group_id, s):
    m = re.search(rf'<g id="{group_id}"[^>]*>', s)
    start = m.end()
    depth, i = 1, start
    while depth:
        o, c = s.find("<g", i), s.find("</g>", i)
        if o != -1 and o < c:
            depth += 1; i = o + 2
        else:
            depth -= 1; i = c + 4
    seg = s[start:i].replace("<path ", '<path pathLength="1" ')
    return s[:start] + seg + s[i:]
for gid in ["arch-frame", "mountain-path", "mountain-ridge"]:
    s = add_len(gid, s)
css = """<style>
#arch-frame path,#mountain-path path,#mountain-ridge path{stroke-dasharray:1 1;stroke-dashoffset:1;animation:br-draw 1.4s cubic-bezier(.4,0,.2,1) forwards}
#mountain-path path,#mountain-ridge path{animation-duration:1.4s;animation-delay:.6s}
#landscape-details,#rocks,#rock-hatching,#flank-hatching{opacity:0;animation:br-fade .8s ease-out 1.4s forwards}
#pilgrim{opacity:0;transform:translateY(3px);animation:br-rise .9s cubic-bezier(.2,.6,.2,1) 1.9s forwards}
#summit-light{opacity:0;animation:br-fade .6s ease-out 2.6s forwards}
#wordmark{opacity:0;animation:br-fade .8s ease-out 2.9s forwards}
#brand-descriptor{opacity:0;animation:br-fade .8s ease-out 3.4s forwards}
@keyframes br-draw{to{stroke-dashoffset:0}}
@keyframes br-fade{to{opacity:1}}
@keyframes br-rise{to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;stroke-dashoffset:0!important;transform:none!important}}
</style>"""
s = s.replace("</title>", "</title>\n" + css, 1)
open(out, "w").write(s)
