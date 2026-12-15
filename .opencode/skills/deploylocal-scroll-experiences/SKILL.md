---
name: deploylocal-scroll-experiences
description: Design and implement scroll-driven experiences for DeployLocal websites, including pinned films, parallax scenes, self-drawing paths and sideways reels, with responsive and reduced-motion fallbacks. Use when a page needs a memorable scroll moment rather than stacked fade-ins.
---

# DeployLocal Scroll Experiences

A memorable page has **one moment the scroll performs**. This skill chooses,
builds and verifies that moment.

## When to use

- A page needs a hero or narrative section that responds to scroll.
- A reviewer says the page "scrolls like a document".
- Adding a gallery, timeline, process explainer or cinematic project story.

## Choose the mechanism first

| Need | Use |
| --- | --- |
| Simple reveal / stagger | IntersectionObserver + CSS transitions |
| Scrubbed timeline tied to scroll | CSS `animation-timeline: scroll()` where supported, otherwise a small rAF scrubber |
| Pinned cinematic sequence | Sticky container + progress calculation |
| Path drawing | SVG `stroke-dasharray` driven by progress |
| Horizontal reel | Sticky track translate driven by progress |
| Heavy 3D scene | Only with `deploylocal-shader-engineering` approval |

Do not load GSAP, Motion and Lenis on every route. The smallest mechanism
that achieves the moment wins.

## Method

1. Write the scroll script: what the visitor sees at 0%, 25%, 50%, 75%, 100%.
2. Build the static end state first, so the page is complete without JS.
3. Add progressive enhancement with a single rAF loop and cached
   measurements.
4. Respect `prefers-reduced-motion`: skip pinning, show final states.
5. Test at 320, 390, 768, 1024, 1440 and 1920 widths.
6. Capture screenshots at each checkpoint (`npm run capture:scroll`).
7. Confirm nothing breaks after resize, back-navigation or repeated
   scrolling.

## Performance rules

- Animate transform and opacity; never layout properties.
- Pause work when the section is offscreen or the tab is hidden.
- No scroll-jacking. Native scrolling must remain intact.
- Text must never be unreadable mid-transition.
- Provide a static fallback when JS or WebGL is unavailable.

## Verification

- `screenshots/scroll/<route>/<checkpoint>.png` exist.
- Reduced-motion capture shows complete content.
- No console errors, no horizontal overflow.
- Interaction test confirms the page is still navigable afterwards.

## References

- `.opencode/skills/_vendor/scrolltide/scrolltide-ai-studio/patterns/`
- `.opencode/skills/_vendor/scrolltide/scrolltide-ai-studio/checks.md`
