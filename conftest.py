import pytest
import requests

@pytest.fixture
def api_url() -> str:
    return "https://restful-booker.herokuapp.com"

@pytest.fixture
def auth_token(api_url: str) -> str:
    payload = {
        "username": "admin",
        "password": "password123"
    }
    response = requests.post(f"{api_url}/auth", json=payload)
    return response.json()["token"]
