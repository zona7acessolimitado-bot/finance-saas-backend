import requests
from requests.auth import HTTPBasicAuth

def test_get_dashboard_health_status():
    base_url = "http://localhost:8000"
    endpoint = "/health"
    timeout = 30
    username = "franciscoprodutos92@gmail.com"
    password = "123456"

    try:
        response = requests.get(
            f"{base_url}{endpoint}",
            auth=HTTPBasicAuth(username, password),
            timeout=timeout
        )
    except requests.RequestException as e:
        assert False, f"Request to {endpoint} failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    
    try:
        data = response.json()
    except ValueError:
        assert False, "Response is not a valid JSON"

    assert "status" in data, "'status' key missing in response"
    assert isinstance(data["status"], str), "'status' should be a string"

    required_counts = ["users_count", "accounts_count", "transactions_count", "categories_count"]
    for count_key in required_counts:
        assert count_key in data, f"'{count_key}' key missing in response"
        assert isinstance(data[count_key], int), f"'{count_key}' should be an integer"

test_get_dashboard_health_status()