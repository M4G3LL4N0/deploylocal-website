---
name: deploylocal-asset-production
description: Produce, source, optimize and record provenance for images, illustrations, textures, icons and motion assets used on DeployLocal websites. Use before a page relies on imagery, and whenever an asset's licence or quality is unknown.
---

# DeployLocal Asset Production

The original portfolio was rejected partly for weak visual assets. Every
asset must be relevant, high quality, licensed and recorded.

## Available means (verify before claiming)

- Authorized image generation (when the environment actually provides it).
- Original vector graphics, diagrams and brand marks written by hand.
- Legitimately licensed photography or icon sets.
- Screenshots generated from our own working sites.

Never: Google Images, Pinterest, inspiration-gallery screenshots, stock
previews, or anything without a recorded licence.

## Asset brief

For each asset record:

- Purpose and placement
- Industry relevance
- Required dimensions and aspect ratios
- Style constraints (lighting, palette, grain)
- Alt text intent
- Licence and source

## Production method

1. Write the asset brief before generating or sourcing.
2. Produce at the largest needed size; keep an original.
3. Check anatomy, equipment accuracy, lighting, composition and
   consistency with the brand.
4. Optimize: AVIF/WebP with fallbacks, responsive `srcset`, explicit width
   and height, lazy loading below the fold.
5. Store locally. No fragile hotlinks.
6. Record in `docs/omega/asset-provenance.json`.
7. Inspect the asset inside the rendered page, not only in isolation.

## Quality gates

- [ ] Not a placeholder, gradient blob or generic AI artifact
- [ ] Correct crop at 320, 390, 768, 1440
- [ ] File size appropriate
- [ ] Decorative images use empty alt; informative images have real alt text
- [ ] Provenance complete
- [ ] Commercial use permitted

## Honesty rule

If the environment cannot generate premium raster imagery, do not claim it
can. Use original vector work, licensed alternatives, or clearly marked
placeholder plans - never fabricated screenshots of the work.
