import os, cv2
import numpy as np
H, W = 700, 500
os.makedirs("images", exist_ok=True)
page = np.full((H, W), 235, np.uint8)
rng = np.random.default_rng(0)
y = 60
while y < H - 60:
    if rng.random() < 0.12:
        y += 34
        continue
    L = int(W * rng.uniform(0.45, 0.82))
    page[y:y + 9, 45:45 + L] = 45
    y += 26
cv2.imwrite("images/clean.jpg", page)
ramp = np.linspace(1.0, 0.35, W, dtype=np.float32)
cv2.imwrite("images/shadow.jpg", (page * ramp).clip(0, 255).astype(np.uint8))
cv2.imwrite("images/lowcontrast.jpg", (page * 0.24 + 100).clip(0, 255).astype(np.uint8))
for n in ("clean", "shadow", "lowcontrast"):
    im = cv2.imread(f"images/{n}.jpg", cv2.IMREAD_GRAYSCALE)
    print(n, im.shape, "min", im.min(), "max", im.max())
