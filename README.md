# 🛡️ SurveilX - Face Surveillance System

**SurveilX** is an intelligent, real-time facial detection, recognition, and tracking system built with Python, OpenCV, YOLO, and FaceNet. It processes video streams, cross-references detected faces with a pre-registered database, and triggers real-time alert notifications (including GPS location coordinates and timestamps) to administrators and authorities upon detecting flagged individuals.

---

## ✨ Features

- **🎥 Real-Time Live Face Detection:** Employs the **YOLO (You Only Look Once)** deep learning model for high-speed, single-pass facial detection across live video feeds[cite: 8].
- **🧠 Accurate Facial Recognition:** Uses Google’s **FaceNet** model to generate 128-dimensional facial feature embeddings and match identities via Euclidean distance comparison[cite: 6, 8].
- **🚨 Automated Alert & Notification System:** Integrates with messaging APIs (e.g., Twilio) to automatically dispatch real-time SMS/push alerts containing detected suspect details, latitude, longitude, and accurate timestamps.
- **🖥️ Desktop Dashboard GUI:** Features an intuitive **Tkinter-based interface** ("SurveilX") supporting User Authentication, Catch/Watch List monitoring, Missing Person reporting, Crowd Counting, and Smart Attendance tracking[cite: 6, 8].
- **🔒 Encrypted Biometric Database:** Securely serializes and stores facial embeddings and metadata locally using `pickle`/`joblib` and `Pandas` DataFrames[cite: 8].

---

## 🛠️ Tech Stack & Requirements

### Software Stack
- **Language:** Python 3.8+[cite: 8]
- **Computer Vision & ML:** OpenCV, Dlib, `face_recognition` library, NumPy, Pandas[cite: 8]
- **Deep Learning Algorithms:** YOLOv5 / Custom YOLO, FaceNet[cite: 8]
- **Frontend / GUI:** Tkinter, OpenCV GUI Windows[cite: 8]
- **Notifications:** Twilio API[cite: 8]

### Hardware Specifications
- **Processor:** Intel Core i5 (8th Gen+) or AMD Ryzen 5[cite: 8]
- **RAM:** Minimum 4 GB (8 GB recommended)[cite: 8]
- **Camera:** HD Webcam or IP Camera (30+ FPS)[cite: 8]
- **GPU (Optional):** NVIDIA GPU with CUDA support for accelerated model inference[cite: 8]

---

## 📊 Performance Benchmarks

| Metric | YOLO Face Detection | FaceNet Recognition |
| :--- | :--- | :--- |
| **Accuracy (%)** | 98.2%[cite: 8] | 99.1%[cite: 8] |
| **False Positive Rate (FPR)** | 1.3%[cite: 8] | 0.9%[cite: 8] |
| **False Negative Rate (FNR)** | 2.1%[cite: 8] | 0.7%[cite: 8] |
| **Processing Speed (FPS)** | ~45 FPS[cite: 8] | ~35 FPS[cite: 8] |

---

## 🚀 Getting Started

### Prerequisites

Ensure Python 3.8+ is installed on your system.

bash
python --version
