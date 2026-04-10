from pathlib import Path
from pydantic.v1 import BaseSettings


class Settings(BaseSettings):
    project_root: Path = Path(__file__).resolve().parent.parent
    backend_root: Path = project_root / "backend"
    datasets_dir: Path = project_root / "datasets"
    card_crops_dir: Path = datasets_dir / "card_crops"
    raw_images_dir: Path = card_crops_dir / "raw_images"
    ml_models_dir: Path = backend_root / "ml_models"
    detector_model_path: Path = ml_models_dir / "yolov8m.pt"
    detector_confidence_threshold: float = 0.85
    detector_iou_threshold: float = 0.5
    detector_max_detections: int = 64

    class Config(BaseSettings.Config):
        env_file = ".env"


settings = Settings()