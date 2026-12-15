# Muse note — Med Spas (Serein Skin Studio) · OMEGA X 05

## Thesis
Quiet Ritual: ivory, limestone, botanical greens — the consultation is the treatment before the treatment.
Provisional candidate A over a Skin-Science Concept B; founder retains choice; both preserved.

## References (inspected 2026-12-15)
- https://www.tatcha.com/ — ritual finder, skin-type/benefit navigation, heritage + science storytelling, consultation page; adopted finder-style educational navigation, heritage-tone restraint (no products, claims or imagery copied).
- https://www.aad.org/public/cosmetic — safety-first framing (provider skill decides outcomes), concern categories, find-a-dermatologist; adopted conservative educational language, concern-based organization, clinician-decides framing.
- https://aestheramarketing.com/blog/best-med-spa-websites — 17-site roundup: trust at decision point, concern-based navigation (Facile faceted, Ever/Body shop-by-concern), hover-reveal service grids, real interiors, always-visible booking CTA; adopted concern-first discovery, decision-point CTAs, interior-led trust.
- https://www.scrolltide.co/components + https://ui.aceternity.com/components + https://magicui.design/docs/components + https://ui.shadcn.com/ + https://reactbits.dev/ + https://tympanus.net/codrops/ + https://60fps.design/ (current + prior sessions) — reveals, tickers, direction-aware hover, tabs (instruction only, original code).
- Aesop.com: 403, recorded unavailable. Land-book 403 / SiteInspire 429 (prior sessions).

## Concepts (both rendered, screenshots/omega-x5/)
- CONCEPT A — Quiet Ritual: ivory/limestone/botanical, editorial serif, hospitality calm. axe 0.
- CONCEPT B — Skin Science: platinum/lavender, contemporary sans, educational layers. axe 0.
- Provisional: A. The library is warm hospitality photography; A is maximally distinct from Apex (dark slate), Mesa (dark ember), Forma (warm architectural) and Obsidian (black/crimson).

## What changed
17 pages: home + discovery + facials/peels/microneedling/laser/injectables + consultation + routines + studio + preparation + aftercare + membership + about + faq + booking + contact. Sitemap 159 URLs.
Signatures: educational treatment explorer (topic filters, always ends with clinician); simplified skin-layer SVG with selectable layers (no depths/percentages); direction-aware gallery of rooms/objects (no patients, no clinicians, no outcomes — zero before/after imagery by design); 5-step concierge (admin data only; health info never asked) + admin desk (missing-info flags, assign, reset; localStorage, no PHI); 3-tier membership comparison (no pressure, illustrative prices); 14-input calculator (attendance + maintenance separated, capacity caps, clinical-independence warning, tickers).
Showcase rebuilt: live device preview, walkthrough, concierge + calculator iframes, proposal preview, new-tab full site.

## Assets
5 recovered flagship WebP (inspected: treatment room, second room, serum still life, ritual objects, lounge; licence UNKNOWN — fictional-concept reuse only) + 7 original generations (project tooling, no people/text/faces, rights held): reception, serum macro, botanical/stone, device study, pearl texture, linen/stone, glass ritual. Provenance: docs/omega/serein-assets.json. No stock, no placeholders, no claimed results.

## Evidence
- screenshots/omega-x5/desktop+mobile: concepts, full-length home, showcase, consultation, discovery.
- artifacts/omega-x5-serein-a11y.json — 17/17 routes 0 violations; showcase + concepts 0.
- Interactions: explorer filters, layer buttons, full concierge (missing-time flagged), desk assign, discovery filter, booking preview, calculator recompute (hand-verified) — 0 JS errors.
- Widths 320–1920: 0 overflow after navwrap tightening; reduced-motion safe.
- Before: recovered single-page examples/med-spas @ 56750b0 (replaced).

## Medical-content limitations
Educational language only; no diagnosis, eligibility, prescribing, or recommendations. No practitioner bios, licenses, testimonials, awards, success rates, before/afters, or outcome promises. No PHI fields anywhere; localStorage holds admin-only rows; no HIPAA claim. Prep/aftercare labeled educational, clinician instructions override. Financial estimates must not drive clinical decisions (stated on page).

## Rubric self-check (no invented scores)
Independent visual approval: PENDING. Flagship bar 95; founder retains acceptance.

## Open issues
No real consultations, bookings or payments. No deploy performed.
