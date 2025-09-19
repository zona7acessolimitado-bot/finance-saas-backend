import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30

# Assuming there is a test user for auth
TEST_USER_EMAIL = "testuser@example.com"
TEST_USER_PASSWORD = "testpassword"

def get_auth_token():
    url = f"{BASE_URL}/auth/signin"
    headers = {"Content-Type": "application/json"}
    payload = {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD
    }
    response = requests.post(url, json=payload, headers=headers, timeout=TIMEOUT)
    assert response.status_code == 200, f"Authentication failed with status code {response.status_code}"
    data = response.json()
    # Assuming the token is returned in 'token' field
    token = data.get('token')
    assert token is not None, "Authentication response does not contain token"
    return token

def test_create_account_with_valid_data():
    token = get_auth_token()
    url = f"{BASE_URL}/accounts"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }
    payload = {
        "name": "Test Account",
        "type": "checking"
    }

    response = None
    account_id = None

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=TIMEOUT)
        assert response.status_code == 201, f"Expected status code 201, got {response.status_code}"
        response_data = response.json()
        # Assuming the API returns the created account details including its id
        account_id = response_data.get("id") or response_data.get("accountId") or response_data.get("account_id")
        assert account_id is not None, "Response does not contain account ID"
    finally:
        if account_id:
            # Cleanup: delete the created account
            delete_url = f"{BASE_URL}/accounts/{account_id}"
            try:
                del_response = requests.delete(delete_url, headers={"Authorization": f"Bearer {token}"}, timeout=TIMEOUT)
                # It is allowed that delete might fail, but we try best effort
                if del_response.status_code != 200:
                    print(f"Warning: Failed to delete account {account_id}, status code: {del_response.status_code}")
            except Exception as e:
                print(f"Warning: Exception when deleting account {account_id}: {e}")

test_create_account_with_valid_data()
