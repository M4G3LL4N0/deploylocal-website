# DeployLocal source handoff - verified record

Date: 2026-12-15

## Verified GitHub repository (remote of record for website source)

**https://github.com/M4G3LL4N0/deploylocal-website** (public, default branch `main`)

Determination, checked against the live Vercel project:

- Vercel project `noaerth/deploylocal`
  (`prj_w4e4RtPAgqreOCD7kVSmsisJDwdO`, team
  `team_Lz4OCU2eTnruvq8tL9XUVkUZ`) serves `www.deploylocal.app`.
- Its API record has **`link: null`** - the project is deployed by CLI upload
  and is not Git-connected. Neither GitHub repository is the deployment
  source, so there is no Vercel-configured remote of record.
- `M4G3LL4N0/deploylocal-website` is the public **website** repository, so it
  is the appropriate destination for website source.
- `M4G3LL4N0/deploylocal` is the Next.js prospect/outreach application
  (Stripe, Supabase), not this website.

## Pushed remote branches

| Branch | Commit | Contents |
| --- | --- | --- |
| `integration/omega-vii` | `5003458` (contains repair commit `a13595b`) | Recovered 238-file source, OMEGA VII repairs, legal-route verification |
| `muse/flagship-rebuild` | `7f8a145` | Muse Batch 1: rebuilt plumbing + roofing, extended HVAC, records |

`main` on the remote was not touched; no force-push occurred.

`git ls-remote` resolves both refs to the exact local commits above.

## Local repository and worktrees

- Integration repository: `/Users/matador/deploylocal-omega-vi`
  - branch `integration/omega-vii` at `5003458`
  - branches `main` and `recovery/omega-iv-deployment-238` at `50f43c0`
  - remote `website` = https://github.com/M4G3LL4N0/deploylocal-website.git
- Muse worktree: `/Users/matador/deploylocal-muse-worktree`
  - branch `muse/flagship-rebuild` at `7f8a145`
- Website clone (not a worktree): `/Users/matador/deploylocal-omega-vi/site`
  - `M4G3LL4N0/deploylocal-website` main at `d794795`

## Verified Git bundle (transfer fallback)

- Path: `/Users/matador/deploylocal-omega-vi/artifacts/deploylocal-omega-vii-20261215.bundle`
- Size: 38 MB, all refs, verified with `git bundle verify`
  ("records a complete history")
- SHA-256: `d9ee51d058bcdf194895b51c964512ff4deb3a9191145a18daad77c251384ee4`
- Checksum file: `artifacts/deploylocal-omega-vii-20261215.bundle.sha256`
  (note: `artifacts/*.bundle` is gitignored, so the bundle is local only).
- Uncommitted source/assets: none. The only untracked item is a
  `node_modules` convenience symlink in the Muse worktree.

## /privacy and /terms

- Source: `privacy.html` and `terms.html` at the site root; all 59 pages link
  `/privacy` and `/terms`; `vercel.json` sets `cleanUrls: true`, so those URLs
  serve the pages.
- Contents checked: real DeployLocal privacy notice and terms, last updated
  December 14, 2026, with operator address and `hello@deploylocal.app`.
- Verified in the local Playwright environment: `/privacy` and `/terms` both
  return 200 with the correct titles and policy text, and the footer links on
  `/` resolve. Both pages pass axe with 0 violations.
- Production still returned 404 on 2026-12-14 because it serves an older
  deployment. Fixing production requires an authorized deployment, which was
  not performed.

## Remaining limitations

- No Git-linked Vercel project exists; the deployment source is still a
  local upload directory that has not been located.
- The pushed branches have unrelated history to `deploylocal-website` main;
  they are preservation branches, not a merge target.
- Both GitHub repositories are public. Internal docs were reviewed for
  credentials (none), and the server hostname was redacted before pushing.
- Google Fonts and the Supabase CDN remain external runtime dependencies.
