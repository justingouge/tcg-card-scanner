from torch import mode
from ultralytics import YOLO
import cv2
import numpy as np

model = YOLO("yolov8s.pt")


def detect_cards(image_bytes):
    # Convert bytes to numpy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    # Decode image
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Run YOLO model on the image
    results = model(img)

    # Extract detected cards
    cards = []
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            confidence = box.conf[0].item()
            class_id = box.cls[0].item()
            cards.append(
                {
                    "class_id": class_id,
                    "confidence": confidence,
                    "bbox": [x1, y1, x2, y2],
                }
            )

    return cards
