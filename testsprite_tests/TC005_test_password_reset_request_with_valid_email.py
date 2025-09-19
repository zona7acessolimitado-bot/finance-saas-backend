import requests
from requests.auth import HTTPBasicAuth

base_url = "http://localhost:8000"
auth_username = "franciscoprodutos92@gmail.com"
auth_password = "123456"


def test_password_reset_request_with_valid_email():
    url = f"{base_url}/auth/reset-password"
    headers = {
        "Content-Type": "application/json"
    }
    payload = {"email": auth_username}
    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            auth=HTTPBasicAuth(auth_username, auth_password),
            timeout=30,
        )
    except requests.RequestException as e:
        assert False, f"Request to {url} failed with exception: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    # Optionally verify response content if API returns any confirmation message
    # e.g. assert "email sent" in response.text.lower()
    

test_password_reset_request_with_valid_email()