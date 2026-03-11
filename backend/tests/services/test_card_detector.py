import pytest
import tempfile
import os
from PIL import Image
import io
from services.card_detector import detect_cards

def test_detect_cards_with_valid_image():
    """Test card detection with a valid image."""
    # Create a test image
    img = Image.new('RGB', (400, 300), color='blue')
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='JPEG')
    img_byte_arr.seek(0)
    image_bytes = img_byte_arr.getvalue()

    # Test that function runs without crashing
    result = detect_cards(image_bytes)
    assert isinstance(result, list)

    # Clean up any created card crop files
    for card in result:
        if 'image_path' in card and os.path.exists(card['image_path']):
            os.unlink(card['image_path'])

def test_detect_cards_with_invalid_data():
    """Test card detection with invalid image data."""
    with pytest.raises(ValueError, match="Invalid image data"):
        detect_cards(b"not an image")

def test_detect_cards_with_empty_data():
    """Test card detection with empty data."""
    with pytest.raises(ValueError, match="Invalid image data"):
        detect_cards(b"")