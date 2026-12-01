#!/usr/bin/env python3
"""Regression checks for import-safe, palette-validated SVG gradients."""
import importlib.util
from pathlib import Path
import sys
import re

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("svg_glyphs", ROOT / "scripts/gen/svg_glyphs.py")
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_gradient_ids_are_glyph_namespaced():
    glyph = mod.Glyph("ring-resonator-01", "ring-resonator", 1, {})
    gid = glyph.linear(30, ["#009D67", "#F36B55"])
    assert gid.startswith("ring_resonator_01_")
    assert f'id="{gid}"' in glyph.defs[0]


def test_stops_span_full_gradient():
    glyph = mod.Glyph("two-stop", "test", 1, {})
    glyph.linear(0, ["#009D67", "#F36B55"])
    offsets = re.findall(r'<stop offset="([^"]+)"', glyph.defs[0])
    assert offsets == ["0%", "100%"]


def test_stop_colors_must_be_in_brand_palette():
    glyph = mod.Glyph("bad-color", "test", 1, {})
    try:
        glyph.linear(0, ["#009D67", "#123456"])
    except ValueError:
        return
    raise AssertionError("off-palette gradient color was accepted")

def test_regeneration_preserves_committed_glyphs(tmp_path):
    manifest = mod.build(tmp_path, 2026)
    for glyph in manifest["glyphs"]:
        assert (tmp_path / f'{glyph["id"]}.svg').read_bytes() == (ROOT / glyph["file"]).read_bytes()



if __name__ == "__main__":
    test_gradient_ids_are_glyph_namespaced()
    test_stops_span_full_gradient()
    test_stop_colors_must_be_in_brand_palette()
    print("PASS: gradient namespace, endpoint placement, and palette validation")
