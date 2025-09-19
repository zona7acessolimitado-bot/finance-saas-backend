import requests
from requests.auth import HTTPBasicAuth
import uuid

BASE_URL = "http://localhost:8000"
AUTH = HTTPBasicAuth("franciscoprodutos92@gmail.com", "123456")
TIMEOUT = 30

def test_update_account_with_valid_id():
    headers = {
        "Content-Type": "application/json"
    }
    # First, create a new account to ensure a valid account_id is available
    create_payload = {
        "name": f"Test Account {uuid.uuid4()}",
        "type": "checking",
        "balance": 1000.0,
        "limit": 500.0
    }
    account_id = None
    try:
        create_response = requests.post(
            f"{BASE_URL}/accounts",
            auth=AUTH,
            headers=headers,
            json=create_payload,
            timeout=TIMEOUT
        )
        assert create_response.status_code == 201, f"Account creation failed: {create_response.text}"
        account_data = create_response.json()
        # Assuming the response returns the created account data with an 'id' field
        if "id" in account_data:
            account_id = account_data["id"]
        elif "account_id" in account_data:
            account_id = account_data["account_id"]
        else:
            # fallback: try to parse location header for ID if any
            location = create_response.headers.get("Location", "")
            if location:
                account_id = location.rstrip("/").split("/")[-1]
            else:
                raise AssertionError("Account ID not found in creation response")
        
        update_payload = {
            "name": f"Updated Account {uuid.uuid4()}",
            "type": "savings",
            "balance": 2500.25,
            "limit": 1000.0
        }
        update_response = requests.put(
            f"{BASE_URL}/accounts/{account_id}",
            auth=AUTH,
            headers=headers,
            json=update_payload,
            timeout=TIMEOUT
        )
        assert update_response.status_code == 200, f"Account update failed: {update_response.text}"

        # Optionally, verify if returned data matches update_payload
        updated_account = update_response.json()
        for key in update_payload:
            assert key in updated_account, f"Updated account missing field '{key}'"
            # For balance and limit, allow float comparison tolerance
            if isinstance(update_payload[key], float):
                assert abs(updated_account[key] - update_payload[key]) < 0.0001, f"Field '{key}' mismatch"
            else:
                assert updated_account[key] == update_payload[key], f"Field '{key}' mismatch"
    finally:
        # Clean up by deleting the account if created
        if account_id:
            try:
                delete_response = requests.delete(
                    f"{BASE_URL}/accounts/{account_id}",
                    auth=AUTH,
                    timeout=TIMEOUT
                )
                assert delete_response.status_code == 200, f"Cleanup delete failed: {delete_response.text}"
            except Exception:
                pass

test_update_account_with_valid_id()