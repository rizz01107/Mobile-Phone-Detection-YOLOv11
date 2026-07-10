"""
Mobile Phone Detection - Real-time
Using custom trained YOLOv11 model (Roboflow)

SETUP:
1. pip install ultralytics opencv-python --break-system-packages
2. Apni downloaded "best.pt" file isi folder mein rakho
   (ya neeche MODEL_PATH mein pura path likh do)
3. Neeche SOURCE change karo apni zaroorat ke hisaab se
"""

from ultralytics import YOLO

# ============ SETTINGS ============

MODEL_PATH = "train/weights/best.pt"   # apni weights file ka path yahan daalo

# Source options:
#   0                                  -> laptop ka built-in webcam
#   "http://192.168.1.5:8080/video"    -> mobile phone camera (IP Webcam app)
SOURCE = 0

CONFIDENCE = 0.5   # 0.5 = 50% confidence threshold, kam karo agar detection miss ho rahi ho

# ===================================

model = YOLO(MODEL_PATH)

print(f"Model load ho gaya: {MODEL_PATH}")
print(f"Source: {SOURCE}")
print("Detection window band karne ke liye 'q' dabao\n")

model.predict(
    source=SOURCE,
    show=True,
    conf=CONFIDENCE,
)
