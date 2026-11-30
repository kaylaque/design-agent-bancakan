#!/usr/bin/env python3
"""Namespace SVG definition ids by filename before Penpot imports."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = ROOT / "assets/svg"
manifest_path = SVG_DIR / "manifest.json"
manifest = json.loads(manifest_path.read_text())
for entry in manifest["glyphs"]:
    path = ROOT / entry["file"]
    source = path.read_text()
    old_slug = re.sub(r"[^A-Za-z0-9_-]", "_", entry["id"])
    slug = old_slug.replace("-", "_")
    ids = re.findall(r'\bid="([^"]+)"', source)
    for old in ids:
        suffix = old
        for separator in ("__", "_"):
            if old.startswith(old_slug + separator):
                suffix = old[len(old_slug + separator):]
                break
        new = f"{slug}_{suffix}"
        source = source.replace(f'id="{old}"', f'id="{new}"')
        source = source.replace(f'url(#{old})', f'url(#{new})')
    def normalize_gradient(match):
        block = match.group(0)
        stop_count = len(re.findall(r"<stop\b", block))
        index = 0
        def offset(_match):
            nonlocal index
            value = f'{index * 100 / (stop_count - 1):g}%'
            index += 1
            return value
        return re.sub(r'(<stop\b[^>]*\boffset=")[^"]+("[^>]*>)', lambda m: m.group(1) + offset(m) + m.group(2), block)
    source = re.sub(r"<linearGradient\b[^>]*>.*?</linearGradient>", normalize_gradient, source, flags=re.S)
    path.write_text(source)
    entry["sha256_16"] = hashlib.sha256(source.encode()).hexdigest()[:16]
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
print(f"namespaced {len(manifest['glyphs'])} SVG assets")
