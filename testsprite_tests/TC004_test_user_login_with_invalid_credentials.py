import requests
from requests.auth import HTTPBasicAuth

def test_user_login_with_invalid_credentials():
    base_url = "http://localhost:8000"
    endpoint = "/auth/signin"
    url = base_url + endpoint

    # Invalid credentials (wrong password)
    payload = {
        "email": "franciscoprodutos92@gmail.com",
        "password": "wrongpassword123"
    }
    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        # We expect 401 Unauthorized status
        assert response.status_code == 401, f"Expected status 401, got {response.status_code}"
    except requests.exceptions.RequestException as e:
        assert False, f"Request failed: {e}"

test_user_login_with_invalid_credentials()