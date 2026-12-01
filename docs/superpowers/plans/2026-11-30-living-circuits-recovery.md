# Living Circuits Composition Recovery Implementation Plan

> **For agentic workers:** Use `executing-plans` to implement sequentially. Steps use checkboxes. Do not cross the named human checkpoints on prior approval of a different phase.

**Goal:** Repair the asset reproducibility gate, then explore and implement two expressive, editable announcement directions selected from four visually evaluated studies.

**Architecture:** Preserve existing assets and poster revisions. Resolve SVG production determinism without changing existing artwork; reuse the Blender engine for a small, reviewable set of composition-ready candidates. Build four distinct Penpot studies, compare their actual exports, and refine two as new boards using the existing brand system and approved additions.

**Tech stack:** Python 3, SVG, existing Paper.js and SVG tooling where useful, Blender Python, official Penpot MCP and Plugin API, image contact-sheet tooling.

**Spec:** User brief “Living Circuits — Art Direction and Composition Recovery” in the conversation; repository contracts `AGENTS.md`, `DESIGN.md`, `brand/tokens.json`, `brand/layout-rules.json`, and `docs/evaluation.md`.

## Global constraints

- Existing poster boards `Announcement poster / rev00` and `/ rev01` are unapproved and must remain unchanged. Approved assets and boards are immutable; create revisioned successors.
- Facts: Bancakan 2026: Software is now everyone business; 19 December 2026; Universitas Teknologi Yogyakarta; organiser JogjaDevs. Unknown information is visibly marked as a placeholder.
- Use the supplied official marks unchanged. The moodboard is a reference, never shipped artwork.
- Dummy portraits are permitted for internal study and must be marked dummy; do not publish them. Do not imply they are real speakers or event attendees.
- Stop bulk glyph generation until master assets are approved. Candidate exploration is allowed; preserve the existing infinity as experimental.
- Run `scripts/verify/check_glyphs.py --regenerate`; a red report blocks Penpot production. Do not weaken the verifier to make it pass.
- Route Penpot tasks through `penpot-router`; read the global Penpot rules. In a new session call `high_level_overview` first; verify uncertain API methods with `penpot_api_info`. One logical mutation per call; inspect structure or an export before the next mutation; view every export before presenting it.
- Reuse approved tokens/components; propose missing values and obtain approval before using them. Native editable text, 4px grid, replaceable images, meaningful layer names, separated foreground/background, and protected faces and event information are required.
- No visual score until mandatory technical gates pass. Overall pass ≥85/100 with zero mandatory failures; maximum three automatic revision cycles per surface. Human approval is required before batch production.
- Preserve existing work; never force-push, publish placeholder content, or overwrite approved files. Commit only if separately requested.

## Review focus

1. ID normalization changes identifiers without changing gradient references or visual appearance; repeated normalization must not add prefixes.
2. Regeneration with a non-default seed must remain deterministic and must not touch the source artwork.
3. Missing or inaccessible source logos and portraits must yield visible, truthful placeholders, not invented logos or unlabeled people.
4. Foreground graphics may cross a portrait but must not obscure eyes, mouth, logos, or event information.
5. Existing boards and approved assets must retain their IDs and contents after creation of new revision boards.

## File map

- `scripts/gen/svg_glyphs.py`: generator and canonical generated SVG serialization.
- `scripts/verify/namespace_svg_ids.py`: current post-generation normalization; refactor only if needed, preserving its callers and making operation idempotent.
- `scripts/verify/check_glyphs.py`: existing technical gate; retain all required checks.
- `scripts/verify/test_svg_gradients.py`: existing gradient validation tests; add focused regression coverage only if current tests do not cover the identified bug.
- `assets/svg/manifest.json`, `assets/svg/*.svg`: existing committed artwork and checksums; do not rewrite to pass the gate.
- `reports/technical-report.json`: verifier output; update only by running the verifier.
- `scripts/gen/blender_ribbons.py`, `assets/3d/candidates/`: reuse existing 3D machinery; new candidate specs/renders use distinct names and never overwrite existing ones.
- `brand/layout-rules.json`, `brand/typography.json`, `brand/tokens.json`, `DESIGN.md`: consult first; make only reviewed, approved contract changes, keeping JSON and prose consistent.
- `brand/asset-manifest.json`: update component mapping when reusable Penpot assets are actually created; do not claim uncreated components.
- `reports/`: store the baseline, study comparison, exported previews, contact sheet, technical and visual results; use versioned names.

## Task 1: Repair the reproducibility gate

**Inputs:** `scripts/gen/svg_glyphs.py`, `scripts/verify/namespace_svg_ids.py`, `scripts/verify/check_glyphs.py`, committed SVGs and manifest.

**Output:** The original SVG bytes and checksums remain unchanged; the declared generation pipeline produces equivalent committed artifacts; the original gate passes.

- [ ] Record SHA-256 hashes of `assets/svg/*.svg` and `assets/svg/manifest.json` outside the working tree. Generate into a temporary directory using the manifest seed and compare every SVG. Classify actual differences: IDs/references, gradient offsets, geometry, or other content. Record findings before choosing the fix; doubled IDs are a hypothesis, not proof of the only cause.
- [ ] If existing tests do not cover the observed consumer-visible mismatch, add a focused regression test in `scripts/verify/test_svg_gradients.py`: generate in two temporary directories from the same seed, verify stable output and namespace/reference integrity, and verify a second normalization pass does not change the normalized SVG. Include a different seed and references to multiple distinct gradients. The test must not write to `assets/svg/`.
- [ ] Run that targeted test and confirm it fails for the diagnosed issue, not for setup. Implement the smallest correction at the actual source: align generation and normalization, preserving existing image appearance and committed artwork. If differences include geometry that cannot be reproduced without changing committed artwork, stop and report rather than silently replacing it.
- [ ] Run the targeted regression test. Run `python3 scripts/verify/check_glyphs.py --regenerate` once; require exit 0 and report `ok: true`. Compare the saved SHA-256 inventory to prove the SVGs and manifest were not changed. Report any unresolved failure rather than bypassing it.

## Task 2: Establish direction and reconcile constraints

**Inputs:** moodboard `references/living-circuits.png`, exports of both existing boards, `brand/layout-rules.json`, `brand/typography.json`, existing tokens and components.

**Output:** A concise visual baseline and a reviewed direction for the four studies; no existing board changes.

- [ ] Inspect the moodboard and fresh exports of `rev00` and `rev01`. Document scale, cropping, type hierarchy, negative space, layering, color distribution, movement, human presence, and festival energy. Cite visible evidence, not inferred artist intent.
- [ ] Re-read the connected Penpot page structure, tokens, components, available fonts and source assets; confirm the intended file. Record board IDs, dimensions, and available official logos. Verify whether local images can be imported; use documented remote URL import only if necessary.
- [ ] Present the composition premise for A immersive flow, B editorial sculpture, C kinetic typography, and D human-centered circuits. Distinguish moodboard observations from proposals. Propose a controlled-density exception or replacement for the proposed one-hero and 15% accent caps; preserve protected text zones and face clearance.
- [ ] **Checkpoint:** Show the direction and any proposed token, type, or layout-rule changes for approval. Update JSON and `DESIGN.md` only after approval; do not treat candidate artwork or future studies as approved.

## Task 3: Prepare a small asset candidate set

**Inputs:** existing SVG and Blender assets, approved direction, `scripts/gen/blender_ribbons.py`, user-supplied source assets.

**Output:** Versioned candidates for open waveguides, asymmetric loops, a photonic flower, branching optical paths, and an edge-to-edge band; original specs and previews where generated.

- [ ] Inspect existing gray/material previews for each relevant family. Reuse suitable forms; create only the candidates missing for the four studies. Do not generate a bulk glyph library or modify approved rev03 sources.
- [ ] Generate low-resolution previews first. For any new Blender asset, preserve a versioned parameter specification and source `.blend`; use saturated but controlled transitions, softer highlights, and satin/acrylic where appropriate. Confirm transparent renders have nonempty alpha and subject bounds.
- [ ] Assemble an asset contact sheet showing candidate name and version. View it and check open-ended paths, visual continuity, color transitions, usable cropping, and absence of unintended clipping. Record artifacts and limitations.
- [ ] **Checkpoint:** Present candidates for master-asset approval. Do not call them approved or produce bulk variants before the user approves them. Dummy portraits are internal, labeled placeholders, not real people claims.

## Task 4: Build four low-fidelity composition studies

**Inputs:** approved direction and available approved tokens; candidates from Task 3; documented Penpot API capabilities.

**Output:** Four new study boards, one per premise, with editable text, supplied logos, separate foreground/background layers, and placeholder labeling; `rev00` and `rev01` untouched.

- [ ] Route via `penpot-build-screen` adapted to posters and perform its discovery/brief checkpoint. Set up a fresh, revisioned run; record existing board IDs and state. Use the existing portrait 1080×1350 format for all studies to support direct comparison.
- [ ] Create A: large open paths enter and exit multiple canvas edges, leading toward the title and protected event information.
- [ ] Create B: oversized asymmetric sculpture intersects a disciplined editorial type grid without covering copy.
- [ ] Create C: the event theme is the central typographic graphic; optical paths interact with, but do not obscure, its letterforms.
- [ ] Create D: labeled dummy portrait imagery sits between foreground and background paths; eyes and mouth remain unobstructed.
- [ ] Build incrementally, one logical Penpot mutation per call, followed by a structure read or viewed export. Use supplied official marks, verified facts, live native text, sensible layer names, and approved tokens. Do not invent a logo, title, speaker, or event detail.
- [ ] Export and inspect each board. Check 1080×1350 dimensions, event content, editable text, token usage, logo polarity, face clearance, and unintentional overlap/clipping. Correct defects within the permitted revision limit before scoring; report any technical failure instead of awarding a passing score.

## Task 5: Compare exports and choose two

**Inputs:** four actual Penpot PNG exports, original moodboard, `docs/evaluation.md`.

**Output:** A versioned four-up contact sheet, a qualitative comparison, a recommendation of two directions, and a record of technical gates.

- [ ] Assemble a contact sheet labeled A–D from the four actual exports at equal scale. Inspect the sheet and each full-size export. Do not use the moodboard itself as poster artwork.
- [ ] Describe visible evidence for moodboard fidelity, typography/hierarchy, balance, graphic interaction, color harmony, festival personality, community expression, and originality. Score only after all mandatory technical gates pass; use the repository’s weighted rubric for the official score and report the eight requested dimensions as evidence, not a replacement rubric.
- [ ] Recommend two genuinely different studies for refinement; explain why the other two are weaker and record limitations, including the fact that dummy portraits are placeholders.
- [ ] **Checkpoint:** Present contact sheet, full-size exports, comparisons and recommendation for human review. Approval of the study selection does not constitute final approval or permission for batch production.

## Task 6: Refine and hand off two revision boards

**Inputs:** user-selected two studies, approved asset masters and design tokens, Penpot system inventory.

**Output:** Two new, named revision boards with editable layers, reusable approved components where supported, visual exports and technical reports.

- [ ] Duplicate into new revision boards using verified Plugin API methods; never mutate existing revisions or approved assets. Record original and new IDs and confirm the originals are unchanged.
- [ ] Refine each selected direction incrementally. Reuse approved components or create reviewed components where absent; use approved tokens, replaceable graphics and native text. Update `brand/asset-manifest.json` only for components verified in Penpot.
- [ ] Export and look at each revision. Verify board dimensions, required facts, live text, spacing/grid, token bindings, asset availability, official logo placement and polarity, contrast, intentional cropping, and face/text clearance. Run technical gates before visual scoring; fix actual failures, without exceeding three automatic revision cycles per surface.
- [ ] Evaluate both rendered exports against the repository’s weighted rubric. A score below 85 or any mandatory technical failure is not a pass. Record unresolved limitations and do not claim approval.
- [ ] Present the contact sheet, individual exports, board names and IDs, evaluation, tokens/components used, approved or proposed changes, and accessibility/governance results. Request human approval before batch production; do not begin batch production in this plan.
