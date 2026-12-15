---
name: deploylocal-component-discovery
description: Research, license-check and select premium UI patterns from 21st.dev, Aceternity UI, Magic UI, React Bits, shadcn/ui, Kokonut UI, Animate UI and Motion Primitives before implementing anything custom. Use when a website needs a distinctive interaction or component.
---

# DeployLocal Component Discovery

Do not reinvent a solved interaction, and do not install a library because it
looks impressive. Discover, verify, select, adapt.

## Ecosystem map

| Source | Strength | Licence caution |
| --- | --- | --- |
| shadcn/ui | Accessible primitives, owned source | MIT |
| Magic UI | Marketing motion, marquees, bento | MIT |
| Aceternity UI | Spectacular hero effects | Per-component terms; check each |
| 21st.dev | Aggregated registry | Each component inherits upstream licence |
| React Bits | Text/animation effects | Commons Clause on some components |
| Kokonut UI | Polished app blocks | Check repository licence |
| Animate UI | Animated primitives | Check repository licence |
| Motion Primitives | Small motion utilities | MIT |

## Method

1. Define the job: what must the visitor understand or do?
2. Search the ecosystems above for patterns that do that job.
3. For every candidate record: source URL, upstream author, licence,
   commercial-use status, source-redistribution status, dependencies.
4. Render or preview the component where possible. Reject anything that is
   inaccessible, desktop-only, or heavier than the job requires.
5. Select at most the patterns the design calls for. Every website needs at
   least **two meaningful premium patterns**, but more is not better.
6. Adapt to the brand: tokens, typography, motion timing. Never ship a stock
   component with default styling.
7. Record the decision in `docs/omega/component-provenance.json` and in the
   industry's manifest entry.

## Red flags

- A component that only works with React when the site is static HTML.
- A "free" component whose licence forbids commercial use.
- Components requiring a remote runtime dependency.
- Ten effects competing on one page.
- Copy-pasted source with no attribution.

## Deliverable per industry

A component selection record:

```json
{
  "industry": "hvac",
  "patterns": [
    {
      "name": "sticky service selector",
      "inspiredBy": "shadcn/ui tabs",
      "licence": "MIT",
      "commercialUse": true,
      "sourceRedistribution": true,
      "localPath": "examples/hvac/index.html",
      "why": "Lets homeowners narrow 12 services without leaving the page."
    }
  ]
}
```

## References

- `.opencode/skills/_vendor/scrolltide/scrolltide-components/patterns/INDEX.md`
- `docs/standards/DEPLOYLOCAL_CREATIVE_STANDARD.md`
