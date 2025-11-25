# ============================================================
#  ASTRONOMICAL EVENT DETECTION SYSTEM – Raspberry Pi Zero 2W
# ============================================================

import cv2
import numpy as np
from datetime import datetime
from sklearn.cluster import DBSCAN


# ============================
# 1. IMAGE CAPTURE
# ============================
def capture_image():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    cam.release()

    if not ret:
        raise RuntimeError("Camera capture failed")

    filename = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    cv2.imwrite(filename, frame)
    return filename, frame


# ============================
# 2. PREPROCESSING
# ============================
def preprocess(img_bgr):
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    eq = cv2.equalizeHist(blur)
    return eq


# ============================
# 3. METEOR DETECTION (streak)
# ============================
def detect_meteor(img_gray):
    edges = cv2.Canny(img_gray, 50, 150)

    lines = cv2.HoughLinesP(
        edges, 1, np.pi / 180, threshold=60,
        minLineLength=30, maxLineGap=5
    )

    if lines is None:
        return False, None

    annotated = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
    for x1, y1, x2, y2 in lines[:, 0]:
        cv2.line(annotated, (x1, y1), (x2, y2), (0, 0, 255), 2)

    return True, annotated


# ============================================
# 4. SATELLITE DETECTION (small thin streaks)
# ============================================
def detect_satellite(img_gray):
    thresh = cv2.adaptiveThreshold(
        img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    small_streaks = []
    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if 2 < w < 20 and h < 10:
            small_streaks.append((x, y, w, h))

    if not small_streaks:
        return False, None

    annotated = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
    for (x, y, w, h) in small_streaks:
        cv2.rectangle(annotated, (x, y), (x + w, y + h), (255, 255, 0), 2)

    return True, annotated


# ================================================
# 5. STAR CLUSTERS (DBSCAN on bright pixel groups)
# ================================================
def detect_star_clusters(img_gray):
    _, thresh = cv2.threshold(img_gray, 200, 255, cv2.THRESH_BINARY)

    points = np.column_stack(np.where(thresh > 0))
    if len(points) < 5:
        return False, None

    db = DBSCAN(eps=5, min_samples=5).fit(points)
    labels = db.labels_

    annotated = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
    for point, label in zip(points, labels):
        if label != -1:
            annotated[point[0], point[1]] = [0, 255, 255]

    return True, annotated


# ============================================
# 6. AURORA DETECTION (green hue dominance)
# ============================================
def detect_aurora(img_bgr):
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

    lower_green = np.array([40, 40, 40])
    upper_green = np.array([90, 255, 255])

    mask = cv2.inRange(hsv, lower_green, upper_green)
    green_pixels = cv2.countNonZero(mask)

    if green_pixels > img_bgr.size * 0.02:
        annotated = img_bgr.copy()
        annotated[mask > 0] = (0, 255, 0)
        return True, annotated

    return False, None


# ===================================================
# 7. PLANETARY ALIGNMENT (aligned bright points)
# ===================================================
def detect_planetary_alignment(img_gray):
    _, thresh = cv2.threshold(img_gray, 200, 255, cv2.THRESH_BINARY)
    edges = cv2.Canny(thresh, 50, 150)

    lines = cv2.HoughLines(edges, 1, np.pi / 180, 100)
    if lines is None:
        return False, None

    annotated = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
    for rho, theta in lines[:, 0]:
        a = np.cos(theta)
        b = np.sin(theta)
        x0 = a * rho
        y0 = b * rho
        x1 = int(x0 + 1000 * (-b))
        y1 = int(y0 + 1000 * (a))
        x2 = int(x0 - 1000 * (-b))
        y2 = int(y0 - 1000 * (a))
        cv2.line(annotated, (x1, y1), (x2, y2), (255, 0, 0), 2)

    return True, annotated


# ===================================================
# 8. MAIN ANALYSIS PIPELINE
# ===================================================
def analyze_image(path, img_bgr):
    results = {}
    gray = preprocess(img_bgr)

    meteor, m_img = detect_meteor(gray)
    if meteor:
        results["meteor"] = m_img

    satellite, s_img = detect_satellite(gray)
    if satellite:
        results["satellite"] = s_img

    stars, st_img = detect_star_clusters(gray)
    if stars:
        results["star_clusters"] = st_img

    aurora, a_img = detect_aurora(img_bgr)
    if aurora:
        results["aurora"] = a_img

    alignment, p_img = detect_planetary_alignment(gray)
    if alignment:
        results["planetary_alignment"] = p_img

    return results


# ===================================================
# 9. RUNNING THE APPLICATION
# ===================================================
if __name__ == "__main__":
    print("Capturing image...")
    path, img = capture_image()

    print(f"Analyzing {path} ...")
    events = analyze_image(path, img)

    if not events:
        print("No astronomical events detected.")
    else:
        print("\nDetected Events:")
        for event, annotated_img in events.items():
            print(f" - {event}")
            cv2.imwrite(f"{event}_{path}", annotated_img)

    print("\nAnalysis complete.")
