# Visual evaluation rubric — Bancakan 2026

Weights fixed by the brief. Score 0–100 per surface, from **rendered previews**
(`export_shape` PNG viewed by the evaluator), never from layer metadata alone.

| Criterion | Weight | What is being judged |
|---|---|---|
| Moodboard fidelity | 20 | Does the surface look like `references/living-circuits.png`: cream editorial field, glossy iridescent ribbons, real portraits, heavy grotesque? |
| Visual hierarchy | 20 | One element dominates; the title is the first read; info band is the second; nothing competes at equal weight. |
| Composition | 15 | Grid discipline; hero break is deliberate; protected zones are clear; ribbons sandwich the portrait. |
| Typography | 10 | At most three sizes; deliberate line breaks; no white-on-lime; letter spacing tight on display, plain on body. |
| Color harmony | 10 | Palette from `brand/tokens.json` only; spectrum used as one object or adjacent pair; accent area ≤ 15%. |
| Originality | 10 | Photonic geometry composed from primitives; no circuit wallpaper, no robot heads, no generic AI look. |
| Human-centered expression | 10 | Real faces visible and unobstructed; people interact with graphics; festive, inclusive. |
| Technical quality | 5 | Editable text, semantic names, tokens bound, no clipping or unintended overlap. |

## Gates

- Technical report (`scripts/verify/check_glyphs.py` + board checks) must be green before scoring.
- **Pass: ≥ 85/100 and zero mandatory technical failures.**
- Automatic revision: at most **3 cycles** per surface; each cycle must name its defects first.
- Approved versions are never overwritten — revisions land on a new board `…-rev{n}`.

## Mandatory technical failures (any one blocks review)

1. Board dimensions off-spec for the format.
2. Missing required content (title, date, venue, organiser mark).
3. Flattened/outlined text, or text outside a protected zone overlapped by graphics.
4. Off-palette colour, or a token bound to the wrong value.
5. Face or mouth line covered by a graphic.
6. Missing organiser mark, or organiser lockup on the wrong surface polarity.
