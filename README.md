# 📱 Real-Time Mobile Phone Detection using YOLOv11

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![YOLOv11](https://img.shields.io/badge/YOLO-v11-success)](https://github.com/ultralytics/ultralytics)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red?logo=opencv)]
[![Ultralytics](https://img.shields.io/badge/Ultralytics-Object%20Detection-blueviolet)]
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A real-time **Mobile Phone Detection System** built using a **custom-trained YOLOv11 model** and **OpenCV**. The application detects mobile phones from a live webcam or IP camera stream with high accuracy and displays real-time bounding boxes, confidence scores, and object tracking.

---

## 🚀 Features

- 📱 Real-time mobile phone detection
- 🎥 Webcam & IP Webcam support
- ⚡ YOLOv11 custom-trained model
- 📦 Live bounding boxes with confidence score
- 🎯 High-speed inference
- 📊 FPS display
- 🔄 Object tracking support
- 🖥️ Easy to use and lightweight

---

## 🛠️ Tech Stack

- Python 3.11
- YOLOv11 (Ultralytics)
- OpenCV
- Roboflow
- NumPy

---

## 📂 Project Structure

```text
Mobile-Phone-Detection-YOLOv11/
│
├── assets/
│   ├── demo.gif
│   └── screenshot.png
│
├── train/
│   └── weights/
│       ├── best.pt
│       └── last.pt
│
├── phone_detector.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 📊 Model Performance

| Metric | Score |
|--------|------:|
| Precision | **93%** |
| Recall | **86%** |
| mAP@50 | **89%** |
| mAP@50-95 | **60%** |

**Dataset Information**

- Custom Roboflow Dataset
- 549 Images
- Single Class: **Mobile Phones**
- Image Size: **640 × 640**
- Data Augmentation Enabled

---

## 📸 Demo

### Live Detection

> Replace this image with your own screenshot.

![Demo](assets/screenshot.png)

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/rizz01107/Mobile-Phone-Detection-YOLOv11.git
```

Move into the project directory

```bash
cd Mobile-Phone-Detection-YOLOv11
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python phone_detector.py
```

---

## 🎥 Camera Source

Laptop Webcam

```python
SOURCE = 0
```

Mobile Camera (IP Webcam)

```python
SOURCE = "http://192.168.1.5:8080/video"
```

---

## ⚙️ Configuration

```python
MODEL_PATH = "train/weights/best.pt"

SOURCE = 0

CONFIDENCE = 0.25

IMG_SIZE = 1280
```

---

## 📈 Sample Output

```text
1 mobile-phone detected
Confidence: 0.91
FPS: 24
```

---

## 📦 Requirements

```text
ultralytics
opencv-python
numpy
```

or

```bash
pip install ultralytics opencv-python numpy
```

---

## 🔮 Future Improvements

- Multi-class object detection
- Person + Mobile Phone relationship detection
- Detection history logging (CSV)
- Screenshot capture on detection
- Alarm notification
- Flask/FastAPI Web Dashboard
- Streamlit Interface
- Video file detection support
- ONNX & TensorRT deployment

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Muhammad Rizwan**

AI & Machine Learning Engineer

- GitHub: https://github.com/rizz01107
- LinkedIn: https://www.linkedin.com/in/rizz01107

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps support the project and motivates future improvements.

---