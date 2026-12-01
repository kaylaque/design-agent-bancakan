# Visual evaluation rubric — Bancakan 2026

Weights fixed by the brief. Score 0–100 per surface, from **rendered previews**
(`export_shape` PNG viewed by the evaluator), never from layer metadata alone.

| Criterion | Weight | What is being judged |
|---|---|---|
| Moodboard fidelity | 20 | Does the surface match the reference's scale, intertwined optical forms, layered people, depth and connected movement? Cream and navy are both permitted. |
| Visual hierarchy | 20 | Bancakan identity and EVERYONE lead; the exact theme and protected event facts remain readable. |
| Composition | 15 | The connected hero and up to three supporting glyphs create deliberate movement; protected zones are clear; paths pass behind and in front of portraits. |
| Typography | 10 | Up to four approved exploration sizes; verified native MuseoModerno and Plus Jakarta Sans variants; deliberate line breaks preserve the complete theme. |
| Color harmony | 10 | Use campaign tokens and specified optical materials; concentrate saturated material color in the optical forms. Preserve the official marks. |
| Originality | 10 | Photonic geometry composed from primitives; no circuit wallpaper, no robot heads, no generic AI look. |
| Human-centered expression | 10 | Real faces visible and unobstructed; people interact with graphics; festive, inclusive. |
| Technical quality | 5 | Editable text, semantic names, tokens bound, no clipping or unintended overlap. |

## Gates

- Technical report (`scripts/verify/check_glyphs.py` + board checks) must pass before scoring. Missing evidence is unverified, not a pass. Evaluate storytelling separately from the numeric visual score.
- **Pass: ≥ 85/100 and zero mandatory technical failures.**
- Automatic revision: at most **3 cycles** per surface; each cycle must name its defects first.
- Approved versions are never overwritten — revisions land on a new board `…-rev{n}`.

## Mandatory technical failures (any one blocks review)

1. Board dimensions off-spec for the format.
2. Missing required content (title, date, venue, organiser mark).
3. Flattened or outlined campaign text, unintended text obstruction, or graphics entering the protected information zone.
4. Unresolved or incorrectly bound campaign tokens, or optical materials inconsistent with their approved specifications.
5. Face or mouth line covered by a graphic.
6. Missing organiser mark, or organiser lockup on the wrong surface polarity.
