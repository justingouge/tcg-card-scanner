import pytest
from fastapi.testclient import TestClient
from app import app

@pytest.fixture
def client():
    """Test client for FastAPI app."""
    return TestClient(app)

@pytest.fixture
def sample_image_bytes():
    """Sample image bytes for testing."""
    # Create a minimal valid image for testing
    import io
    from PIL import Image

    # Create a small test image
    img = Image.new('RGB', (100, 100), color='red')
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='JPEG')
    img_byte_arr.seek(0)
    return img_byte_arr.getvalue()