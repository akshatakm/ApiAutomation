import pytest

@pytest.fixture(scope="session")
def auth_headers():
    # You can enhance this to get a fresh token before each session
    from config import config
    return config.HEADERS
