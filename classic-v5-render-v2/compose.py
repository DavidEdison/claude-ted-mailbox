"""Composite an RGBA ring render onto the Classic dark stage (#1E1A12) with a feathered warm pool of light. No frames, no edges."""
import sys
from PIL import Image, ImageDraw, ImageFilter
src, out = sys.argv[1], sys.argv[2]
ring = Image.open(src).convert("RGBA"); w, h = ring.size
bg = Image.new("RGB", (w, h), (0x1E, 0x1A, 0x12))
glow = Image.new("L", (w, h), 0); d = ImageDraw.Draw(glow)
d.ellipse((w*0.18, h*0.12, w*0.82, h*0.92), fill=255)
glow = glow.filter(ImageFilter.GaussianBlur(w*0.12))
warm = Image.new("RGB", (w, h), (0x3A, 0x31, 0x22))   # lighter tan-black, from the same family
bg = Image.composite(warm, bg, glow.point(lambda v: int(v*0.55)))
bg.paste(ring, (0, 0), ring)
bg.save(out, quality=92) if out.endswith(".jpg") else bg.save(out)
