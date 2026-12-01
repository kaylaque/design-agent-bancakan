---
version: alpha
name: bancakan-2026-living-circuits
description: "Bancakan 2026 Living Circuits campaign exploration. Machine-readable tokens, typography and layout rules are authoritative. The official event mark is unchanged; optical materials and campaign colors are distinct from its spectrum."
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

Oversized typography establishes the reading order on a modular grid. Event information occupies a protected zone. One connected hero assembly and up to three secondary photonic glyphs may deliberately break the grid.

Density is a controlled variable, not a height. Colour is plentiful, but the number of simultaneous shapes, ribbons and type weights is budgeted per surface so the poster reads as festive rather than busy.

Depth is relational. Translucent ribbons pass behind and in front of portraits, so the photograph sits inside the network rather than beside it. Overlap does the work that shadow would do elsewhere.

Humans are participants, not stock. Real people interacting with abstract graphics is the required image logic; abstract geometry never stands alone as the subject.

**Key Characteristics:**
- Preserve the supplied event mark and its original spectrum.
- Use the campaign palette in `brand/tokens.json`; optical materials may shade these colors.
- Use gradients for purposeful optical forms, not arbitrary backgrounds.
- The connected hero assembly and secondary photonic glyphs may break the grid deliberately.
- Event information occupies a reserved, graphic-free zone.
- Type is bold with a four-level editorial hierarchy — display, subhead, body, caption.
- Ribbons are layered both behind and in front of portrait photography.
- Keep campaign text native and editable. Optical 3D effects may use raster renders with editable source geometry.
- No invented dates, venues, or sponsor marks: only supplied event facts appear.

## Colors

The following colors describe the original event mark. Campaign colors and semantic values are defined in `brand/tokens.json`; the mark is not recolored.

### Official mark spectrum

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

The official mark retains its original spectrum. Campaign colors are governed by `brand/tokens.json`; optical materials may combine and shade them. Check contrast on the actual background.

### Surface

Campaign cream and stage navy are defined in `brand/tokens.json`. Preserve the correct polarity of supplied marks.

### Text

Use the campaign text colors in `brand/tokens.json` and verify contrast against the actual background.

## Typography

### Font Family

For campaign exploration, use native MuseoModerno 800/900 for display, 700 for subordinate theme, and Plus Jakarta Sans 400 for details. Use the original JogjaDevs lockup rather than retyping it. Use no fallback fonts, synthetic widths, or stretching.

### Hierarchy

Use up to four sizes at 1080px width: 224, 120, 44 and 28px. Use 176px instead of 224px only when measured text does not fit. Keep the complete theme across deliberate line breaks.

### Principles

Editorial: the page reads top-down in a clear sequence, and the largest element is what the reader must see first. Boldness belongs to display and subhead; body and caption stay plain so the hierarchy survives at poster distance. The title is long — *Bancakan 2026: Software is now everyone business* — so plan a deliberate line break rather than letting it wrap by accident.

## Layout

### Spacing System

Use the 4px placement rhythm and the existing spacing tokens where applicable.

### Grid & Container

The portrait proposal is 1080 × 1350px, with 12 columns, 72px margins and 24px gutters. Other formats are defined in `brand/layout-rules.json`.

### Whitespace Philosophy

Clear areas are reserved for event information, not left over after graphics are placed. Density is managed by removing elements from a surface rather than shrinking them. With 20 speakers, the roster is the densest block on any poster: it needs its own grid and its own reserved band, or it will destroy the composition.

## Elevation & Depth

Flat by construction: no shadow spec exists and none is implied. Depth is produced by overlap and translucency — the mark does exactly this with its two crossing ribbon sweeps — plus the optical reading of nested rings. Do not introduce drop shadows.

## Shapes

### Border Radius Scale

The shape language is organic and photonic. Existing radius tokens are defined in `brand/tokens.json`.

### Graphic Language

Permitted vocabulary, from the brief: optical waveguides, ring resonators, infinity loops, radial flowers, branching paths, translucent ribbons. These are geometry, not iconography — compose them as structure (paths, strokes, overlaps), never as dropped-in decorative icons.

### Brand Mark Geometry

Observed in `logobancakan26.png`: a droplet/leaf form that resolves to a point at the apex and splits into two rounded lobes at the base; two broad translucent bands sweep diagonally across it, creating the light-transport reading; the Tugu Yogyakarta monument sits centred in solid black, tip crossing the droplet's midline. The mark is the reference implementation of "photonic geometry, not generic AI imagery" — new graphics should be composable from the same primitives (tapered band, rounded lobe, needle apex).

## Components

The last live discovery found no local components. Build reusable event information, official marks and optical assemblies only after their approval. Recheck the live library before use.

## Do's and Don'ts

### Do

- Keep the modular grid and let the connected hero assembly and supporting glyphs break it deliberately.
- Reserve clear zones for event information before placing graphics (Composition rules).
- Layer ribbons behind and in front of portraits (Composition rules, Graphic language).
- Combine digital logic with organic expression (Principles).
- Keep people in the frame, interacting with the abstract graphics (Principles).
- Use the campaign token palette and purposeful optical materials; preserve the official mark unchanged.
- Place the JogjaDevs lockup as the supplied image on a dark surface; place the Bancakan mark on a light surface (observed asset polarity).
- Keep all campaign text live and editable; retain editable source geometry for optical renders.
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

1. Reuse the existing tokens and verified native font variants. Propose missing tokens for approval before use.
2. Build reusable poster parts with `penpot-component-factory` — masthead, event-information block, portrait card, ribbon stack, speaker-grid cell — so every surface instantiates components instead of redrawing them.
3. Compose posters with `penpot-build-screen` adapted to poster format: grid first, hero graphic last, one section per call.
4. Derive the deck with `penpot-build-deck`, inheriting grid, type scale and ribbon logic so slides and posters read as one family.
5. Populate the speaker grid from `data/speakers.json` (20 dummy profiles); replace names, roles and avatars with real data before any public export.
6. Gate the result: `penpot-audit-tokens` for off-system colour, `penpot-audit-accessibility` for contrast and text size at poster distance, `penpot-anti-slop` as the final check — the prohibited list is the brief's own slop test.
7. Keep layers semantic with `penpot-rename-layers` so audits and later edits stay tractable.
8. Keep this document consistent with the machine-readable token, typography and layout contracts.

## Known Gaps

- Existing Penpot color and typography-lab tokens do not cover every campaign need. Recheck live bindings and propose missing values before use.
- Print specifications and deck aspect ratio remain proposals or undefined.
- Real photography absent: 20 dummy avatars stand in (Appendix B, `data/speakers.json`). The brief requires real people interacting with the graphics; avatars cannot satisfy that.
- Speaker content is fictional: all 20 names and roles are placeholders and must be replaced before publication.
- No sponsor marks supplied, and none may be invented.
- No logo usage licence stated: clear space, minimum size and permitted backgrounds are undecided beyond the observed polarity.
- Copy language unspecified (Bahasa Indonesia, English, or bilingual).
- Motion and interaction undefined; relevant only if screens or a playable deck flow are produced.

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
