from typing import Literal

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from schemas.scan import DetectorAlert, ScanResult
from services.card_detector import (
    DetectorConfigurationError,
    DetectorError,
    InvalidImageError,
    get_card_detector,
)

router = APIRouter(prefix="/scan", tags=["scan"])


@router.get("/")
def scan_root():
    return {
        "message": "Welcome to the TCG Card Scanner API! Use POST /scan or /scan/detect with an image or video frame."
    }


@router.post("", response_model=ScanResult)
@router.post("/detect", response_model=ScanResult)
async def scan_cards(
    file: UploadFile = File(...),
    source: Literal["image", "video_frame"] = Form("image"),
):
    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="No file uploaded")

    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Upload an image or video frame capture.",
        )

    try:
        result = get_card_detector().detect_from_bytes(
            contents,
            persist_crops=source == "image",
        )
    except InvalidImageError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except DetectorConfigurationError as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    except DetectorError as exc:
        raise HTTPException(status_code=500, detail=f"Card detection failed: {exc}")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Card detection failed: {exc}")

    alerts = build_detector_alerts(result["cards"], source)
    return ScanResult(source=source, alerts=alerts, **result)


def build_detector_alerts(cards, source: Literal["image", "video_frame"]):
    if cards:
        lowest_confidence = min(card["detection_confidence"] for card in cards)
        alerts = [
            DetectorAlert(
                level="info",
                message=f"Detected {len(cards)} card(s).",
                suggestion=(
                    "Live mode is running. Keep the camera steady for more consistent boxes."
                    if source == "video_frame"
                    else "Review the boxes before moving on to OCR and card lookup."
                ),
            )
        ]
        if lowest_confidence < 0.55:
            alerts.append(
                DetectorAlert(
                    level="warning",
                    message="Some detections are low confidence.",
                    suggestion="Try a flatter angle, stronger lighting, or move closer to the cards.",
                )
            )
        return alerts

    return [
        DetectorAlert(
            level="warning",
            message="No cards detected in the current frame.",
            suggestion="Center the cards, reduce glare, and make sure the full card borders are visible.",
        )
    ]
