"""Build 32x32 SVG wrapper for BaseScan — references PNG on GitHub raw (HTTPS).

Chromium/Edge often fail to paint data: URIs inside <svg><image> when you open the
.svg URL in the tab. An external https://raw.githubusercontent.com/.../file.png
reference usually displays correctly. BaseScan typically follows the <image> href.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "ghost-token-logo-32x32.svg"

# Must match the file committed on main (same repo).
PNG_RAW_URL = (
    "https://raw.githubusercontent.com/RT01010011/Ghost-token/main/"
    "assets/ghost-token-logo-64x64.png"
)


def main() -> None:
    png = ROOT / "assets" / "ghost-token-logo-64x64.png"
    if not png.is_file():
        print("Missing:", png, file=sys.stderr)
        sys.exit(1)

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="32" height="32" viewBox="0 0 32 32" role="img" aria-label="GHOST token logo">
  <image width="32" height="32" preserveAspectRatio="xMidYMid meet" href="{PNG_RAW_URL}" xlink:href="{PNG_RAW_URL}"/>
</svg>
'''
    OUT.write_text(svg, encoding="utf-8")
    print("Wrote", OUT, OUT.stat().st_size, "bytes (external PNG:", PNG_RAW_URL, ")")


if __name__ == "__main__":
    main()
