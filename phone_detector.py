"""
==========================================================
        Mobile Phone Detection using YOLOv11
==========================================================

Author      : Muhammad Rizwan
Framework   : Ultralytics YOLOv11
Language    : Python 3.11

Requirements:
    pip install ultralytics opencv-python

Controls:
    Press 'Q' to Exit

==========================================================
"""

from ultralytics import YOLO
import cv2
import time

from detector_utils import calculate_fps, count_detections

# ==========================================================
# Configuration
# ==========================================================

MODEL_PATH = "model/weights/best.pt"

SOURCE = 0                  # 0 = Laptop Webcam
# SOURCE = "http://192.168.1.5:8080/video"   # IP Webcam

CONFIDENCE = 0.25
IMAGE_SIZE = 1280

WINDOW_NAME = "Real-Time Mobile Phone Detection"

# ==========================================================
# Load YOLO Model
# ==========================================================

print("=" * 55)
print("Loading YOLOv11 Model...")
print("=" * 55)

model = YOLO(MODEL_PATH)

print("[INFO] Model Loaded Successfully!")
print(f"[INFO] Model Path : {MODEL_PATH}")
print(f"[INFO] Confidence : {CONFIDENCE}")
print(f"[INFO] Image Size : {IMAGE_SIZE}")
print("=" * 55)

# ==========================================================
# Initialize Camera
# ==========================================================

cap = cv2.VideoCapture(SOURCE)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print("[ERROR] Unable to access camera.")
    exit()

prev_time = time.time()

# ==========================================================
# Main Loop
# ==========================================================

while True:

    success, frame = cap.read()

    if not success:
        print("[ERROR] Failed to capture frame.")
        break

    # ---------------- Detection ---------------- #

    results = model.track(
        frame,
        conf=CONFIDENCE,
        imgsz=IMAGE_SIZE,
        persist=True,
        verbose=False
    )

    annotated = results[0].plot()

    # ---------------- FPS ---------------- #

    current_time = time.time()

    fps = calculate_fps(prev_time, current_time)

    prev_time = current_time

    # ---------------- Detection Count ---------------- #

    phone_count = count_detections(results)

    # ---------------- Display Info ---------------- #

    cv2.putText(
        annotated,
        f"FPS : {fps:.1f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated,
        f"Phones : {phone_count}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated,
        "Press Q to Exit",
        (20, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # ---------------- Show Output ---------------- #

    cv2.imshow(WINDOW_NAME, annotated)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

# ==========================================================
# Cleanup
# ==========================================================

cap.release()
cv2.destroyAllWindows()

print("\nApplication Closed Successfully.")