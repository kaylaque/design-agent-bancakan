# Gray geometry review — rev01

Status: geometry exploration, not approved. The four 512 × 512 transparent gray previews and their source `.blend` and `.spec.json` files are in `assets/3d/candidates/storytelling/`. The contact sheet is `gray-geometry-contact-sheet.png`.

## Visible findings

- **Intertwined loops:** The two paths cross with depth, but the center is cramped and the silhouette looks like a tangled knot. It does not yet provide the monumental open negative space or edge-to-edge flow shown in concepts A and C.
- **Network branch:** The three arms are connected without a spherical hub, but the inside corner is sharp and the geometry reads as a simple Y rather than the richer shared route in concept B.
- **Bloom:** The broad petals read as a flat daisy; the crowded center and small petal openings weaken the optical-ribbon reading.
- **Resonator:** The ring is broad and legible but very symmetrical and isolated. Its relationship to a hero path has not been tested.

These observations are from the gray renders, not a material or poster evaluation. Do not approve material or production from this checkpoint. Further geometry refinement is recommended.

## Technical evidence and limits

`python3 scripts/verify/test_ribbon_geometry.py` passed. `BLENDER_BIN=/Applications/Blender.app/Contents/MacOS/Blender python3 scripts/verify/test_blender_ribbons.py` passed, including a Blender check that the new branch is one connected manifold mesh with finite normals and junction UV values. A projected centerline check found the first loop's self-crossing separated by approximately 0.97 scene units in Z. This is not a complete surface-intersection proof for every part of the geometry.

The new pipeline is incomplete: gray layer-pass equivalence, final composition sizing, all crossing surfaces, complete branch parameter reproduction and source scenes for material variants have not been verified. Do not publish these assets or treat the current specs as final. The interactive Blender MCP was unavailable; the images were rendered using headless Blender.
