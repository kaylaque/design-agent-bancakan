#!/usr/bin/env python3
"""Blender (bpy) hero-ribbon generator — Bancakan 2026 Living Circuits.

Run (Blender 4.x, background):
    blender -b -P scripts/gen/blender_ribbons.py -- --out assets/renders --count 12 --seed 2026

Deterministic: every ribbon derives from a seeded spec; specs are written next to the renders so a
ribbon can be regenerated or rebuilt as a vector approximation. No AI image generation.

Produces per ribbon:
  assets/renders/ribbon-NN.png          transparent render 1600x1600
  assets/renders/ribbon-NN.spec.json    geometry + material parameters
  assets/renders/ribbons.blend          saved scene (last ribbon)

Fallback when Blender is absent: use the Phase-2 SVG `ribbon` family; they are 2D approximations of
the same specs (`ribbon-01/02.svg`), which keeps layouts unblocked until renders exist.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

PALETTE = {  # mirrors brand/tokens.json
    "brand-yellow": (0.945, 0.949, 0.020),
    "brand-lime": (0.792, 0.976, 0.090),
    "brand-green": (0.376, 0.894, 0.329),
    "brand-teal": (0.008, 0.733, 0.631),
    "brand-cyan": (0.004, 0.725, 0.733),
    "brand-sky": (0.004, 0.671, 0.851),
    "brand-blue": (0.004, 0.580, 0.796),
}


def build_ribbon(spec: dict, out_dir: Path, index: int) -> str:
    import bpy  # only importable inside Blender

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    # --- curve: Catmull-Rom through seeded control points
    curve = bpy.data.curves.new(f"ribbon-{index:02d}", "CURVE")
    curve.dimensions = "3D"
    spline = curve.splines.new("NURBS")
    pts = spec["controlPoints"]
    spline.points.add(len(pts) - 1)
    for i, (x, y, z) in enumerate(pts):
        spline.points[i].co = (x, y, z, 1.0)
    spline.use_endpoint_u = True
    spline.order_u = 4
    obj = bpy.data.objects.new(f"ribbon-{index:02d}", curve)
    scene.collection.objects.link(obj)

    # --- geometry: flattened tube with twist
    bevel = bpy.data.curves.new(f"bevel-{index:02d}", "CURVE")
    bevel.dimensions = "3D"
    bs = bevel.splines.new("NURBS")
    segs = spec["crossSectionSides"]
    bs.points.add(segs)
    for i in range(segs):
        ang = 2 * math.pi * i / segs
        bs.points[i].co = (spec["width"] * math.cos(ang) * spec["flatten"],
                           spec["width"] * math.sin(ang), 0.0, 1.0)
    bs.use_endpoint_u = True
    bs.order_u = 4
    curve.bevel_object = bpy.data.objects.new(f"bevel-{index:02d}", bevel)
    curve.bevel_depth = 1.0
    curve.tilt_interpolation = "EASE_IN_OUT"
    curve.fill_mode = "FULL"

    # twist along the ribbon from the spec
    mod = obj.modifiers.new("twist", "SIMPLE_DEFORM")
    mod.deform_method = "TWIST"
    mod.angle = spec["twist"]
    mod.deform_axis = "Z"

    # --- material: iridescent gradient along the curve + transmission
    mat = bpy.data.materials.new(f"ribbon-{index:02d}")
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Transmission Weight"].default_value = spec["transmission"]
    shader.inputs["Roughness"].default_value = spec["roughness"]
    shader.inputs["IOR"].default_value = 1.45
    ramp = nodes.new("ShaderNodeValToRGB")
    stops = spec["gradientStops"]
    ramp.color_ramp.interpolation = "B_SPLINE"
    for i, hexcolor in enumerate(stops):
        pos = i / (len(stops) - 1)
        if i == 0:
            e = ramp.color_ramp.elements[0]
            e.position = pos
        else:
            e = ramp.color_ramp.elements.new(pos)
        e.color = (*_hex_to_rgb(hexcolor), 1.0)
    coord = nodes.new("ShaderNodeTexCoord")
    objsh = nodes.new("ShaderNodeTexCoord")
    sep = nodes.new("ShaderNodeSeparateXYZ")
    Map = nodes.new("ShaderNodeMapping")
    links.new(coord.outputs["Object"], sep.inputs["Vector"])
    links.new(sep.outputs["X"], Map.inputs["Vector"])  # placeholder wiring; refined per axis
    links.new(Map.outputs["Vector"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], shader.inputs["Base Color"])
    links.new(shader.outputs["BSDF"], out.inputs["Surface"])
    obj.data.materials.append(mat)

    # --- lights: soft studio (3-point, large area lights)
    for name, loc, size in (("key", (4, -4, 6), 6), ("fill", (-6, -2, 3), 8), ("rim", (0, 6, 4), 5)):
        light = bpy.data.lights.new(name, "AREA")
        light.energy = spec["lightEnergy"] * (1.0 if name == "key" else 0.5)
        light.size = size
        lo = bpy.data.objects.new(name, light)
        lo.location = loc
        scene.collection.objects.link(lo)

    # --- render settings: transparent, 1600x1600
    scene.render.engine = "CYCLES"
    scene.cycles.samples = spec["samples"]
    scene.cycles.use_denoising = True
    scene.render.resolution_x = scene.render.resolution_y = 1600
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = str(out_dir / f"ribbon-{index:02d}.png")
    bpy.ops.render.render(write_still=True)

    blend_path = out_dir / "ribbons.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), relative_remap=True)
    return str(scene.render.filepath)


def _hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]


def make_spec(rng: random.Random) -> dict:
    stops = rng.sample(list(PALETTE), 4)
    return {
        "controlPoints": [
            [rng.uniform(-6, -4), rng.uniform(-2.5, 2.5), rng.uniform(-1.2, 1.2)],
            [rng.uniform(-3, -1), rng.uniform(-3, 3), rng.uniform(-1.0, 1.0)],
            [rng.uniform(-0.5, 0.5), rng.uniform(-3, 3), rng.uniform(-0.6, 0.6)],
            [rng.uniform(1, 3), rng.uniform(-3, 3), rng.uniform(-1.0, 1.0)],
            [rng.uniform(4, 6), rng.uniform(-2.5, 2.5), rng.uniform(-1.2, 1.2)],
        ],
        "width": rng.uniform(0.22, 0.34),
        "flatten": rng.uniform(0.45, 0.7),
        "twist": rng.uniform(-1.2, 1.2),
        "crossSectionSides": rng.choice([12, 16]),
        "gradientStops": stops,
        "transmission": rng.uniform(0.55, 0.8),
        "roughness": rng.uniform(0.08, 0.16),
        "lightEnergy": rng.uniform(600, 900),
        "samples": 128,
        "seed": None,
    }


def main() -> None:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(argv)
    ap.add_argument("--out", default="assets/renders")
    ap.add_argument("--count", type=int, default=12)
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args(argv)

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    specs = []
    for i in range(args.count):
        rng = random.Random(args.seed + i * 977)
        spec = make_spec(rng)
        spec["seed"] = args.seed + i * 977
        try:
            path = build_ribbon(spec, out_dir, i + 1)
            status = "rendered"
        except ImportError:
            print("blender bpy unavailable - run inside Blender: "
                  "blender -b -P scripts/gen/blender_ribbons.py -- --out assets/renders")
            status = "not-run"
            path = None
        (out_dir / f"ribbon-{i + 1:02d}.spec.json").write_text(json.dumps(spec, indent=2) + "\n")
        specs.append({"assetId": f"ribbon-hero-{i + 1:02d}", "status": status, "render": path})
    print(json.dumps({"ok": True, "ribbons": specs}, indent=2))


if __name__ == "__main__":
    main()  # type: ignore[unreachable]
