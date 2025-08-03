import pytest
from utils import requestHelper
from config import config

def test_config_loading():
    """Test that configuration is properly loaded"""
    assert hasattr(config, 'BASE_URL')
    assert hasattr(config, 'HEADERS')
    assert config.BASE_URL == "https://api.weatherstack.com"

def test_request_helper_import():
    """Test that request helper can be imported and used"""
    assert hasattr(requestHelper, 'get')
    assert hasattr(requestHelper, 'post')
    assert callable(requestHelper.get)
    assert callable(requestHelper.post)

def test_api_base_endpoint():
    """Test that the API base endpoint is accessible"""
    response = requestHelper.get("/")
    # Should get some response (even if it's an error)
    assert response.status_code in [200, 401, 403, 404, 405]

def test_api_without_authentication():
    """Test API behavior without authentication"""
    response = requestHelper.get("/current")
    # Should return 200 with error message about missing API key
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    # Should contain error information
    assert "error" in data or "success" in data 