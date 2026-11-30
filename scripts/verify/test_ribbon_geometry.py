#!/usr/bin/env python3
"""Pure-Python regression tests for Blender-independent ribbon geometry math."""
import importlib.util
from pathlib import Path
import sys
import math

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("ribbon_engine", ROOT / "scripts/gen/blender_ribbons.py")
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_resampling_is_uniform_and_preserves_endpoints():
    pts = [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (9.0, 0.0, 0.0)]
    sampled = mod.resample_by_arc_length(pts, 6)
    assert len(sampled) == 6
    assert sampled[0] == pts[0] and sampled[-1] == pts[-1]
    ds = [math.dist(sampled[i], sampled[i+1]) for i in range(5)]
    assert max(ds) - min(ds) < 1e-6


def test_rotation_minimizing_frames_are_orthonormal():
    pts = [(float(i), math.sin(i * 0.2), math.cos(i * 0.2)) for i in range(12)]
    frames = mod.rotation_minimizing_frames(pts)
    assert len(frames) == len(pts)
    for tangent, normal, binormal in frames:
        assert abs(math.sqrt(sum(v*v for v in tangent)) - 1) < 1e-6
        assert abs(sum(a*b for a,b in zip(tangent, normal))) < 1e-6
        assert abs(sum(a*b for a,b in zip(tangent, binormal))) < 1e-6
        assert abs(sum(a*b for a,b in zip(normal, binormal))) < 1e-6


def test_closed_sweep_wraps_uv_and_has_no_degenerate_faces():
    pts = [(math.cos(2 * math.pi * i / 64), math.sin(2 * math.pi * i / 64), 0.0) for i in range(64)]
    vertices, faces, uvs = mod.sweep_mesh(pts, width=0.4, thickness=0.12, sides=12, closed=True)
    assert len(faces) == len(pts) * 12
    assert len(faces) == len(uvs)
    seam_uv = [uv for face in uvs[-12:] for uv in face]
    assert max(uv[0] for uv in seam_uv) == 1.0
    assert min(uv[0] for uv in seam_uv) < 1.0
    assert all(mod.norm(mod.cross(mod.sub(vertices[f[1]], vertices[f[0]]), mod.sub(vertices[f[3]], vertices[f[0]]))) > 1e-8 for f in faces)


def test_open_sweep_has_rounded_closed_ends():
    pts = [(0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, 2.0)]
    vertices, faces, uvs = mod.sweep_mesh(pts, width=0.4, thickness=0.12, sides=12)
    assert len(faces) == 10 * 12 + 2
    assert sorted(len(face) for face in faces).count(12) == 2
    assert len(faces) == len(uvs)
    assert min(p[2] for p in vertices) < 0.0
    assert max(p[2] for p in vertices) > 2.0


def test_master_families_have_distinct_semantics():
    infinity = mod.master_paths('infinity-twist')[0][0]
    assert max(p[2] for p in infinity) > 0.25
    assert min(p[2] for p in infinity) < -0.25
    assert len(mod.master_paths('photonic-bloom')) == 9
    coupled = mod.master_paths('coupled-rings')
    assert len(coupled) == 2
    assert all(closed for _, closed, _ in coupled)
    assert len(mod.master_paths('splitter')) == 3


if __name__ == "__main__":
    test_resampling_is_uniform_and_preserves_endpoints()
    test_rotation_minimizing_frames_are_orthonormal()
    test_closed_sweep_wraps_uv_and_has_no_degenerate_faces()
    test_open_sweep_has_rounded_closed_ends()
    test_master_families_have_distinct_semantics()
    print("PASS: arc length, RMF, caps, closed seam, and master geometry")

