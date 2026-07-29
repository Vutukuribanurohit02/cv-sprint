import time, cv2, numpy as np
img = np.random.randint(0, 255, (480, 640), dtype=np.uint8)
blur = cv2.GaussianBlur(img, (5, 5), 0)
N = 500
for name, fn in [
    ("gaussian+adaptive", lambda: cv2.adaptiveThreshold(
        cv2.GaussianBlur(img, (5, 5), 0), 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
    ("adaptive only", lambda: cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
    ("fixed only", lambda: cv2.threshold(blur, 127, 255, cv2.THRESH_BINARY)),
]:
    fn()
    t = time.perf_counter()
    for _ in range(N):
        fn()
    ms = (time.perf_counter() - t) / N * 1000
    print(f"{name:20s} {ms:6.3f} ms/frame   {1000/ms:8.1f} fps ceiling")
