# Muse note — Roofing (Ridgeline Roofing)

## Thesis
Craft and field journal: a surveyor's notebook — measured drawings, before/after evidence, a photo checklist the visitor can hold.

## References (inspected 2026-12-15)
- https://www.scrolltide.co/components — reveal/step-path patterns; adapted as range-input before/after slider + self-drawing survey path. Original code.
- https://resultsdigitalus.com/articles/best-roofing-websites/ — 24-site conversion gallery (Mr. Roof, Baker, Hippo, Yuras…): persistent mobile CTA, trust band above fold, filterable gallery, single-field ZIP form, 3-field ceiling; adopted sticky inspection bar, filter chips with honest counts, 3-field intake. Fictionalized: no real phone, no review counts, no manufacturer badges.
- https://skillmammoth.com/blog/roofing-website-design — proof line under button, area in headline; adopted fictional area headline + process proof line.
- https://www.devzey.com/blogs/roofing-company-website-design — gallery as captioned portfolio; adopted scope-captioned project cards.

## What changed this session
Full rebuild of legacy template into a complete concept: sticky header with sample-inspection CTA, hero with self-drawing survey SVG, before/after range slider (keyboard accessible, 50/50 no-JS), repair-vs-replace comparator, filterable 6-project gallery with honest counts, inspection console returning 5-item photo checklist, areas, illustrative economics, FAQ, contact, footer.

## Components (2+ premium)
1. Before/after comparison slider — original code (range input + clip-path, no-JS fallback at 50/50).
2. Filter chips + gallery — inspired by shadcn/ui tabs/toggles (MIT); original code.
3. Inspection console with photo-checklist handoff — Scrolltide form discipline.

## Assets
All original inline SVG (survey, slopes, projects). No stock, no hotlinks. Commercial use: owned.

## Evidence
- screenshots/muse/desktop+mobile/examples-roofing.png
- artifacts/muse-roofing-a11y.json — 0 violations
- artifacts/muse-interactions.json — slider, filter, intake PASS
- Rendered inspection performed by model; creative score: UNVERIFIED.

## Open issues
Gallery uses drawings, not photos; a future asset pass could add photographed project WebP sets like the flagships.
