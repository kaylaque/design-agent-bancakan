# Bancakan 2026 — Agentic Design Production Environment

Reproducible, agent-driven design factory for **Bancakan 2026: Software is now everyone business**
(19 December 2026, Universitas Teknologi Yogyakarta), organised by **JogjaDevs**.
Creative direction: **Living Circuits** — photonic geometry, optical waveguides, translucent
iridescent ribbons, human-centered photography.

Penpot is the primary editable workspace; the Penpot MCP server drives it through the Plugin API.

## Status

| Phase | State |
|---|---|
| 0 — Environment verification | **partial**: MCP tools + Penpot file verified; plugin session not persistently connected; Blender absent |
| 1 — Brand specification | **done**: `DESIGN.md`, `brand/*.json`, moodboard sampled |
| 2 — Procedural SVG engine | **done**: 24 glyphs, 8 families, deterministic seeds |
| 3 — 3D ribbon engine | **scripts only**: `scripts/gen/blender_ribbons.py`; Blender not installed on this machine |
| 4 — Penpot foundations | **pending**: requires live MCP → Connect session |
| 5 — Campaign templates | **pending** |
| 6 — Verification loop | **technical checks implemented**, visual scoring pending canvas |
| 7 — Batch production | **pending** |

Nothing is claimed beyond what was executed. See `docs/phase0-capabilities.md` for the exact
capability matrix and its evidence.

## Repository layout

```
brand/            machine-readable brand system (brief, tokens, type, layout, asset manifest)
docs/             capability report, architecture, evaluation rubric
references/       moodboard and source artwork
assets/svg/       generated procedural glyphs + manifest
assets/renders/   3D renders (transparent PNG) produced by Blender
scripts/gen/      deterministic generators (Python, Blender)
scripts/verify/   technical verification
scripts/penpot/   Plugin-API programs executed through the MCP `execute_code` tool
data/             event data — speakers, sessions, partners (placeholders marked)
reports/          evaluation output
```

## Setup

### 1. Penpot MCP

Remote (used here):

1. Penpot → **Your account → Integrations → MCP Server** → enable, copy the URL containing
   `userToken`.
2. MCP client config — the key must live outside this repo:

```json
"penpot": {
  "type": "http",
  "url": "https://design.penpot.app/mcp/stream?userToken=YOUR_KEY",
  "enabled": true
}
```
3. Open the file, then **MCP → Connect** in the toolbar. Keep that tab focused.
4. Verify: `high_level_overview` then a structure read.

Local mode (only needed for `import_image` or filesystem export): `npx -y @penpot/mcp@stable`,
load `http://localhost:4400/manifest.json` via **Plugins → Load from URL**, client URL
`http://localhost:4401/mcp`.

### 2. Agent skills

```bash
git clone https://github.com/penpot/penpot-ai-kit vendor/penpot-ai-kit
cd vendor/penpot-ai-kit && node scripts/install/install.mjs \
  --client codex --mode none --scope project --target-dir "$OLDPWD"
```

Installs 14 self-contained skills into `.agents/skills/penpot-*` and a rules block in `AGENTS.md`.

### 3. Generators

```bash
python3 scripts/gen/svg_glyphs.py --out assets/svg   # 24 glyphs + manifest
python3 scripts/verify/check_glyphs.py               # technical checks
```

Blender (optional, Phase 3):

```bash
brew install --cask blender
blender -b -P scripts/gen/blender_ribbons.py -- --out assets/renders --count 12
```

## Usage

- Brand values: `brand/tokens.json` is authoritative; `DESIGN.md` is the human/agent contract.
- Glyph generation is seeded: the same `--seed` reproduces identical geometry.
- Penpot work: run `scripts/penpot/<step>.js` through the MCP `execute_code` tool, one phase per
  call; export and look at the result before the next call.
- Evaluation: `python3 scripts/verify/check_glyphs.py` for technical gates; visual scoring is
  recorded in `reports/`.

## Non-negotiables

- No invented event facts, prices, sponsors or logos. Placeholders are labelled `dummy`.
- No AI-generated imagery as a substitute for reusable geometry.
- Never overwrite an approved design version; supersede with a new board.
- Credentials never enter the repo.
