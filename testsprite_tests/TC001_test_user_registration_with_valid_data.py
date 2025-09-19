import requests
from requests.auth import HTTPBasicAuth

BASE_URL = "http://localhost:8000"
AUTH = HTTPBasicAuth("franciscoprodutos92@gmail.com", "123456")
TIMEOUT = 30

def test_user_registration_with_valid_data():
    url = f"{BASE_URL}/auth/signup"
    user_data = {
        "email": "testuser_valid_email@example.com",
        "password": "StrongPassword123!",
        "displayName": "Test User"
    }
    headers = {"Content-Type": "application/json"}

    response = requests.post(url, json=user_data, headers=headers, auth=AUTH, timeout=TIMEOUT)
    try:
        assert response.status_code == 201, f"Expected 201 Created, got {response.status_code}"
    finally:
        # Cleanup: Try to delete the created user if the API supported it.
        # Since no delete endpoint for user is given, no cleanup implemented.
        # This is a placeholder if delete user api becomes available.
        pass

test_user_registration_with_valid_data()