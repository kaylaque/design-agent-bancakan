# Living Circuits reference audit

## Scope and evidence

The supplied kit is at `references/bancakan_living_circuits_kit/`. Its selected moodboard is the primary visual reference; its 70 manifest records are marked `schematic_unapproved`. The kit's SVG/PNG studies are reference material, not approved production art. The kit-selected moodboard is a lower-resolution rendering of the same composition as the repository's `references/living-circuits.png`.

All 24 existing `assets/svg/*.svg` files were rendered with `@resvg/resvg-js` and viewed as `reports/existing-svg-contact-sheet.png`. Three existing rev03 Blender look-dev images were inspected: infinity twist, waveguide and photonic bloom. This is a sample of the existing 3D outputs, not a full audit of every Blender scene or material.

## Visual observations

- **G01 infinity:** Existing 2D glyphs visibly form smooth continuous crossings, but the uniform horizontal silhouette feels flatter and more symmetric than the rounded, variable-width reference. The rev03 3D infinity has a clear crossing but a hard glossy highlight, muted olive section, and isolated closed form. Preserve it as experimental; do not use it as the only hero.
- **G03 clover / G05 bloom:** Existing radial flowers are separate solid petals around an empty polygon; the kit's G05 is interlocking loop geometry with visible internal openings. The sampled Blender bloom is a ring of fine tubes rather than broad intertwined ribbons. It is not a matching replacement.
- **G02 resonator / G04 splitter:** Existing resonators read as nested, open circular arcs with a central black dot, not the kit's simple continuous single ring. Existing splitters branch from prominent black terminal dots, whereas G04 uses a broad flowing three-way junction. These are different design roles, not automatically defective assets.
- **R01–R04 open forms:** Existing 2D ribbons bend but are relatively uniform zigzag bands. The sampled rev03 Blender waveguide is a short, narrow capped S-curve with ample transparent margin; it does not provide the broad open loop and off-canvas continuation in R02. Existing waveguide SVGs are parallel tracks with hard right-angle turns, useful as functional graphics but not as sculptural ribbon heroes.
- **Color and material:** The kit's studies use saturated planar gradients and are not 3D proof. The selected moodboard shows soft, saturated pink/orange/violet/green optical forms. The sampled 3D renders are substantially paler or more specular, with less apparent broad translucent body. Material conclusions are visual observations, not shader verification.
- **Composition:** K01–K06 are wireframes. The moodboard combines large cropped forms, human cutouts, layered foreground/background elements and heavy editorial typography. Existing rev00/rev01 poster exports inspected in the preceding task isolate a small closed form and contain no people; neither is approved.

## Technical and approval status

- The SVG reproducibility mismatch was traced to duplicated gradient ID prefixes in the committed assets after normalization. The generator now reproduces those IDs and the normalizer no longer adds another prefix on an already-namespaced ID. `python3 scripts/verify/check_glyphs.py --regenerate` returned `ok: true`; existing SVG artwork was not replaced.
- Kit colors and font suggestions are proposals. Repository `brand/tokens.json` remains authoritative, and new tokens require approval. The kit-selected moodboard and studies are not sources of authoritative event facts or logos.
- The supplied kit marks all 70 records schematic and unapproved. The user previously approved rev03 silhouettes; this does not automatically approve new kit-based masters, material treatments, production assets or campaign boards.
- Placeholder portraits are allowed for internal exploration and must not be published or represented as real speakers.
- The gray open-loop candidate was revised through rev03 after the user selected crossing readability as the next focus. Current render and source are `assets/3d/candidates/open-loop-r02-rev03-gray.png` and `assets/3d/candidates/open-loop-r02-rev03.blend`; the revised geometry is still unapproved. A broad-petal `bloom-ribbon-g05` gray pilot was also rendered and rejected as an overly fused blob. No signature glyph family was approved.
- Four editable 1080×1350 composition studies now exist on Penpot page `07 Poster explorations`; see `reports/poster-exploration-evaluation.md`. C and D are recommended for human review, not approved. Local reusable components remain absent.
- A PNG contact sheet exists for the 24 SVG assets. Individual poster exports were reviewed, but Penpot page-level export failed with HTTP 500; a combined poster contact sheet and an independent aesthetic review remain unavailable.
- The Blender integration/geometry checks and SVG reproducibility checks passed on the latest run. These checks establish deterministic generation and code/artifact conditions, not visual approval.
- Next gate: human review of open-loop rev03 gray geometry and poster studies C/D. Only after approval should the exact geometry receive material calibration and any selected poster move toward a draft production library. Do not batch-generate variants yet.
