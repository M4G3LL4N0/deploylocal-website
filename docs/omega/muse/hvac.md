# Muse note — HVAC (Apex Climate) · OMEGA IX flagship

## Thesis
Industrial precision with warm human service on a drafting-table grid.
Concept A selected over a cinematic-comfort Concept B after rendering both.

## References (inspected 2026-12-15)
- https://servicetitan.com/blog/hvac-websites — 10-site roundup; adopted: service-area-first strip, prominent scheduling CTA, financing-clarity habit (fictionalized, no prices), separate page per service.
- https://www.bradhambrothers.com/ — adopted: services/shop/maintenance/service-area IA, instant-quote framing as guided intake, review/social-proof placement (no reviews invented here), community strip idea (not copied).
- https://ui.shadcn.com/docs/components/tabs — TabsList/Trigger/Content pattern (MIT); adopted as interaction model for seasonal planner; original code, no component copied.
- https://www.scrolltide.co/components — physical interaction discipline; adopted scrubbed airflow diagram with still-frame reduced-motion state (instruction only, no upstream source copied).
- https://kensingtonmechanical.com/ (prior session) — area-first strip, persistent scheduling CTA; fictionalized, no real phone.
- Awwwards search results (Idealworks, Dontechcenter, Blackwell, Huston Engineering, ZettaJoule, Podium) — observed via search snippets for industrial composition discipline; no layout, text or assets copied.

## Concepts (both rendered, screenshots in screenshots/omega-ix/)
- CONCEPT A — Industrial Precision: drafting grid, mono spec labels, outline display type, animated supply/return loop. `examples/hvac/concepts/concept-a.html` — axe 0, no overflow, no errors.
- CONCEPT B — Cinematic Comfort: serif editorial, full-bleed image, thermal gradient, chapters. `examples/hvac/concepts/concept-b.html` — axe 0 after scoping one override.
- Selection: A. It renders distinctively with the licensed assets on hand; B depends on residential interior photography we have no licence for, and both concepts share one equipment photo. Warmth is carried by copy, not fabric.

## What changed (OMEGA IX)
Rebuilt `examples/hvac/index.html` on Concept A: sticky 10-link nav with working mobile menu; hero with restrained canvas thermal shimmer (hidden under reduced motion); interactive system explorer (4 components, aria tab pattern); animated duct-flow diagram; seasonal planner tabs; 9 subpages (heating, air-conditioning, indoor-air-quality, maintenance, commercial, about, service-areas, resources, contact) with shared chrome; project gallery reusing 4 flagship WebP + hero; 5-step guided request wizard with validation + gas/burn escalation; synthetic dispatcher dashboard (qualify → schedule → handoff → follow-up, advance + reset); 8-input value calculator (revenue vs profit vs recovered time, break-even, payback); 3-tier plan comparison (illustrative, no prices); towns, FAQ, close band; sitemap +9 URLs.
Rebuilt `industries/hvac/index.html`: live device-switching preview (desktop/mobile iframes of the real implementation), gallery evidence, 6-card feature walkthrough with deep links, automation + calculator iframes, fictional proposal request rendering locally, prominent new-tab Open Full Website.

## Components (2+ premium)
1. Interactive system explorer — aria-selected tab/stage pattern inspired by shadcn/ui Tabs (MIT); original code; local: examples/hvac/index.html#explorer.
2. Guided 5-step request wizard with deterministic lead pipeline — multi-step form + dashboard pattern; original code; local: examples/hvac/index.html#request.
3. Editable value calculator with break-even/payback — original code; local: examples/hvac/index.html#calculator.
4. Restrained thermal canvas shimmer — inspired by Scrolltide shader discipline (instruction only); progressive enhancement with static fallback; local: examples/hvac/index.html#therm.

## Assets
Reused 5 recovered flagship WebP images (hero + gallery-1..4) with descriptive alt text; no new raster generated; no third-party imagery. Provenance: OMEGA IV Vercel deployment dpl_CzawCcLWXRSkb4RPapuB54zoPtVU. No primitive placeholders. System type stack only (no webfont requests).

## Evidence
- screenshots/omega-ix/desktop+mobile: concept-a, concept-b, examples-hvac (full-length), industries-hvac, heating, contact, maintenance.
- artifacts/omega-ix-hvac-a11y.json — 10/10 routes 0 violations; showcase + concepts re-tested 0 after scoped overrides.
- Interaction test (local Playwright): explorer switch, full wizard → LEAD-1004 + qualification, pipeline advance ×2, gas escalation, calculator recompute ($1,674/mo net at 20 inquiries), season tabs — 0 JS errors.
- Width sweep 320/375/390/430/768/1024/1440/1920: 0 overflow (contained table scroll at 320; 1px letter-spacing rounding guarded with overflow-x:clip, sticky preserved); reduced-motion verified (canvas hidden).
- Before: screenshots/muse/desktop+mobile/examples-hvac.png (previous single-page version).

## Rubric self-check (no invented scores)
Direction, composition, typography, responsive, functionality, motion, a11y, performance judged from rendered captures above; independent visual approval: PENDING (no vision-capable reviewer in session). Target 95/100.

## Open issues
Fonts are system stack by design (no external requests). Concept prototypes are noindex and excluded from sitemap. Production deploy not performed.
