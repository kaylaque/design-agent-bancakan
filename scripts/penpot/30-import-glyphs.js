// 30-import-glyphs.js — import generated SVG glyphs into `03 Icon library`.
// Caller substitutes each glyph's SVG text and runs one call per batch of up to 5
// (one logical step per call; export and look at the result between batches).
//
// Idempotency: shapes are named `glyph/<id>`; existing names are skipped.

const GLYPHS = [ /* { id, svg } entries supplied by the caller from assets/svg/manifest.json */ ];

const page = penpotUtils.getPageByName("03 Icon library") ||
  (() => { throw new Error("run 20-pages-scaffold.js first"); })();

const existing = new Set(
  penpotUtils.findShapes((s) => s.name?.startsWith("glyph/"), page.root).map((s) => s.name)
);

let x = 0;
const imported = [], skipped = [];
for (const { id, svg } of GLYPHS) {
  const name = `glyph/${id}`;
  if (existing.has(name)) { skipped.push(name); continue; }
  const shape = penpot.createShapeFromSvg(svg);
  if (!shape) { skipped.push(`${name} (import failed)`); continue; }
  shape.name = name;
  shape.x = x; shape.y = 0;
  page.root.appendChild(shape);
  x += 560;
  imported.push(name);
}
({ imported, skipped, total: imported.length + existing.size });
