from ultralytics import YOLO
import cv2
import numpy as np
import os
import uuid

model = YOLO("backend/ml_models/yolov8s.pt")


def detect_cards(image_bytes):
    # Convert bytes to numpy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    # Decode image
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Invalid image data: unable to decode image")

    # Run YOLO model on the image
    results = model(img)

    # Extract detected cards
    cards = []
    card_crops_dir = "../datasets/card_crops"
    os.makedirs(card_crops_dir, exist_ok=True)
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            confidence = box.conf[0].item()
            class_id = box.cls[0].item()
            card_crop = img[int(y1) : int(y2), int(x1) : int(x2)]

            # Generate unique filename
            card_id = str(uuid.uuid4())
            filename = f"card_{card_id}.jpg"
            filepath = os.path.join(card_crops_dir, filename)

            # Save high-quality image
            cv2.imwrite(filepath, card_crop, [cv2.IMWRITE_JPEG_QUALITY, 95])

            cards.append(
                {
                    "class_id": class_id,
                    "confidence": confidence,
                    "bbox": [x1, y1, x2, y2],
                    "image_path": filepath,
                }
            )

    return cards
