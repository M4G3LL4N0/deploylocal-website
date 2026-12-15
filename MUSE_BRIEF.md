# MUSE BRIEF - DeployLocal flagship creative rebuild

Worktree: `~/deploylocal-muse-worktree`
Branch: `muse/flagship-rebuild` (from `integration/omega-vii`)
Prepared: 2026-12-15

## What you have

- `site-source/` - the actual recovered website source (238 files, from
  Vercel deployment `dpl_CzawCcLWXRSkb4RPapuB54zoPtVU`). This is the
  deployment root: pages, `styles.css`, `script.js`, `assets/`, `omega/`,
  `api/`, `portal/`, `admin/`, `vercel.json`.
- `site-source/assets/omega/flagships/<industry>/` - hero + 4 gallery WebP
  images for the six flagships, plus 7 industry hero images.
- `site-source/omega/industry-catalog.json` and
  `industry-art-directions.json` - the 48-industry brand/catalog data.
- `.opencode/skills/` - the 10 permanent DeployLocal skills and the
  vendored Scrolltide instruction references.
- `docs/omega/DEPLOYLOCAL_OMEGA_VI_TASKS.json` - the 48-industry manifest.
- `node_modules` - linked to the main workspace; Playwright + axe work.

## Read first (in this order)

1. `.opencode/skills/deploylocal-creative-direction/SKILL.md`
2. `.opencode/skills/deploylocal-industry-production/SKILL.md`
3. `.opencode/skills/deploylocal-component-discovery/SKILL.md`
4. `.opencode/skills/deploylocal-asset-production/SKILL.md`
5. `.opencode/skills/deploylocal-visual-qa/SKILL.md`
6. `docs/omega/DEPLOYLOCAL_CREATIVE_STANDARD.md`

## Priority assignments

Six flagships first, in this order. Do not start the next until the current
one has rendered before/after evidence.

1. `hvac` - Apex Climate - industrial precision
2. `remodeling` - luxury editorial
3. `auto-detailing` - cinematic motorsport luxury
4. `restaurants` - cinematic culinary editorial
5. `med-spas` - luxury skincare editorial
6. `accounting` - refined financial credibility

Then the seven further redesigned industries:

7. `catering` 8. `coffee-shops` 9. `independent-hotels`
10. `property-management` 11. `real-estate` 12. `vacation-rentals`
13. `wedding-venues`

Each has `/industries/<slug>/` (showcase) and `/examples/<slug>/`
(complete demonstration website).

## Commands (run from the worktree root)

```
# capture desktop / mobile (full page)
node tools/capture.mjs --viewport desktop --routes /examples/hvac/,/industries/hvac/ --site site-source --out screenshots/muse
node tools/capture.mjs --viewport mobile  --routes /examples/hvac/,/industries/hvac/ --site site-source --out screenshots/muse

# scroll checkpoints
node tools/capture_scroll.mjs --routes /examples/hvac/ --viewport desktop

# accessibility (axe WCAG A/AA)
node tools/test_pages.mjs --site site-source --routes /examples/hvac/ --out artifacts/muse-hvac-a11y.json

# contrast detail and repair
node tools/contrast_audit.mjs --site site-source --route /examples/hvac/
python3 tools/fix_contrast.py --site site-source --route /examples/hvac/

# dead links / missing assets
node tools/validate_routes.mjs
```

## Quality bar

- 90/100 minimum on the rubric, 95 for a flagship, with rendered evidence.
- At least two meaningful premium interface patterns per site, recorded
  with licence provenance.
- Original brand identity per industry: palette, type pairing, composition,
  signature interaction. No reused template with different pictures.
- Complete website: homepage, services, gallery/projects, about, pricing or
  quote, booking/consultation, contact, FAQ.
- Responsive 320-1920, keyboard accessible, reduced-motion safe.
- No fabricated reviews, certifications, awards, or real transactions.
  Fictional-concept disclosure stays visible.
- Regulated industries (med spas, accounting, law, dentistry, veterinary,
  insurance) stay administrative - no advice, diagnosis, or real bookings.

## Deliverables per industry

- Revised `site-source/examples/<slug>/index.html` and
  `site-source/industries/<slug>/index.html` (+ any new assets).
- Before/after captures and axe results.
- A row update in `docs/omega/DEPLOYLOCAL_OMEGA_VI_TASKS.json`:
  artDirection, selectedComponents, visualAssets, creativeScore,
  reviewerEvidence, requiredCorrections, revisionHistory.
- A short note in `docs/omega/muse/<slug>.md`: thesis, references
  (actual URLs), what changed, score with observations, open issues.

Commit per industry with a conventional message. Never deploy.

## Honesty

If you cannot inspect a rendered image, say so and mark the visual score
UNVERIFIED. Never invent a score. If a reference cannot be inspected, do
not list it as researched.
