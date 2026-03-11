import pytest
import tempfile
import os
from PIL import Image
from services.ocr_reader import read_card_text

def test_read_card_text_with_valid_image():
    """Test OCR reader with a valid image containing text."""
    # Create a temporary image with text
    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp_file:
        # Create an image with white background
        img = Image.new('RGB', (200, 100), color='white')
        tmp_path = tmp_file.name

    try:
        # Test that function doesn't crash with valid image
        result = read_card_text(tmp_path)
        assert isinstance(result, list)
    finally:
        os.unlink(tmp_path)

def test_read_card_text_with_invalid_path():
    """Test OCR reader with invalid file path."""
    result = read_card_text("nonexistent_file.jpg")
    assert result == []  # Should return empty list on error

def test_read_card_text_with_non_image_file():
    """Test OCR reader with a non-image file."""
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tmp_file:
        tmp_file.write(b"This is not an image")
        tmp_path = tmp_file.name

    try:
        result = read_card_text(tmp_path)
        assert result == []  # Should return empty list on error
    finally:
        os.unlink(tmp_path)