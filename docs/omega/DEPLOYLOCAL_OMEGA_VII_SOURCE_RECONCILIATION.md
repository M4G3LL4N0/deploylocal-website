# OMEGA VII - SOURCE RECONCILIATION

Date: 2026-12-14/15
Deployment: `dpl_CzawCcLWXRSkb4RPapuB54zoPtVU`
(`deploylocal-kx7zjv8j5-noaerth.vercel.app`, project `prj_w4e4RtPAgqreOCD7kVSmsisJDwdO`)

## Sources compared

| Source | Revision | Content |
| --- | --- | --- |
| Vercel deployment | dpl_CzawCcLWXRSkb4RPapuB54zoPtVU | 238 files: full public site, flagship rebuilds, WebP assets, catalogs, API handlers, portal, admin, Vercel config |
| `M4G3LL4N0/deploylocal-website` | d794795 | Lean standalone marketing page (index.html 4 KB, styles.css, app.js) |
| `M4G3LL4N0/deploylocal` | 81567bf | Next.js prospect/outreach application (Stripe, Supabase) |
| Production mirror | www.deploylocal.app, 2026-12-14 | 103 routes, 165 resources |
| OMEGA VI workspace | local commits 939b425..3cbe830 | Docs, skills, tooling, evidence |

## Hash comparison: deployment vs production mirror

- 131 files byte-identical.
- 33 files differ: exactly the 13 reconstructed examples (6 flagships + 7
  additional industries), their favicons, the 6 flagship industry showcase
  pages, and the portfolio page. The deployment is **newer**.
- 74 files exist only in the deployment: gallery/hero WebP assets, the
  `demos/` micro-sites, `omega/industry-catalog.json`,
  `omega/industry-art-directions.json`, `privacy.html`, `terms.html`,
  `api/*.js`, `admin/`, `portal/` and `vercel.json`.
- 1 file exists only in the mirror: `.DS_Store` (junk).

Artifact: `artifacts/examples-source-vs-production.json`.

## Repository of record

**Determination: no existing remote repository matches this source.**

- The Vercel project has no Git link (`link: null`); it is deployed by CLI
  upload, so there is no configured repository of record.
- `deploylocal-website` contains a *different* lean marketing site; it is
  not this source.
- `deploylocal` is a Next.js sales/outreach product; it is not this source.

Therefore the repository of record for the recovered website source is the
local OMEGA workspace repository, on branch
`recovery/omega-iv-deployment-238`, until the founder designates a remote.
`deploylocal-website` is the closest public-site repository but must not be
overwritten without confirmation.

## Preservation

The recovered tree includes `api/config.js`, `api/create-invoice.js`,
`api/invite-client.js`, `api/stripe-webhook.js`, `portal/`, `admin/`,
`robots.txt`, `sitemap.xml` and `vercel.json`. These are preserved verbatim.
No secrets are present in the file inventory; environment-dependent values
are read from `process.env`.

## Working copy

`site-source/` is the deployment root (`src/src` in the recovered tree).
`deployment-recovery/` remains untouched as the byte-exact recovery.
