---
name: deploylocal-dashboard-design
description: Design business-owner dashboards and customer-facing app screens for the DeployLocal Automation Lab - CRM, scheduling, quotes, tickets, inventory, reporting - with data that reconciles, semantic tables, plain-SVG charts and a responsive app shell.
---

# DeployLocal Dashboard Design

A dashboard is an answer, not a wall of cards. Every number must agree with
every other number on the screen.

## When to use

- Automation Lab demonstrations.
- Customer portal mockups.
- Property-management maintenance dashboards.
- Sales/CRM or reporting views.

## Method

1. **Name the decision** the screen helps the owner make ("which jobs are at
   risk this week?").
2. **Model the data first.** Write the deterministic seed data and compute
   totals, shares and deltas from it. Never hand-type a KPI that a chart
   also displays.
3. **Reconcile arithmetic.** Shares sum to 100, totals equal the sum of rows,
   currency uses `Intl.NumberFormat`, dates use a single timezone.
4. **Layout the shell:** skip link, sidebar or topbar, primary action,
   content region, responsive collapse.
5. **Tables:** semantic `<table>`, sortable headers with `aria-sort`,
   tabular figures, empty and error states.
6. **Charts:** plain SVG with accessible summaries; no chart library unless
   justified.
7. **States:** loading, empty, populated, error, and success after an action.
8. **Interactivity:** real state changes, validation, reset. Clearly label
   simulated workflows.

## Quality gates

- [ ] Numbers reconcile under a script check
- [ ] Contrast passes AA; focus visible
- [ ] No clipped labels at 320px
- [ ] Keyboard-only path works
- [ ] Reset returns to a clean state
- [ ] No real customer data is collected or transmitted

## References

- `.opencode/skills/_vendor/scrolltide/scrolltide-ui/patterns/`
- `.opencode/skills/_vendor/scrolltide/scrolltide-ui/checks.md`
