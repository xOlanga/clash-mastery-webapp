# app/main.py
from fastapi import FastAPI
from .clash_api import get_player, get_all_cards
from .mastery import raw_mastery_progress

app = FastAPI(title="Clash Mastery Optimizer")

@app.get("/player/{player_tag}")
def player_mastery(player_tag: str):
    """Return mastery suggestions sorted by fastest completion"""
    player = get_player(player_tag)
    badges = player.get("badges", [])

    all_cards_list = get_all_cards()  # returns list of card objects
    progress = raw_mastery_progress(badges, all_cards_list)

    # Sort by pointsToNext ascending (fastest to complete first)
    progress.sort(key=lambda x: x["pointsToNext"])

    return {
        "player": player["name"],
        "tag": player["tag"],
        "suggestions": progress
    }

@app.get("/player/{player_tag}/raw")
def player_mastery_raw(player_tag: str):
    """Return raw mastery progress per card, per task set (no scoring)"""
    player = get_player(player_tag)
    badges = player.get("badges", [])

    all_cards_list = get_all_cards()  # already a list
    progress = raw_mastery_progress(badges, all_cards_list)

    return {
        "player": player["name"],
        "tag": player["tag"],
        "mastery": progress
    }

@app.get("/cards")
def fetch_all_cards():
    """Return all card metadata from Clash Royale API"""
    return get_all_cards()
