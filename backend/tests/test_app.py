from fastapi.testclient import TestClient
from app import app
from services.card_detector import InvalidImageError

client = TestClient(app)


class FakeDetector:
    def detect_from_bytes(self, image_bytes, persist_crops=False):
        if image_bytes == b"not an image":
            raise InvalidImageError("Unable to decode the uploaded image")

        return {
            "cards": [
                {
                    "class_id": 0,
                    "label": "card",
                    "detection_confidence": 0.91,
                    "bbox": {"x1": 10.0, "y1": 20.0, "x2": 80.0, "y2": 90.0},
                    "crop_path": None,
                }
            ],
            "image_width": 100,
            "image_height": 100,
            "processing_ms": 12.5,
        }


def install_fake_detector(monkeypatch):
    monkeypatch.setattr("routes.scan.get_card_detector", lambda: FakeDetector())

def test_root_endpoint():
    """Test the root endpoint returns welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the TCG Card Scanner API! Use POST /scan to upload an image."
    }

def test_scan_root_endpoint():
    """Test the scan root endpoint."""
    response = client.get("/scan/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the TCG Card Scanner API! Use POST /scan or /scan/detect with an image or video frame."
    }

def test_scan_cards_endpoint(sample_image_bytes, monkeypatch):
    """Test the scan cards endpoint with sample image."""
    install_fake_detector(monkeypatch)
    files = {"file": ("test.jpg", sample_image_bytes, "image/jpeg")}
    response = client.post("/scan", files=files)

    assert response.status_code == 200
    data = response.json()
    assert "cards" in data
    assert isinstance(data["cards"], list)
    assert data["image_width"] == 100
    assert data["source"] == "image"
    assert data["alerts"]

def test_scan_cards_live_frame(sample_image_bytes, monkeypatch):
    """Test the scan endpoint for live video frames."""
    install_fake_detector(monkeypatch)
    files = {"file": ("frame.jpg", sample_image_bytes, "image/jpeg")}
    response = client.post("/scan/detect", files=files, data={"source": "video_frame"})

    assert response.status_code == 200
    data = response.json()
    assert data["source"] == "video_frame"
    assert data["cards"][0]["bbox"]["x1"] == 10.0

def test_scan_cards_invalid_file(monkeypatch):
    """Test scan cards endpoint with invalid file."""
    install_fake_detector(monkeypatch)
    files = {"file": ("test.txt", b"not an image", "text/plain")}
    response = client.post("/scan", files=files)

    assert response.status_code == 400