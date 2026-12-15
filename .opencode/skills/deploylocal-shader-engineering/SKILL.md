---
name: deploylocal-shader-engineering
description: Build reusable WebGL2/GLSL creative backgrounds for DeployLocal websites (fluid gradients, metallic reflections, glass refraction, light fields, organic noise, particles, procedural water, technical grids) with mobile fallbacks and reduced-motion support. Use only when a shader genuinely serves the brand.
---

# DeployLocal Shader Engineering

A shader is a picture, not an effect. It must belong to the industry and must
never be required to use the business website.

## When to use

- Automotive detailing: controlled metallic reflections and studio light.
- Pool services: procedural water.
- Architecture: restrained material or light study.
- Energy/solar: technical energy-flow graphics.
- Fitness: controlled energetic motion.
- DeployLocal agency: interactive system diagram.

Do **not** use a shader for accounting, law, insurance or dentistry merely
because it is available. Restrained typography and photography often win.

## Prerequisites

- Creative direction approved (`deploylocal-creative-direction`).
- A static fallback image or CSS gradient designed first.

## Method

1. Write the visual brief: palette (five stops), motion character, grain,
   loop length, where it sits, what it must not cover.
2. Choose the renderer: CSS/canvas for cheap effects, WebGL2 for true
   shaders. One shader per page at most.
3. Implement with:
   - fixed internal resolution capped (e.g. max 1280px wide, DPR capped at 1.5),
   - pause when offscreen (`IntersectionObserver`) or tab hidden,
   - `prefers-reduced-motion` → single still frame,
   - WebGL context-loss handling and cleanup on route change,
   - no text or controls drawn inside the canvas.
4. Verify the loop seam, banding, and context loss with
   `.opencode/skills/_vendor/scrolltide/scrolltide-shaders/scripts/shadercheck.mjs`
   if the project has a Node toolchain.
5. Capture mobile and desktop screenshots, plus a reduced-motion capture.

## Hard rules

- Never use Scrolltide marketing videos or screenshots as DeployLocal work.
- Original shader code, or a licensed implementation with provenance
  recorded in `docs/omega/component-provenance.json`.
- No shader may block navigation, forms or reading.
- Always ship a non-WebGL fallback.

## References

- `.opencode/skills/_vendor/scrolltide/scrolltide-shaders/patterns/`
- `.opencode/skills/_vendor/scrolltide/scrolltide-shaders/checks.md`
