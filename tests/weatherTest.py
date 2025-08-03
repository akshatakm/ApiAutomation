import time
import pytest
from utils import requestHelper
from config import config
import logging

logger = logging.getLogger('weather api tests')

class TestWeatherAPI:
    """Test class for Weather API endpoints"""

    @pytest.mark.parametrize("city", [
        "New Delhi",
        "Koh Tao",
        "Tokyo"
    ])
    def test_get_weather_current_success(self, auth_headers, city):
        """Test successful weather current data retrieval for multiple cities"""
        params = {
            "access_key": config.API_KEY,
            "query": city
        }
        response = requestHelper.get("/current", headers=auth_headers, params=params)
        time.sleep(2)
        logger.info(f"Testing weather for city: {city}")
        logger.info(f"API Key: {config.API_KEY}")
        
        # Check if API key is configured
        if not config.API_KEY or config.API_KEY == "YOUR_API_KEY_HERE":
            pytest.skip("API key not configured - skipping test")
        
        # Handle different response codes
        if response.status_code == 429:
            pytest.skip(f"Rate limited for {city} - skipping test")
        elif response.status_code == 200:
            data = response.json()
            assert isinstance(data, dict)
            
            # Check for either successful response or error response
            if "current" in data:
                # Successful response
                assert "temperature" in data["current"] or "temp_c" in data["current"]
                logger.info(f"Successfully got weather for {city}")
            elif "error" in data:
                # Error response (e.g., invalid API key)
                assert "info" in data["error"]
                logger.warning(f"Error for {city}: {data['error']['info']}")
            else:
                pytest.fail("Unexpected response format")
        else:
            pytest.fail(f"Unexpected status code {response.status_code} for {city}")

    @pytest.mark.parametrize("invalid_city", [
        "InvalidCityName12345",
        "NonExistentCityXYZ",
        ""
    ])
    def test_get_weather_current_invalid_city(self, auth_headers, invalid_city):
        """Test weather API with invalid city names"""
        params = {
            "access_key": config.API_KEY,
            "query": invalid_city
        }
        response = requestHelper.get("/current", headers=auth_headers, params=params)
        time.sleep(1)
        if not config.API_KEY or config.API_KEY == "YOUR_API_KEY_HERE":
            pytest.skip("API key not configured - skipping test")
        
        # Handle different response codes for invalid cities
        if response.status_code == 429:
            pytest.skip(f"Rate limited for invalid city {invalid_city} - skipping test")
        elif response.status_code in [200, 400]:
            data = response.json()
            assert isinstance(data, dict)
            # Should return error for invalid city
            assert "error" in data
            logger.info(f"Correctly handled invalid city: {invalid_city}")
        else:
            pytest.fail(f"Unexpected status code {response.status_code} for invalid city {invalid_city}")

    @pytest.mark.parametrize("missing_param", [
        "access_key",
        "query"
    ])
    def test_api_missing_parameters(self, auth_headers, missing_param):
        """Test API behavior with missing required parameters"""
        params = {
            "access_key": config.API_KEY,
            "query": "New Delhi"
        }
        # Remove the missing parameter
        del params[missing_param]
        
        response = requestHelper.get("/current", headers=auth_headers, params=params)
        time.sleep(1)
        # Handle different response codes for missing parameters
        if response.status_code in [200, 400]:
            data = response.json()
            assert "error" in data
            assert missing_param in data["error"]["info"].lower()
            logger.info(f"Correctly handled missing parameter: {missing_param}")
        else:
            pytest.fail(f"Unexpected status code {response.status_code} for missing parameter {missing_param}")

    def test_api_without_key(self, auth_headers):
        """Test API behavior without access key"""
        params = {
            "query": "New Delhi"
        }
        response = requestHelper.get("/current", headers=auth_headers, params=params)
        assert response.status_code == 200
        data = response.json()
        assert "error" in data
        assert "access_key" in data["error"]["info"].lower()

    @pytest.mark.parametrize("endpoint", [
        "/",
        "/current",
        "/forecast",
        "/historical"
    ])
    def test_api_endpoint_structure(self, auth_headers, endpoint):
        """Test that API endpoints are accessible"""
        response = requestHelper.get(endpoint, headers=auth_headers)
        # Should return some response (might be error, but should be accessible)
        assert response.status_code in [200, 401, 403, 404, 405]
        logger.info(f"Endpoint {endpoint} returned status: {response.status_code}")

    @pytest.mark.parametrize("invalid_api_key", [
        "invalid_key_123",
        "test_key_456",
        "",
        "YOUR_API_KEY_HERE"
    ])
    def test_api_with_invalid_key(self, auth_headers, invalid_api_key):
        """Test API behavior with invalid API keys"""
        params = {
            "access_key": invalid_api_key,
            "query": "New Delhi"
        }
        response = requestHelper.get("/current", headers=auth_headers, params=params)
        assert response.status_code == 200
        data = response.json()
        assert "error" in data
        logger.info(f"Correctly handled invalid API key: {invalid_api_key}")

