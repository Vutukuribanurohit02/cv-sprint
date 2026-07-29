import argparse, sys, cv2
ap = argparse.ArgumentParser()
ap.add_argument("image")
ap.add_argument("--thresh", type=int, default=127)
ap.add_argument("--save", action="store_true")
a = ap.parse_args()
img = cv2.imread(a.image)
if img is None:
    sys.exit(f"Could not read {a.image}")
print("loaded", img.shape)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
_, fixed = cv2.threshold(blur, a.thresh, 255, cv2.THRESH_BINARY)
t, otsu = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print("Otsu chose", t)
adap = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                             cv2.THRESH_BINARY, 11, 2)
res = {"1_gray": gray, "2_fixed": fixed, "3_otsu": otsu, "4_adaptive": adap}
if a.save:
    for k, v in res.items():
        cv2.imwrite(f"out_{k}.png", v)
        print("wrote out_" + k + ".png")
else:
    cv2.imshow("original", img)
    for k, v in res.items():
        cv2.imshow(k, v)
    print("Press any key in a window to quit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
