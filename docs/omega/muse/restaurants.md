# Muse note — Restaurants (Mesa Table) · OMEGA X 02

## Thesis
Neighborhood editorial: a paper menu you can read, hours on the door, and a separate door for big nights.
Concept A selected over a night-room Concept B after rendering both.

## References (inspected 2026-12-15)
- https://www.elevenmadisonpark.com/ — Reservations-first minimal menu, Book on Resy, address+phone on homepage, gift cards in 3 places, farm story; adopted booking-first header, hours/address strip, farm→hearth story (no PDFs here — our menu is HTML).
- https://primidigital.com/best-restaurant-websites/ — 25-site 2026 roundup judged on book/order-in-one-tap, location/hours/menu findability, separate events path (24/25), beyond-the-table revenue; adopted separate private-events + catering paths, walk-in policy beside booking (Via Carota pattern), location-before-booking thinking, HTML menus.
- https://www.scrolltide.co/components — Hover List (menu rows that reveal), Neon Stay (booking calendar), Brim (pour), Dock/Spotlight/Expanded galleries, Step Accordion; adopted hover-reveal menu-row discipline + booking-grid idea as original code (instruction only, nothing copied).
- Awwwards restaurant results (search-level: Sans Cravate reservations-first, Restaurant GEM seamless booking flow) — booking-flow-first composition discipline.
- toimi.pro 2026 restaurant roundup (search-level: Noma, EMP as editorial-restraint references) — restraint over effects.

## Concepts (both rendered, screenshots/omega-x/)
- CONCEPT A — Neighborhood Editorial: cream paper, tomato/olive, hours strip, menu-first editorial rows. axe 0.
- CONCEPT B — Night Room: dark ember, candlelight, story-first. axe 0.
- Selection: A. It puts tonight's hours, address and walk-in policy on screen immediately (the #1 research-backed conversion pattern) and reads as a neighborhood room rather than fine dining. Distinct from Apex Climate (no drafting grid, no mono spec, no dark industrial).

## What changed (OMEGA X)
Rebuilt `examples/restaurants/index.html` on Concept A: hours strip; sticky 8-link nav with working mobile menu; editorial hero; readable-menu explorer (4 course tabs + V/VG/GF/N filters + photo plates); story + 4-photo gallery; private-events/catering band with separate doors; reservation demo (party size + 14 evenings, deterministic seeded slots, 9+ routes to events, confirmation preview) + synthetic host book (requested→confirmed→seated→complete, advance + reset); 9-input covers calculator (revenue, contribution, rescued no-shows kept separate, host hours, break-even covers/week, payback); FAQ; close band.
7 subpages (menu, reservations, private-events, catering, our-story, visit, contact) with shared chrome; sitemap +7 URLs (119 total).
Rebuilt `industries/restaurants/index.html`: live device-switching preview, gallery evidence, 6-card walkthrough with deep links, reservation + calculator iframes, fictional proposal request rendering locally, new-tab Open Full Website.

## Components (2+ premium)
1. Interactive menu explorer — course tabs + dietary filter chips + photo plates; inspired by Scrolltide Hover List + shadcn Tabs discipline (instruction only); original code; local: examples/restaurants/#menu-explorer.
2. Reservation availability grid + host-book ledger — deterministic seeded slots, validation, 9+ escalation, state machine; inspired by Scrolltide Neon Stay booking-calendar idea (instruction only); original code; local: examples/restaurants/#reserve.
3. Covers-based value calculator — revenue vs contribution vs rescued no-shows vs time; original code; local: examples/restaurants/#calculator.

## Assets
Reused 5 recovered flagship WebP (hero + gallery-1..4) with inspected alt text: golden-hour dining room + plated fish; fire-roasted roots; hearth bread; banquette room; blood-orange cocktail. No new raster, no third-party imagery. Provenance: OMEGA IV Vercel deployment dpl_CzawCcLWXRSkb4RPapuB54zoPtVU. Dish photos without a matching plate use a monogram plate, not fake photography.

## Evidence
- screenshots/omega-x/desktop+mobile: concept-a, concept-b, examples-restaurants (full-length), industries-restaurants, menu.
- artifacts/omega-x-restaurants-a11y.json — 8/8 routes 0 violations; showcase + concepts 0 after one scoping pass.
- Interaction test: course tabs (3 fire dishes), VG filter (0 + empty state), drink course, 6 enabled slots, hold → SYN row + requested, advance → confirmed, 9+ → events path, calculator recompute — 0 JS errors.
- Width sweep 320/375/390/430/768/1024/1440/1920: 0 overflow, 0 console errors; reduced-motion verified.
- Before: recovered single-page examples/restaurants/index.html @ c344c0a^ (this build replaces it).

## Rubric self-check (no invented scores)
Independent visual approval: PENDING. Target 90+ (flagship bar 95). Founder retains acceptance.

## Open issues
Menu prices are illustrative fiction (disclosed). No real reservations, orders, or messages. Production deploy not performed.
