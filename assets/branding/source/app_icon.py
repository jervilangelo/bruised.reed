"""App/touch icon: parchment small mark on a charcoal tile (export_variants flattens two-colour marks)."""
import sys, hill as H
PARCHMENT, CHARCOAL, GOLD = "#EAE4D7", "#292822", "#99815B"
def icon(pad_scale):
    body = H.small_mark_groups(PARCHMENT, GOLD, frame_sw=9)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
            f'<rect width="512" height="512" fill="{CHARCOAL}"/>'
            f'<g transform="translate(256 258) scale({pad_scale}) translate(-100 -130)">{body}</g></svg>\n')
open(sys.argv[1] + "/bruisedreed-app-icon.svg", "w").write(icon(1.42))
open(sys.argv[1] + "/bruisedreed-maskable.svg", "w").write(icon(1.12))
