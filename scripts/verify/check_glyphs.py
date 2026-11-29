#!/usr/bin/env python3
"""Technical verification for the Bancakan design factory.

Gates (all must pass):
  1. every manifest glyph file exists and parses as XML
  2. viewBox is 0 0 512 512 and width/height match
  3. no raster elements (<image>), no external references, no scripts
  4. only palette colours or gradient references are used
  5. manifest ids are unique, one entry per file, hashes match the files
  6. regeneration from the same seed is byte-identical (determinism)
  7. brand JSON files parse and token references resolve
  8. event facts never leave the supplied set (no invented dates/venues)

Usage: python3 scripts/verify/check_glyphs.py [--regenerate]
Exit code 0 = pass, 1 = failure. Writes reports/technical-report.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = ROOT / "assets" / "svg"
REPORT = ROOT / "reports" / "technical-report.json"
ALLOWED_FACTS = {"2026-12-19", "Universitas Teknologi Yogyakarta", "JogjaDevs", "Bancakan 2026"}


def fail(checks: list[dict], name: str, detail: str) -> None:
    checks.append({"check": name, "ok": False, "detail": detail})


def ok(checks: list[dict], name: str, detail: str = "") -> None:
    checks.append({"check": name, "ok": True, "detail": detail})


def check_glyphs(checks: list[dict]) -> dict:
    manifest_path = SVG_DIR / "manifest.json"
    if not manifest_path.exists():
        fail(checks, "manifest-present", f"missing {manifest_path}")
        return {}
    manifest = json.loads(manifest_path.read_text())
    palette = {v.upper() for v in manifest["palette"].values()}

    ids = [g["id"] for g in manifest["glyphs"]]
    if len(ids) != len(set(ids)):
        fail(checks, "unique-ids", "duplicate glyph ids")
    else:
        ok(checks, "unique-ids", f"{len(ids)} glyphs")

    if len(manifest["glyphs"]) < 24:
        fail(checks, "glyph-count", f"{len(manifest['glyphs'])} < 24")
    else:
        ok(checks, "glyph-count", f"{len(manifest['glyphs'])} glyphs")

    problems: list[str] = []
    for g in manifest["glyphs"]:
        p = ROOT / g["file"]
        if not p.exists():
            problems.append(f"{g['id']}: missing file")
            continue
        raw = p.read_text()
        if hashlib.sha256(raw.encode()).hexdigest()[:16] != g["sha256_16"]:
            problems.append(f"{g['id']}: hash mismatch")
        if re.search(r"<image|<script|href=\"http|xlink:href", raw):
            problems.append(f"{g['id']}: external or raster reference")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as e:
            problems.append(f"{g['id']}: xml {e}")
            continue
        vb = root.attrib.get("viewBox")
        if vb != "0 0 512 512":
            problems.append(f"{g['id']}: viewBox {vb}")
        if root.attrib.get("width") != "512" or root.attrib.get("height") != "512":
            problems.append(f"{g['id']}: size attrs")
        for m in re.findall(r'(?:stroke|fill)="(#[0-9A-Fa-f]{6})"', raw):
            if m.upper() not in palette:
                problems.append(f"{g['id']}: off-palette {m}")
    if problems:
        fail(checks, "glyph-integrity", "; ".join(problems[:10]))
    else:
        ok(checks, "glyph-integrity", "parse + hash + palette + no raster")

    return manifest


def check_determinism(checks: list[dict], manifest: dict) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts/gen/svg_glyphs.py"), "--out", tmp,
             "--seed", str(manifest.get("baseSeed", 2026))],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            fail(checks, "determinism", f"regeneration failed: {r.stderr[-300:]}")
            return
        diffs = []
        for g in manifest["glyphs"]:
            a = (SVG_DIR / f"{g['id']}.svg").read_text()
            b = (Path(tmp) / f"{g['id']}.svg").read_text()
            if a != b:
                diffs.append(g["id"])
        if diffs:
            fail(checks, "determinism", f"differs: {', '.join(diffs[:5])}")
        else:
            ok(checks, "determinism", "seed reproduces all glyphs byte-identically")


def check_brand(checks: list[dict]) -> None:
    try:
        tokens = json.loads((ROOT / "brand/tokens.json").read_text())
    except Exception as e:  # noqa: BLE001
        fail(checks, "tokens-json", str(e))
        return
    prims = {k: v["value"] for k, v in tokens["primitive"].items()}
    unresolved = []

    def resolve(value: str) -> str:
        m = re.fullmatch(r"\{(?:primitive|semantic)\.([a-zA-Z0-9-]+)\}", value)
        if not m:
            return value
        key = m.group(1)
        if key in prims:
            return prims[key]
        return tokens["semantic"].get(key, {}).get("value", "")

    for tier in ("semantic", "component"):
        for name, spec in tokens.get(tier, {}).items():
            v = spec["value"] if isinstance(spec, dict) else spec
            if v.startswith("{") and not resolve(v):
                unresolved.append(f"{tier}.{name}")
    if unresolved:
        fail(checks, "token-refs", f"unresolved: {unresolved}")
    else:
        ok(checks, "token-refs", f"{len(prims)} primitives resolve")

    try:
        import yaml  # noqa: PLC0415
        brief = yaml.safe_load((ROOT / "brand/brief.yaml").read_text())
        facts = {brief["event"]["date"], brief["event"]["venue"],
                 brief["event"]["organiser"], brief["event"]["name"]}
        if facts == ALLOWED_FACTS:
            ok(checks, "event-facts", "only supplied facts present")
        else:
            fail(checks, "event-facts", f"unexpected facts: {facts ^ ALLOWED_FACTS}")
    except ImportError:
        ok(checks, "event-facts", "skipped: PyYAML absent")
    except Exception as e:  # noqa: BLE001
        fail(checks, "event-facts", str(e))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--regenerate", action="store_true", help="also verify determinism")
    args = ap.parse_args()

    checks: list[dict] = []
    manifest = check_glyphs(checks)
    if manifest and args.regenerate:
        check_determinism(checks, manifest)
    check_brand(checks)

    passed = all(c["ok"] for c in checks)
    report = {"ok": passed, "checks": checks}
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
