# DEPLOYLOCAL OMEGA VI - HANDOFF

Updated: 2026-12-14
Workspace: `~/deploylocal-omega-vi`

## What was recovered

- **Authoritative public artifact:** https://www.deploylocal.app, mirrored into
  `site-recovered/` - 103 routes (home, portfolio, automation lab, pricing,
  help, 48 industry showcases, 48 complete examples), 165 resources.
- **Repository of record (public site):** `M4G3LL4N0/deploylocal-website`
  cloned to `site/` at `d794795`.
- **Application repository:** `M4G3LL4N0/deploylocal` (Next.js outreach app
  with Stripe/Supabase), head `81567bf`. Not the static public site.
- **Vercel project:** `noaerth/deploylocal` → `www.deploylocal.app`.
- **Browser infrastructure:** Playwright + Chromium installed and working.
- **Creative toolkit:** 10 DeployLocal skills + 5 vendored Scrolltide
  instruction sets (MIT, attributed; non-MIT library builds excluded).
- **Manifest:** `docs/omega/DEPLOYLOCAL_OMEGA_VI_TASKS.json` for 48 industries.

## What was NOT found

The mandate names these files. They do not exist on this Mac or on
`the NOAERTH server` under any searched path:

- `deploylocal-omega-iv-checkpoint-20261215-updated.tar.gz`
- `reviewer-source-bundle.zip`
- `DEPLOYLOCAL_OMEGA_IV_STATUS.md`
- `DEPLOYLOCAL_OMEGA_IV_COMPLETION.json`
- `deploylocal-sales-catalog.json`
- `DEPLOYLOCAL_CREATIVE_STANDARD.md` (an earlier version; a new standard was
  written at `docs/omega/DEPLOYLOCAL_CREATIVE_STANDARD.md`)

Consequence: the 13 reconstructed websites, square-arrow glyph fixes and
previous validator scripts could not be recovered as source. The deployed
HTML mirror is the best available baseline. Do not claim it is the original
source tree.

Also not located: the local directory from which the static production
deployments were uploaded. Deployments take 2-6 seconds, i.e. prebuilt
static uploads. The mirror re-creates the served output.

## Verified defects in production

- Footer links to `/privacy` and `/terms` return **404** on every one of the
  54 mirrored pages that link them (108 dead references). The sitemap lists
  both URLs. Fix required.
- Home page logs 3 console errors; portfolio 1 (captured in
  `screenshots/*/capture-report.json`).
- axe-core (WCAG 2.x A/AA tags) on 10 flagship routes: 8 violation types.
  Home: 45 colour-contrast nodes across nearly every muted text style.
  Portfolio: 1 `aria-prohibited-attr`. Remodeling 6, restaurants 5,
  med-spas 3, automation lab 4, pricing 2 contrast nodes. Artifact:
  `artifacts/accessibility.json`. Fix by auditing the colour tokens in
  `styles.css` against AA contrast, not by spot-patching elements.

## Commands

```
cd ~/deploylocal-omega-vi
npm run serve:recovered                 # http://127.0.0.1:4173
npm run capture:desktop                # all 103 routes
npm run capture:mobile
npm run capture:contact-sheets
npm run validate:routes
npm run audit:release
python3 tools/build_manifest.py
```

## Next actions (in order)

1. Finish desktop + mobile captures of all 103 routes; review contact sheets.
2. Fix `/privacy` and `/terms` (real production defect).
3. Copy the recovered tree into the authoritative repository on a
   `recovery/omega-vi` branch, after confirming with the owner which of the
   two repos is the deployment source.
4. Re-run `deploylocal-creative-direction` for the six flagships against
   their reference boards; record scores with rendered evidence.
5. Scale to the remaining industries in batches of six.
6. Only after all gates: preview deployment, then authorized production.

## Model routing

Preferred: SubQ Savant Free (architecture, integration, orchestration) and
Muse Ember Free (creative frontend). Fallback to OpenCode Go capacity or
another authorized free model. No paid GPT APIs. On quota exhaustion:
commit, preserve evidence, update this handoff, switch model, resume - do
not restart the project.

## Honesty notes for the next session

- Single-agent session: no independent creative council exists here.
  Independent approval must be marked UNVERIFIED until a separate reviewer
  (agent or human) inspects the captures.
- If the model cannot actually perceive images, it may capture screenshots
  but must not assign visual scores.
- 48/48 source reconstructions have **not** been done. The manifest marks
  them UNKNOWN.
