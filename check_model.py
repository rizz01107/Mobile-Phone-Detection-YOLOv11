from ultralytics import YOLO

model = YOLO("model/weights/best.pt")

print("Classes:", model.names)
print("Model Path:", model.ckpt_path)