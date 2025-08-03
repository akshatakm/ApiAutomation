import requests
from config import config

def get(endpoint, headers=None, params=None):
    # Ensure proper URL construction with leading slash
    if not endpoint.startswith('/'):
        endpoint = '/' + endpoint
    return requests.get(
        f"{config.BASE_URL}{endpoint}",
        headers=headers or config.HEADERS,
        params=params
    )

def post(endpoint, data=None, headers=None):
    # Ensure proper URL construction with leading slash
    if not endpoint.startswith('/'):
        endpoint = '/' + endpoint
    return requests.post(
        f"{config.BASE_URL}{endpoint}",
        headers=headers or config.HEADERS,
        json=data
    )

# Add put, delete, patch similarly
