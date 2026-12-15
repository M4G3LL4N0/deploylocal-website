---
name: deploylocal-release-engineering
description: Prepare, validate and (only when authorized) deploy DeployLocal releases - repository checkpoints, provenance and route validation, preview deployments, production verification and rollback. Use at the end of a batch or when touching deployment configuration.
---

# DeployLocal Release Engineering

A READY deployment is not proof the website is ready.

## Authoritative project

- Vercel project: `noaerth/deploylocal` → https://www.deploylocal.app
- Repository of record: verify before touching (`deploylocal` app repo and
  `deploylocal-website` static repo both exist; never assume).
- Record the baseline revision before any change.

## Pre-release checklist

1. Working tree reviewed; no secrets, `.env` files, customer data or
   protected-preview tokens staged.
2. Route validation passes for all public routes.
3. Component and asset provenance validate against the manifests.
4. Desktop and mobile captures exist for changed pages.
5. Interaction, accessibility and console checks pass.
6. Contact sheets and scorecard updated.
7. Rollback information recorded (previous deployment URL + revision).

## Commands

```
npm run validate:routes
npm run validate:licenses
npm run audit:release
```

## Preview first

Deploy to an isolated preview, then verify:

- The alias serves the intended build.
- Every changed route returns 200 and renders.
- No 404s for assets or previously working routes.
- Forms and simulations behave (and cannot transact).

## Production

Deploy only with explicit authorization. After promotion:

- Verify the production alias, not just the deployment URL.
- Re-run the route and interaction checks against production.
- Record deployment metadata and rollback instructions in the release doc.

## Security boundaries

Never expose production credentials, customer information, private
proposals, sales databases, API secrets or deployment tokens. Public demos
must not execute real transactions, bookings, calls, messages or outreach.
