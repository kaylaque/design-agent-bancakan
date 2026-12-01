# Intertwined spacing — rev03

The user initially approved this gray study, then rejected the intertwined form as still messy after seeing the material comparison. Revision 03 is not approved for further material or production work.

The centerlines now frame an open central region instead of converging into a tight knot. The paths remain separate open cubic Bézier sweeps with a broad lens profile. They cross toward the perimeter, leaving the center for a future text-safe composition. The current gray render is still an isolated asset: placement around real poster typography and a portrait has not yet been proven.

The two arcs run nearly parallel at the top, their crossings collect at the lower right, and four rounded ends compete around the perimeter. The resulting shape reads as nested bands rather than two distinct paths. Three automatic revision numbers have been used; further revisions require an explicit direction decision at the escalation checkpoint.

Files:

- Combined preview: `assets/3d/candidates/storytelling/story-intertwined-loops-rev03-gray.png`.
- Background and foreground: `story-intertwined-loops-rev03-background-gray.png` and `story-intertwined-loops-rev03-foreground-gray.png` in the same directory, with individual Blender source scenes and specs.
- Revision 02 used reversed pass labels; do not use its separate passes. Revision 03 corrects the foreground to the nearer path. Prior files were preserved.

Verification: `python3 scripts/verify/test_ribbon_geometry.py` passed after the layout change, including the new central opening regression. Headless Blender rendered all three rev03 passes. Their specs report identical camera position, orthographic scale and dimensions; each PNG has transparent and visible pixels. A Blender readback confirmed that the nearer path is the foreground pass. These checks do not prove readability of a composed poster or rule out every surface collision.

The ring, bloom and network branch from rev01 remain unchanged. Material comparisons, composition-ready placement and final poster evaluations have not been approved or completed.
