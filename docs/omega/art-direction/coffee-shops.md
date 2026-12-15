# Art direction — Coffee Shops · Common Grounds Coffee · OMEGA X 11

## Thesis

A neighborhood counter at 7:40 in the morning: warm paper, espresso ink and
marigold signage, composed like a printed café menu that keeps moving.

Audience: people who already walk past the shop, plus the owner who needs a
system behind the counter. The site must feel like a place, not a product grid.

## Reference board (inspected 2026-12-15)

| URL | Observation | Translated, never copied |
| --- | --- | --- |
| https://onyxcoffeelab.com/ | Editorial "pilgrimage" voice; huge photography; learn/brew-guide library; classes, locations, wholesale in one IA; cream surfaces with dark-green type. | Education-first sections and a brewing library. No layout, brand, imagery or copy reused. |
| https://www.stumptowncoffee.com/ | Poster-like awning graphics; product cards carry tasting notes and roast level; coffee quiz; club subscription; brew guides. | Tasting-note vocabulary and a playful, print-shop tone. No assets or composition reused. |
| https://counterculturecoffee.com/ | Dense catalogue; brew-guide grid; training centers; transparency framing; rewards and subscriptions. | Honest sourcing language and a rewards simulation. No code, assets or layout reused. |
| Scrolltide Components / Shaders, Aceternity UI, Magic UI, React Bits, Codrops, Motion Primitives (prior sessions + this one) | Pattern vocabulary: marquee tickers, tabbed panels, reveal-on-scroll, canvas particle motion, magnetic buttons. | Instruction only; every effect is hand-written original CSS/JS/canvas. |

## Composition system

**Warm daylight editorial + menu information design.** A cream paper field,
espresso text, one marigold accent and a clay secondary. Asymmetric two-column
hero (wordmark + counter card), full-width photographic bands, sticky tabbed
menu, ruled tables, and a "ticket" motif (dashed edges, mono numerals) for
anything transactional.

## Brand identity

- Wordmark: `COMMON GROUNDS` set tight in a condensed grotesque, with a small
  marigold roundel containing a hand-drawn cup glyph. Tagline: *good morning,
  one cup at a time.*
- Palette tokens:
  - `--paper` #f7f1e6 (warm cream)
  - `--paper-2` #efe5d3
  - `--ink` #231a13 (espresso black-brown)
  - `--espresso` #4a2f1f
  - `--marigold` #e9a227
  - `--clay` #c4552f
  - `--moss` #5c6b46
  - `--cream` #fffaf0
- Display: `"Avenir Next Condensed", "Haettenschweiler", "Arial Narrow", sans-serif`
  (signage energy, uppercase, tight tracking).
- Body/editorial: `Charter, "Iowan Old Style", Georgia, serif`.
- Data/labels: `"SF Mono", Menlo, "Courier New", monospace`.
- Image treatment: warm daylight photography, soft grain, 4:3 and 3:2 crops,
  thin ink rules; no dark-blue tech gradients.

## Typography scale

- Display XL: clamp(48px, 9vw, 132px), line-height .88, uppercase.
- Display L: clamp(36px, 5.5vw, 72px).
- H2: clamp(28px, 3.6vw, 46px) in Charter.
- Body: 16–18px Charter, measure 62ch.
- Labels: 11px mono uppercase, letter-spacing .18em.

## Signature interaction

**The Counter Ticket.** A pickup-order builder (drink, size, milk, extras) that
assembles a live paper ticket with mono line items, running total, prep-time
estimate and a simulated "send to barista" state machine. It appears on the
home page, the order page, and inside the owner dashboard.

## Supporting premium patterns

1. **Dial-a-Cup** brew lab: grind / ratio / temperature sliders drive a canvas
   extraction curve and a tasting-profile readout (body, sweetness, acidity).
2. **Sticky menu tabs** with animated underline and a ruled price table.
3. **Loyalty stamp card**: nine-stamp card, simulated purchase, reward state,
   persisted locally, reset.
4. **Marquee brew ticker** in the header: today's filter lineup, paused under
   reduced motion.
5. **Owner studio dashboard**: order rail with states, loyalty members, event
   capacity, and a small revenue model.

## Anti-references

- No dark navy "AI startup" gradient, no glassmorphism stack.
- No centered hero over a full-bleed stock latte photo with three rounded cards.
- No forest-green botanical serif (that is Verdegrove, project 010).
- No black-velocity automotive minimalism, no desert-hotel warm sand.
- No identical section order across pages; no repeated card grid as the only
  page structure.

## Concept B (competing direction, preserved)

**Night Shift** — a late-listening café: charcoal-plum field, amber neon,
high-contrast Didone display, kinetic event marquee and a vinyl-wall explorer.
Same brand, opposite hour. Rendered at `concepts/night-shift.html` and captured;
founder retains the choice.

## Open questions

- Founder may prefer Concept B's night energy; both are preserved.
- Real photography, real reviews and real awards are absent by design; all
  claims are fictional-concept disclosures.
