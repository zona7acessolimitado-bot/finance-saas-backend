import requests
from requests.auth import HTTPBasicAuth
from datetime import datetime
import pytest

BASE_URL = "http://localhost:8000"
AUTH_USERNAME = "franciscoprodutos92@gmail.com"
AUTH_PASSWORD = "123456"
TIMEOUT = 30

def test_create_transaction_with_valid_data():
    auth = HTTPBasicAuth(AUTH_USERNAME, AUTH_PASSWORD)
    headers = {"Content-Type": "application/json"}

    # First, create an account to get a valid accountId
    account_payload = {
        "name": "Test Account for Transaction",
        "type": "checking",
        "balance": 1000.0,
        "limit": 0
    }
    account_id = None
    transaction_id = None

    try:
        account_resp = requests.post(
            f"{BASE_URL}/accounts",
            json=account_payload,
            auth=auth,
            headers=headers,
            timeout=TIMEOUT
        )
        assert account_resp.status_code == 201, f"Account creation failed: {account_resp.text}"
        account_data = account_resp.json()
        account_id = account_data.get("id")
        assert account_id is not None, "Account ID not returned in response"

        # Now create a transaction with all required fields
        transaction_payload = {
            "amount": 150.75,
            "description": "Salary Payment",
            "type": "income",
            "category": "Salary",
            "accountId": account_id,
            "date": datetime.utcnow().isoformat() + "Z"
        }

        transaction_resp = requests.post(
            f"{BASE_URL}/transactions",
            json=transaction_payload,
            auth=auth,
            headers=headers,
            timeout=TIMEOUT
        )
        assert transaction_resp.status_code == 201, f"Transaction creation failed: {transaction_resp.text}"
        transaction_data = transaction_resp.json()
        transaction_id = transaction_data.get("id")
        assert transaction_id is not None, "Transaction ID not returned in response"

    finally:
        # Clean up transaction
        if transaction_id:
            try:
                del_resp = requests.delete(
                    f"{BASE_URL}/transactions/{transaction_id}",
                    auth=auth,
                    headers=headers,
                    timeout=TIMEOUT
                )
                assert del_resp.status_code == 200 or del_resp.status_code == 204
            except Exception:
                pass
        # Clean up account
        if account_id:
            try:
                del_acc_resp = requests.delete(
                    f"{BASE_URL}/accounts/{account_id}",
                    auth=auth,
                    headers=headers,
                    timeout=TIMEOUT
                )
                assert del_acc_resp.status_code == 200 or del_acc_resp.status_code == 204
            except Exception:
                pass

test_create_transaction_with_valid_data()