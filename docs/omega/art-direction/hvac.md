# Art direction — HVAC (Apex Climate)

## Thesis
Industrial precision with warm human service, built on a drafting-table grid.
A homeowner should feel an engineer is on the other end: measured, legible,
unhurried.

## Audience
Homeowner / service manager; missed after-hours requests, seasonal
maintenance, unclear service areas.

## Reference board (inspected 2026-12-15)
- https://www.scrolltide.co/components — Scrolltide component library.
  Observations: one interaction done physically; spring motion; every state
  (hover, press, drag, focus, touch, reduced motion) checked. Principle
  adopted: scrubbed airflow diagram with still-frame reduced-motion state.
- https://kensingtonmechanical.com/ — Kensington Mechanical (real business).
  Observations: entire headline is the service area ("Serving Eastern New
  England"); 24/7/365 call strip; Schedule Service CTA persistent; trusted-by
  band. Principle adopted: service-area-first headline strip + persistent
  sample-intake CTA, fictionalized (no real phone/booking).
- https://colorlib.com/wp/hvac-company-website-examples/ — 30-site audit.
  Observations: 24/30 name service area; specificity ("two townships") reads
  as local; licence published. Principle adopted: named fictional service
  towns, no fabricated licence numbers.
- https://www.callwaycool.com/ (via Routeless review) — prints the
  service-call fee under the buttons. Principle adopted: honest fee
  *guidance* framing ("what a visit usually covers"), no fabricated prices.

## Composition system
Industrial precision: dark slate field, drafting-grid band, numbered system
list (01/02/03), equipment strip, triage console.

## Brand identity
- Tokens: --paper #101a1e, --ink #e8f1f3, --accent #b8eff0 (cyan), muted
  #8fa2a6, line #34474b.
- Display: Arial/Helvetica tight (-0.05em), uppercase kickers 10px/0.17em.
- Image treatment: desert-home WebP photography, technical captions.
- Voice: plain, diagnostic, "leave diagnosis to a pro".

## Signature interaction
Animated airflow system diagram (SVG path draws on scroll; still frame when
reduced motion) + seasonal planner tabs (cooling / heating / shoulder).

## Supporting patterns
1. Sticky service selector (numbered rows, inspired by shadcn/ui tabs, MIT).
2. Triage console form producing a synthetic handoff summary with reset
   (inspired by Scrolltide form/checks discipline).
3. Equipment gallery strip (lazy images, real alt text).

## Anti-references
No centered hero with three rounded cards; no purple AI gradient; no generic
"we do it all" grid; no live booking claims.

## Status
Source reconstructed from OMEGA IV deployment; refinement pass adds planner
tabs, service areas, FAQ, contact. Score: UNVERIFIED (no vision review).
