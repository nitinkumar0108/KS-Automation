
from utils.api_client import post

def test_createUserData():
    payload =   {
                "userId": 1,
                "id": 3,
                "title": "ea molestias quasi exercitationem repellat qui ipsa sit aut",
                "body": "et iusto sed quo iure\nvoluptatem occaecati omnis eligendi aut ad\nvoluptatem doloribus vel accusantium quis pariatur\nmolestiae porro eius odio et labore et velit aut"
            }

    response = post(
        "/posts",
        payload
    )

    assert response.status_code == 201
    assert response.json()["title"] == "ea molestias quasi exercitationem repellat qui ipsa sit aut"
