# Art direction — Plumbing (Clearflow Plumbing)

## Thesis
Editorial water-and-stone: a calm, print-like service journal where water
flow is the wayfinding metaphor. The visitor follows the pipe, not a menu.

## Audience
Homeowner / dispatcher; incomplete issue details, urgent leaks, repetitive
questions. Must separate emergency from planned work in the first screen.

## Reference board (inspected 2026-12-15)
- https://www.scrolltide.co/components — Scrolltide components.
  Observations: hover-to-expand cards ("Kiln Card": chosen card widens,
  neighbours narrow, text never re-wraps); step accordions with sliding
  picture. Principle adopted: hover-expand service taxonomy cards, single
  open panel.
- https://www.jimmyjoesplumbing.com/ — Jimmy Joe's Plumbing, Mesa AZ (real).
  Observations: menu is a full service taxonomy (heaters, backflow,
  disposals, treatment each own entry); "Valleywide" service-area language;
  Schedule + phone side by side; emergency section distinct from planned.
  Principle adopted: taxonomy-first nav, emergency/planned dual path,
  fictionalized area ("Cedar Valley & river towns").
- https://www.ciwebgroup.com/guides/best-plumbing-website-design —
  conversion guide. Observations: decision system, not template; separate
  drains/sewer/repipe/heaters/treatment/fixtures; publish coverage; planned
  projects need pricing + financing + decision support. Principle adopted:
  per-service detail rows + planning calculator with editable assumptions.
- https://builtrightdigital.com/best-plumbing-websites/ — 25-site audit.
  Observations: winners keep homepage HTML light (<200KB), repeat contact
  path in header/body/footer. Principle adopted: single-file build, CTA
  repeated in three depths.

## Composition system
Luxury editorial meets technical diagram: porcelain field, deep-teal ink,
serif display, mono kickers, a continuous animated pipe-flow SVG running
down the page spine.

## Brand identity
- Tokens: --paper #f6f4ee (porcelain), --ink #123c40 (deep teal),
  --accent #0e7c6b (mint, AA on paper), --accent-ink #ffffff,
  --stone #8a938c, --line #dfe2d8.
- Display: Palatino/Georgia serif, tight; kickers ui-monospace 10px.
- Image treatment: original hand-drawn SVG pipe/house diagrams, no stock.
- Voice: respectful, unhurried, safety-first ("water off first").

## Signature interaction
Animated water-flow diagram: a house pipe schematic whose flow dashes move
toward the fixture the visitor selects in the triage tabs; still frame when
reduced motion.

## Supporting patterns
1. Emergency/planned dual-path tabs (inspired by shadcn/ui tabs, MIT).
2. Hover-expand service taxonomy cards (inspired by Scrolltide Kiln/expanded
   cards; original code, no upstream source copied).
3. Intake console producing a synthetic handoff + deterministic owner-view
   queue card with reset (Scrolltide UI: numbers reconcile, labelled
   simulation).

## Anti-references
No teal-gradient hero with centered headline; no three identical white
cards; no stock photo of a wrench; no "24/7 emergency plumber" claims.

## Status
Full rebuild (legacy template replaced). Score: UNVERIFIED (no vision
review). Captures + axe required before PASS.
