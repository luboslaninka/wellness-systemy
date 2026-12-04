#!/usr/bin/env python3
"""Generate WebP versions of photos in assets/images (requires Pillow).

For every JPG/PNG photo larger than SKIP_BYTES it writes:
  name.webp      – same size as the original
  name-800.webp  – 800 px wide version for phones (only if the original is wider than 1000 px)
and records the sizes in scripts/image-variants.json, which scripts/build.py reads
to wrap <img> tags in <picture> with WebP sources. The original JPG/PNG stays as the
fallback for old browsers.

Run after adding or replacing photos:  python3 scripts/optimize_images.py
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / 'assets/images'
MANIFEST = ROOT / 'scripts/image-variants.json'
SKIP_BYTES = 25_000      # logos and tiny icons are not worth it
MOBILE_WIDTH = 800
QUALITY = 80


def main():
    manifest = {}
    for path in sorted(IMAGES.rglob('*')):
        if path.suffix.lower() not in ('.jpg', '.jpeg', '.png') or path.stat().st_size < SKIP_BYTES:
            continue
        rel = path.relative_to(ROOT).as_posix()
        image = Image.open(path)
        image = image.convert('RGBA' if image.mode in ('RGBA', 'LA', 'P') and path.suffix.lower() == '.png' else 'RGB')
        width, height = image.size
        webp = path.with_suffix('.webp')
        image.save(webp, 'WEBP', quality=QUALITY, method=6)
        entry = {'w': width, 'h': height}
        if width > 1000:
            small = image.resize((MOBILE_WIDTH, round(height * MOBILE_WIDTH / width)), Image.LANCZOS)
            small.save(path.with_name(path.stem + f'-{MOBILE_WIDTH}.webp'), 'WEBP', quality=QUALITY, method=6)
            entry['m'] = MOBILE_WIDTH
        manifest[rel] = entry
    MANIFEST.write_text(json.dumps(manifest, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    print(f'WebP variants for {len(manifest)} images -> {MANIFEST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
