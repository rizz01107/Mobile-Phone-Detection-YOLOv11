# 📱 Real-Time Mobile Phone Detector

Custom-trained YOLOv11 model that detects mobile phones in real-time using a laptop webcam or mobile phone camera feed.

## 🎯 Overview

This project uses a custom object detection model trained on Roboflow to identify mobile phones in a live video stream. Built as a foundation for expanding into a full desk-item detector (phone, glasses, charger, headphones).

## 🛠️ Tech Stack

- **YOLOv11 (Nano)** - object detection architecture
- **Ultralytics** - model training & inference
- **OpenCV** - video capture and display
- **Roboflow** - dataset annotation, augmentation, and training pipeline

## 📊 Model Performance

- Trained on a custom dataset (549 images, 70/20/10 train/valid/test split)
- Preprocessing: Auto-Orient, Resize (640x640)

## 📂 Project Structure

```
├── phone_detector.py    # main detection script
├── best.pt              # trained model weights (not included - see below)
├── requirements.txt
└── README.md
```

## 🚀 Setup & Usage

1. Clone the repo
```bash
git clone https://github.com/rizz01107/phone-detector.git
cd phone-detector
```

2. Install dependencies
```bash
pip install -r requirements.txt --break-system-packages
```

3. Add your trained weights (`best.pt`) to the project folder

4. Configure source in `phone_detector.py`:
   - `SOURCE = 0` for laptop webcam
   - `SOURCE = "http://<phone-ip>:8080/video"` for mobile camera (via IP Webcam app)

5. Run
```bash
python phone_detector.py
```

## 🔮 Future Improvements

- Expand to multi-class detection (glasses, charger, headphones)
- Add Flask web dashboard for live monitoring
- Deploy as a lightweight desktop/mobile app

## 👤 Author

**Muhammad Rizwan (Rizz)**
- GitHub: [rizz01107](https://github.com/rizz01107)
- LinkedIn: [rizz01107](https://linkedin.com/in/rizz01107)
- Portfolio: [rizz01107.github.io](https://rizz01107.github.io)
