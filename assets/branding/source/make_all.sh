#!/usr/bin/env bash
# Rebuild every bruised.reed logo asset. Usage: make_all.sh <assets/branding dir>
set -e
R=${1:?branding dir}
SK=${SKILL_SCRIPTS:?set SKILL_SCRIPTS to logo-design-skill/skills/logo-design/scripts}
HERE=$(cd "$(dirname "$0")" && pwd)
rm -rf "$R/svg" "$R/png" "$R/favicon"; mkdir -p "$R/svg/outlined" "$R/png" "$R/favicon"
(cd "$HERE" && python3 build_brand.py "$R")
for f in "$R"/svg/*.svg; do b=$(basename "$f" .svg)
  inkscape "$f" --actions="select-all:all;object-stroke-to-path;export-plain-svg;export-filename:$R/svg/outlined/$b-outlined.svg;export-do" >/dev/null 2>&1
done
python3 - "$R/svg/outlined" <<'PY'
import re,glob,sys
for f in glob.glob(sys.argv[1]+'/*.svg'):
    s=open(f).read()
    s=re.sub(r'\s(stroke|stroke-width|stroke-linecap|stroke-linejoin)="[^"]*"','',s)
    s=re.sub(r'(<g[^>]*?)\sfill="none"',r'\1',s)
    s=s.replace('-inkscape-stroke:none','stroke:none')
    open(f,'w').write(s)
PY
# high-resolution transparent PNGs
for f in "$R"/svg/bruisedreed-{primary,secondary-stacked,horizontal,emblem,mark-small,wordmark,wordmark-descriptor}-*.svg; do
  b=$(basename "$f" .svg); rsvg-convert -w 2400 "$f" -o "$R/png/$b-2400w.png"; done
for f in "$R"/svg/bruisedreed-avatar-*.svg; do b=$(basename "$f" .svg); rsvg-convert -w 1024 "$f" -o "$R/png/$b-1024.png"; done
# primary on parchment (non-transparent) for quick sharing
rsvg-convert -w 2400 -b "#EAE4D7" "$R/svg/bruisedreed-primary-color.svg" -o "$R/png/bruisedreed-primary-color-on-parchment-2400w.png"
rsvg-convert -w 2400 -b "#292822" "$R/svg/bruisedreed-primary-reversed.svg" -o "$R/png/bruisedreed-primary-reversed-on-charcoal-2400w.png"
# web icon set (skill script); simplified favicon drawing for 16-48 px
python3 "$SK/export_variants.py" "$R/svg/outlined/bruisedreed-mark-small-charcoal-outlined.svg" --name bruisedreed \
  --title "bruised.reed" --icon-bg "#292822" --icon-fg "#EAE4D7" \
  --favicon-source "$R/svg/outlined/bruisedreed-favicon-outlined.svg" --web-icons --out-dir "$R/favicon" >/dev/null
cp "$R/svg/outlined/bruisedreed-favicon-outlined.svg" "$R/favicon/favicon.svg"
echo "built: $(find "$R/svg" "$R/png" "$R/favicon" -type f | wc -l) files"
(cd "$HERE" && python3 app_icon.py "$R/favicon")
rsvg-convert -w 180 "$R/favicon/bruisedreed-app-icon.svg" -o "$R/favicon/apple-touch-icon.png"
rsvg-convert -w 192 "$R/favicon/bruisedreed-app-icon.svg" -o "$R/favicon/icon-192.png"
rsvg-convert -w 512 "$R/favicon/bruisedreed-app-icon.svg" -o "$R/favicon/icon-512.png"
rsvg-convert -w 512 "$R/favicon/bruisedreed-maskable.svg" -o "$R/favicon/maskable-512.png"
mkdir -p "$R/animation"
(cd "$HERE" && python3 animate.py "$R/svg/bruisedreed-primary-color.svg" "$R/animation/bruisedreed-logo-intro.svg")
cp "$R/svg/bruisedreed-primary-color.svg" "$R/animation/bruisedreed-primary-layered.svg"
rm -f "$R/favicon/bruisedreed-favicon.svg"
