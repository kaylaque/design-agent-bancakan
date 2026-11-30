---
version: alpha
name: bancakan-2026-living-circuits
description: "Event brand spec for Bancakan 2026 — Living Circuits, organised by JogjaDevs at Universitas Teknologi Yogyakarta on 19 December 2026. Palette is sampled from the supplied event mark, not from tokens: a single continuous spectrum from {colors.brand-yellow} through lime and green to {colors.brand-blue}, wrapped in two translucent ribbon sweeps over a {colors.ink} silhouette of the Tugu Yogyakarta monument — so the brand's gradient is literal light through a photonic element, never decoration. No typography, spacing or component values exist yet; the Penpot file is empty. Hierarchy comes from oversized editorial display type on a modular grid that one hero graphic may break; depth comes from ribbons layered in front of and behind portraits, never from shadow; every surface must stay editable text and vector shape."
colors:
  brand-yellow: "#F1F205"
  brand-lime: "#CAF417"
  brand-lime-deep: "#8DED36"
  brand-green: "#60E454"
  brand-emerald: "#30DC7A"
  brand-teal: "#02BBA1"
  brand-cyan: "#01B9BB"
  brand-sky: "#01ABD9"
  brand-blue: "#0194CB"
  ink: "#000000"
  moodboard-green: "#009D67"
  moodboard-coral: "#F36B55"
  moodboard-purple: "#7443FA"
  moodboard-blue: "#0368FB"
  moodboard-lime: "#CBF94E"
  moodboard-peach: "#FCCCAE"
  canvas-cream: "#FDF5EB"
  stage-navy: "#221259"
  chip-coral: "#FE979E"
  chip-mint: "#DDF5AD"
  chip-sky: "#A9E7EB"
typography: {}
rounded: {}
spacing: {}
components: {}
---

## Overview

Bancakan 2026 carries the theme *"Software is now everyone business"* and the concept *"Technology, people and ideas flow together like a living network."* It is organised by **JogjaDevs** and takes place **19 December 2026 at Universitas Teknologi Yogyakarta**. The design language is the argument: a network is drawn as light in motion — waveguides, rings, loops, branches — not as a picture of a computer.

The supplied event mark already states the system's central mechanic: a droplet-shaped field carrying a continuous yellow→lime→green→teal→blue gradient, crossed by two translucent ribbon sweeps, with the Tugu Yogyakarta monument held in black at the centre. Everything on a poster is a variation on that one move — colour as transported light, a human landmark as the anchor, geometry as the carrier.

The system is editorial before it is decorative. Oversized display typography establishes reading order, an underlying modular grid holds the composition, and event information occupies protected zones that no graphic may enter. One hero graphic per surface may break the grid; nothing else may.

Density is a controlled variable, not a height. Colour is plentiful, but the number of simultaneous shapes, ribbons and type weights is budgeted per surface so the poster reads as festive rather than busy.

Depth is relational. Translucent ribbons pass behind and in front of portraits, so the photograph sits inside the network rather than beside it. Overlap does the work that shadow would do elsewhere.

Humans are participants, not stock. Real people interacting with abstract graphics is the required image logic; abstract geometry never stands alone as the subject.

**Key Characteristics:**
- One continuous brand spectrum, {colors.brand-yellow} → {colors.brand-blue}; stops are sampled from the event mark, not chosen.
- Black ({colors.ink}) carries the landmark silhouette and is the only "dark" in the identity so far.
- Gradient is admissible only when it reads as light through a photonic element — the mark itself sets the standard.
- Modular grid governs every surface; exactly one hero graphic is exempt per composition.
- Event information occupies a reserved, graphic-free zone.
- Type is bold with a four-level editorial hierarchy — display, subhead, body, caption.
- Ribbons are layered both behind and in front of portrait photography.
- All text remains live, editable text; all graphics remain vector shapes.
- No invented dates, venues, or sponsor marks: only supplied event facts appear.

## Colors

> Source: `logobancakan26.png` (1254×1254, alpha) — dominant stops extracted by median-cut quantisation of the mark's opaque pixels, plus a direct pixel sample at the apex. Values are asset-derived, **not** yet Penpot tokens: no token sets or library colours exist in the file.

### Brand & Accent

The palette is one spectrum, used as a single object rather than as separate accents.

| Semantic name | Hex | Notes |
|---|---|---|
| `brand-yellow` | {colors.brand-yellow} | apex of the droplet; the highest-luminance stop |
| `brand-lime` | {colors.brand-lime} | upper-right sweep |
| `brand-lime-deep` | {colors.brand-lime-deep} | transition into green |
| `brand-green` | {colors.brand-green} | dominant mid stop |
| `brand-emerald` | {colors.brand-emerald} | inner right lobe |
| `brand-teal` | {colors.brand-teal} | mid-left field |
| `brand-cyan` | {colors.brand-cyan} | ribbon highlight |
| `brand-sky` | {colors.brand-sky} | left lobe |
| `brand-blue` | {colors.brand-blue} | deepest stop, lower-left |

Usage rule: a surface may use the whole spectrum (as the mark does) or **two adjacent stops**, never a rainbow of unrelated hues. Contrast rule, computed: **white text fails AA on all nine stops** (best case `brand-blue` at 3.44:1; worst `brand-yellow` at 1.20:1), while ink ({colors.ink}) passes on every one (6.10:1 – 17.44:1). Treat the spectrum as a light field and set ink on it, never white.

### Surface

Undefined. No canvas tone, no surface ladder, no token exists. The supplied lockup for JogjaDevs is a **white** mark, observed from its pixels (pure-white strokes on transparent), which means the organiser lockup requires a dark surface; the Bancakan mark carries a black silhouette on transparency, which requires a light surface. A dual-surface system (light poster / dark poster) is therefore implied by the assets, but the exact tone values are a `penpot-foundations` decision.

### Text

Only {colors.ink} is attested. No ink-muted or ink-subtle tier exists, and no text has been sampled from the canvas — there is no type in the file.

### Semantic

None. This is an event identity, not a product UI; do not pad a semantic palette into it.

## Typography

### Font Family

Not defined. The brief specifies "bold typography with editorial hierarchy" and nothing about families. The JogjaDevs lockup contains lettering, but it is a supplied raster (772×1356 PNG), not a usable font — the wordmark must be placed as an image, never retyped. Display and text faces remain a `penpot-foundations` decision.

### Hierarchy

No styles exist in the file. Required hierarchy is four levels of intent: display (event title), subhead (theme line), body (speaker names and roles), caption (date, venue, credits). Each level must differ in at least two of size, weight and tracking.

### Principles

Editorial: the page reads top-down in a clear sequence, and the largest element is what the reader must see first. Boldness belongs to display and subhead; body and caption stay plain so the hierarchy survives at poster distance. The title is long — *Bancakan 2026: Software is now everyone business* — so plan a deliberate line break rather than letting it wrap by accident.

## Layout

### Spacing System

No spacing tokens exist. Once authored, the kit rule applies: all spacing on the 4px grid, with poster margins and gutters taken from the scale rather than hand-tuned per surface.

### Grid & Container

An underlying modular grid is mandatory. Hero graphics may break it; type and event information may not. Column count, margins and gutter are undefined and must be fixed once for posters and inherited by the deck.

### Whitespace Philosophy

Clear areas are reserved for event information, not left over after graphics are placed. Density is managed by removing elements from a surface rather than shrinking them. With 20 speakers, the roster is the densest block on any poster: it needs its own grid and its own reserved band, or it will destroy the composition.

## Elevation & Depth

Flat by construction: no shadow spec exists and none is implied. Depth is produced by overlap and translucency — the mark does exactly this with its two crossing ribbon sweeps — plus the optical reading of nested rings. Do not introduce drop shadows.

## Shapes

### Border Radius Scale

Undefined; no shapes exist in the file. The shape language is organic and photonic, not corner-driven, so radius values must not be borrowed from a UI kit.

### Graphic Language

Permitted vocabulary, from the brief: optical waveguides, ring resonators, infinity loops, radial flowers, branching paths, translucent ribbons. These are geometry, not iconography — compose them as structure (paths, strokes, overlaps), never as dropped-in decorative icons.

### Brand Mark Geometry

Observed in `logobancakan26.png`: a droplet/leaf form that resolves to a point at the apex and splits into two rounded lobes at the base; two broad translucent bands sweep diagonally across it, creating the light-transport reading; the Tugu Yogyakarta monument sits centred in solid black, tip crossing the droplet's midline. The mark is the reference implementation of "photonic geometry, not generic AI imagery" — new graphics should be composable from the same primitives (tapered band, rounded lobe, needle apex).

## Components

> Source: the file has 0 library components. Nothing here is extracted from the canvas.

No reusable parts exist yet. The intended families — poster masthead, event-information block, portrait card, ribbon stack, speaker grid cell — belong in `penpot-component-factory` once the palette and type scale exist, so posters and deck slides share one source. Supplied artwork (marks, avatars) is catalogued in Appendix B; it is not a library component and must be imported as images.

## Do's and Don'ts

### Do

- Keep an underlying modular grid and let one hero graphic break it (Composition rules).
- Reserve clear zones for event information before placing graphics (Composition rules).
- Layer ribbons behind and in front of portraits (Composition rules, Graphic language).
- Combine digital logic with organic expression (Principles).
- Keep people in the frame, interacting with the abstract graphics (Principles).
- Use the brand spectrum as one continuous object, or two adjacent stops (derived from the mark).
- Reconstitute the mark's geometry as vector shapes when scaling up — tapered bands, rounded lobes, needle apex (Brand Mark Geometry).
- Place the JogjaDevs lockup as the supplied image on a dark surface; place the Bancakan mark on a light surface (observed asset polarity).
- Keep all text live and editable; keep graphics as vector shapes (Prohibited list).
- Keep the organiser credit "JogjaDevs" and the venue "Universitas Teknologi Yogyakarta" exactly as supplied.

### Don't

- No generic robot-head illustrations (Prohibited).
- No arbitrary gradients: a gradient must model brand-purpose light, e.g. through a waveguide (Prohibited).
- No conventional circuit-board wallpaper — traces and pads as surface texture are off-brand (Prohibited).
- No unrelated decorative icons (Prohibited).
- No flattened poster exports used as artwork: text must remain text (Prohibited).
- Never invent event dates or sponsor logos (Prohibited). The only facts in this document are the ones supplied: 19 December 2026, Universitas Teknologi Yogyakarta, JogjaDevs.
- Don't let decorative elements obscure faces or text (Composition rules).
- Don't recut or retype the JogjaDevs wordmark; it exists only as raster (observed).
- Don't set white text on any brand stop — all nine fail AA against white (1.20:1 – 3.44:1); use ink (computed).

## Iteration Guide

1. Author tokens with `penpot-foundations`: register the nine brand stops as colour tokens, add canvas/ink/surface values for the light and dark surfaces the assets imply, a 4px spacing scale, and the display/body type pair. Nothing else on the canvas until palette and type are approved.
2. Build reusable poster parts with `penpot-component-factory` — masthead, event-information block, portrait card, ribbon stack, speaker-grid cell — so every surface instantiates components instead of redrawing them.
3. Compose posters with `penpot-build-screen` adapted to poster format: grid first, hero graphic last, one section per call.
4. Derive the deck with `penpot-build-deck`, inheriting grid, type scale and ribbon logic so slides and posters read as one family.
5. Populate the speaker grid from `data/speakers.json` (20 dummy profiles); replace names, roles and avatars with real data before any public export.
6. Gate the result: `penpot-audit-tokens` for off-system colour, `penpot-audit-accessibility` for contrast and text size at poster distance, `penpot-anti-slop` as the final check — the prohibited list is the brief's own slop test.
7. Keep layers semantic with `penpot-rename-layers` so audits and later edits stay tractable.
8. Re-export this DESIGN.md once tokens and components exist; the maps must then hold real token names and type metrics instead of asset samples.

## Known Gaps

- No token library: 0 colour tokens, 0 type tokens, 0 spacing tokens, 0 components. Frontmatter values are sampled from supplied artwork and must be promoted to tokens.
- No typography metrics: no family, size, weight, line-height or tracking anywhere. The lockup lettering is raster and cannot be read as a font.
- No canvas or surface values; the light/dark split is inferred from asset polarity, not decided.
- Poster formats undefined: print dimensions, bleed, safe margins. Deck aspect ratio undefined.
- Real photography absent: 20 dummy avatars stand in (Appendix B, `data/speakers.json`). The brief requires real people interacting with the graphics; avatars cannot satisfy that.
- Speaker content is fictional: all 20 names and roles are placeholders and must be replaced before publication.
- No sponsor marks supplied, and none may be invented.
- No logo usage licence stated: clear space, minimum size and permitted backgrounds are undecided beyond the observed polarity.
- Copy language unspecified (Bahasa Indonesia, English, or bilingual).
- Motion and interaction undefined; relevant only if screens or a playable deck flow are produced.
- No `export_shape` review possible: the Penpot file has no shapes, and at write time the plugin tab was suspended by the browser. No visual claim is derived from a viewed export of the canvas.

## Appendix A — Event Facts (supplied)

| Field | Value |
|---|---|
| Title | Bancakan 2026: Software is now everyone business |
| Date | 19 December 2026 |
| Venue | Universitas Teknologi Yogyakarta |
| Organiser | JogjaDevs |
| Theme | Software is now everyone business |
| Concept | Technology, people and ideas flow together like a living network |
| Speakers | 20 dummy profiles in `data/speakers.json` |

## Appendix B — Supplied Assets

| Asset | Source | Intrinsic size | Role |
|---|---|---|---|
| `brand-mark-bancakan` | `https://raw.githubusercontent.com/JogjaDevs/asset/main/logobancakan26.png` | 1254×1254, alpha | Primary event mark; gradient droplet + Tugu silhouette |
| `brand-lockup-jogjadevs-dark` | `https://raw.githubusercontent.com/JogjaDevs/asset/main/JogjaDevs-white.png` | 772×1356, alpha | Organiser lockup, white on dark; vertical mark + wordmark |
| `brand-lockup-jogjadevs` | `https://raw.githubusercontent.com/JogjaDevs/asset/main/JogjaDevs-logo.png` | — | Colour variant, for light surfaces |
| `brand-mark-jogjadevs-notext` | `https://raw.githubusercontent.com/JogjaDevs/asset/main/JogjaDevs-LogoNoText.png` | — | Mark only, for favicons and tight spaces |
| `speaker-avatar-01…20` | `https://github.com/BaseMax/free-user-avatars/tree/main/png-transparent` | ~square PNG | Dummy portraits; one per roster entry |

Import note: remote MCP mode has no `import_image`, so these must be brought in as hosted URLs (`uploadMediaUrl`) or live inside the Penpot file already. Avatars are third-party placeholder artwork — check licence before publishing.
