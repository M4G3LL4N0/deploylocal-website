---
name: deploylocal-industry-production
description: The end-to-end pipeline for producing one DeployLocal industry website - research, reference board, art direction, component selection, assets, implementation, automation, financial model, browser verification, review and revision. Use whenever building or rebuilding an industry demonstration.
---

# DeployLocal Industry Production

This is the production line. Each industry moves through every stage and
records evidence. No stage may be skipped because the route already exists.

## Stage 0 - Brief

- Business type, services, customer, service area, tone.
- Required routes (home, services, gallery/projects, about, pricing/quote,
  booking/consult, contact, FAQ, resources).
- Regulated-industry boundary (dentistry, law, veterinary, med spa,
  insurance): administrative-only interactions, no clinical or legal
  advice, no real bookings or payments.

## Stage 1 - Research (mandatory)

- Minimum three high-quality references, including at least one real
  business in the category.
- Primary sources: scrolltide.co, land-book.com, 21st.dev, ui.aceternity.com,
  magicui.design. Secondary: godly.website, awwwards, siteinspire, 60fps,
  footer.design, landingfolio, locomotive.ca, apple.com.
- Inspect each one; record URLs and observations in the reference board.

## Stage 2 - Direction

Run `deploylocal-creative-direction`. Output the art-direction document.

## Stage 3 - Components

Run `deploylocal-component-discovery`. Select at least two meaningful
premium patterns. Record provenance.

## Stage 4 - Assets

Run `deploylocal-asset-production`. Produce the imagery and graphics the
direction requires.

## Stage 5 - Implementation

- Build every route as a complete business website.
- All navigation and interactions work.
- Responsive from 320 to 1920.
- Use shaders/motion only per `deploylocal-shader-engineering` and
  `deploylocal-scroll-experiences`.
- No dead links, no broken forms, no unhandled errors.

## Stage 6 - Automation and value

- An appropriate automation demonstration (quote request, booking intake,
  service selector, dashboard).
- A financial model with editable assumptions, clearly separating revenue,
  profit, recovered time and cash savings. No guaranteed results.

## Stage 7 - Verification

Run `deploylocal-visual-qa`: desktop and mobile full-page captures, scroll
checkpoints, interaction tests, console/network/overflow checks,
accessibility pass.

## Stage 8 - Independent review and revision

- Score against the rubric with rendered evidence.
- List specific deficiencies.
- Revise source, rebuild, re-capture.
- Repeat until the target is met or the limitation is documented.

## Stage 9 - Record

Update the industry's entry in `DEPLOYLOCAL_OMEGA_VI_TASKS.json`:
references, direction, components, assets, routes, captures, tests, score,
reviewer evidence, corrections, revision history.

Status vocabulary: PASS, PARTIAL, BLOCKED, UNKNOWN. Missing evidence is
never PASS.

## Anti-template rule

Before accepting, place the page beside two unrelated industries. If they
share palette, type, section order and signature interaction, reject.
