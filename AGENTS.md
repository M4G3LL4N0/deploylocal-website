# AGENTS.md - DeployLocal OMEGA VI workspace

## Mission

Produce exceptional, original, commercially credible websites for the 48
DeployLocal industry demonstrations and for DeployLocal itself. A working
route is not a finished website. Quality is judged from rendered evidence.

## Mandatory pre-flight

Before building or redesigning any website, load and follow the applicable
skills in `.opencode/skills/`:

1. `deploylocal-creative-direction` - establish original art direction.
2. `deploylocal-industry-production` - the end-to-end pipeline.
3. `deploylocal-component-discovery` - premium patterns and licences.
4. `deploylocal-asset-production` - imagery and provenance.
5. `deploylocal-premium-sections` - page vocabulary.
6. `deploylocal-scroll-experiences` - only if the design needs scroll.
7. `deploylocal-shader-engineering` - only if a shader serves the brand.
8. `deploylocal-dashboard-design` - automation/portal screens.
9. `deploylocal-visual-qa` - before claiming any quality result.
10. `deploylocal-release-engineering` - before any deployment.

Vendored reference instructions live in
`.opencode/skills/_vendor/scrolltide/` (MIT, attributed; library builds
excluded).

## Evidence rules

- Every route claim needs a capture: `screenshots/<viewport>/<slug>.png`.
- Every captured page needs a check in the `capture-report.json`.
- Missing evidence is `UNKNOWN`, never `PASS`.
- Do not fabricate expert participation, independence, scores, tests or
  screenshots.
- If the active model cannot inspect images, mark visual judgment
  `UNVERIFIED` and route the captures to a vision-capable reviewer.

## Honesty and safety

- Fictional-concept disclosures on every demonstration.
- No fabricated reviews, certifications, awards or business claims.
- No real bookings, dispatches, payments, calls, messages or outreach from
  public demos.
- Regulated industries stay administrative: no clinical or legal advice.
- Never expose credentials, customer data, private proposals or tokens.

## Commands

```
npm run serve:recovered      # serve the recovered public site on :4173
npm run capture:desktop      # Playwright full-page captures
npm run capture:mobile
npm run capture:contact-sheets
npm run validate:routes      # dead links / missing assets
npm run audit:release        # release gate summary
node tools/capture.mjs --viewport desktop --routes all --site site-source
node tools/test_pages.mjs --site site-source --routes all
```

## Layout

- `site-source/` - recovered website source (deployment root, 238 files from
  Vercel deployment dpl_CzawCcLWXRSkb4RPapuB54zoPtVU). Edit here.
- `deployment-recovery/` - byte-exact recovery with hashes; never edit.
- `site-recovered/` - deployed public artifact mirrored from
  https://www.deploylocal.app (103 routes, 165 resources).
- `site/` - clone of the GitHub repository of record
  (M4G3LL4N0/deploylocal-website).
- `docs/omega/` - manifest, provenance, standards, handoff.
- `screenshots/` - rendered evidence.
- `artifacts/` - deterministic validation output.
- `tools/` - capture, mirror, validation and manifest scripts.

## Standing cautions

- The OMEGA IV checkpoint archives named in the mandate were not present on
  this Mac or on the NOAERTH server. The deployed site is the recovered baseline.
- The production source directory has not been located. Do not pretend the
  recovered HTML mirror is the original source tree.
- Search policy for the NOAERTH server applies: bounded roots only, no
  recursive scans over `/home`, `/srv`, `/var`, `/usr`, `/etc`.
