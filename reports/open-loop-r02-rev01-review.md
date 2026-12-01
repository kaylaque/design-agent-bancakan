# Open-loop R02 rev01 — geometry and material comparison

Status: **unapproved candidate; not ready for production publishing**.

See the five-up comparison: `reports/open-loop-r02-pilot-contact-sheet.png`.

- Geometry source scene: `assets/3d/candidates/open-loop-r02-rev01.blend`
- Gray geometry: `assets/3d/candidates/open-loop-r02-rev01-gray.png`
- Material comparison source record: `assets/3d/candidates/open-loop-r02-rev01-materials-pilot01.spec.json`
- Variants: satin optical acrylic, translucent silicone, dichroic glass; all rendered at 512×512 RGBA with the same scene/camera/lighting and moodboard primitive ramp.

## Observations

- Relative to rev00, rev01 preserves ribbon width across the rightward sweep and reads as a continuous broad band; the automated top-view width check passes.
- The form remains a stylized open loop, not a close match to the schematic R02 folded loop. Its crossover reads as a pinch/merge rather than an unambiguous over-under pass. The straight overhead view makes depth separation difficult to judge.
- Satin acrylic and dichroic show sharp, hard highlights and visible pixel stair-stepping at this small preview resolution. Silicone is softer but the color and form remain muted compared with the moodboard.
- All three renders are visually different materials on a common mesh, but this preview does not prove physical correctness or alpha compositing over a poster background. Transparency was used; cream/dark background composite was not tested.
- Material-stage output and existing Blender integration tests completed with exit 0. The geometry test passed. These tests verify artifact and code conditions, not subjective visual approval.

## Recommendation

Keep rev01 geometry for a further look-development preview, but do not approve it as a master yet. Improve crossing readability and compare over actual cream/dark backgrounds. Revisit material response/color management for softer, more saturated color while retaining existing approved token colors. Do not publish any of these variants into the main Penpot library until approved and the local Penpot plugin connection is awake for structure/read-back verification.
