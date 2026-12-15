---
name: deploylocal-premium-sections
description: Build page sections (hero, services, pricing, testimonials, FAQ, CTA, footer, contact) that drop into a DeployLocal site without breaking it, with scoped tokens, fluid layouts, honest forms and entrances that always finish.
---

# DeployLocal Premium Sections

A section adds to a page; it never rearranges it. Sections are the vocabulary
of every DeployLocal website, so they must be coherent, accessible and
reusable without looking reused.

## When to use

- Assembling a page from a section plan.
- Adding a pricing table, contact block, FAQ, CTA band or footer.
- A section looks fine alone but breaks inside a host page.

## Method

1. **Slot it.** Decide where the section sits and what it must not disturb
   (host headings, buttons, spacing rhythm).
2. **Prefix and scope.** Namespace classes and design tokens. Include a
   scoped reset strong enough to survive hostile host CSS.
3. **Layout fluidly.** Container queries or clamp-based spacing; verify at
   320, 390, 768, 1024, 1440 and 1920.
4. **Motion that finishes.** Entrance animations must end at full opacity
   even if the observer fires late or reduced motion is on.
5. **Honest forms.** Label every field, validate inline, and never pretend to
   send. Simulated submissions must say they are simulated.
6. **No fake content.** No invented awards, certifications, reviews or
   client names. Use fictional-concept disclosures.
7. **Compose for variety.** Do not repeat the same section order across
   unrelated industries.

## Acceptance checklist

- [ ] Keyboard reachable, visible focus, labelled controls
- [ ] No horizontal overflow at any tested width
- [ ] Text contrast meets WCAG 2.2 AA
- [ ] Reduced-motion safe
- [ ] No console errors
- [ ] Works with JS disabled (content remains)
- [ ] Does not restyle the host page

## References

- `.opencode/skills/_vendor/scrolltide/scrolltide-sections/patterns/`
- `.opencode/skills/_vendor/scrolltide/scrolltide-sections/checks.md`
