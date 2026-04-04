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
    # Chromium/Edge often show a broken icon for <svg><image xlink:href="data:..."> when the
    # SVG is opened as a top-level document. foreignObject + HTML <img> renders reliably.
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32" role="img" aria-label="GHOST token logo">
  <foreignObject width="32" height="32">
    <div xmlns="http://www.w3.org/1999/xhtml" style="margin:0;padding:0;line-height:0;width:32px;height:32px;">
      <img src="data:image/png;base64,{b64}" width="32" height="32" alt="" style="display:block;width:32px;height:32px;"/>
    </div>
  </foreignObject>
</svg>
'''
    OUT.write_text(svg, encoding="utf-8")
    print("Wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
