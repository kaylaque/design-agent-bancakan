# Art direction — Living Circuits

## 1 / Concept and inherited identity
JogjaDevs: modular digital logic, functional typography, adaptable campaign identities, grids and system thinking. Previous Bancakan: expressive wordmark, warm background, vivid colors, friendly human collages, festive bursts and playful layering. This year's direction combines those identities rather than repeating the old palette or becoming a hardware conference.

**Digital logic, organic expression.** Software is spreading across professions, sectors and daily life. Silicon is the physical backbone; photonics provides a metaphor for people, ideas and knowledge flowing together. AI and vibe coding inspire transformation; agents and APIs inspire connections; robotics inspires physical material and motion; scientific computing inspires emergent patterns. CPU/GPU floorplans offer modular layout structure, chiplets offer specialized units, wafer tessellation offers repetition and color, HBM offers stacked depth, interconnects offer routes, and silicon photonics offers rings, splitters, coupled paths and organic loops. Use these as graphic abstractions, not engineering diagrams or claims about exact chip circuitry.

## 2 / Brand system
- Main visual: wide, flowing, translucent optical ribbons interacting with people, type, other ribbons and canvas edges.
- Signature glyphs: loops, clover, bloom, ring, splitter, coupler, soft cross and spiral. Keep matching silhouettes in solid vector, expressive gradient vector and sculptural 3D versions.
- Supporting graphics: connectors, particles, bursts, ripple rings, subtle optical patterns; use sparingly.
- Palette: preserve logo-derived core colors and separate approved campaign expression and optical material colors. `palette_presets.json` contains proposed values only. Reconcile with the repository's DESIGN.md and tokens before use. Forest text on warm cream is the primary editorial direction; dark purple is a possible alternate. No arbitrary gradients or dull mixed colors.
- Type: strong custom display wordmark (preserve official logo), heavy editorial headline, readable supporting sans-serif, selective technical monospace. Space Grotesk/Manrope, Satoshi/Inter, IBM Plex Mono are suggested starting points, not locked fonts. Avoid treating event name and theme as one undifferentiated paragraph.
- Photography: genuine consented, candid community imagery; separate replaceable cutouts and foreground/background ribbon layers. Don't generate fake speaker identities.
- Materials: optical satin acrylic (primary), soft translucent silicone (support), optional dichroic glass and matte polymer. Rich colors, variable width, gentle edge highlights and intentional optical depth rather than harsh chrome.
- Layout: stable underlying grid, expressive elements break it intentionally. Text-safe areas, legible date/venue and clear hierarchy; avoid random circles or boxes and large empty regions with no compositional purpose.

## 3 / Asset inventory and application
| Prefix | Asset family | Count | Usage |
|---|---|---:|---|
| G | Signature glyphs | 8 | Recognition, stickers, poster accents; L1 solid, L2 gradient, L3 optical study |
| R | Hero ribbons | 8 | Movement, framing, portrait wraps, main visual; replace previews with approved 3D renders |
| C | Connecting shapes | 6 | Track routes, link communities, content frames |
| D | Decorative shapes | 8 | Rhythm and emphasis; small flat assets |
| F | Functional icons | 12 | Wayfinding and information; legibility first |
| T | Textures | 6 | Supporting backgrounds; subtle, not dominant |
| K | Composition recipes | 6 | Layout wireframes, not final posters |

The first 20-item pilot: G01–G05, R01–R04, C01/C03, D01/D03/D04, T01/T03, K01–K04. Start by approving one excellent open ribbon, one infinity or bloom, and one announcement composition before scaling. G01 existing Blender infinity can be retained as an exploration; do not rely on it alone.

## 4 / Composition recipes
K01 edge-to-edge flow (announcement); K02 portrait surround (speaker); K03 optical frame (information); K04 glyph cluster (community); K05 photonic landscape (stage); K06 corner framing (schedule/sponsor). The PNGs are wireframes and the SVGs can be edited, but use separately placed editable Penpot text and components for the actual layouts.

Explore four poster approaches before refinement: immersive flow (oversized ribbons enter/exit edges); editorial sculpture (large integrated hero); kinetic typography (theme becomes key visual); human-centered circuits (portraits layered between ribbons). Compare actual exported images and select two. Rev00 and rev01 in the reference folder are rejected as main-poster designs: generic typography, isolated ribbon, inactive space, weak interaction and insufficient festival energy. Rev01's cream circle is not a rule to inherit.

## 5 / Phase 3 — shape, material, render
Use reference crops, curated Bézier centerlines, arc-length sampling and rotation-minimizing frames. Sweep a rounded rectangular or elliptical lens profile, with authored width/thickness curves and local tangent twist. Resolve crossings explicitly; check closed profile, mesh validity, UV continuity and normals. Target width:thickness 4:1–8:1 as a starting point, not a final setting. Use longitudinal UV for curated color ramp, Fresnel/edge highlights, Principled BSDF, controlled key/fill/rim light, camera aimed and framed from bounds. Do not use a global-axis twist or object-space X gradient as a substitute. Calibrate plain gray geometry, then material, then lighting, then transparent output, then actual poster composition. On Apple Silicon 16 GB, preview at 512–768 px, 16–32 samples, then approved renders at 1600–2400 px and 64–128 samples initially; test device acceleration and memory. Save per-asset `.blend`, geometry JSON, alpha PNG and preview.

## 6 / Phase 4 — safe Penpot integration
Use the connected official Penpot MCP / Plugin API; local bridge if local PNG import is needed. Read current capabilities rather than assume API methods. Verify correct file/page, connection, inspect existing asset ID/hash, make idempotent versioned mutations, read back layers and export preview, commit registry. On timeout inspect whether operation already happened before retry. Native text, shapes, tokens and components where possible; use replaceable raster hero images with original source scenes. Round-trip SVG export and compare rendered output; check gradient stops, masks, compound paths, editability and actual token binding. Keep draft assets separate from approved library. Never overwrite approved boards. Validate date, venue, logos, contrast, safe margins, text and layer names.

## 7 / Evaluation
Asset rubric: silhouette 25%, curvature/topology 15%, color progression 15%, material/depth 20%, family coherence 15%, application suitability 10%. Layout rubric: moodboard fidelity 20%, hierarchy 20%, composition 15%, typography 10%, color harmony 10%, originality 10%, human/community expression 10%, technical quality 5%. These are proposed weights, not measured results. Compare candidates pairwise using rendered previews and reference crops; provide region-specific actionable criticism. Keep geometry and material separate during diagnosis. Suggested 85/100 + hard gates + human review before approval; no more than three automated refinements without escalation. Never claim visual quality from XML validation alone.
