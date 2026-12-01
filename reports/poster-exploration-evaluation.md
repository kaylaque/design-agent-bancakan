# Living Circuits poster exploration — internal evaluation

Status: **four editable studies exported and reviewed; none approved for campaign use**.

Penpot page: `07 Poster explorations` (`d5d6be4e-6496-8003-8009-05e553ccec1e`). Each study is a 1080×1350 board. Individual PNG previews were exported and reviewed through Penpot. A page-level contact-sheet export failed with HTTP 500. A test SVG contact sheet did not render its embedded PNGs, and `uploadMediaUrl` rejects `data:` URLs, so no combined poster contact-sheet file is available. The failed temporary board was removed. The four study boards remain side-by-side on the Penpot page for comparison.

## Comparative visual review

Qualitative review of rendered exports, not a numeric score. This is an internal design review, not an independent external evaluation.

| Study | Fidelity and strengths | Weaknesses | Disposition |
| --- | --- | --- | --- |
| A — Immersive flow | Large edge-cropped gradient ribbons create scale and movement; event facts and official marks are present. | Headline and ribbon field remain disconnected; large unproductive gap; ribbons dominate and read as generic bands rather than optical paths. | Do not advance. |
| B — Editorial sculpture | Strong editorial title stack and centered hero form; clear information footer. | Hero is a flat vector loop, not a sculptural material study; still feels like a static graphic placed below the title. | Do not advance. |
| C — Kinetic typography | Most distinctive typographic rhythm; theme itself is the graphic, with a clear event title and high contrast. | Sparse human/community expression; headline treatment needs a small-size/legibility check; ribbon integration remains secondary. | **Recommend for human review** as the strongest type-led direction. |
| D — Human circuits | The dummy portrait is integrated with both rear and foreground ribbon layers; the face remains clear; title, photo, date and official marks are legible. | The left/right weight is uneven and some open space remains; image is explicitly a dummy placeholder and must not ship; ribbon is still a flat SVG, not the calibrated 3D hero material. | **Recommend for human review** as the strongest people-led direction. |

The pair C + D provides meaningfully different directions: kinetic type and human-centered composition. This is a recommendation for approval, not approval itself.

## Technical checks

- All four Penpot boards are 1080×1350.
- Rendered exports show the official Bancakan mark and JogjaDevs lockup on all boards; D also contains an explicit `DUMMY PORTRAIT · INTERNAL STUDY` label.
- Editable native text includes the supplied event name/theme, 19 December 2026 and Universitas Teknologi Yogyakarta. No speaker names, sponsors or other invented facts were added.
- Bound checks on background and footer layers pass. Ribbons intentionally extend past the board edge to create edge cropping.
- Board backgrounds and poster text use available tokens. A’s event title/theme were replaced with clones of token-bound typography. Imported gradient SVG fills use palette values but remain literal gradient stops, not live token references.
- Penpot local component library currently has zero components; studies use clearly named layers but do not yet satisfy reusable-component/library handoff.
- Local image import is not exposed by the connected MCP toolset. Remote `uploadMediaUrl` was used for official marks and the internal dummy portrait.

## Remaining gates

1. Human approval of C and/or D before refinement.
2. Independent visual review and a combined poster contact sheet; page export returned HTTP 500.
3. Componentization, live gradient-token strategy, and detailed overlap/contrast/accessibility evaluation before any production handoff.
4. Replace the dummy portrait before public release; the user stated licensing is not a concern for this internal placeholder, but its dummy status remains a publication blocker.