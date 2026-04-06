# ✋ Air Painter — Hand Gesture Drawing App

A real-time air painting application built with **Python**, **OpenCV**, and **MediaPipe**. Draw on screen using just your index finger — pinch your thumb and index finger together to switch to eraser mode.

---

## 🎥 Demo

> Point your index finger at the camera and move it around to paint. Pinch thumb + index to erase!

---

## ✨ Features

- 🖌️ **Paint mode** — move your index finger to draw green strokes on screen
- 🧽 **Eraser mode** — pinch thumb + index finger (distance < 40px) to erase
- 🧹 **Clear canvas** — press `C` to wipe the entire canvas
- ❌ **Quit** — press `Q` to exit

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| `OpenCV` | Webcam capture & image rendering |
| `MediaPipe` | Hand landmark detection |
| `NumPy` | Canvas frame manipulation |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/air-painter.git
cd air-painter
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the MediaPipe Hand Landmarker model

Download `hand_landmarker.task` from the official MediaPipe link:

👉 [Download hand_landmarker.task](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)

Place it in the **root of the project folder** (same directory as `air_painter.py`).

```
air-painter/
├── air_painter.py
├── hand_landmarker.task   ← place it here
├── requirements.txt
└── README.md
```

### 4. Run the app

```bash
python air_painter.py
```

---

## 🎮 Controls

| Key | Action |
|---|---|
| Move index finger | Paint on canvas |
| Pinch thumb + index | Switch to eraser |
| `C` | Clear the canvas |
| `Q` | Quit the application |

---

## 📁 Project Structure

```
air-painter/
├── air_painter.py         # Main application script
├── hand_landmarker.task   # MediaPipe model (download separately)
├── requirements.txt       # Python dependencies
└── README.md              # You are here
```

---

## 🔮 Future Plans

This was a backup project built while working toward a **Sign Language to Text Converter**. Future improvements may include:

- [ ] Multiple brush colors
- [ ] Adjustable brush size via gestures
- [ ] Save canvas as image
- [ ] Sign language recognition integration

---

## 📋 Requirements

- Python 3.8+
- Webcam
- Windows / macOS / Linux

---

## 🙏 Acknowledgements

- [MediaPipe by Google](https://mediapipe.dev/) — for the hand landmark model
- [OpenCV](https://opencv.org/) — for real-time computer vision

---

## 📄 License

MIT License — feel free to use, modify, and share.
