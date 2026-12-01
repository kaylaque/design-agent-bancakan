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

def test_open_loop_crosses_with_depth_and_open_ends():
    points, closed, widths = mod.master_paths('open-loop-r02')[0]
    assert not closed and points[0][0] < -2 and points[-1][0] > 2
    assert max(p[1] for p in points) - min(p[1] for p in points) > 1.5
    assert max(widths) > min(widths)
    upper, lower = points[80:160], points[240:320]
    distance, over, under = min((math.hypot(a[0]-b[0], a[1]-b[1]), a, b) for a in upper for b in lower)
    assert distance < 0.05 and abs(over[2]-under[2]) > 1.5


def test_bloom_ribbon_g05_uses_broad_loop_geometry():
    paths = mod.master_paths('bloom-ribbon-g05')
    assert len(paths) == 9
    assert all(closed and width >= 0.45 for _, closed, width in paths)

def test_bloom_ribbon_uses_known_camera():
    assert mod.master_camera('bloom-ribbon-g05') == (0.0, 0.0, 12.0)

def test_open_loop_width_remains_visible_from_above():
    points, _, widths = mod.master_paths('open-loop-r02')[0]
    vertices, _, _ = mod.sweep_mesh(points, widths, 0.18, sides=12, face_up=True)
    # Opposite profile vertices span the ribbon width at every centerline station.
    for row in range(4, 4 + len(points)):
        a, b = vertices[row * 12], vertices[row * 12 + 6]
        assert math.hypot(a[0] - b[0], a[1] - b[1]) > 0.45


def test_open_loop_preview_uses_oblique_camera_for_crossing_review():
    assert mod.master_camera('open-loop-r02') == (0.0, -7.0, 10.0)

def test_smooth_open_loop_preserves_crossing_and_has_constant_width():
    points, closed, width = mod.master_paths('open-loop-r02-smooth')[0]
    assert not closed and points[0][0] < -2 and points[-1][0] > 2
    assert isinstance(width, float) and width >= 0.6
    assert max(p[2] for p in points) - min(p[2] for p in points) > 1.0
    assert mod.master_camera('open-loop-r02-smooth') == mod.master_camera('open-loop-r02')

def test_poster_waveguide_is_broad_and_open():
    points, closed, width = mod.master_paths('poster-waveguide')[0]
    assert not closed
    assert points[0][0] < -3 and points[-1][0] > 3
    assert min(width) >= 0.9

def test_wavy_poster_waveguide_changes_direction_smoothly():
    points, closed, width = mod.master_paths('poster-waveguide-wavy')[0]
    assert not closed and min(width) >= 0.9
    assert max(p[1] for p in points) > 0.7
    assert min(p[1] for p in points) < -0.7
    assert all(a[0] < b[0] for a, b in zip(points, points[1:]))

def test_story_loops_have_open_broad_crossing_with_clearance_and_uv():
    paths = mod.master_paths('story-intertwined-loops')
    assert len(paths) == 2
    for points, closed, width in paths:
        assert not closed and math.dist(points[0], points[-1]) > 1
        assert min(width) >= 0.6
        assert min(math.hypot(p[0], p[1]) for p in points) > 1.25, 'central composition opening is too cramped'
        verts, faces, uvs = mod.sweep_mesh(points, width, [v / 6 for v in width],
                                          sides=24, twist=0.15, face_up=True)
        assert all(mod.norm(mod.cross(mod.sub(verts[f[1]], verts[f[0]]),
                                      mod.sub(verts[f[2]], verts[f[0]]))) > 1e-10
                   for f in faces)
        assert max(u for face in uvs for u, _ in face) == 1.0
        assert min(u for face in uvs for u, _ in face) == 0.0
        row = len(points) // 2 + 4
        assert math.hypot(verts[row * 24][0] - verts[row * 24 + 12][0],
                          verts[row * 24][1] - verts[row * 24 + 12][1]) > 0.45
    a, b = paths[0][0], paths[1][0]
    near = [(p, q) for p in a for q in b if math.hypot(p[0]-q[0], p[1]-q[1]) < 0.06]
    assert near, 'projected paths must cross'
    assert all(abs(p[2]-q[2]) > (max(paths[0][2]) + max(paths[1][2])) / 12 + 0.05
               for p, q in near), 'crossing clearance is insufficient'


def test_story_secondary_families_are_available_for_lighting():
    for name in ('story-network-branch', 'story-bloom', 'story-resonator'):
        assert mod.master_paths(name)
        assert mod.master_spec(name)
        assert name in mod.LOOKDEV_MATERIALS
    assert len(mod.master_paths('story-network-branch')) == 3


def test_story_loops_spec_records_reproducible_geometry():
    spec = mod.master_spec('story-intertwined-loops')
    assert len(spec['paths']) == 2
    for path in spec['paths']:
        assert path['bezierSegments'] and path['widthProfile']
        assert path['thicknessProfile'] and path['twistProfile']
    assert spec['crossingDepths']

def test_alternate_flow_is_separate_open_and_has_crossing_clearance():
    paths = mod.master_paths('story-alternate-flow')
    assert len(paths) == 2
    for points, closed, widths in paths:
        assert not closed and math.dist(points[0], points[-1]) > 2
        assert min(widths) >= 0.6
    a, b = paths[0][0], paths[1][0]
    crossings = [(p, q) for p in a for q in b if math.hypot(p[0]-q[0], p[1]-q[1]) < 0.05]
    assert crossings and all(abs(p[2]-q[2]) > 0.3 for p, q in crossings)
    assert mod.master_spec('story-alternate-flow')['layerPasses'] == ['background', 'foreground']

def test_independent_revised_flow_silhouettes():
    for name in ('story-open-flow', 'story-flow-connector'):
        paths = mod.master_paths(name)
        assert len(paths) == 1
        points, closed, widths = paths[0]
        assert not closed and math.dist(points[0], points[-1]) > 2
        assert min(widths) >= 0.7
        assert max(p[0] for p in points) - min(p[0] for p in points) > 5
        assert mod.master_spec(name)['paths'][0]['bezierSegments']
    points = mod.master_paths('story-open-flow')[0][0]
    assert max(p[1] for p in points) - min(p[1] for p in points) > 3

def test_single_knot_has_one_open_ribbon_and_depth_separated_crossing():
    paths = mod.master_paths('story-single-knot')
    assert len(paths) == 1
    points, closed, widths = paths[0]
    assert not closed and points[0][0] < -3 and points[-1][0] > 3
    assert min(widths) >= 0.7
    crossings = [(a, b) for i, a in enumerate(points) for j, b in enumerate(points)
                 if j > i+40 and math.hypot(a[0]-b[0], a[1]-b[1]) < 0.06]
    assert crossings and all(abs(a[2]-b[2]) > max(widths)/6 + 0.05 for a, b in crossings)
    assert mod.master_spec('story-single-knot')['paths'][0]['bezierSegments']







if __name__ == "__main__":
    test_resampling_is_uniform_and_preserves_endpoints()
    test_rotation_minimizing_frames_are_orthonormal()
    test_closed_sweep_wraps_uv_and_has_no_degenerate_faces()
    test_open_sweep_has_rounded_closed_ends()
    test_master_families_have_distinct_semantics()
    test_open_loop_crosses_with_depth_and_open_ends()
    test_open_loop_width_remains_visible_from_above()
    test_open_loop_preview_uses_oblique_camera_for_crossing_review()
    test_smooth_open_loop_preserves_crossing_and_has_constant_width()
    test_poster_waveguide_is_broad_and_open()
    test_wavy_poster_waveguide_changes_direction_smoothly()
    test_story_loops_have_open_broad_crossing_with_clearance_and_uv()
    test_story_secondary_families_are_available_for_lighting()
    test_story_loops_spec_records_reproducible_geometry()
    test_alternate_flow_is_separate_open_and_has_crossing_clearance()
    test_independent_revised_flow_silhouettes()
    test_single_knot_has_one_open_ribbon_and_depth_separated_crossing()
    print("PASS: arc length, RMF, caps, UV seam, six masters, and open-loop framing")

