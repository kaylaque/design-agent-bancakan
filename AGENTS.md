# AGENTS.md — Bancakan 2026 design factory

Project rules for any agent working in this repository. The Penpot AI Kit's global rules apply
(`~/.penpot-ai-kit/AGENTS.md`); this file layers the project-specific contract on top.

## Ground truth

- Event: **Bancakan 2026: Software is now everyone business**, 19 December 2026,
  Universitas Teknologi Yogyakarta, organised by **JogjaDevs**. No other facts exist;
  everything else is a labelled placeholder (`dummy: true` in `data/`).
- Brand truth: `brand/tokens.json` (machine) and `DESIGN.md` (human/agent contract).
  `typography.json` and `layout-rules.json` extend them. When code and prose disagree,
  the JSON wins and the prose gets fixed.
- The moodboard (`references/living-circuits.png`) is the fidelity reference for visual scoring —
  never shipped as artwork.

## Operating rules

1. **Route first.** Any Penpot task goes through `penpot-router`; never improvise a flow a skill
   already defines. `high_level_overview` is the first Penpot call of every session.
2. **Never one-shot.** One logical step per `execute_code` call; verify with a structure read or an
   export before the next step. Look at every export before showing it.
3. **Tokens before shapes.** No hardcoded colour/spacing/radius when a token exists. Missing token →
   propose in `brand/tokens.json` (with `source: proposal`) and get approval.
4. **Facts are closed.** Never invent dates, venues, prices, speakers, sponsors or logos. All 20
   speakers are dummy placeholders until replaced in `data/speakers.json`.
5. **Assets are generated, seeded and verified.** Run `scripts/gen/...`, then
   `scripts/verify/check_glyphs.py --regenerate`; a red report blocks Penpot work.
6. **Approved work is immutable.** Revisions go to `…-rev{n}` boards; never overwrite an approved
   version. Keep `brand/asset-manifest.json` ↔ Penpot components in sync (`penpotComponent` field).
7. **Secrets never enter the repo.** MCP keys live in `~/.omp/agent/mcp.json` or the client config;
   `.gitignore` blocks `.mcp.json` and `.env*`.
8. **Checkpoints.** "Looks good" approves only the phase just shown; state the next phase before
   proceeding. Technical gates (`docs/evaluation.md`) must pass before visual scoring; pass is
   ≥ 85/100 with zero mandatory failures; at most 3 auto-revision cycles per surface.
9. **Verify API before use.** Penpot API ≠ Figma API (`createBoard` not `createFrame`). When unsure,
   `penpot_api_info`; never call an undocumented method.

<!-- penpot-ai-kit:begin -->
# Penpot AI Kit — project operating rules
Penpot skills are installed as native, self-contained Codex skills in this project's .agents/skills directory.

Before ANY Penpot design work:
1. Read /Users/macbookpro/.penpot-ai-kit/AGENTS.md and follow it.
2. Your FIRST Penpot tool call each session is `high_level_overview` (no arguments).
3. Let the request trigger the matching penpot-* skill; use penpot-router when it spans several skills.

The MCP configuration remains in the user's global Codex config so secrets never land in this project.
<!-- penpot-ai-kit:end -->
