# app/mastery.py
from .rewards import MASTERY_REWARDS

def raw_mastery_progress(player_badges: list, all_cards: list):
    """
    Returns raw mastery progress per card, per task set, without scoring.
    Each card may have 1-3 task sets depending on its rarity.
    Includes rewards for each task set.
    """
    print("Badges:", [b["name"] for b in player_badges])

    # Normalize card names from the API: remove spaces, lowercase
    card_rarity_map = {
        card["name"].replace(" ", "").lower(): card["rarity"]
        for card in all_cards
    }

    # Keep original names for display
    card_name_display_map = {
        card["name"].replace(" ", "").lower(): card["name"]
        for card in all_cards
    }

    result = []

    for badge in player_badges:
        name = badge.get("name", "")
        if not name.startswith("Mastery"):
            continue

        # Normalize badge name to match card names
        card_key = name.replace("Mastery", "").lower()

        rarity = card_rarity_map.get(card_key)
        if not rarity:
            continue

        # Get task sets for this card's rarity
        task_sets = MASTERY_REWARDS.get(rarity, [])

        level = badge.get("level", 0)
        max_level = badge.get("maxLevel", 0)
        progress = badge.get("progress", 0)
        target = badge.get("target", None)
        points_to_next = max(target - progress, 0) if target is not None else 0

        result.append({
            "card": card_name_display_map.get(card_key, card_key),
            "rarity": rarity,
            "currentLevel": level,
            "maxLevel": max_level,
            "points": progress,
            "pointsToNext": points_to_next,
            "taskSets": task_sets
        })

    return result
