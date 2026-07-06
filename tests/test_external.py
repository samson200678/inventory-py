import pytest
from unittest.mock import patch, Mock
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from api_service import fetch_from_openfoodfacts

def test_fetch_valid_barcode():
    """Test that a valid barcode returns product data"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Test Milk",
            "brands": "Test Brand",
            "ingredients_text": "Water, milk",
            "categories": "Dairy",
            "image_url": "http://test.com/image.jpg"
        }
    }

    with patch("api_service.requests.get", return_value=mock_response):
        result = fetch_from_openfoodfacts("1234567890")
        assert result is not None
        assert result["product_name"] == "Test Milk"
        assert result["brands"] == "Test Brand"

def test_fetch_invalid_barcode():
    """Test that invalid barcode returns None"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"status": 0}

    with patch("api_service.requests.get", return_value=mock_response):
        result = fetch_from_openfoodfacts("0000000000")
        assert result is None

def test_fetch_api_failure():
    """Test that API failure returns None gracefully"""
    import requests
    with patch("api_service.requests.get", side_effect=requests.exceptions.RequestException):
        result = fetch_from_openfoodfacts("1234567890")
        assert result is None