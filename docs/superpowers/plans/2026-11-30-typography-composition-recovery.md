# Typography and Composition Recovery Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Develop a typography-first Bancakan announcement, starting with B, then compare four distinct layouts and two graphic-integrated revisions for human review.

**Architecture:** Use the existing `02 — Typography Lab` Penpot page and native editable text; preserve existing boards and create new, versioned boards. Keep typography-only, color comparisons, and graphic-integrated revisions separate. Export actual Penpot boards, run technical checks first, and evaluate rendered images against the appropriate rubric.

**Tech stack:** Official Penpot MCP and Plugin API; existing Penpot design tokens and fonts; Blender production scripts for deterministic ribbons; Python/Pillow for contact sheets.

**Spec:** The user’s “Design Critique & Revision — V2 A1 MuseoModerno” brief and the subsequent implementation recommendations in this conversation. Existing evidence: `reports/typography-lab/v2-revision-evaluation.md`, `brand/typography.json`, `brand/tokens.json`, `brand/font-capabilities.json`, and `docs/evaluation.md`.

## Global constraints

- Event copy is exactly “Bancakan 2026: Software is now everyone business”; date 19 December 2026; venue Universitas Teknologi Yogyakarta; organizer JogjaDevs. Never invent event facts.
- Preserve all existing approved boards and source files. New work uses unique `rev{n}` board names and versioned asset filenames.
- Use native MuseoModerno variants, Plus Jakarta Sans for practical information, and the existing official logos. Text stays editable. Do not synthesize weight, stretch text or modify logos.
- Proposed forest `#07372B` is approved for exploration only. Use existing color, size and spacing tokens; obtain approval before adding any missing token. Never update production typography tokens without approval.
- Poster: 1080 × 1350 px. Revision-specific grid: 12 columns, 64 px outer margins, 24 px gutters; this explicitly overrides the existing 72 px portrait-margin proposal for the study only.
- Typography-only comparisons precede graphic integration. Two graphical revisions must use approved assets, or explicitly labeled internal placeholders with the production blocker recorded.
- Penpot `high_level_overview` must already have run in the session; route through `penpot-router`. One logical operation per `execute_code`; inspect structure or an export before the next. Inspect every exported image.
- Human approval is required at each named checkpoint, and no batch campaign production begins until the main composition is approved. Maximum three automatic revision cycles per surface.
- Typography-study scores and full campaign scores use their respective rubrics; do not equate them. Campaign gate: technical report green, no mandatory failures, ≥85/100; aim for 90, never claim it without an evaluated export.

## Review focus

- A native font becomes unavailable or resolves to another variant: stop that candidate and report requested versus resolved ID; do not substitute.
- Wide glyphs and line breaks overflow or touch: inspect both rendered output and actual text bounds at full and feed sizes.
- A logo’s white/colored polarity or aspect ratio is wrong on a changed background: use the original media and compatible background, and check intrinsic proportions and clear space.
- An unapproved or low-resolution ribbon is mistaken for a final asset: label it internal, keep it on a separate copy and block production approval.
- Typography-only success is mistaken for campaign fidelity: score type studies separately; the campaign rubric requires human-centered expression and actual integrated visuals.

## Artifact map

- Read: `reports/typography-lab/v2-revision-evaluation.md` and `reports/typography-lab/v2-font-variants.json` — prior evidence and native variant readback.
- Read: `brand/tokens.json`, `brand/typography.json`, `brand/layout-rules.json`, `brand/asset-manifest.json` — authority and approvals.
- Create during execution: `reports/typography-lab/recovery/` — full-size and 360 × 450 PNGs, contact sheets and evaluations.
- Modify only if approved: relevant `brand/` token definitions and the matching Penpot token set. Never silently promote experimental tokens.
- Penpot: new revision boards in `02 — Typography Lab`; do not alter V2 A1, A1 rev01, B1 rev01, C1 rev01, D1 rev01 or their existing graphic studies.

## Task 1: Preflight and create B typography pilot

**Consumes:** Existing `V2 B1 rev01 / Kinetic emphasis` board; current tokens; MuseoModerno 700/800/900 and Plus Jakarta Sans native variants.

**Produces:** One new typography-only B revision, exported at 1080 × 1350 and 360 × 450.

- [ ] Read current file, pages, local token sets and exact font variants through read-only Penpot operations. Confirm the current B board exists. Abort rather than substituting if required variants are absent.
- [ ] Clone B to a new available revision name. Preserve the original. Use native MuseoModerno 800 for the masthead, a smaller native 700/800 `2026`, and test horizontal and compact-stacked year lockups on separate copies.
- [ ] Create a cohesive editable theme: “Software is now” in 700/800, “EVERYONE” in 900 as the primary emphasis, and “business” in 700/800 at a smaller scale. Keep the exact wording and group/name related layers. Start with line height 90–105% where supported; inspect actual glyphs before tightening further.
- [ ] Integrate event information into the composition without a full-width footer. Keep both official logos proportionate, on compatible surfaces, with clear space. Do not treat an isolated light square as a finished logo solution.
- [ ] Read back board size, text, font IDs/weights/variant IDs, tokens and bounding boxes. Export the board through Penpot and inspect it. Export a 360 × 450 downsample; inspect headline and event information at that size. Correct visible clipping, unintended overlap and unreadable information.
- [ ] **Checkpoint:** Show the actual pilot export and remaining defects. Ask for approval of typography-first B only; do not treat approval as approval of color, ribbons or production.

## Task 2: Compare color without changing the type composition

**Consumes:** Approved B typography pilot and approved local palette tokens.

**Produces:** Three versioned color copies with identical geometry, content and font variants.

- [ ] Clone the approved pilot three times: cream/forest/lime, navy/cream/lime, and cream/forest with limited coral or violet. Use existing palette tokens. Experimental forest remains explicitly labeled non-production.
- [ ] Apply only color changes. Check that body text uses accessible contrast, no white text sits on lime, logos remain unchanged and organizer-mark polarity is correct. Compare shape geometry and text content across copies to ensure typography is controlled.
- [ ] Export and inspect full-size and 360 × 450 previews. Record the actual color values and contrast calculations; do not claim a full accessibility audit from color ratios alone.
- [ ] **Checkpoint:** Present the three rendered colorways and choose the one to carry into the layout studies; human approval applies to color only.

## Task 3: Build four genuinely distinct typography-only layouts

**Consumes:** Approved B pilot and selected color direction; same verified event copy and official logos.

**Produces:** Four new 1080 × 1350 editable boards A–D, not copies distinguished only by text position.

- [ ] A: compact editorial. Integrate `BANCAKAN 2026` into a single masthead; use a tight left-aligned theme block and editorial metadata without a heavy footer.
- [ ] B: kinetic emphasis. Make `EVERYONE` the main visual statement; use smaller masthead and deliberate asymmetry in the surrounding phrase, not arbitrary tilted text or sticker clutter.
- [ ] C: photonic-flow typography. Create a coherent one-sided text anchor and an intentional edge-to-edge movement route; the layout must still work with no graphic present.
- [ ] D: modular festival. Build a selective emphasis module and a related information block using shared alignment and scale. Avoid a dashboard of cards and avoid invented content.
- [ ] For each board, inspect actual export and test exact text, bounds, editable native fonts, token bindings, logo polarity and clear space. A board that merely resembles another with shifted rows fails this task.
- [ ] Export all four at full size and 360 × 450; assemble a labeled contact sheet. Record first visual read, reading order, intent of negative space and whether each works without a graphic.
- [ ] **Checkpoint:** Present all four actual previews and recommend two for graphic integration. Approval of these type-only directions does not approve final campaign art.

## Task 4: Qualify one ribbon and integrate two graphic studies

**Consumes:** Two human-selected typography-only boards; existing versioned Blender geometry/specifications and brand palette.

**Produces:** One reviewed ribbon candidate and two separate graphic-integrated revision boards; no production approval implied.

- [ ] Inspect current source, spec and previews before editing `scripts/gen/blender_ribbons.py`. Preserve prior source scenes. Do not enlarge the small, narrow waveguide placeholder and call it a final asset.
- [ ] If current approved assets cannot meet the composition, generate a versioned open-ended pilot with a broad smooth centerline, no visible local kinks, transparent RGBA output, and satin and dichroic previews using the same geometry and camera. Run the existing narrow geometry and Blender checks; inspect actual renders before selecting a treatment.
- [ ] Present the geometry/material previews for human approval. If suitable assets remain unavailable, continue only with a clearly labeled internal composition placeholder and record that production is blocked.
- [ ] Duplicate each selected typography-only board. Place the ribbon so it enters an edge, directs attention toward/around the theme, exits another edge and clears text, logos and protected metadata. Preserve native type and official logos.
- [ ] Export and inspect both integrated boards at full and feed size. Describe the ribbon’s job, where the eye enters and exits, any occlusion and the actual remaining defects.

## Task 5: Technical gate and separate visual evaluations

**Consumes:** Four typography-only boards, two graphic studies and their actual PNG exports.

**Produces:** Labeled contact sheets, board-specific technical results, visual reviews, and a recommendation for human review.

- [ ] Run `python3 scripts/verify/check_glyphs.py --regenerate`; record the exact result. Check every board for 1080 × 1350 dimensions, exact required facts, editable text, font/variant metadata, actual text bounds, graphic collisions, palette/token binding and logo aspect ratio, polarity and clear space. Report each failure; do not infer renderer font loading solely from metadata.
- [ ] Assemble contact sheets from real Penpot exports, with full-size originals retained. Verify PNG dimensions and visually inspect both the sheets and 360 × 450 individual previews.
- [ ] Evaluate typography-only boards with the user’s study rubric: hierarchy 20%, composition 20%, moodboard 20%, festival 15%, readability 10%, distinctiveness 10%, editability 5%. State evaluator and label subjective scores; do not claim an independent review unless one was performed.
- [ ] Evaluate only campaign candidates that pass the technical gate using `docs/evaluation.md`: moodboard 20%, hierarchy 20%, composition 15%, typography 10%, color 10%, originality 10%, human-centered expression 10%, technical 5%. An announcement without people may be valid, but do not grant it unearned human-centered points.
- [ ] Record a recommended direction, evidence, unresolved defects, placeholder assets and approval status in `reports/typography-lab/recovery/evaluation.md`. A score of 90 is a target, not a promised result. No batch campaign production before human approval.
