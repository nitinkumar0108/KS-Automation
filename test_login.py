import requests

def test_get_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    # Validate status code
    assert response.status_code == 200

    # Validate response body
    data = response.json()
    assert len(data) > 0
    assert data[0]["id"] == 1
