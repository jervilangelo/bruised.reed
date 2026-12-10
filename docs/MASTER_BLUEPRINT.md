# bruised.reed — Master Development Blueprint

**Version:** 0.1 (planning)  
**Date:** 2026-12-10  
**Repository:** https://github.com/jervilangelo/bruised.reed  
**Planned domain:** `bruisedreed.online` — **not yet purchased or configured**  
**Brand inspiration:** *The Bruised Pilgrim* and Richard Sibbes' *The Bruised Reed*  
**Proposed tagline:** *Earthly Beauty. Eternal Truth.* — **subject to branding approval**

> **Status:** Concept and planning only. No product, pricing, registration, licensing, domain ownership, or supplier relationship is assumed to be approved.

## 1. Executive concept

**bruised.reed** is a Philippines-based, Christian-founded fine-art and heritage studio curating historically significant artwork, producing carefully considered canvas reproductions and collectible art postcards, and eventually offering original artworks and stationery.

The Christian foundation shapes curation and storytelling, but the visual language and customer experience should welcome art lovers, readers, collectors, history enthusiasts, and gift buyers regardless of religious affiliation.

**Initial product scope (MVP):**
1. **The Gallery:** classical paintings reproduced on artist canvas and professionally framed, preferentially made to order.
2. **The Press:** premium artwork postcards, including a collectible format that can double as a bookmark.

**Explicitly out of launch scope:** magnets, stickers, notebooks, conference merchandise, custom painting commissions, marketplace integrations, complex personalization, international shipping, and a public multi-vendor marketplace. These may follow validation.

## 2. Product principles

- **Faithful reproductions:** no misleading claims that a print is an original painting, hand-painted artwork, museum-certified replica, or archival/giclée product without evidence.
- **Artistic integrity:** no stretching to a wrong aspect ratio, arbitrary AI reconstruction, deceptive color editing, or uncredited attribution.
- **Source traceability:** every historical artwork has title, artist, date, source institution, source URL, rights evidence, download date, permitted use and print/master resolution logged.
- **Theological care:** distinguish verified historical facts from the studio's devotional interpretation; consider Reformed convictions and differing approaches to visual depictions of Christ/God.
- **Quality and value:** physical sample verification precedes a public listing; packaging must protect framed glass/acrylic and canvas in Philippine courier conditions.
- **Low inventory exposure:** hold samples and small postcard batches; use made-to-order framed canvas with transparent lead times.
- **Accessibility:** create affordable entry points without reducing painting print quality.

## 3. Target audiences and positioning

**Primary validation audience:** The Bruised Pilgrim readership; Reformed and other Christian readers; church book/conference networks.

**Secondary audience:** general classical art enthusiasts, historical art collectors, home decorators, literature and dark-academia audiences, and gift customers.

**B2B opportunities later:** conferences, bookstores, churches, libraries and educational groups. Distinguish retailer brand from ministry or church endorsement.

**Brand positioning:** an independent fine-art and print studio, historically rooted and contemplative rather than a generic merchandise shop.

## 4. Phase roadmap and gates

| Phase | Focus | Deliverables | Exit gate |
|---|---|---|---|
| **0 — Branding** | Identity, strategy and clearance | Brand brief, logo system, typography/colors, packaging and mockups, voice guide, name/domain/trademark check, asset library | Consistent approved identity with no unresolved material naming conflict |
| **1 — Artwork & rights archive** | Licensed/public-domain masters | 8 launch candidates, provenance and rights registry, print-ready exports, interpretations | At least 4 artwork masters commercially cleared and technically printable |
| **2 — Supplier sourcing** | Canvas, framing, postcard printers | RFQs, quotes, MOQs, lead times, supplier scoring and backup suppliers | At least 2 viable options per critical process |
| **3 — Prototype & QC** | Physical validation | Framed samples, postcard samples, packing/drop tests, quality specs | Samples pass repeatable QC checklist and costing |
| **4 — Commerce architecture & UX** | Design the online store | Storefront wireframes, product/variant schema, order workflow, privacy/security plan | Approved clickable flows and data model |
| **5 — Website MVP** | Catalog + orders | Public catalog, variants, cart, checkout/order creation, payments, guest orders, email notices, admin fulfillment | Tested end-to-end order, refund and cancellation flows in staging |
| **6 — Content & prelaunch** | Catalog photography and outreach | Product pages, FAQ, policies, approved artworks, marketing assets, test audience | Readiness checklist passed; legal registration and payment provider verified |
| **7 — Soft launch** | Controlled sales | Preorders or limited runs, fulfillment feedback, margin tracking | Positive unit contribution, acceptable defects and support response times |
| **8 — Iteration & growth** | Broader assortment | Analytics-led improvements, new collections and optional B2B portal | Expand only when demand and service levels justify |

**Phases are sequential gates, not promises of specific launch dates.** Parallelize nondependent research where useful, but never open paid sales before approvals and tested fulfillment.

## 5. Phase 0 — Branding (first implementation phase)

### 5.1 Strategy and naming
- Confirm name rendered **bruised.reed** (period is part of the wordmark; practical domain has no period).
- Preliminary naming collision risk: an overseas **Bruised Reed Studio** operates in art and postcards. **Do not treat the name as legally cleared.**
- Search DTI BNRS, IPOPHL, WIPO and relevant social handles with `bruised.reed`, `bruised reed`, `bruisedreed` and close variants; record date/results/screenshots or reference numbers.
- Check and **purchase only if available and approved**: `bruisedreed.online`; record registrar, renewal cost and ownership in private administration records, not the repository.
- Draft mission, brand story, positioning and brand language based on Matthew 12:20 and Richard Sibbes; quote Scripture from a translation whose use is permitted, and attribute historical material correctly.
- Avoid misrepresenting a modern brand as a ministry, historical publisher or official rights holder.

### 5.2 Visual identity
Explore at least three distinct concepts:
1. **Reedmark** — spare botanical reed engraving/line-art with editorial wordmark.
2. **Imprint** — typographic, gallery-label visual identity with subtle reed motif.
3. **Gilded Study** — restrained antique-frame geometry and warm heritage palette.

Suggested initial palette (proposal, not final):
- Parchment `#EAE4D7`
- Charcoal `#292822`
- Antique Gold `#99815B`
- Olive `#454B39`
- Oxblood `#592E32`

Typography direction: elegant, legally licensed serif display + highly legible body type. Verify commercial font licenses and website embedding rights.

Create:
- Primary horizontal wordmark, stacked mark, symbol-only mark, favicon and social avatar.
- Light/dark and monochrome exports; SVG masters and accessible PNG derivatives.
- Safe-area/minimum size rules and contrast tests.
- Postcard front/back designs, painting label/information card, package seal, thank-you insert, shipping label.
- Digital templates for website hero, catalog cards, Instagram artwork history and educational posts.
- A written visual style guide and brand voice: restrained, warm, scholarly, historically accurate and non-pretentious.

### 5.3 Phase 0 acceptance checklist
- [ ] Brand purpose, mission, audiences and differentiators approved.
- [ ] DTI/IPOPHL/WIPO/name similarity review documented; unresolved risk escalated.
- [ ] Domain `bruisedreed.online` availability and renewal pricing verified; not marked owned until purchased.
- [ ] Final logo package includes SVG, PNG, favicon and alternate contrast variants.
- [ ] Fonts, stock motifs and brand assets have recorded commercial licenses.
- [ ] Brand guidelines include colors, typography, logo usages, spacing, accessibility and voice.
- [ ] At least two framed-painting and two postcard packaging/mockup treatments reviewed.
- [ ] README accurately describes the *current* stage rather than claiming a live shop.
- [ ] No physical production or paid order collection before subsequent gates.

## 6. Phase 1 — Artwork catalog and licensing

Build a registry record per artwork:
`id, slug, canonicalTitle, artist, year, medium, institution, sourceUrl, imageUrl, imageFile, imageDimensions, rightsBasis, rightsEvidenceUrl, rightsCheckedAt, attributionRequirement, theologicalThemes, curatorialText, approvedForSale`.

Possible first collection: **The Earthly Pilgrimage** — Thomas Cole's *The Voyage of Life* (Childhood, Youth, Manhood, Old Age), subject to verifying the exact source image and its commercial-use status.

A second candidate collection can include creation/landscape allegories (e.g., Thomas Cole, Caspar David Friedrich, Albert Bierstadt), **only after each work and digital image passes rights review**. A public-domain artwork does not automatically mean every digital photograph, branding asset or edition is unrestricted.

Maintain original downloads separate from color-corrected print masters; document edits and avoid introducing fictitious artwork details. Print at a supplier-verified suitable PPI, preferably near 300 at final physical dimensions, without fabricated resolution.

## 7. Phases 2–3 — Suppliers, prototypes and unit economics

Supplier RFQ must specify:
- Canvas composition, gsm, coating, pigment/dye method, ink/profile, available sample swatches.
- Stretching method, stretcher dimensions, frame profile and materials, corner quality, hangers, frame weight, dust cover if applicable.
- Postcard dimensions: A6 (105 × 148 mm) and optionally bookmark format (60 × 150 mm); 300–350 gsm matte/textured stock; color consistency; front/back alignment; corner finishing.
- Quantity tiers, min order, reprint/rework terms, production turnaround, breakage policy, shipping and tax invoice capability.
- Packaging: corner protectors, moisture barriers, rigid mailers for postcards, sturdy canvas packaging, courier/drop and scratch tests.

**Framed canvas options (planning placeholders):** miniature / small / medium / large; dimensions must follow the artwork's native ratio and frame constraints. Offer two frame finishes initially, e.g. Antique Gold and Walnut.

Pricing must be recalculated with supplier quotations and actual packing, payment fees, returns, marketing and delivery subsidies. Do not publish provisional prices as finalized.

Prototype gate: inspect canvas color/tension, frame squareness and corners, hanging safety, postcard legibility, surface feel, packaging damage, weight and final landed cost. Photograph and record pass/fail outcomes.

## 8. Phase 4 — E-commerce architecture and UX

### 8.1 Recommended MVP stack
- **Web:** Next.js (App Router), TypeScript, Tailwind CSS; responsive, SEO and accessible.
- **Hosting:** Vercel, after checking commercial usage/pricing terms for the chosen account.
- **Data:** Supabase Postgres, Auth for admin only, Storage for catalog images as appropriate.
- **Payments:** evaluate PayMongo or another PH-supported gateway; verify fees, settlement, eligibility and onboarding before choosing.
- **Email:** transactional provider (e.g., Resend), only after testing deliverability and consent.
- **Code:** GitHub `jervilangelo/bruised.reed`; preview builds for PRs, production on `main`.
- **Domain:** planned `bruisedreed.online` (not owned yet), connect DNS/HTTPS after purchase.

### 8.2 Customer-facing pages
1. Home — editorial hero, story, featured collection, new arrivals.
2. Gallery — searchable/filterable historical artwork catalog.
3. Artwork detail — provenance, high-quality previews, description, available formats, dimensions and color/print notes.
4. Postcards — individual cards and curated sets.
5. About — inspiration from The Bruised Pilgrim and *The Bruised Reed*; no false affiliations.
6. Collections — thematic discovery and artwork histories.
7. Cart and Checkout — guest-friendly and mobile-first.
8. Order status — private, tokenized lookup or secure email confirmation; no public order enumeration.
9. FAQ / Shipping / Returns / Privacy / Terms / Contact.

### 8.3 Order model and business rules
- **Catalog:** `artworks`, `collections`, `products`, `variants`, `product_media`, `inventory`, `price_history`.
- **Commerce:** `carts`, `orders`, `order_items`, `payments`, `refunds`, `shipment_events`, `discounts` (optional).
- **Operations:** `production_jobs`, `suppliers`, `quality_checks`, `audit_events`.
- **Critical fields:** order price snapshots, fulfillment status, production lead time, rights clearance and catalog publishing status.
- Framed canvas = made-to-order variant with art/size/frame choice and lead-time notice.
- Postcards = stock-controlled physical SKU, available individually or as predefined sets.
- Reservation of low postcard stock must avoid overselling; enforce at the database boundary.
- Checkout must calculate shipping and total server-side; never trust client-side totals.
- Payment webhooks must be signature-verified, idempotent and reconciliation-safe.
- Do not treat an order as paid based only on a browser redirect.
- Do not store raw card numbers or sensitive gateway tokens in your database.
- Fulfillment statuses: `pending_payment → paid → queued_for_production → quality_check → packed → shipped → delivered`; allow cancellation/refund exceptions.
- Adopt clear policy for damaged, misprinted, faulty, made-to-order and change-of-mind returns consistent with PH consumer law.
- Do not accept payments until the business registration, tax, checkout and relevant policies are ready.

### 8.4 Admin MVP
- Protected admin sign-in with MFA where possible, role separation and Supabase RLS.
- Artwork rights registry, artwork and product CRUD, variant pricing and status controls.
- Order queue, production jobs, invoice/receipt workflows, refunds and shipping status.
- Inventory adjustments and low-stock alerts for postcards.
- Basic analytics: visits, conversions, AOV, gross margin, refunds, defects and order lead times.
- Sensitive customer details visible only to authorized roles; no public Supabase tables exposing addresses.

### 8.5 UX requirements
- Museum-grade editorial design without sacrificing checkout clarity.
- Responsive from low-end mobile to desktop; optimized image delivery and sensible loading states.
- Keyboard navigation, form labels, adequate contrast and reduced-motion support.
- Proper metadata, Open Graph previews, sitemap, robots and structured product data when accurate.
- Optimize page performance and Core Web Vitals; never ship full-resolution print masters as public webpage images.
- Legible PHP prices and clear per-variant cost/size/frame information, shipping rates, production timelines and availability.
- Phased design review: wireframes → responsive prototypes → usability testing → production UI.

## 9. Phase 5 — Website implementation milestones

**5A Foundation:** Next.js, lint/format/typecheck, test tooling, env templates, Vercel configuration, safe secrets, CI.

**5B Brand UI:** design tokens, fonts, header/footer, reusable product components, typography, responsive navigation, skeleton/loading treatments.

**5C Catalog:** artwork schema, approved images, categories/collections, filters/search, SEO-ready product pages, variant selectors.

**5D Cart/order flow:** persistent session cart, PH shipping form, server-side validation, orders and price snapshots, reservation strategy.

**5E Payment and communication:** gateway test environment, webhook verification, receipt confirmation, status notifications, no-payments-live-by-default switch.

**5F Administration:** secure access, product management, order workflow, inventory, payment reconciliation, audit logs.

**5G QA and deployment:** unit/integration/e2e tests, accessibility, perf, security, mobile browsers, failure recovery, backups, policy/legal content, staged domain cutover.

**Acceptance tests:** anonymous customer can browse all approved products, choose correct canvas variants, order an in-stock postcard, see the correct final total, complete sandbox payment, receive email confirmation; admin can fulfill; invalid/duplicate webhooks cannot double-charge or double-fulfill; no unpublished or rights-unapproved artwork can be purchased.

## 10. Budget guardrails (PHP)

**Total proposed available capital: ₱150,000.** Initial allocation is *planning only*:

| Bucket | Allocation |
|---|---:|
| Brand, rights research and prototype validation | ₱30,000 |
| Controlled launch production, site and marketing | ₱45,000 |
| Protected reserve and working capital | ₱75,000 |
| **Total** | **₱150,000** |

Do **not** spend the full ₱75,000 launch allocation automatically. Release in smaller approved tranches after suppliers and unit economics are verified. Owner labor, taxes, depreciation, payment fees, shipping returns and recurring software charges must be included before treating any gross margin as profit.

**Initial hypotheses:** made-to-order framed canvas; small postcard production batches; no permanent store, employees or owned large-format printer. Research home-based DTI/BIR/LGU requirements before accepting paid orders.

## 11. Measurement and launch decisions

Minimum tracked metrics:
- Paid preorder interest (not merely likes), paid orders by SKU, AOV, checkout conversion, contribution after shipping/payment costs.
- Canvas production lead time; postcard stock sell-through; defect/damage/refund rate.
- Supplier repeatability, customer satisfaction and support response time.
- Actual CAC/ROAS only when enough campaign data supports them.
- Net free cash relative to protected reserve.

**Stop/go criteria:** no launch without rights-cleared masters, passed product samples, sustainable per-unit contribution, reliable fulfillment, legal/compliance setup, tested payment handling and customer policies.

## 12. Repository and documentation layout

Proposed *future* structure (do not create empty framework code solely to imply progress):

```text
/
├── README.md
├── docs/
│   ├── MASTER_BLUEPRINT.md
│   ├── BRAND_GUIDELINES.md          # after Phase 0 approval
│   ├── ARTWORK_RIGHTS.md            # after Phase 1 audit
│   ├── PRODUCT_SPECS.md             # after prototypes
│   ├── SUPPLIER_SCORECARD.md        # after RFQs
│   └── COMMERCE_ARCHITECTURE.md     # after Phase 4
├── assets/
│   ├── brand/
│   ├── mockups/
│   └── artworks/                   # rights-verified assets only
└── web/                            # future Next.js app in Phase 5
```

Keep high-resolution masters and supplier/customer financial data appropriately access-controlled; do not commit secrets, personal information, unlicensed assets, or supplier contracts to a public repo.

## 13. Immediate next actions

**Start Phase 0 only.** Establish brand identity and clearance first; develop the website only according to the later phase gates.

1. Confirm wordmark, tagline and brand voice.
2. Document exact-name/similar-name checks and brand-collision risks.
3. Verify (but do not assume ownership of) `bruisedreed.online`.
4. Create three brand directions and select one.
5. Export logo and identity assets with commercial rights.
6. Produce painting and postcard packaging mockups.
7. Review Phase 0 against acceptance criteria; only then begin artwork-rights and supplier work.

---

**Governance:** This is the single source of truth for the project's proposed roadmap. Update this document when decisions change; maintain truthful status and record assumptions rather than silently treating suggestions as confirmed commitments.
