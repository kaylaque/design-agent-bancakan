# Open-loop R02 rev00 — gray geometry pilot

Status: **unapproved; revise geometry before material trials**.

Reference: `references/bancakan_living_circuits_kit/02_assets/hero_ribbons/R02_open_loop.png` (schematic study); primary visual reference is the selected Living Circuits moodboard. This preview is a Blender render, not the schematic reference.

- Render: `assets/3d/candidates/open-loop-r02-rev00-gray.png`
- Source scene: `assets/3d/candidates/open-loop-r02-rev00.blend`
- Geometry specification: `assets/3d/candidates/open-loop-r02-rev00.spec.json`
- Render: Blender 5.3.0, Cycles, 16 samples, 512×512, RGBA, transparent background, AgX.
- Alpha bounding box: (27, 139, 489, 342), in image pixels. Alpha coverage: 9.64% of the canvas, counting nonzero-alpha pixels. PNG SHA-256: `8fd78207651c37e1602af31bb76a76e2a0807179314edf8f3b6671933e1c6013`.
- Verification: `python3 scripts/verify/test_ribbon_geometry.py` passed, including the new open-path, width and depth variation checks. These tests do not verify mesh self-intersections, actual crossing clearance or aesthetic quality.

## Visual review

The image shows an open left-to-right path with an asymmetric loop and visibly different depths near the crossing. The left segment is a broad, rounded tube; the right half appears progressively thin and cord-like, rather than retaining the broad, flat ribbon body in R02. The image leaves large vertical transparent areas and has visibly capped endpoints; the composition-ready use case needs edges that can be intentionally cropped. The crossing is tight and visually difficult to read. The rendered subject is entirely gray, as intended for geometry review; this image does not evaluate color or optical material.

**Next revision:** adjust the local-frame orientation and width/thickness profile to keep a broad visible face through the right-hand sweep; inspect crossing clearance from another camera angle and refine depth separation if necessary. Preserve the left-to-right open path and asymmetric loop. Do not treat this candidate as an approved production asset.
