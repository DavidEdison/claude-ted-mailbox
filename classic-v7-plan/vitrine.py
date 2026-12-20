"""Place a real, cut-out ring photo into a dark vitrine: tan-black stage, overhead pool of light,
contact shadow and faint floor reflection. No generated imagery: every pixel of the ring is Classic's photo."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out = sys.argv[1], sys.argv[2]
W, H = 1600, 1000
ring = Image.open(src).convert("RGBA"); ring = ring.crop(ring.getbbox())
a = np.asarray(ring).astype(np.float32)
al = a[..., 3:4] / 255.0
edge = (al > 0.02) & (al < 0.98)                      # defringe: pull marble-white out of soft edges
a[..., :3] = np.where(edge, a[..., :3] * (0.55 + 0.45 * al), a[..., :3])
ring = Image.fromarray(a.astype(np.uint8), "RGBA")
k = (H * 0.56) / ring.height; ring = ring.resize((int(ring.width * k), int(ring.height * k)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0x0E, 0x0C, 0x08))
pool = Image.new("L", (W, H), 0); d = ImageDraw.Draw(pool)
d.ellipse((W * .2, H * .05, W * .8, H * .95), fill=255); pool = pool.filter(ImageFilter.GaussianBlur(W * .1))
bg = Image.composite(Image.new("RGB", (W, H), (0x3A, 0x31, 0x22)), bg, pool.point(lambda v: int(v * .75)))
x = (W - ring.width) // 2; y = int(H * .14)
floor = y + ring.height
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((x + ring.width * .12, floor - 26, x + ring.width * .88, floor + 30), fill=210)
sh = sh.filter(ImageFilter.GaussianBlur(22)); bg = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), bg, sh)
ref = ring.transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3))
ra = np.asarray(ref).astype(np.float32); fade = np.clip(np.linspace(.10, -.05, ra.shape[0]), 0, 1)[:, None]
ra[..., 3] *= fade; ref = Image.fromarray(ra.astype(np.uint8), "RGBA")
bg.paste(ref, (x, floor - 4), ref); bg.paste(ring, (x, y), ring)
bg.save(out, quality=92); print(out)
