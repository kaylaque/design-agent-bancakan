// 20-pages-scaffold.js — create the eleven canonical pages (idempotent).
// Run via `execute_code`. Order matters: this must run before component/token phases
// that expect the pages to exist.

const PAGES = [
  "00 Brand board", "01 Foundations", "02 Wordmarks", "03 Icon library",
  "04 Ribbons and materials", "05 Photography", "06 Social templates",
  "07 Stage and signage", "08 Merchandise", "09 Archive", "99 Smoke Test",
];

const existing = new Set(penpotUtils.getPages().map((p) => p.name));
const created = [], present = [];
for (const name of PAGES) {
  if (existing.has(name)) { present.push(name); continue; }
  penpot.createPage();
  // createPage does not take a name; rename after creation
  const pages = penpotUtils.getPages();
  const newest = pages[pages.length - 1];
  newest.name = name;
  created.push(name);
}
({ created, present, pages: penpotUtils.getPages().map((p) => p.name) });
