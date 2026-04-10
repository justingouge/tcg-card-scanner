from pathlib import Path
from re import split
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
DATA_YAML = ROOT / "datasets/card_detection/training/dataset.yaml"
BASE_WEIGHTS = ROOT / "backend/ml_models/yolov8m.pt"
OUT_DIR = ROOT / "backend/ml_models/trained_detector"

def main():
    model = YOLO(BASE_WEIGHTS)
    model.train(
        data=str(DATA_YAML),
        epochs=100,
        batch=16,
        imgsz=1024,
        workers=4,
        project=str(OUT_DIR),
        name="card_detector",
        patience=20,
        pretrained=True,
        #exist_ok=True,
    )   
    
    model.val(data=str(DATA_YAML), split="val")
    
if __name__ == "__main__":  
    main()