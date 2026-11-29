# Architecture

## Roles

```
moodboard ─▶ brand spec (brand/*.json) ─▶ glyph engine (scripts/gen) ─▶ Penpot library
                                              │                              │
                                              └▶ 3D engine (Blender) ──▶ renders ─┤
                                                                             ▼
                              event data (data/*.json) ─▶ campaign recipes ─▶ Penpot templates
                                                                             ▼
                                   technical verifier + visual evaluation ─▶ reports/ ─▶ human review
```

1. **Orchestrator** — the agent session. Routes via `penpot-router`, one phase per MCP call,
   checkpoints at every skill boundary.
2. **Creative direction** — `penpot-anti-slop` (direction step, slop score) + `DESIGN.md` as the
   contract. The moodboard is the fidelity reference for visual scoring.
3. **Procedural SVG** — `scripts/gen/svg_glyphs.py`. Deterministic, seeded, pure Python; 8 families,
   24 glyphs. Emits `manifest.json` (id → seed → sha256) and an HTML contact sheet.
4. **3D engine** — `scripts/gen/blender_ribbons.py` (bpy): Bézier ribbons with twist, iridescent and
   translucent materials, transparent renders, per-asset JSON spec. Never substitutes AI imagery for
   geometry.
5. **Image prep** — portraits from `data/speakers.json`; remote mode imports via `uploadMediaUrl`.
6. **Penpot system** — `scripts/penpot/*.js`, staged: pages → tokens → type styles → components →
   variants. Native shapes and text; raster only for genuine renders.
7. **Templates** — recipes per campaign surface, component-driven, four formats.
8. **Evaluation** — `scripts/verify/` (technical gates) + visual rubric on rendered previews.
9. **Reproducibility** — every asset has a spec + seed; `asset-manifest.json` maps ids to Penpot
   components; git history is the version record; approved boards are never overwritten.

## Execution rules

- One logical step per `execute_code`; validate with a structure read or export between steps.
- Every write phase ends at a named checkpoint for human approval.
- `RUN_ID` ledger via `setSharedPluginData` for multi-call runs (resumable after context loss).
- Technical gates run before any visual scoring; a failed technical gate blocks review.
- Visual scoring minimum 85/100 with no mandatory technical failure; at most 3 auto-revision cycles.
