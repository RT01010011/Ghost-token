"""Build 32x32 SVG wrapping PNG (raster-in-SVG) for BaseScan token logo field."""
import base64
import io
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "ghost-token-logo-64x64.png"
OUT = ROOT / "assets" / "ghost-token-logo-32x32.svg"


def main() -> None:
    if not SRC.is_file():
        print("Missing:", SRC, file=sys.stderr)
        sys.exit(1)
    img = Image.open(SRC).convert("RGBA")
    img = img.resize((32, 32), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.standard_b64encode(buf.getvalue()).decode("ascii")
    data_uri = f"data:image/png;base64,{b64}"
    # Use both href (SVG2) and xlink:href — some Chromium builds only paint <image> with href.
    # foreignObject is often blocked or empty on raw.githubusercontent.com in the address bar.
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="32" height="32" viewBox="0 0 32 32" role="img" aria-label="GHOST token logo">
  <image width="32" height="32" preserveAspectRatio="xMidYMid meet" href="{data_uri}" xlink:href="{data_uri}"/>
</svg>
'''
    OUT.write_text(svg, encoding="utf-8")
    print("Wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
