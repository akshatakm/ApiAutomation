# API Automation Framework

A Python-based API automation framework using pytest for testing weather API endpoints.

## Project Structure

```
APIAutomation/
├── config/
│   └── config.py          # Configuration settings and API keys
├── utils/
│   └── requestHelper.py   # HTTP request helper functions
├── tests/
│   └── weatherTest.py     # Test cases for weather API
├── conftest.py            # Pytest configuration and fixtures
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
# Activate virtual environment (if using one)
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Configure API Key

1. Get a free API key from [Weatherstack](https://weatherstack.com/)
2. Open `config/config.py`
3. Replace `YOUR_API_KEY_HERE` with your actual API key:

```python
API_KEY = "your_actual_api_key_here"
```

### 3. Run Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/weatherTest.py -v

# Run with detailed output
python -m pytest tests/ -v -s
```

```
## Test Cases

The framework includes comprehensive test cases:

- **Current Weather**: Tests current weather data retrieval
- **Invalid City**: Tests error handling for invalid city names
- **Missing API Key**: Tests API behavior without authentication
- **Endpoint Structure**: Tests basic API accessibility

## Features

- **Modular Design**: Separated configuration, utilities, and tests
- **Reusable Components**: HTTP helper functions for different request types
- **Comprehensive Testing**: Multiple test scenarios with proper error handling
- **Easy Configuration**: Centralized settings in config file
- **Pytest Integration**: Full pytest framework support with fixtures

## Usage Examples

### Making API Requests

```python
from utils import requestHelper
from config import config

# GET request
params = {"access_key": config.API_KEY, "query": "London"}
response = requestHelper.get("/current", params=params)

# POST request
data = {"key": "value"}
response = requestHelper.post("/endpoint", data=data)
```

### Adding New Tests

```python
def test_new_endpoint(auth_headers):
    params = {"access_key": config.API_KEY}
    response = requestHelper.get("/new-endpoint", params=params)
    assert response.status_code == 200
    # Add your assertions here
```

## Troubleshooting

### Common Issues

1. **"No module named pytest"**: Make sure you've activated your virtual environment and installed requirements
2. **"API key not configured"**: Update the API key in `config/config.py`
3. **Connection errors**: Check your internet connection and API endpoint availability
4. **Test failures**: Review the API documentation for correct endpoint usage

### Getting Help

- Check the [Weatherstack API Documentation](https://weatherstack.com/documentation)
- Review test output for specific error messages
- Ensure all dependencies are properly installed 