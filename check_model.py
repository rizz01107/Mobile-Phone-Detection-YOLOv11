from ultralytics import YOLO

model = YOLO("train/weights/best.pt")

print("Classes:", model.names)
print("Model Path:", model.ckpt_path)