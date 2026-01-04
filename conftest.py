import pytest
from utils.auth import get_bearer_token

@pytest.fixture(scope="session")
def auth_headers():
    token = get_bearer_token()
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    

# @pytest.fixture(scope="session")
# def user_id_headers():
#     userId = get_id()
#     return {
#         "ID": f"ID is {userId}",
#         "Content-Type": "application/json"
#     }