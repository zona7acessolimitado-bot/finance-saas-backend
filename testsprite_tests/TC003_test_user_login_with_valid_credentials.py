import requests
from requests.auth import HTTPBasicAuth

def test_user_login_with_valid_credentials():
    base_url = "http://localhost:8000"
    login_endpoint = f"{base_url}/auth/signin"
    email = "franciscoprodutos92@gmail.com"
    password = "123456"
    headers = {
        "Content-Type": "application/json"
    }
    payload = {
        "email": email,
        "password": password
    }
    try:
        response = requests.post(login_endpoint, json=payload, headers=headers, timeout=30)
    except requests.RequestException as e:
        assert False, f"Request failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    # Optionally check response content for expected fields (like token or user data)
    try:
        data = response.json()
    except ValueError:
        assert False, "Response is not in JSON format"

    # Basic verification that the response contains something relevant to a successful login
    assert "token" in data or "user" in data, "Response JSON does not contain expected login success keys"

test_user_login_with_valid_credentials()