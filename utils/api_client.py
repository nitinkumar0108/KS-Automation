import requests
from utils.config_reader import get_config

BASE_URL = get_config("api", "base_url")

def get(endpoint, headers=None):
    return requests.get(
        f"{BASE_URL}{endpoint}"
    )

def post(endpoint, payload, headers=None):
    return requests.post(
        f"{BASE_URL}{endpoint}",
        json=payload,
        headers=headers
    )
