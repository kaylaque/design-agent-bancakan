#!/usr/bin/env python3
"""Procedural photonic glyph generator for Bancakan 2026 — Living Circuits.

Deterministic geometry only: no raster input, no model calls. Every glyph is a
seeded function of its parameters, so the same manifest reproduces the same SVG
byte-for-byte.

Families (24 glyphs):
  infinity-loop (3) · ring-resonator (3) · waveguide (3) · optical-splitter (3)
  radial-flower (3) · connected-nodes (3) · branching-path (2) · wafer-pattern (2)
  ribbon (2)

Usage:
  python3 scripts/gen/svg_glyphs.py --out assets/svg [--seed 2026]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from dataclasses import dataclass, field
from pathlib import Path

# Palette sampled from the moodboard + event mark (brand/tokens.json).
PALETTE = {
    "green": "#009D67",
    "coral": "#F36B55",
    "purple": "#7443FA",
    "blue": "#0368FB",
    "lime": "#CBF94E",
    "peach": "#FCCCAE",
    "cream": "#FDF5EB",
    "ink": "#000000",
    "stage-navy": "#221259",
}
ACCENTS = ["green", "coral", "purple", "blue", "lime"]

SIZE = 512


def r2(v: float) -> str:
    """Round for stable, compact path data."""
    return f"{round(v, 2):g}"


@dataclass
class Glyph:
    id: str
    family: str
    seed: int
    params: dict
    body: list[str] = field(default_factory=list)
    defs: list[str] = field(default_factory=list)
    colors: list[str] = field(default_factory=list)

    def path(self, d: str, **attrs: object) -> None:
        a = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
        self.body.append(f'<path d="{d}" {a}/>' if a else f'<path d="{d}"/>')

    def el(self, tag: str, **attrs: object) -> None:
        a = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
        self.body.append(f"<{tag} {a}/>")

    def linear(self, angle: float, stops: list[str]) -> str:
        if len(stops) < 2 or any(color not in PALETTE.values() for color in stops):
            raise ValueError("gradient needs at least two approved palette colors")
        slug = self.id.replace("-", "_")
        gid = f"{slug}_{slug}_g{len(self.defs)}"
        rad = math.radians(angle)
        x1, y1 = 0.5 - 0.5 * math.cos(rad), 0.5 - 0.5 * math.sin(rad)
        x2, y2 = 0.5 + 0.5 * math.cos(rad), 0.5 + 0.5 * math.sin(rad)
        s = "".join(f'<stop offset="{r2(i * 100 / (len(stops) - 1))}%" stop-color="{c}"/>' for i, c in enumerate(stops))
        self.defs.append(
            f'<linearGradient id="{gid}" x1="{r2(x1)}" y1="{r2(y1)}" x2="{r2(x2)}" y2="{r2(y2)}">{s}</linearGradient>'
        )
        return gid

    def svg(self) -> str:
        d = f'<defs>{"".join(self.defs)}</defs>' if self.defs else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" '
            f'width="{SIZE}" height="{SIZE}" fill="none">\n'
            f'<title>{self.id}</title>\n{d}\n' + "\n".join(f"  {b}" for b in self.body) + "\n</svg>\n"
        )


def pick(rng: random.Random, n: int = 3) -> list[str]:
    return rng.sample(ACCENTS, n)


def make_infinity(g: Glyph, rng: random.Random) -> None:
    """Lemniscate of Bernoulli, sampled and stroked: a true crossing infinity."""
    w = rng.choice([26, 30, 34])
    tilt = rng.uniform(-14, 14)
    a, b = pick(rng, 2)
    gid = g.linear(rng.choice([20, 45, 70]), [PALETTE[a], PALETTE[b], PALETTE["lime"]])
    g.colors += [a, b, "lime"]
    cx, cy, scale = SIZE / 2, SIZE / 2, rng.uniform(190, 215)
    steps = 240
    pts = []
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        den = 1 + math.sin(t) ** 2
        pts.append((cx + scale * math.cos(t) / den, cy + scale * math.sin(t) * math.cos(t) / den))
    d = f"M {r2(pts[0][0])} {r2(pts[0][1])}" + "".join(f" L {r2(x)} {r2(y)}" for x, y in pts[1:])
    g.path(d, stroke=f"url(#{gid})", stroke_width=w, stroke_linecap="round",
           stroke_linejoin="round", opacity=r2(rng.uniform(0.9, 1)),
           transform=f"rotate({r2(tilt)} {r2(cx)} {r2(cy)})")


def make_rings(g: Glyph, rng: random.Random) -> None:
    n = rng.choice([2, 3, 3])
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    cx, cy = SIZE / 2 + rng.uniform(-20, 20), SIZE / 2 + rng.uniform(-20, 20)
    for i in range(n):
        rad = 70 + i * rng.uniform(48, 62)
        gap = rng.uniform(24, 64)
        start = rng.uniform(0, 360)
        large = 1 if (360 - gap) > 180 else 0
        x1 = cx + rad * math.cos(math.radians(start))
        y1 = cy + rad * math.sin(math.radians(start))
        x2 = cx + rad * math.cos(math.radians(start + 360 - gap))
        y2 = cy + rad * math.sin(math.radians(start + 360 - gap))
        g.path(
            f"M {r2(x1)} {r2(y1)} A {r2(rad)} {r2(rad)} 0 {large} 1 {r2(x2)} {r2(y2)}",
            stroke=f"url(#{gid})", stroke_width=rng.choice([16, 20, 24]),
            stroke_linecap="round", opacity=r2(rng.uniform(0.85, 1)),
        )
    g.el("circle", cx=r2(cx), cy=r2(cy), r=r2(rng.choice([10, 14])), fill=PALETTE["ink"])


def make_waveguide(g: Glyph, rng: random.Random) -> None:
    tracks = rng.choice([3, 4, 5])
    gap = rng.uniform(46, 60)
    bend = rng.uniform(70, 110)
    a, b = pick(rng, 2)
    gid = g.linear(rng.choice([0, 90]), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    y0 = SIZE / 2 - gap * (tracks - 1) / 2
    for i in range(tracks):
        y = y0 + i * gap
        x_end = SIZE * 0.5 + rng.uniform(-40, 40)
        g.path(
            f"M 24 {r2(y)} H {r2(x_end - bend)} Q {r2(x_end)} {r2(y)} {r2(x_end)} {r2(y + bend)} "
            f"V {r2(SIZE - 24)}",
            stroke=f"url(#{gid})", stroke_width=rng.choice([12, 16, 20]),
            stroke_linecap="round", stroke_linejoin="round",
        )


def make_splitter(g: Glyph, rng: random.Random) -> None:
    branches = rng.choice([2, 2, 4])
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    cx, cy, w = SIZE / 2 + rng.uniform(-30, 30), SIZE * 0.62, rng.choice([14, 18, 22])
    g.path(f"M {r2(cx)} 40 V {r2(cy)}", stroke=f"url(#{gid})", stroke_width=w * 1.8,
           stroke_linecap="round")
    for i in range(branches):
        if branches == 2:
            dx = -rng.uniform(90, 140) if i == 0 else rng.uniform(90, 140)
        else:
            dx = (-1.5 + i) * rng.uniform(70, 95)
        g.path(
            f"M {r2(cx)} {r2(cy)} Q {r2(cx)} {r2(cy + 90)} {r2(cx + dx)} {r2(cy + 150)} "
            f"V {r2(SIZE - 40)}",
            stroke=f"url(#{gid})", stroke_width=w, stroke_linecap="round", stroke_linejoin="round",
        )
    g.el("circle", cx=r2(cx), cy=r2(cy), r=r2(w * 1.4), fill=PALETTE["ink"])


def make_flower(g: Glyph, rng: random.Random) -> None:
    petals = rng.choice([5, 6, 7, 8])
    r_in, r_out = rng.uniform(44, 60), rng.uniform(150, 185)
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    cx = cy = SIZE / 2
    for k in range(petals):
        ang = 2 * math.pi * k / petals + rng.uniform(-0.03, 0.03)
        half = math.pi / petals
        # teardrop: inner arc start -> tip (two symmetric cubics) -> back
        a0, a1 = ang - half * 0.86, ang + half * 0.86
        px, py = cx + r_in * math.cos(a0), cy + r_in * math.sin(a0)
        qx, qy = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        tx, ty = cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)
        spread = rng.uniform(0.52, 0.64)
        tw = r_out * rng.uniform(0.14, 0.19)  # half-width of the rounded tip
        perpx, perpy = -math.sin(ang), math.cos(ang)
        c1x = cx + r_out * spread * math.cos(a0 - half * 0.30)
        c1y = cy + r_out * spread * math.sin(a0 - half * 0.30)
        c2x, c2y = tx - perpx * tw, ty - perpy * tw
        c3x, c3y = tx + perpx * tw, ty + perpy * tw
        c4x = cx + r_out * spread * math.cos(a1 + half * 0.30)
        c4y = cy + r_out * spread * math.sin(a1 + half * 0.30)
        g.path(
            f"M {r2(px)} {r2(py)} C {r2(c1x)} {r2(c1y)} {r2(c2x)} {r2(c2y)} {r2(tx)} {r2(ty)} "
            f"C {r2(c3x)} {r2(c3y)} {r2(c4x)} {r2(c4y)} {r2(qx)} {r2(qy)} Z",
            fill=f"url(#{gid})", opacity=r2(rng.uniform(0.82, 0.95)),
        )
    g.el("circle", cx=r2(cx), cy=r2(cy), r=r2(r_in * 0.55), fill=PALETTE["cream"])


def make_nodes(g: Glyph, rng: random.Random) -> None:
    count = rng.choice([5, 6, 7])
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    pts = []
    for i in range(count):
        ang = 2 * math.pi * i / count + rng.uniform(-0.2, 0.2)
        rad = rng.uniform(120, 190)
        pts.append((SIZE / 2 + rad * math.cos(ang), SIZE / 2 + rad * math.sin(ang)))
    for i in range(count):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % count]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        cx, cy = SIZE / 2, SIZE / 2
        g.path(
            f"M {r2(x1)} {r2(y1)} Q {r2(mx + (cx - mx) * 0.4)} {r2(my + (cy - my) * 0.4)} {r2(x2)} {r2(y2)}",
            stroke=f"url(#{gid})", stroke_width=rng.choice([10, 12, 14]), stroke_linecap="round",
        )
    for i, (x, y) in enumerate(pts):
        g.el("circle", cx=r2(x), cy=r2(y), r=r2(rng.choice([18, 22, 26])),
             fill=PALETTE["cream"], stroke=f"url(#{gid})", stroke_width=8)


def make_branching(g: Glyph, rng: random.Random) -> None:
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    w = rng.choice([20, 24])

    def branch(x: float, y: float, ang: float, length: float, width: float, depth: int) -> None:
        if depth == 0 or length < 24:
            return
        x2 = x + length * math.cos(ang)
        y2 = y + length * math.sin(ang)
        g.path(f"M {r2(x)} {r2(y)} Q {r2(x)} {r2(y2)} {r2(x2)} {r2(y2)}",
               stroke=f"url(#{gid})", stroke_width=r2(width), stroke_linecap="round")
        spread = rng.uniform(0.38, 0.62)
        branch(x2, y2, ang - spread, length * rng.uniform(0.66, 0.80), width * 0.70, depth - 1)
        branch(x2, y2, ang + spread * rng.uniform(0.75, 1.15), length * rng.uniform(0.64, 0.78),
               width * 0.66, depth - 1)

    branch(SIZE / 2 + rng.uniform(-24, 24), SIZE - 28, -math.pi / 2, rng.uniform(200, 230), w * 1.7, 3)


def make_wafer(g: Glyph, rng: random.Random) -> None:
    cols = rng.choice([4, 5])
    cell = SIZE / (cols + 1.6)
    pad = cell * 0.16
    a, b = pick(rng, 2)
    gid = g.linear(rng.uniform(0, 90), [PALETTE[a], PALETTE[b]])
    g.colors += [a, b]
    origin = (SIZE - cols * cell) / 2
    for row in range(cols):
        for col in range(cols):
            if rng.random() < 0.12:
                continue
            x = origin + col * cell + pad
            y = origin + row * cell + pad
            g.el("rect", x=r2(x), y=r2(y), width=r2(cell - 2 * pad), height=r2(cell - 2 * pad),
                 rx=r2(pad * 0.6), stroke=f"url(#{gid})", stroke_width=rng.choice([6, 8]),
                 opacity=r2(rng.uniform(0.55, 1)))
    g.el("circle", cx=r2(SIZE / 2), cy=r2(SIZE / 2), r=r2(cell * 0.22), fill=PALETTE["ink"])


def _catmull(points: list[tuple[float, float]], samples: int = 28) -> list[tuple[float, float]]:
    p = [points[0]] + list(points) + [points[-1]]
    out: list[tuple[float, float]] = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for s in range(samples):
            t = s / samples
            t2, t3 = t * t, t * t * t
            out.append((
                0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
            ))
    out.append(points[-1])
    return out


def make_ribbon(g: Glyph, rng: random.Random) -> None:
    """Filled continuous ribbon: a Catmull-Rom centerline offset into two rails."""
    a, b, c = pick(rng, 3)
    gid = g.linear(rng.uniform(10, 80), [PALETTE[a], PALETTE[b], PALETTE[c]])
    g.colors += [a, b, c]
    base_w = rng.uniform(54, 78)
    ctrl = [
        (18, SIZE * rng.uniform(0.68, 0.78)),
        (SIZE * 0.30, SIZE * rng.uniform(0.30, 0.40)),
        (SIZE * 0.55, SIZE * rng.uniform(0.55, 0.66)),
        (SIZE * 0.78, SIZE * rng.uniform(0.26, 0.36)),
        (SIZE - 18, SIZE * rng.uniform(0.50, 0.62)),
    ]
    pts = _catmull(ctrl, 30)
    top, bot = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(i - 1, 0)]
        x1, y1 = pts[min(i + 1, n - 1)]
        dx, dy = x1 - x0, y1 - y0
        length = math.hypot(dx, dy) or 1
        nx, ny = -dy / length, dx / length
        t = i / (n - 1)
        w = base_w * (0.55 + 0.45 * math.sin(t * math.pi)) * (0.85 + 0.15 * math.sin(t * math.pi * 3))
        top.append((x + nx * w / 2, y + ny * w / 2))
        bot.append((x - nx * w / 2, y - ny * w / 2))
    d = f"M {r2(top[0][0])} {r2(top[0][1])}"
    d += "".join(f" L {r2(x)} {r2(y)}" for x, y in top[1:])
    d += "".join(f" L {r2(x)} {r2(y)}" for x, y in reversed(bot))
    g.path(d + " Z", fill=f"url(#{gid})", opacity=r2(rng.uniform(0.86, 0.96)))


FAMILIES = {
    "infinity-loop": (make_infinity, 3),
    "ring-resonator": (make_rings, 3),
    "waveguide": (make_waveguide, 3),
    "optical-splitter": (make_splitter, 3),
    "radial-flower": (make_flower, 3),
    "connected-nodes": (make_nodes, 3),
    "branching-path": (make_branching, 2),
    "wafer-pattern": (make_wafer, 2),
    "ribbon": (make_ribbon, 2),
}


def build(out: Path, base_seed: int) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"schema": "bancakan-glyphs/1", "size": SIZE, "baseSeed": base_seed,
                "palette": PALETTE, "glyphs": []}
    index_rows = []
    n = 0
    for family, (fn, count) in FAMILIES.items():
        for i in range(count):
            n += 1
            seed = base_seed + n * 101
            rng = random.Random(seed)
            gid = f"{family}-{i + 1:02d}"
            g = Glyph(id=gid, family=family, seed=seed, params={"index": i})
            fn(g, rng)
            g.params.update({
                "strokeWidth": _find(g.body, "stroke-width"),
                "colors": sorted(set(g.colors)),
            })
            svg = g.svg()
            p = out / f"{gid}.svg"
            p.write_text(svg, encoding="utf-8")
            digest = hashlib.sha256(svg.encode()).hexdigest()[:16]
            manifest["glyphs"].append({
                "id": gid, "family": family, "seed": seed, "file": f"assets/svg/{p.name}",
                "sha256_16": digest, "colors": g.params["colors"],
                "params": {"index": i, "strokeWidth": g.params["strokeWidth"]},
                "penpotComponent": None,
            })
            index_rows.append((gid, p.read_text(encoding="utf-8")))
    (out / "index.html").write_text(render_index(index_rows), encoding="utf-8")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def _find(body: list[str], attr: str) -> str | None:
    for b in body:
        if attr + "=" in b:
            return b.split(attr + '="')[1].split('"')[0]
    return None


def render_index(rows: list[tuple[str, str]]) -> str:
    cells = []
    for gid, svg in rows:
        cells.append(
            f'<figure><div class="g">{svg}</div><figcaption>{gid}</figcaption></figure>'
        )
    return (
        "<!doctype html><meta charset='utf-8'><title>Bancakan glyphs</title>"
        "<style>body{background:#FDF5EB;font:13px/1.4 Inter,system-ui;margin:24px;color:#000}"
        "main{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}"
        ".g{background:#fff;border-radius:16px;aspect-ratio:1}svg{width:100%;height:100%}"
        "figcaption{font-size:11px;margin-top:6px;opacity:.65}</style>"
        f"<h1>Bancakan 2026 — procedural glyphs ({len(rows)})</h1><main>{''.join(cells)}</main>"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="assets/svg")
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    m = build(Path(a.out), a.seed)
    print(json.dumps({"ok": True, "count": len(m["glyphs"]), "out": a.out,
                      "families": {f: c for f, (_, c) in FAMILIES.items()}}, indent=2))


if __name__ == "__main__":
    main()
