# Muse note — Plumbing (Clearflow Plumbing)

## Thesis
Editorial water-and-stone: a print-like service journal where water flow is the wayfinding metaphor.

## References (inspected 2026-12-15)
- https://www.scrolltide.co/components — hover-expand cards (Kiln), step accordions; adapted as taxonomy cards + dual-path tabs. Original code, no upstream source copied.
- https://www.jimmyjoesplumbing.com/ — full service taxonomy in nav, emergency/planned split, Valleywide area language, schedule + phone side by side; adopted taxonomy-first IA and dual-path intake (fictionalized).
- https://www.ciwebgroup.com/guides/best-plumbing-website-design — decision system per service + planning pricing support; adopted per-lane detail rows + editable planning calculator.
- https://builtrightdigital.com/best-plumbing-websites/ — light pages, repeated contact path; adopted single-file build, CTA in three depths.

## What changed this session
Full rebuild of legacy template (7.8 KB generic page) into a complete concept: utility bar, sticky header, hero with animated pipe-flow SVG responding to triage tabs, emergency/planned dual path, 6-lane hover-expand taxonomy, intake console with ticket queue + reset (owner view), service areas, illustrative economics calculator, FAQ, contact, footer.

## Components (2+ premium)
1. Dual-path triage tabs — inspired by shadcn/ui tabs (MIT); original code.
2. Hover-expand service taxonomy cards — inspired by Scrolltide Kiln/expanded-cards (instruction only); original code.
3. Intake console with deterministic ticket queue — inspired by Scrolltide UI screen discipline (numbers reconcile, labelled simulation).

## Assets
All original inline SVG (pipe schematic, no raster available for plumbing). No stock, no hotlinks. Commercial use: owned.

## Evidence
- screenshots/muse/desktop+mobile/examples-plumbing.png
- artifacts/muse-plumbing-a11y.json — 0 violations; contrast audit 0 failing nodes
- artifacts/muse-interactions.json — path tabs, intake queue + reset, calculator PASS
- Rendered inspection performed by model; creative score: UNVERIFIED.

## Open issues
No photographic assets for plumbing (none exist in recovery). A future asset pass could add 3–5 original photos or WebP illustrations.
