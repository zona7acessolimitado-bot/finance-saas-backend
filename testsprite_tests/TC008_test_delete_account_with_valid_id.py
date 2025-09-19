import requests

BASE_URL = "http://localhost:8000"
AUTH = ("franciscoprodutos92@gmail.com", "123456")
HEADERS = {"Content-Type": "application/json"}
TIMEOUT = 30

def test_delete_account_with_valid_id():
    create_url = f"{BASE_URL}/accounts"
    delete_url_template = f"{BASE_URL}/accounts/{{account_id}}"
    # Data to create a test account
    account_data = {
        "name": "Test Account for Deletion",
        "type": "checking",
        "balance": 1000,
        "limit": 500
    }

    account_id = None

    try:
        # Create an account to be deleted
        create_resp = requests.post(create_url, json=account_data, auth=AUTH, headers=HEADERS, timeout=TIMEOUT)
        assert create_resp.status_code == 201, f"Failed to create account, status code {create_resp.status_code}"
        created_account = create_resp.json()
        # The API might return the created account including its ID
        # Try common keys for ID
        if "id" in created_account:
            account_id = created_account["id"]
        elif "_id" in created_account:
            account_id = created_account["_id"]
        elif "account_id" in created_account:
            account_id = created_account["account_id"]
        else:
            # If no ID returned, attempt to get accounts and find created one
            get_resp = requests.get(create_url, auth=AUTH, headers=HEADERS, timeout=TIMEOUT)
            assert get_resp.status_code == 200, f"Failed to list accounts, status code {get_resp.status_code}"
            accounts = get_resp.json()
            for acc in accounts:
                if acc.get("name") == account_data["name"]:
                    account_id = acc.get("id") or acc.get("_id") or acc.get("account_id")
                    break
        assert account_id is not None, "Account ID not found after creation"

        # Delete the created account
        delete_url = delete_url_template.format(account_id=account_id)
        delete_resp = requests.delete(delete_url, auth=AUTH, headers=HEADERS, timeout=TIMEOUT)
        assert delete_resp.status_code == 200, f"Failed to delete account, status code {delete_resp.status_code}"

        # Verify account no longer exists
        get_resp_after_delete = requests.get(delete_url, auth=AUTH, headers=HEADERS, timeout=TIMEOUT)
        assert get_resp_after_delete.status_code == 404 or get_resp_after_delete.status_code == 400, (
            "Deleted account still accessible or unexpected status code"
        )

    finally:
        # Cleanup in case delete did not succeed
        if account_id is not None:
            try:
                requests.delete(delete_url_template.format(account_id=account_id), auth=AUTH, headers=HEADERS, timeout=TIMEOUT)
            except Exception:
                pass

test_delete_account_with_valid_id()