from typing import List, Literal, Optional

from pydantic import BaseModel, Field


class DetectorAlert(BaseModel):
    level: Literal["info", "warning", "error"]
    message: str
    suggestion: Optional[str] = None


class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float


class DetectedCard(BaseModel):
    class_id: int
    label: str
    detection_confidence: float
    bbox: BoundingBox
    crop_path: str
    game: Optional[str] = None
    game_confidence: Optional[float] = None
    ocr_text: List[str] = Field(default_factory=list)
    set_code: Optional[str] = None
    card_number: Optional[str] = None
    name: Optional[str] = None
    rarity: Optional[str] = None    
    condition: Optional[str] = None
    external_card_id: Optional[str] = None
    price: Optional[float] = None
    
class ScanResult(BaseModel):
    source: Literal["image", "video_frame"]
    image_width: int
    image_height: int
    processing_ms: float
    cards: List[DetectedCard] = Field(default_factory=list)
    alerts: List[DetectorAlert] = Field(default_factory=list)

class DetectorErrorResponse(BaseModel):
    detail: str