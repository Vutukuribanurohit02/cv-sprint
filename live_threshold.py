import time
import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # CAP_DSHOW = fast startup on Windows
if not cap.isOpened():
    raise SystemExit("No camera. Check privacy settings or close other apps using it.")

mode, thresh, t0, frames, fps = 4, 127, time.time(), 0, 0.0
print("keys: 1 gray  2 fixed  3 otsu  4 adaptive  [ ] threshold  s save  q quit")

while True:
    ok, frame = cap.read()
    if not ok:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    if mode == 1:
        out, label = blur, "gray"
    elif mode == 2:
        _, out = cv2.threshold(blur, thresh, 255, cv2.THRESH_BINARY)
        label = f"fixed t={thresh}"
    elif mode == 3:
        t, out = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        label = f"otsu t={t:.0f}"
    else:
        out = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY, 11, 2)
        label = "adaptive"

    frames += 1
    if frames % 10 == 0:
        now = time.time()
        fps = 10 / (now - t0)
        t0 = now

    view = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)   # back to 3ch so we can draw colour
    cv2.putText(view, f"{label}  {fps:.1f} fps", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.imshow("live", view)

    k = cv2.waitKey(1) & 0xFF
    if k == ord("q"):
        break
    elif k in (ord("1"), ord("2"), ord("3"), ord("4")):
        mode = k - ord("0")
    elif k == ord("["):
        thresh = max(0, thresh - 5)
    elif k == ord("]"):
        thresh = min(255, thresh + 5)
    elif k == ord("s"):
        cv2.imwrite(f"live_{label.split()[0]}.png", view)
        print("saved")

cap.release()
cv2.destroyAllWindows()
