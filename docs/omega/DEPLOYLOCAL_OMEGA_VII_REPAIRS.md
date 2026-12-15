# OMEGA VII - Functional repair record

Date: 2026-12-15
Branch: `integration/omega-vii` (workspace `~/deploylocal-omega-vi`)
Scope: shared site systems only. Muse-owned pages
(`site-source/examples/{hvac,plumbing,roofing}`) were not touched.

## Defects confirmed and repaired

1. **Portfolio card actions rendered raw SVG markup** (`portfolio/index.html`).
   `textContent` was used with an SVG string, so all 48 cards showed literal
   `<svg ...>` text. Fixed with `innerHTML`. Verified by DOM test
   (0 raw-markup links, 6 new-tab demo links initially, 48 after show-all).

2. **Industries hub omitted 32 of 48 showcases** (`industries/index.html`).
   Only 23 cards existed. Added the missing 32 catalog cards in-grid with
   original blurbs; hub now links all 48. Verified by capture (all cards
   in-grid) and axe (0 violations).

3. **Sitemap omitted the industries hub.** Added
   `https://www.deploylocal.app/industries/` (now 104 URLs, 0 unmapped).

4. **Six demo micro-sites were orphaned and indexable** (`demos/*`).
   No inbound links, not in sitemap, no robots tag. Added
   `noindex,nofollow` (they are superseded concept demos, preserved verbatim
   otherwise).

5. **Unsplash hotlinks on all six demos pages.** Replaced the six
   `images.unsplash.com` hero URLs with locally hosted copies under
   `site-source/assets/vendor/unsplash/` (same bytes the pages referenced;
   JPEG decode + 1800x1200 verified). Footer attribution kept. Provenance
   recorded in `docs/omega/DEPLOYLOCAL_ASSET_PROVENANCE.json`.

6. **No custom 404 page.** Added `site-source/404.html` (branded, noindex,
   links home/portfolio/industries; served automatically by Vercel).
   Deliberately excluded from sitemap.

7. **Contrast failures on newly covered pages.** The sitemap addition
   exposed 1 failure on `/industries/`; demos (previously outside the
   sitemap-scoped axe runs) had 13–16 each; `/404` had 1. Repaired via
   `fix_contrast.py` plus one systemic fix: darkened shared `--muted`
   `#707a72 → #4f5952` in `demos/demo.css` (also fixed same-class/different-
   background collisions on terrain with section-scoped rules).

## Verification (all deterministic, artifacts in `artifacts/`)

- `tools/test_site_systems.mjs`: **12/12 pass** — portfolio render/search/
  card-links/show-all; automation-lab tabs, reception (gas-safety + hot),
  booking, restaurant math ($8.00 reconciles), estimate defers price;
  pricing CTAs; sitemap hub; demos noindex + local hero.
- `tools/check_site_integrity.py`: 104 sitemap URLs, 0 unmapped, 0 missing
  refs. Remaining 23 orphans are intentional (noindex pages, redirect
  stubs, 404).
- `tools/test_pages.mjs` full axe run: see
  `artifacts/accessibility-source-final.json` (in progress at time of
  writing; per-page re-tests of every touched page report 0 violations).
- Captures: `screenshots/repairs/desktop/` (industries, portfolio, 404,
  voltworks, terrain) — 0 overflow, 0 console/page errors.

## Deliberately not changed

- Muse's three rebuilt examples (coordination boundary).
- Portal/admin/API functionality (verified present; Supabase usage is
  confined to the noindexed portal/admin pages; no secrets in source).
- `vercel.json` (`cleanUrls`), `robots.txt`, sitemap structure.
- No deployments, no outreach, no transactions.

## Known remaining limitations

- Fonts still load from Google Fonts CDN (accepted limitation, noted in VII
  handoff).
- Supabase CDN on portal/admin floats `@2` (not pinned; changing it risks
  auth flows that cannot be tested without credentials).
- Demos pages use photography without per-photo author credit beyond the
  shared Unsplash footer note.
