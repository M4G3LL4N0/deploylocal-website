
## Photography gallery / proofing patterns (Project 026)
- **Catalog + viewer:** JSON image catalog with stable IDs; shared lightbox dialog supports zoom (1×/2×/3× via buttons/wheel), pointer pan when zoomed, arrow-key navigation, Escape close, fullscreen request, saved-selection toggle, accessible captions. Original implementation, no third-party gallery dependency.
- **Archive:** editorial masonry vs contact-sheet views share one filter function (series/orientation/mode/search/saved-only); buttons carry aria-pressed; no-result state.
- **Exhibition:** chapter select + ordered image list, direction-aware CSS transition with reduced-motion fallback, thumbnail strip, keyboard arrows, deep image captions.
- **Presentation lab:** reversible CSS filters/aspect/background/mat only; source files untouched; explicit note that browser preview does not recover detail.
- **Print visualisation:** conceptual 2D wall (CSS art + sofa silhouette) with size/frame/mat selects updating relative dimensions; explicitly not 3D.
- **Proofing + gating:** selection limit enforced before mutation; submit locks and disables controls; revision request unlocks and moves project stage; operations delivery step blocked until proofing submitted+locked AND human rights review recorded. All state in shared localStorage demo key.
- **Capacity model:** photographer capacity from (available hours)/(prep+shoot+edit), studio capacity from available studio hours/shoot; completed projects capped by both; invoiced vs collected separated; print contribution separate; variable production cost deducted once outside margin.
- **Image pipeline:** sequential generate_image only (attempt 5 failed "Insufficient credits"); outputs saved under site-source/assets/omega/<project>; dimensions/sizes recorded in asset manifest; visual inspection pending when no vision model available.

## Catering menu / dietary / event patterns (Project 027)
- **Menu catalog schema:** 24 dish records (id, category, ingredients, example diet tags, declared example allergens, unknown flag, cost cents, compatible service styles). Service-style rule table (`allowed`, `max` per category, `req`) validates combinations server-side-in-client before save; prices derived only from catalog cents (no double count).
- **Dietary responsibility pattern:** preference filter is label-based only; allergy/medical flags set a persistent `dietaryReviewRequired` hold with no auto-clear path; human ops action records review. Copy explicitly states listed-allergen absence is not safety and cross-contact cannot be excluded.
- **2D tablescape SVG:** single `tableSVG(config)` function render round/rect tables, chairs, place settings, centerpiece, lighting glow with explicit "2D not to scale" label; config persisted in shared state.
- **Event estimate pattern:** `estimate({guests, food, add, bev, staffHours, rate, setup, equip, transport, adminPct})` shared by estimator and portal revision recalculation; cents arithmetic; optional admin % only; no invented tax/gratuity.
- **Portal revision gating:** pending revision (`{guestCount,note}`) stored separately from approved project fields; approval applies new guest count, recomputes estimate, and logs revision; rejection leaves baseline unchanged; ops advancement blocked while pending revision or dietary hold exists.
- **Resource-fit pattern:** resource vector `{kitchen,culinary,event,equipment,transport}` checked by summing overlapping active events per resource against capacities (not an event-count limit); cancel releases; revalidation at request.
- **Image generation reality:** sequential request attempted and failed `Insufficient credits`; outputs absent, provenance records 0 successes/1 failure; no derivatives possible without originals.
