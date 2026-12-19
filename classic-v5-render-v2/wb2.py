"""Remove the faint warm-green tint Cycles dispersion adds to diamonds, by diamond mask only.
Low-saturation pixels (the tint) are pulled to neutral; strongly coloured pixels (real fire) are kept. Metal untouched. Alpha unchanged."""
import sys
import numpy as np
from PIL import Image
src, dia, out = sys.argv[1], sys.argv[2], sys.argv[3]
a = np.asarray(Image.open(src).convert("RGBA")).astype(np.float32)
d = np.asarray(Image.open(dia).convert("RGBA"))[..., 3].astype(np.float32)[..., None] / 255.0
rgb = a[..., :3]; L = rgb.mean(-1, keepdims=True)
c = rgb - L; sat = np.abs(c).max(-1, keepdims=True) / (L + 8)
keep = np.clip((sat - 0.22) / 0.30, 0, 1) * np.clip((L - 60) / 70, 0, 1)   # 0 = tint or dark (neutralise), 1 = bright fire (keep)
k = d * (1 - keep) * 0.97
a[..., :3] = np.clip(L + c * (1 - k), 0, 255)
Image.fromarray(a.astype(np.uint8), "RGBA").save(out)
m = (a[..., 3] > 200) & (d[..., 0] > 0.9)
print(out, "diamond mean", a[m][:, :3].mean(0).round(1))
