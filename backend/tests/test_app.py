import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_root_endpoint():
    """Test the root endpoint returns welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the TCG Card Scanner API!"}

def test_scan_root_endpoint():
    """Test the scan root endpoint."""
    response = client.get("/scan/")
    assert response.status_code == 200
    assert response.json() == {"message": "Scan endpoint"}

def test_scan_cards_endpoint(sample_image_bytes):
    """Test the scan cards endpoint with sample image."""
    files = {"file": ("test.jpg", sample_image_bytes, "image/jpeg")}
    response = client.post("/scan/scan", files=files)

    # Should return 200 even if no cards detected
    assert response.status_code == 200
    data = response.json()
    assert "cards" in data
    assert isinstance(data["cards"], list)

def test_scan_cards_invalid_file():
    """Test scan cards endpoint with invalid file."""
    files = {"file": ("test.txt", b"not an image", "text/plain")}
    response = client.post("/scan/scan", files=files)

    # Should handle invalid image gracefully
    assert response.status_code in [200, 400]  # Either succeeds with empty results or fails