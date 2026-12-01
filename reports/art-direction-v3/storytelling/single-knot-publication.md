# Single-knot internal component verification

Status: eight internal Penpot components are verified for media round-trip: four 512 px variants and four 1536 px variants. This is not approval of a poster, complete library, public release or the other asset families.

The user selected both satin and dichroic materials and the top-balanced and oblique-softbox setups. Each is a separate 512 × 512 transparent PNG and a separate component. The source `.blend`, render, SHA-256, specification, Penpot file/page/component/main-instance/media IDs and approval scope are recorded in `brand/asset-manifest.json`.

For each variant, the publisher created a named draft rectangle, uploaded one locally hashed PNG, read back 512 × 512 media dimensions and SHA metadata, created a component, exported its main instance and compared the resulting RGBA pixels with the original. All four exports matched their source pixels exactly and were viewed. All four component readbacks then recorded `verified`.

A repeat publication of the satin/top-balanced revision and hash returned the same component ID without another upload. A request using the same asset ID and revision with a different hash returned `same revision has a different or missing hash`. `node scripts/verify/test_optical_publisher.js` passed the local verified-reuse, conflicting-hash and pending-import checks. The publisher refuses blind retries after an uncertain upload; it requires state reconciliation.

Four 1536 × 1536 placement renders were subsequently generated for the two selected materials and two selected setups. All four were imported as distinct internal components; each main-instance export was viewed and matched its source pixels exactly. Component, main-instance, media IDs and source hashes are recorded in `brand/asset-manifest.json`. Their cream/navy edge comparison is `single-knot-placement-edges.png`. At contact-sheet scale no obvious fringe is visible; this is not a pixel-level halo certification.

The 512 px variants are suitable for placement at no more than 512 source pixels per dimension; the verified 1536 px variants support larger placements. The single-knot image is not split into foreground and background occlusion passes, so the complete portrait-wrapped poster remains unverified. Other planned assets and the complete reusable library remain separate work.
