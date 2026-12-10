# bruised.reed — Brand Guidelines (Phase 0, logo revision 2)

> **Status:** draft for owner approval. Name and trademark clearance are still open (see `MASTER_BLUEPRINT.md` §5.1). Nothing here claims a registered mark.

## 1. Brand story

**bruised.reed — ART & HERITAGE** is a Christian-founded studio for classical art reproductions, fine-art postcards and printed keepsakes. The name comes from Matthew 12:20 and Richard Sibbes' *The Bruised Reed*: Christ does not break what is frail but keeps it. The wider inspiration is *The Bruised Pilgrim*: a life lived as a pilgrimage.

The emblem shows **Christian from John Bunyan's *The Pilgrim's Progress* climbing the Hill Difficulty**. He carries a burden, leans on his staff, holds the Book and climbs a steep path toward a small light at the summit. The mark stands for perseverance, human frailty and hope in Christ. It is drawn like an engraving from an antique edition, set in a gallery-niche arch.

## 2. Visual rationale

| Element | Meaning / role |
|---|---|
| Arched doorway, double rule | A chapel window and museum niche. This is the brand's main shape, and it frames every application. |
| Christian (side profile, leaning about 28°) | The pilgrim: weary but going on. He is bareheaded with curly hair and wears a short belted tunic with a ragged hem. His legs and feet are bare. |
| Burden sack, staff, the Book | The classic attributes from the engraved tradition. They make him read as Bunyan's Christian, not as a generic hiker. |
| Winding path to the summit | The drawing leads the eye up and to the right, toward the curve of the arch. |
| Antique-gold rays at the summit | Distant hope, near the Celestial City. This is the only gold in the drawing. |
| Bent reed at lower left | A quiet nod to the name: a reed cracked at the node but not broken. |
| Engraved hatching (flank, rocks, tunic, sack) | Copperplate shading. It is always fine lines and never solid shading. |

**Revision history**

- **r1:** pilgrim kneeling in a skiff, after Cole's *Voyage of Life: Manhood*, plus a staff-bearing half-figure concept. This version is archived in `assets/branding/archive/r1-voyage-skiff/`.
- **r2 (current):** the Hill Difficulty illustration. The arch, palette, wordmark, descriptor, proportions and spacing from r1 are kept unchanged.

> **Interpretive note:** in Bunyan's text, Christian's burden falls away at the Cross *before* he reaches the Hill Difficulty. The emblem follows the costume of the traditional engraved Christian, burden included, by owner direction. If strict narrative accuracy is preferred, the sack can be reduced to a small travel pack without changing anything else.

## 3. Logo system

All files are in `assets/branding/`. Each lockup comes in five colourways: `color`, `charcoal`, `reversed`, `black` and `white`.

| Asset | File stem | Use |
|---|---|---|
| Primary logo | `bruisedreed-primary-*` | Default: arched emblem + wordmark + descriptor with gold rules |
| Secondary stacked | `bruisedreed-secondary-stacked-*` | Small labels, stickers, social. Uses the small-size mark |
| Horizontal | `bruisedreed-horizontal-*` | Site header, letterhead, wide placements |
| Emblem only | `bruisedreed-emblem-*` | Seals, packaging, art labels, hero art |
| Small-size mark | `bruisedreed-mark-small-*` | Simplified silhouette for 24–96 px |
| Wordmark | `bruisedreed-wordmark-*`, `bruisedreed-wordmark-descriptor-*` | Text-only contexts |
| Favicon / app icons | `favicon/` | Browser tab, touch icon, PWA (`head-snippet.html`, `site.webmanifest`) |
| Avatar | `bruisedreed-avatar-oxblood/olive` | Social profile images |

**Folders**

- `svg/`: stroke-based masters. These are editable and keep their named layers.
- `svg/outlined/`: the same art with strokes expanded to fills (production/print masters). Rendering was checked to match the stroke masters.
- `png/`: transparent PNGs at 2400 px wide, plus copies on parchment and on charcoal.
- `animation/`: the layered master and the intro animation.
- `source/`: the generator scripts and the OFL fonts. Rebuild with `SKILL_SCRIPTS=<logo-design-skill>/skills/logo-design/scripts assets/branding/source/make_all.sh assets/branding` (needs Python 3, fontTools, uharfbuzz, rsvg-convert and Inkscape ≥ 1.2).

**SVG layers (emblem)**

- `arch-frame`: contains `arch-outer` and `arch-inner`.
- `landscape-details`: contains `summit-light`, `sky-hatching` and `vegetation`.
- `mountain-rocks`: contains `mountain-ridge`, `rocks`, `rock-hatching` and `flank-hatching`.
- `mountain-path`
- `pilgrim`: contains `pilgrim-staff`, `pilgrim-body`, `pilgrim-clothing` and `pilgrim-head`. `pilgrim-clothing` holds `pilgrim-tunic`, `pilgrim-burden`, `pilgrim-burden-shading`, `pilgrim-book` and `pilgrim-shading`. `pilgrim-head` holds `pilgrim-face` and `pilgrim-hair`.

Lockups add the `wordmark` group (which contains `wordmark-letters` and `wordmark-point`) and the `brand-descriptor` group.

## 4. Colour

| Name | HEX | RGB | Role |
|---|---|---|---|
| Parchment | `#EAE4D7` | 234 228 215 | Background; reversed linework |
| Charcoal | `#292822` | 41 40 34 | Primary ink |
| Antique Gold | `#99815B` | 153 129 91 | Accent only: summit light, wordmark point, rules |
| Deep Olive | `#454B39` | 69 75 57 | Secondary background (avatar, packaging) |
| Oxblood | `#592E32` | 89 46 50 | Secondary background (seal, avatar) |

- The logo must work in one colour first. Gold is an accent and never fills an area.
- No gradients, no metallic effects, no shadows.
- Charcoal on Parchment has a contrast ratio of about 11.7:1. Gold on Parchment is only about 2.9:1 and Gold on Charcoal about 4.0:1, so use Gold for decorative accents and never for readable small text.
- Print colour values (CMYK and Pantone) are to be matched to physical proofs in Phase 3.

## 5. Typography

- **Wordmark:** *bruised.reed* in Cormorant Garamond (SIL OFL 1.1), weight 560, lowercase. The period is drawn as an engraver's lozenge, which keeps the period as part of the name.
- **Descriptor:** ART & HERITAGE in EB Garamond caps (SIL OFL 1.1), weight 520, tracked +0.30 em. The ampersand is the EB Garamond Italic *et* form.
- **Web/body pairing (proposal):** EB Garamond for text and Cormorant Garamond for display.
- All logo type is converted to outlines, so the logo files need no fonts installed. Both fonts are under the SIL Open Font License. The license text is in `assets/branding/source/fonts/OFL.txt`.

## 6. Clear space and minimum sizes

- **Clear space:** on every side, keep at least twice the cap height of "ART & HERITAGE" as used in that lockup.
- **Primary logo:** at least 120 px / 32 mm wide.
- **Horizontal:** at least 160 px / 40 mm wide.
- **Full emblem:** at least 64 px / 18 mm tall. Below that, use the small-size mark.
- **Small-size mark:** down to 24 px / 8 mm.
- **Favicon:** 16–48 px. It is a solid arch with Christian, his staff and the ridge knocked out.

## 7. Usage rules

**Do**

- Place the logo on Parchment, Charcoal, Olive or Oxblood.
- Use the `reversed` files on dark grounds. They are thinned 10% to offset irradiation.
- Keep the emblem and wordmark at their locked sizes.

**Don't**

- Recolour the figure in Gold.
- Add a rectangular frame around the arch.
- Stretch or rotate the logo, or place it over busy artwork.
- Add effects.
- Separate the lozenge period from the wordmark.
- Redraw the figure at a different scale inside the arch.
- Use the full emblem below its minimum size.

## 8. Animation principles

`animation/bruisedreed-logo-intro.svg` is a self-contained CSS animation, about 4.2 s long, that plays once:

1. The arch draws itself (0–1.4 s).
2. The path and ridge draw upward to the summit (0.6–2.0 s).
3. Rocks and landscape fade in (1.4–2.2 s).
4. Christian appears on the path, with a 3 px rise and a fade (1.9–2.8 s).
5. The summit light warms in (2.6–3.2 s).
6. The wordmark fades in (2.9–3.7 s).
7. ART & HERITAGE appears (3.4–4.2 s).

The animation respects `prefers-reduced-motion` by showing the final frame immediately. Keep easing soft, play it once and never loop it. Avoid bounces, spins and mascot-like motion. The still logo is always the source of truth.

## 9. Licensing notes

- The illustration and all marks are original vector drawings made for bruised.reed. They are not traced from any engraving or reproduction. The classic 19th-century engraved Christian was used only as a costume reference.
- *The Pilgrim's Progress* (1678) and Matthew 12:20 are public-domain sources. Any Scripture quotation must name its translation.
- The fonts are covered by the SIL OFL 1.1.
- Trademark and name clearance have **not** been done (DTI/IPOPHL/WIPO checks are pending).
