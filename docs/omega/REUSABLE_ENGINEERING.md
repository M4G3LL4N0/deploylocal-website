
## Photography gallery / proofing patterns (Project 026)
- **Catalog + viewer:** JSON image catalog with stable IDs; shared lightbox dialog supports zoom (1×/2×/3× via buttons/wheel), pointer pan when zoomed, arrow-key navigation, Escape close, fullscreen request, saved-selection toggle, accessible captions. Original implementation, no third-party gallery dependency.
- **Archive:** editorial masonry vs contact-sheet views share one filter function (series/orientation/mode/search/saved-only); buttons carry aria-pressed; no-result state.
- **Exhibition:** chapter select + ordered image list, direction-aware CSS transition with reduced-motion fallback, thumbnail strip, keyboard arrows, deep image captions.
- **Presentation lab:** reversible CSS filters/aspect/background/mat only; source files untouched; explicit note that browser preview does not recover detail.
- **Print visualisation:** conceptual 2D wall (CSS art + sofa silhouette) with size/frame/mat selects updating relative dimensions; explicitly not 3D.
- **Proofing + gating:** selection limit enforced before mutation; submit locks and disables controls; revision request unlocks and moves project stage; operations delivery step blocked until proofing submitted+locked AND human rights review recorded. All state in shared localStorage demo key.
- **Capacity model:** photographer capacity from (available hours)/(prep+shoot+edit), studio capacity from available studio hours/shoot; completed projects capped by both; invoiced vs collected separated; print contribution separate; variable production cost deducted once outside margin.
- **Image pipeline:** sequential generate_image only (attempt 5 failed "Insufficient credits"); outputs saved under site-source/assets/omega/<project>; dimensions/sizes recorded in asset manifest; visual inspection pending when no vision model available.
