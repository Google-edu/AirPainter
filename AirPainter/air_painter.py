import cv2
import mediapipe as mp
import numpy as np
import time
import os
import math
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# 1. PATH SETUP
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(SCRIPT_DIR, "hand_landmarker.task")

base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1,
    running_mode=vision.RunningMode.VIDEO
)

cap = cv2.VideoCapture(0)
canvas = None

with vision.HandLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        if canvas is None: canvas = np.zeros_like(frame)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        result = landmarker.detect_for_video(mp_image, int(time.time() * 1000))

        if result.hand_landmarks:
            # Get Tips
            thumb_tip = result.hand_landmarks[0][4]
            idx_tip = result.hand_landmarks[0][8]
            
            tx, ty = int(thumb_tip.x * w), int(thumb_tip.y * h)
            ix, iy = int(idx_tip.x * w), int(idx_tip.y * h)
            
            # Calculate distance between Thumb and Index
            dist = math.hypot(ix - tx, iy - ty)

            # ERASER LOGIC: If pinched (dist < 40), draw black. Else, draw green.
            if dist < 40:
                color = (0, 0, 0)
                size = 30  # Bigger size for easier erasing
                msg = "MODE: ERASER"
            else:
                color = (0, 255, 0)
                size = 10
                msg = "MODE: PAINT"
            
            cv2.circle(canvas, (ix, iy), size, color, -1)
            cv2.putText(frame, msg, (w-200, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        output = cv2.addWeighted(frame, 0.7, canvas, 1.0, 0)
        cv2.imshow("Air Painter", output)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'): canvas = np.zeros_like(frame)
        if key == ord('q'): break

cap.release()
cv2.destroyAllWindows()
