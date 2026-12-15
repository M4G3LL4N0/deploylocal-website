# Art direction — Roofing (Ridgeline Roofing)

## Thesis
Craft and field journal: a surveyor's notebook where every claim is shown,
not told — measured drawings, before/after evidence, a photo checklist the
visitor can hold in their head.

## Audience
Homeowner / estimator; inspection requests, unclear scopes, project
follow-up; storm-urgent vs planned-replacement split.

## Reference board (inspected 2026-12-15)
- https://www.scrolltide.co/components — Scrolltide components.
  Observations: before/after reveals ("Reveal Gallery": second picture
  breaks through by effect); "Step Path": dashed process line draws itself
  on scroll. Principle adopted: range-input before/after slider + SVG
  self-drawing inspection path.
- https://resultsdigitalus.com/articles/best-roofing-websites/ — 24-site
  conversion gallery (Mr. Roof, Baker, Hippo, Yuras…). Observations:
  persistent click-to-call on mobile; trust band above the fold; filterable
  project gallery (Baker: by material/location); single-field ZIP form
  (Hippo); phone in 36px type (Yuras); three-field ceiling on forms.
  Principle adopted: sticky sample-inspection bar, filterable SVG project
  gallery, 3-field inspection intake. Fictionalized: no real phone, no
  fabricated review counts or GAF badges.
- https://skillmammoth.com/blog/roofing-website-design — Cenco/Mama's Metal
  patterns. Observations: proof line under the button; service area in the
  headline; Projects + Financing in main menu. Principle adopted: headline
  carries the fictional service area; repair-vs-replacement comparator
  answers the financing-adjacent question honestly.
- https://www.devzey.com/blogs/roofing-company-website-design —
  Observations: gallery as portfolio (scope + outcome captions), not photo
  dump; inspection form on every page. Principle adopted: captioned project
  cards with scope lines; intake reachable from hero, gallery and FAQ.

## Composition system
Field journal: sandstone paper, ink rules, mono field labels, rust accents,
measured SVG roof drawings, checklist motifs.

## Brand identity
- Tokens: --paper #f4eee1 (sandstone), --ink #26221d, --accent #a34a24
  (rust, AA on paper), --moss #5c6650, --line #ddd2bd.
- Display: Georgia serif with italic accents; labels ui-monospace.
- Image treatment: original measured SVG roof studies (plan/eave/ridge),
  before/after scenes drawn as line + wash pairs.
- Voice: surveyor-plain, "assessment belongs to a qualified roofer".

## Signature interaction
Before/after roof comparison slider (range input, keyboard accessible,
works with JS disabled at 50/50) + filterable project gallery (material /
job-type chips, honest counts).

## Supporting patterns
1. Before/after slider (original code; inspired by comparison-slider
   conventions, no upstream source).
2. Filter chips + gallery (inspired by shadcn/ui tabs/toggles, MIT).
3. Inspection intake producing a synthetic photo-checklist handoff with
   reset (Scrolltide form discipline).

## Anti-references
No dark hero with generic house stock; no three white cards; no star-rating
badges; no manufacturer logos; no storm-chaser urgency copy.

## Status
Full rebuild (legacy template replaced). Score: UNVERIFIED. Captures + axe
required before PASS.
