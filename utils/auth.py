import requests
from utils.config_reader import get_config

# def get_id():
#     url = get_config("api", "base_url")


#     response = requests.get(url)
#     return response.json()["id"]

def get_bearer_token():
    url = get_config("auth", "token_url")

    payload = {
        "client_id": get_config("auth", "client_id"),
        "client_secret": get_config("auth", "client_secret"),
        "grant_type": "client_credentials"
    }

    response = requests.post(url, data=payload)
    response.raise_for_status()

    return response.json()["access_token"]