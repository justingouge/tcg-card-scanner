from __future__ import annotations

import time
import uuid
from pathlib import Path
from threading import Lock
from typing import Any, Dict, List, Tuple

import cv2
import numpy as np
from ultralytics import YOLO

from config import settings


class DetectorError(RuntimeError):
    pass


class DetectorConfigurationError(DetectorError):
    pass


class InvalidImageError(DetectorError):
    pass


class CardDetector:
    def __init__(
        self,
        model_path: Path,
        confidence_threshold: float,
        iou_threshold: float,
        max_detections: int,
    ) -> None:
        self.model_path = Path(model_path)
        self.confidence_threshold = confidence_threshold
        self.iou_threshold = iou_threshold
        self.max_detections = max_detections
        self._model: YOLO | None = None
        self._model_lock = Lock()

    def decode_image(self, image_bytes: bytes) -> np.ndarray:
        if not image_bytes:
            raise InvalidImageError("No image bytes were provided")

        image_array = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
        if image is None:
            raise InvalidImageError("Unable to decode the uploaded image")

        return image

    def detect_from_bytes(
        self,
        image_bytes: bytes,
        *,
        persist_crops: bool = False,
    ) -> Dict[str, Any]:
        image = self.decode_image(image_bytes)
        return self.detect_from_array(image, persist_crops=persist_crops)

    def detect_from_array(
        self,
        image: np.ndarray,
        *,
        persist_crops: bool = False,
    ) -> Dict[str, Any]:
        model = self._load_model()
        image_height, image_width = image.shape[:2]

        started_at = time.perf_counter()
        results = model.predict(
            source=image,
            conf=self.confidence_threshold,
            iou=self.iou_threshold,
            max_det=self.max_detections,
            verbose=False,
        )
        processing_ms = round((time.perf_counter() - started_at) * 1000, 2)

        cards: List[Dict[str, Any]] = []
        for result in results:
            names = getattr(result, "names", {}) or {}
            boxes = getattr(result, "boxes", None)
            if boxes is None:
                continue

            for box in boxes:
                x1, y1, x2, y2 = self._clamp_bbox(box.xyxy[0].tolist(), image_width, image_height)
                class_id = int(box.cls[0].item())
                confidence = float(box.conf[0].item())
                crop_path = self._persist_crop(image, (x1, y1, x2, y2)) if persist_crops else None

                cards.append(
                    {
                        "class_id": class_id,
                        "label": names.get(class_id, "card") if isinstance(names, dict) else "card",
                        "detection_confidence": confidence,
                        "bbox": {
                            "x1": x1,
                            "y1": y1,
                            "x2": x2,
                            "y2": y2,
                        },
                        "crop_path": crop_path,
                    }
                )

        return {
            "cards": cards,
            "image_width": image_width,
            "image_height": image_height,
            "processing_ms": processing_ms,
        }

    def _load_model(self) -> YOLO:
        if self._model is not None:
            return self._model

        with self._model_lock:
            if self._model is not None:
                return self._model

            if not self.model_path.exists():
                raise DetectorConfigurationError(
                    f"Detector model was not found at {self.model_path}"
                )

            self._model = YOLO(str(self.model_path))

        return self._model

    def _persist_crop(
        self,
        image: np.ndarray,
        bbox: Tuple[float, float, float, float],
    ) -> str | None:
        settings.card_crops_dir.mkdir(parents=True, exist_ok=True)
        x1, y1, x2, y2 = (int(value) for value in bbox)
        if x2 <= x1 or y2 <= y1:
            return None

        crop = image[y1:y2, x1:x2]
        if crop.size == 0:
            return None

        crop_path = settings.card_crops_dir / f"card_{uuid.uuid4()}.jpg"
        cv2.imwrite(str(crop_path), crop, [cv2.IMWRITE_JPEG_QUALITY, 95])
        return str(crop_path)

    @staticmethod
    def _clamp_bbox(
        bbox: List[float],
        image_width: int,
        image_height: int,
    ) -> Tuple[float, float, float, float]:
        x1, y1, x2, y2 = bbox
        x1 = max(0.0, min(float(x1), float(image_width)))
        y1 = max(0.0, min(float(y1), float(image_height)))
        x2 = max(0.0, min(float(x2), float(image_width)))
        y2 = max(0.0, min(float(y2), float(image_height)))
        return x1, y1, x2, y2


_card_detector = CardDetector(
    model_path=settings.detector_model_path,
    confidence_threshold=settings.detector_confidence_threshold,
    iou_threshold=settings.detector_iou_threshold,
    max_detections=settings.detector_max_detections,
)


def get_card_detector() -> CardDetector:
    return _card_detector