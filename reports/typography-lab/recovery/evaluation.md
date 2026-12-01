# Typography recovery — internal comparison

Status: **unapproved internal exploration; campaign technical and visual gates not passed**.

## Scope and approvals

The user approved the B rev03 typography-only pilot for color comparison, selected the navy/cream/lime color direction, and requested trying all four type studies with the smooth rev01 satin ribbon **as an internal placeholder only**. No production poster, ribbon geometry or material was approved.

Penpot page: `02 — Typography Lab`. The original boards remain intact. New studies are named `Recovery A/B/C/D ...` and graphic versions are named `Recovery A/B/C/D graphic rev01 / Internal satin placeholder`.

- Type-only feed comparison: `four-layout-contact-sheet.png`; full-sized `layout-{a,b,c,d}-full.png` files are 1080 × 1350.
- Four graphic studies: `graphic-contact-sheet.png`; full-sized `graphic-{a,b,c,d}-full.png` files are 1080 × 1350. Each board visibly identifies the ribbon as an internal placeholder.
- Color comparison: `colorways-contact-sheet.png`. All three colorways use the same text, font/variant IDs, image assets and shape positions. An identical emphasis field and organizer dark backing were added to all copies; on the navy variant both fields blend into the background. This is a controlled comparison among the copies, but adds backing/highlight geometry relative to the approved typography pilot.

## Visual observations

| Study | Typography-only observation | Satin placeholder observation |
| --- | --- | --- |
| A — compact editorial | Stacked masthead and compact left block read in order; the event information is closer to the theme. A and B still share substantial structure. | A lower-edge ribbon fills part of the empty area, but is not yet integrated with the headline. |
| B — kinetic emphasis | EVERYONE dominates; supporting information is larger than in the previous iteration. Asymmetry is restrained, not genuinely kinetic motion. | The lower sweep adds color but sits below the type rather than framing it. |
| C — asymmetric flow | Right-hand theme and lower-left metadata create the clearest asymmetric arrangement; without art, its left side remains largely empty. | The ribbon enters from the left and supports an implied flow toward the right-hand type, but only part of the contained loop is visible and it does not exit a second edge. |
| D — modular festival | Lime emphasis field plus an information divider distinguishes the modules; the divider replaces a heavier rectangular information panel. | The lower sweep adds color but is disconnected from the theme; the highlight remains a rectangular bar. |

B is the clearest typographic candidate; C is the stronger graphic-placement experiment. Neither is recommended for final approval. The same 512 × 512 contained ribbon is enlarged to approximately 1120 × 1120 in A/B/D and 1000 × 1000 in C. It is not a production-resolution or open-ended framing asset; edges are deliberately cropped. The visible 16 px source-board placeholder label becomes small in the feed export. A genuinely broad, smooth edge-to-edge satin or dichroic ribbon and final-resolution render remain necessary.

## Technical observations

- `python3 scripts/verify/check_glyphs.py --regenerate`: `ok: true`, including 24 glyphs, reproducibility, 13 primitive token references and event-fact checks.
- `python3 scripts/verify/test_ribbon_geometry.py`: PASS. `python3 scripts/verify/test_blender_ribbons.py`: PASS for lighting/camera and three material comparisons. These tests do not approve visual quality or production artwork.
- Four graphic boards read back at 1080 × 1350, with native MuseoModerno 700/800/900 and Plus Jakarta Sans regular assigned to editable text. No text shape had a reported `textBounds` width or height larger than its box. The rendered exports were inspected, but plugin metadata does not independently prove the font binary used by the exporter.
- Penpot reports overlapping **text bounding rectangles** for parts of the deliberately tight theme (and for the stacked masthead in A). No visible glyph collision was apparent in the reviewed exports, but automated overlap flags remain unresolved and require a glyph-level or human-confirmed check before a production technical pass.
- The official logo image aspect ratios were preserved in the new boards. Surface polarity is appropriate to the inspected exports. A formal logo clear-space audit is still required.
- The actual source PNG alpha bounding box `(23,139,492,345)` was transformed into each placed image rectangle; its bounding box did not intersect any reported text bounds. This is a conservative bounding-box test, not a complete pixel-level clipping audit. The raster intentionally extends beyond the board.
- Relevant text color contrasts computed from token values: forest/cream 12.22:1, cream/navy 14.97:1, lime/navy 13.24:1, forest/lime 10.81:1. These ratios do not establish complete accessibility compliance.
- Remote MCP has no dedicated local `import_image` tool, but the documented `uploadMediaData` API succeeded by transferring local PNG data in small chunks. A single 171,108-character base64 request was rejected with HTTP 413.

## Remaining gates

1. Resolve the text-bound overlap flags and formally verify glyph clearance and logo clear space.
2. Approve and render a suitable production-quality edge-to-edge ribbon; replace the explicitly unapproved 512 px placeholder and remove internal labels only after approval.
3. Verify token governance and production status of experimental forest; inspect actual rendering at output sizes.
4. Score typography studies and campaign candidates separately, only after their applicable technical checks pass. `docs/evaluation.md` requires ≥85/100 and zero mandatory technical failures; 90 is a target, not an observed result. The campaign rubric includes human-centered expression, absent here.
5. Human approval of the main composition is required before batch production.
