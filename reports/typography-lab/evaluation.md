# Typography Lab — review checkpoint

Status: **exploratory only; no campaign typography approved**. Penpot page: `02 — Typography Lab` (`d5d6be4e-6496-8003-8009-05f36a11ef18`).

## Evidence

- `brand/font-capabilities.json` records the exact Penpot family and variant IDs returned by `penpot.fonts.all` for all 18 unique requested families. All were reported available. Climate Crisis, Dela Gothic One and Righteous each expose only regular 400. The API exposes no variable width axes, so no width variants were assumed.
- `reports/typography-lab/specimen-contact-sheet.png` contains actual exported previews of all 18 Penpot specimens. Each board has identical dimensions and content, and uses the native 400 regular variant. Speaker and session lines are labeled dummy. Penpot text metadata was read back for IDs, weight, variant and size; bounding-box checks reported no text overflow. Rendered previews were inspected, but metadata and appearance do not independently prove the renderer loaded the font binary rather than substituting at export time.
- `reports/typography-lab/layout-contact-sheet.png` compares 12 exported Penpot boards: four layout positions × three type pairings. Within a layout, geometry, content, asset IDs, colors and token sizes are shared; the font family and native variant change. Display uses native 800; supporting text uses native 400. Type size was reduced consistently to avoid the Syne headline wrapping into the next line.
- The layouts use the official Bancakan and JogjaDevs marks and the previously approved rev03 gray infinity silhouette, imported as a raster from the repository. Gray geometry approval does not approve a production material. Existing poster boards and production type tokens were not changed.

## Pairing review

The three combinations below are the only pairings tested across all four layouts; the remaining families were inspected as regular-weight specimens, not exhaustively paired. These are candidates for human evaluation, not a defensible ranking of every possible pairing.

| Pairing | Character and moodboard fit | Hierarchy, readability and layout flexibility | Recommendation |
| --- | --- | --- | --- |
| Bricolage Grotesque 800 + Plus Jakarta Sans 400 | Organic, friendly and relatively restrained; most versatile with the rounded silhouette. Less overtly futuristic. | Clear at the tested sizes, compact event name and stable two-line theme. Supporting information reads cleanly. | First candidate for review. |
| Syne 800 + Manrope 400 | Wide geometric forms feel more technical and distinctive. Less organic; strongly flattened character competes with the soft ribbon. | Wide headline uses space quickly; narrow third layout wraps the theme into four lines. Readable but less flexible. | Second candidate for a technical direction. |
| MuseoModerno 800 + DM Sans 400 | Unusual rounded letterforms have festival personality and relate to loop geometry. The stylized shapes are further from the moodboard’s straightforward heavy grotesque. | Compact enough in these boxes; stylization demands a close-read check at smaller sizes and for individual glyph recognition. | Third candidate for a more expressive direction. |

## Limitations and gates

- The four boards are **controlled typography arrangements**, not finished campaign designs. Their shared gray infinity, large empty areas and common footer make them insufficiently distinct as fully developed organic, photonic, festival and kinetic compositions. They do not satisfy the campaign's ≥85 visual-quality gate and are not ready for batch production.
- The gray shape is a silhouette study, not an approved optical material; the official logos remain unmodified. No people are pictured, so the boards do not test community expression.
- Contrast computed from token values: ink on cream 19.44:1; cream on stage navy 14.97:1. This is a color-pair check, not a complete WCAG or rendered-pixel audit.
- The available fonts are listed by Penpot, and text layers report matching native IDs/weights. The plugin API does not expose font binary verification or width axes.
- No independent aesthetic score has been recorded. Human review is required before selecting a pairing or updating production typography tokens.
