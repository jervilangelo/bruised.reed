<p align="center">
  <img src="assets/branding/png/bruisedreed-primary-color-on-parchment-2400w.png" alt="bruised.reed — Art &amp; Heritage logo: Christian from The Pilgrim's Progress climbing the Hill Difficulty inside an arched niche" width="360">
</p>

# bruised.reed

*Earthly Beauty. Eternal Truth.* **(proposed tagline)**

**bruised.reed** is a developing Christian-founded art and heritage studio inspired by *The Bruised Pilgrim* and Richard Sibbes' *The Bruised Reed*. Its first planned products are framed canvas reproductions of historically significant paintings and collectible fine-art postcards.

**Project status:** Concept development — **Phase 0: Branding**. No products are on sale and the website has not launched.

- **Planned website:** `bruisedreed.online` (not yet purchased)
- **First collections:** The Gallery (framed canvas) and The Press (postcards/bookmarks)
- **Business location:** Philippines
- **Website roadmap:** responsive fine-art catalog, variants, cart, online checkout, customer order updates and private fulfillment/admin panel
- **Architecture direction:** Next.js, Vercel, Supabase and a Philippine-compatible payment gateway, subject to validation

## Master plan

Read **[docs/MASTER_BLUEPRINT.md](docs/MASTER_BLUEPRINT.md)** for the development phases, brand direction, artwork licensing, supplier sourcing, prototype testing, e-commerce architecture, payment and security controls, and launch gates.

### Phase overview

| Phase | Focus |
|---|---|
| 0 | Brand identity and naming clearance |
| 1 | Artworks, source files and commercial-use rights |
| 2 | Canvas/frame/postcard suppliers |
| 3 | Physical prototypes and product QC |
| 4 | Online store architecture and user journeys |
| 5 | Website catalog, cart, orders, payment and admin |
| 6 | Content, prelaunch and compliance |
| 7 | Soft launch and feedback |
| 8 | Expansion guided by validated demand |

> The brand name, typography, imagery and website domain require final review. An overseas similarly named art studio exists; this repository does **not** claim completed trademark clearance.

## Development principles

- Build a genuine, traceable and rights-cleared art catalog.
- Prioritize tangible print quality over rushed product expansion.
- Keep manufacturing outsourced and canvas production made-to-order initially.
- Make prices, lead times and order policies transparent.
- Do not process live payments before required registration, policies and payment tests are complete.

## Brand identity (draft)

The emblem shows **Christian from John Bunyan's *The Pilgrim's Progress* climbing the Hill Difficulty**. He carries his burden, leans on his staff, holds the Book, and climbs a steep path toward a small light at the summit. It is drawn in engraving-style line art inside an arched niche. The emblem is set with the lowercase serif wordmark **bruised.reed**, whose period is an engraver's lozenge, and the descriptor **ART & HERITAGE**.

| | |
|---|---|
| **Guidelines** | [docs/BRAND_GUIDELINES.md](docs/BRAND_GUIDELINES.md): story, colours, typography, clear space, minimum sizes, usage rules |
| **Logo files** | [`assets/branding/svg/`](assets/branding/svg/) holds layered SVG masters and [`svg/outlined/`](assets/branding/svg/outlined/) holds print-ready outlines. Lockups: primary, secondary stacked, horizontal, emblem, small mark, wordmark. Colourways: colour, charcoal, reversed, black, white |
| **PNG exports** | [`assets/branding/png/`](assets/branding/png/): transparent PNGs 2400 px wide, plus an [overview board](assets/branding/png/bruisedreed-r2-overview.png) |
| **Web icons** | [`assets/branding/favicon/`](assets/branding/favicon/): `favicon.ico`/`.svg`, touch and PWA icons, `site.webmanifest`, `head-snippet.html` |
| **Animation** | [`assets/branding/animation/bruisedreed-logo-intro.svg`](assets/branding/animation/bruisedreed-logo-intro.svg): about 4 s, plays once (arch draws, path climbs, Christian appears, wordmark and descriptor fade in); respects `prefers-reduced-motion` |
| **Source** | [`assets/branding/source/`](assets/branding/source/): generator scripts and OFL fonts (Cormorant Garamond, EB Garamond) to rebuild every asset |

**Palette:** Parchment `#EAE4D7` · Charcoal `#292822` · Antique Gold `#99815B` · Deep Olive `#454B39` · Oxblood `#592E32`

Revision 1 (the *Voyage of Life* skiff) is archived in [`assets/branding/archive/`](assets/branding/archive/). The identity is a **draft pending owner approval and name/trademark clearance**.

## Current task

**Phase 0:** create and approve the logo system, visual identity, brand guide, packaging mockups and name/domain clearance record before advancing.

- [x] Logo system draft (revision 2), brand guidelines, web icons and intro animation
- [ ] Owner approval of the logo direction
- [ ] Packaging, postcard and painting-label mockups
- [ ] Name/domain/trademark clearance record
