# Phase 2 glyph review — visual self-review (iteration record)

Generator: `scripts/gen/svg_glyphs.py` (seed 2026) · Reviewed via qlmanage renders, contact sheets.

## Iteration 1 → defects found

| Glyph | Defect | Cause | Fix |
|---|---|---|---|
| `infinity-loop-*` | Rendered as a lens/eye, not an infinity | closed cubic pair collapsed into a lens | replaced with a sampled Bernoulli lemniscate (240 pts), stroked |
| `ribbon-*` | Zig-zag corners | polyline centerline with 6 samples | Catmull-Rom centerline, 30 samples/segment, offset rails |
| `radial-flower-*` | Spiky gear, not a flower | quadratic petals with hard tips | cubic teardrop petals with rounded tip (perp controls) |
| `wafer-pattern-*` | fine | — | kept |

## Iteration 2 → result

- `infinity-loop`: true crossing ∞, gradient reads as light. **pass**
- `ribbon`: smooth tapered band with varying width. **pass**
- `radial-flower`: rounded petals, hollow centre. **pass** (6-petal and 8-petal variants confirmed)
- `branching-path`: full-size, thicker; **note**: some tips bleed past the viewBox edge — accepted
  as "path continues off-canvas", consistent with the hero-bleed composition rule.
- Unchanged pass: connected-nodes, optical-splitter, ring-resonator, waveguide, wafer-pattern.

## Gate

- `scripts/verify/check_glyphs.py --regenerate` → ok (24 glyphs, deterministic, palette-only, no raster).
- Determinism: byte-identical regeneration from seed.

## Outstanding for later phases

- Ribbon family needs 3D iridescence → Phase 3 (Blender absent on this machine; renders pending).
- Glyphs are monochrome-gradient; multi-stop "spectrum along the path" is a Phase 4 review point.
