import uuid
from pathlib import Path
import cv2
import numpy as np

from config import settings
from services.card_detector import detect_cards
from services.ocr_reader import read_card_text, parse_card_code

def save_raw_image(image_bytes, filename):
    settings.raw_images_dir.mkdir(parents=True, exist_ok=True)
    
    image = cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("Invalid image data: unable to decode image")
    
    safe_name = f"{uuid.uuid4()}_{filename}"
    output_path = settings.raw_images_dir / safe_name
    cv2.imwrite(str(output_path), image)
    return output_path

def run_scan_pipeline(image_bytes, filename):
    # Step 1: Save raw image
    save_raw_image(image_bytes, filename)
    
    # Step 2: Detect cards
    detections = detect_cards(image_bytes)
    results = []
    for detection in detections:
        card_crop_path = detection["image_path"]
        
        # Step 3: OCR to read card text
        ocr_text = read_card_text(card_crop_path)
        
        # Step 4: Parse card code from OCR text
        set_code, card_number = parse_card_code(ocr_text)
        
        results.append(
            {
                "detection_confidence": detection["confidence"],
                "bbox" : {
                    "x1": detection["bbox"][0],
                    "y1": detection["bbox"][1],
                    "x2": detection["bbox"][2],
                    "y2": detection["bbox"][3]
                },
                "crop_path": card_crop_path,
                "ocr_text": ocr_text,
                "set_code": set_code,
                "card_number": card_number,
                "name": detection.get("name"),
                "rarity": detection.get("rarity"),
                "condition": detection.get("condition"),
                "game_confidence": detection.get("game_confidence"),
                "game": detection.get("game"),
                "external_card_id": detection.get("external_card_id"),
                "price": detection.get("price")
            }
        )
    
    return results