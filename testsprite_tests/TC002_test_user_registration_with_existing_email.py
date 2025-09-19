import requests
from requests.auth import HTTPBasicAuth

BASE_URL = "http://localhost:8000"
AUTH = HTTPBasicAuth("franciscoprodutos92@gmail.com", "123456")
TIMEOUT = 30

def test_user_registration_with_existing_email():
    url = f"{BASE_URL}/auth/signup"
    existing_email = "franciscoprodutos92@gmail.com"
    payload = {
        "email": existing_email,
        "password": "AnyPassword123!",
        "displayName": "Test User"
    }
    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, auth=AUTH, timeout=TIMEOUT)
    except requests.RequestException as e:
        assert False, f"Request to {url} failed: {e}"

    # Assert that trying to register with an existing email returns 409 Conflict
    assert response.status_code == 409, f"Expected status code 409 but got {response.status_code}. Response text: {response.text}"

test_user_registration_with_existing_email()