import requests
from .config import CLASH_API_KEY, CLASH_API_BASE

HEADERS = {
    "Authorization": f"Bearer {CLASH_API_KEY}"
}

def get_player(player_tag: str):
    if not CLASH_API_KEY:
        raise RuntimeError("CLASH_API_KEY not set")

    # URL encode the tag
    tag = player_tag.replace("#", "%23")
    url = f"{CLASH_API_BASE}/players/{tag}"

    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()  # raises exception if API returns 4xx/5xx
    return response.json()

def get_all_cards():
    """
    Fetch all cards from the Clash Royale API.
    Returns a list of card objects.
    """
    url = f"{CLASH_API_BASE}/cards"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.json()["items"]  # <-- Use ["items"] to get the actual card list

