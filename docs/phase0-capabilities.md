# Phase 0 — Environment capability report

Date: 2026-11-29 · Machine: Apple Silicon (arm64), macOS 26.6 · Node 26.4.0 · Python 3.14.5

Every claim below was executed against the live system on this date. Where a capability could not
be verified, the gap is named with its fallback.

## Penpot MCP transport

| Probe | Result |
|---|---|
| `initialize` on `design.penpot.app/mcp/stream?userToken=…` | HTTP 200, `serverInfo {name: "penpot", version: "1.0.0"}` |
| `tools/list` | exactly 4 tools |
| `resources/list`, `prompts/list` | `-32601 Method not found` (tools-only server) |
| `execute_code` full inspector | ran once successfully (file: `New File 1`, 1 page, 0 shapes); later calls failed while no plugin session was bound |
| Failure modes seen | `No Penpot instance connected for user token` (plugin never bound) · `plugin tab appears to be suspended (no heartbeat for 30s)` (tab frozen) |

**Capability:** connect the file via the Penpot toolbar **MCP → Connect** (remote mode; no plugin
URL). The URL field in `Plugins → Load from URL` is the *local-mode* loader (`manifest.json` from
`npx @penpot/mcp`) and must not receive the MCP stream URL — it is not a manifest and carries the key.

## MCP tool surface (verified)

| Tool | Verified behaviour |
|---|---|
| `high_level_overview` | returns Plugin API orientation + type index |
| `penpot_api_info` | per-type docs; `Penpot` interface enumerated |
| `execute_code` | JS in plugin context; `penpot`, `penpotUtils`, `storage`; returns arbitrary JSON |
| `export_shape` | reached `penpot.app/api/export`; on an empty page it 500s (`locator.waitFor` timeout on a 0.01×0.01 render) — a content error, not a config error |

**Remote mode:** the dedicated `import_image` MCP tool is absent, and the plugin cannot directly
read the local filesystem. `penpot.uploadMediaUrl` accepts reachable HTTP URLs. Local PNG bytes can
also be sent to `execute_code` in chunks and uploaded via the documented
`penpot.uploadMediaData(name, Uint8Array, mimeType)` API: a 128,331-byte PNG was uploaded and its
512 × 512 metadata read back. A single request containing its full base64 data returned HTTP 413;
chunking through session storage avoided the request-size limit.

## Plugin API capabilities verified

- `penpot.currentFile`, `currentPage`, `penpotUtils.getPages/shapeStructure/findShapes` — used in the
  inspector run.
- `penpot.library.local` (`components/colors/typographies/tokens`), `.connected` — read.
- Creation/layout/typography/token surfaces from the `Penpot` interface and `high_level_overview`:
  `createBoard/Rectangle/Ellipse/Path/Text/Boolean`, `createShapeFromSvg(WithImages)`,
  `addFlexLayout/addGridLayout`, `library.local.createColor/createTypography/createComponent`,
  `library.local.tokens.addSet/addToken/addTheme`, `createVariantFromComponents`,
  `uploadMediaUrl/uploadMediaData`, `generateMarkup/generateStyle/generateFontFaces`.
- **Not verified by execution yet:** `createShapeFromSvg` round-trip fidelity, token application
  latency, variant creation on this server version. These are Phase-0 smoke-test items and must run
  on the real file before Phase 4.

## Local toolchain

| Tool | State | Impact |
|---|---|---|
| Python 3.14 + Pillow | present | glyph engine, sampling, verification |
| Node 26 | present | kit installer |
| ffmpeg | present | video/animation later |
| **Blender** | **absent** | Phase 3 blocked; scripts shipped, fallback = SVG ribbons (Phase 2 `ribbon` family) until installed |
| qlmanage | present | SVG → PNG rasterisation for visual review (used for the glyph contact sheet) |
| rsvg/imagemagick | absent | not needed |

## Reversible smoke test — EXECUTED 2026-11-29

On a dedicated `99 Smoke Test` page, one `execute_code` per step, export reviewed visually:

1. `createPage` + `openPage` — ✅ (gotcha found: `createPage()` leaves default name `Page N`;
   must rename, and a failed call can still have created the page — clean up debris)
2. `createBoard` 1080×1080 cream — ✅
3. `createShapeFromSvg(infinity-loop-01.svg)` — ✅ group with 3 children, 512×512,
   **gradient survived the import**; renamed `glyph/infinity-loop-01`
4. `createText("Bancakan 2026")` + fill — ✅, editable, default family (no brand font yet)
5. tokens: created set `bancakan.primitive`, 9 color tokens from the sampled palette — ✅
6. `applyToken(color.cream, ['fill'])` — fill resolved to `#fdf5eb` ✅, but `shape.tokens`
   read back `{}` — token **binding** did not persist on the board; treat token application
   read-back as unreliable until re-probed on a component.
7. `export_shape` PNG — ✅ reviewed: cream field, gradient ∞, live text.
8. Teardown: `page.remove()` — ✅; `Page 1` (user moodboard board) verified intact.

**Verdict: full write path works in remote mode.** Canvas restored to the user's state
(1 page: `Page 1`, moodboard board intact).
