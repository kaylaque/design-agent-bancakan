# Material comparison — first review

Status: internal material trials on user-approved gray geometry. No material, lighting setup, final poster or public use is approved.

The contact sheet `material-comparison-cream-navy.png` shows four assets by row: intertwined loops, network branch, bloom and resonator. From left to right: satin on cream, satin on navy, dichroic on cream and dichroic on navy. Each pair uses the same source geometry and camera. The transparent PNGs and material-specific Blender source scenes are under `assets/3d/candidates/storytelling/`.

## Visible observations

- Satin is softer and lighter, with less contrast in the color transitions. On cream, the branch's pale yellow region has weak separation from the background.
- Dichroic has stronger dark blues, greens and highlights. It separates more clearly on cream but looks darker and glossier on navy.
- The intertwined paths retain a central opening, but their upper arcs still run closely together. Their spacing around actual poster text and a portrait remains untested.
- The bloom's layered center is busy in both treatments. The resonator is clean but still visually isolated.
- Fine bright edge highlights are visible on both grounds. The reduced contact sheet alone is not sufficient to certify that all composited edges are halo-free at final size.

No lighting choice is implied by a material selection. After material approval, compare top and oblique cameras and balanced and softbox rigs. Final-resolution passes, poster placement, technical gates and independent visual review remain separate.

## Verification

The Blender integration test passed after a regression was added for material source scenes. All eight displayed satin/dichroic PNGs are 512 × 512 and contain transparent and visible pixels. The script also rendered silicone and saved separate `.blend` source scenes for each material version. No complete poster or public asset has been published.
