from utils.api_client import get

def test_get_user():


    response = get("/users")
    data = response.json()
    assert response.status_code == 200
    assert len(data) > 0
    assert data[0]["id"] == 1
