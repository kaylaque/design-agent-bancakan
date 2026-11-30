#!/usr/bin/env python3
"""One-render integration smoke test for the Blender ribbon generator.

Run: python3 scripts/verify/test_blender_ribbons.py
Override binary with BLENDER_BIN=/path/to/Blender.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BLENDER = os.environ.get("BLENDER_BIN", "/Applications/Blender.app/Contents/MacOS/Blender")
SCRIPT = ROOT / "scripts/gen/blender_ribbons.py"


def main() -> None:
    assert Path(BLENDER).is_file(), f"Blender binary not found: {BLENDER}"
    with tempfile.TemporaryDirectory(prefix="bancakan-ribbon-") as tmp:
        result = subprocess.run(
            [BLENDER, "-b", "-P", str(SCRIPT), "--", "--out", tmp, "--asset", "resonator",
             "--revision", "smoke01", "--resolution", "64"],
            cwd=ROOT, capture_output=True, text=True, timeout=900,
        )
        assert result.returncode == 0, f"Blender failed\nstdout:\n{result.stdout[-4000:]}\nstderr:\n{result.stderr[-4000:]}"
        png = Path(tmp) / "resonator-smoke01-gray.png"
        spec = Path(tmp) / "resonator-smoke01.spec.json"
        blend = Path(tmp) / "resonator-smoke01.blend"
        assert png.is_file() and png.stat().st_size > 1024, "render missing or empty"
        assert png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "render is not a PNG"
        assert spec.is_file(), "geometry spec missing"
        data = json.loads(spec.read_text())
        assert data["assetId"] == "resonator"
        assert data["revision"] == "smoke01" and data["stage"] == "gray"
        assert data["rotationMinimizingFrames"] and data["closedLoopFrameCorrection"]
        assert blend.is_file() and blend.stat().st_size > 1024, "source scene missing or empty"
        material_result = subprocess.run(
            [BLENDER, "-b", "-P", str(SCRIPT), "--", "--out", tmp, "--source-dir",
             str(ROOT / "assets/3d/candidates"), "--stage", "materials", "--asset", "resonator",
             "--revision", "rev03", "--resolution", "64"],
            cwd=ROOT, capture_output=True, text=True, timeout=900,
        )
        assert material_result.returncode == 0, (
            f"material comparison failed\nstdout:\n{material_result.stdout[-4000:]}\n"
            f"stderr:\n{material_result.stderr[-4000:]}"
        )
        material_names = [
            "satin-optical-acrylic", "translucent-silicone", "dichroic-glass",
        ]
        for material_name in material_names:
            image = Path(tmp) / f"resonator-rev03-material-mat01-{material_name}.png"
            assert image.is_file() and image.stat().st_size > 1000, f"missing material preview: {image.name}"
            assert image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), f"invalid PNG: {image.name}"
        material_spec = Path(tmp) / "resonator-rev03-materials-mat01.spec.json"
        assert material_spec.is_file(), "material comparison specification missing"
        comparison = json.loads(material_spec.read_text())
        assert comparison["materialSet"] == "mat01"
        variants = {entry["preset"]: entry for entry in comparison["variants"]}
        assert set(variants) == set(material_names)
        assert all(entry["uvRamp"] == "Bancakan moodboard primitive palette" for entry in variants.values())
        assert all(entry["uvLayer"] == "RibbonUV" for entry in variants.values())
        assert variants["translucent-silicone"]["settings"]["roughness"] > variants["satin-optical-acrylic"]["settings"]["roughness"]
        lookdev_result = subprocess.run(
            [BLENDER, "-b", "-P", str(SCRIPT), "--", "--out", tmp, "--source-dir",
             str(ROOT / "assets/3d/candidates"), "--stage", "lighting", "--asset", "resonator",
             "--revision", "rev03", "--resolution", "64", "--lookdev-set", "look01"],
            cwd=ROOT, capture_output=True, text=True, timeout=900,
        )
        assert lookdev_result.returncode == 0, (
            f"lighting/camera comparison failed\nstdout:\n{lookdev_result.stdout[-4000:]}\n"
            f"stderr:\n{lookdev_result.stderr[-4000:]}"
        )
        setups = ["top-balanced", "oblique-balanced", "top-softbox", "oblique-softbox"]
        for setup in setups:
            image = Path(tmp) / f"resonator-rev03-lookdev-look01-satin-optical-acrylic-{setup}.png"
            assert image.is_file() and image.stat().st_size > 1000, f"missing lookdev preview: {image.name}"
        lookdev_spec = Path(tmp) / "resonator-rev03-lookdev-look01.spec.json"
        assert lookdev_spec.is_file(), "lighting/camera spec missing"
        lookdev = json.loads(lookdev_spec.read_text())
        assert lookdev["materialPreset"] == "satin-optical-acrylic"
        assert {entry["setup"] for entry in lookdev["renders"]} == set(setups)
        print("PASS: 4 lighting/camera comparisons on approved geometry")
        print("PASS: satin, silicone, and dichroic comparisons on approved geometry")


if __name__ == "__main__":
    main()
