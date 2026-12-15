---
name: deploylocal-visual-qa
description: Capture and review rendered DeployLocal websites - desktop and mobile full-page screenshots, scroll checkpoints, overflow and console checks, contact sheets, and the 100-point creative rubric - before any claim of quality is made.
---

# DeployLocal Visual QA

A route returning 200 is not a website. This skill produces the evidence a
reviewer needs and applies the rubric honestly.

## Capture matrix

| Viewport | Width | Required |
| --- | --- | --- |
| Mobile S | 320 | spot check |
| Mobile | 390 | full-page, every example |
| Mobile L | 430 | spot check |
| Tablet | 768 | spot check |
| Desktop | 1024 | spot check |
| Desktop | 1440 | full-page, every example |
| Wide | 1920 | spot check |

Plus: scroll checkpoints for animated routes, reduced-motion capture, and a
WebGL-disabled capture where shaders are used.

## Commands

```
npm run capture:desktop
npm run capture:mobile
npm run capture:scroll
npm run capture:contact-sheets
```

Artifacts live under `screenshots/<viewport>/` with a machine-readable
`capture-report.json` per run.

## Review procedure

1. Open the full-page capture, not just the first view.
2. Compare against the industry's reference board.
3. Inspect: imagery, typography, composition, navigation, responsive
   behavior, conversion path.
4. Exercise interactions in the browser (menu, form, selector, carousel,
   booking simulation).
5. Check console and network errors, missing assets, horizontal overflow.
6. Score with the approved 100-point rubric only when rendered evidence
   exists.
7. Write specific deficiencies ("hero headline overlaps the CTA at 390px",
   not "needs polish").
8. Send back to implementation; re-capture after every revision.

## Rubric (100)

- Visual art direction 20
- Composition and layout 15
- Brand originality 15
- Typography and readability 10
- Photography and graphics 10
- Responsive experience 10
- Functionality and conversion 10
- Motion and interaction 5
- Accessibility and performance 5

Publication target 90; flagship 95.

## Hard rejections

Any recurrence of: recolored-template repetition, generic AI composition,
inadequate imagery, weak typography, broken responsive layout, dead
navigation, broken forms, fabricated reviews or claims, unlicensed assets,
serious accessibility failures, unhandled JS errors, misleading automation.

## Honesty rule

If the reviewing model cannot actually inspect images, mark visual judgment
UNVERIFIED and hand the capture set to a vision-capable reviewer. Never
invent a score.
