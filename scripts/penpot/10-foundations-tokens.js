// 10-foundations-tokens.js — create the approved primitive palette as Penpot tokens.
// Source of truth: brand/tokens.json (primitive + semantic). Values below are copied from it.
// Mode: Apply-with-review — the reviewer approves the printed set before this runs.
// Idempotent: re-running finds existing sets/tokens by name and skips creation.

const PRIMITIVES = {
  green: "#009D67", coral: "#F36B55", purple: "#7443FA", blue: "#0368FB",
  lime: "#CBF94E", peach: "#FCCCAE", cream: "#FDF5EB", ink: "#000000",
  "stage-navy": "#221259",
};

const cat = penpot.library.local.tokens;
let set = cat.sets.find((s) => s.name === "bancakan.primitive");
if (!set) set = cat.addSet({ name: "bancakan.primitive" });
if (!set.active) set.toggleActive();

const created = [], skipped = [];
for (const [name, hex] of Object.entries(PRIMITIVES)) {
  if (set.tokens.some((t) => t.name === `color.${name}`)) { skipped.push(name); continue; }
  const t = set.addToken({ type: "color", name: `color.${name}`, value: hex });
  created.push({ name: t.name, value: t.resolvedValue });
}

const themes = cat.themes.map((t) => `${t.group}/${t.name}`);
({
  setId: set.id, setName: set.name, active: set.active,
  created, skipped, total: set.tokens.length, themes,
});
