// 00-smoke-test.js — reversible capability probe on a dedicated page.
// Run via the MCP `execute_code` tool. One phase per call:
//   Phase A: create page + board + SVG import + text   (this file, up to PHASE A RETURN)
//   Phase B: token create + apply                      (10-foundations-tokens.js)
//   Phase C: export + inspect + teardown               (via export_shape, then this file's tail)
//
// Preconditions: `high_level_overview` ran this session; the file is connected (MCP → Connect).

const RUN = "smoke-" + new Date().toISOString().slice(0, 10);
const PAGE_NAME = "99 Smoke Test";

// --- idempotent page setup
let page = penpotUtils.getPageByName(PAGE_NAME);
if (!page) page = penpot.createPage();
await penpot.openPage(page);

const result = { runId: RUN, pageId: page.id };

// --- board
const board = penpot.createBoard();
board.name = "smoke-board";
board.x = 0; board.y = 0;
board.resize(1080, 1080);
board.fills = [{ fillColor: "#FDF5EB", fillOpacity: 1 }];
result.board = { id: board.id, w: board.width, h: board.height };
storage.smokeBoard = board;

// --- svg import (one generated glyph)
const svg = `__GLYPH_SVG__`; // replaced by the caller with assets/svg/infinity-loop-01.svg
const imported = penpot.createShapeFromSvg(svg);
result.svgImport = imported ? { id: imported.id, type: imported.type, children: imported.children?.length ?? 0 } : null;
if (imported) board.appendChild(imported);

// --- text
const text = penpot.createText("Bancakan 2026");
text.name = "poster-title";
text.x = 64; text.y = 120;
text.fills = [{ fillColor: "#000000", fillOpacity: 1 }];
result.text = { id: text.id, chars: text.characters };
board.appendChild(text);

// --- PHASE A RETURN
result;

// --- PHASE C (teardown) — run only after the export has been reviewed:
// page.remove();
// const gone = !penpotUtils.getPageByName(PAGE_NAME);
// ({ runId: RUN, tornDown: gone });
