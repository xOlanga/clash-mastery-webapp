# app/rewards.py

# Maps rarity -> list of 3 task sets -> each task set is list of 3 reward dicts
# Rewards include gold, gems, cards, wildcards
MASTERY_REWARDS = {
    "Common": [
        [
            {"cards": {"Common": 200}},
            {"gold": 2000},
            {"gems": 100}
        ],
        [
            {"gold": 3000},
            {"wildcards": {"Common": 200}},
            {"gold": 5000}
        ],
        [
            {"gold": 6000},
            {"gold": 8000},
            {"gold": 10000}
        ]
    ],
    "Rare": [
        [
            {"cards": {"Rare": 100}},
            {"gold": 4000},
            {"gems": 100}
        ],
        [
            {"gold": 6000},
            {"wildcards": {"Rare": 100}},
            {"gold": 9000}
        ],
        [
            {"gold": 6000},
            {"gold": 8000},
            {"gold": 10000}
        ]
    ],
    "Epic": [
        [
            {"cards": {"Epic": 20}},
            {"gold": 6000},
            {"gems": 100}
        ],
        [
            {"gold": 9000},
            {"wildcards": {"Epic": 20}},
            {"gold": 15000}
        ],
        [
            {"gold": 6000},
            {"gold": 8000},
            {"gold": 10000}
        ]
    ],
    "Legendary": [
        [
            {"cards": {"Legendary": 2}},
            {"gold": 8000},
            {"gems": 100}
        ],
        [
            {"gold": 12000},
            {"wildcards": {"Legendary": 2}},
            {"gold": 18000}
        ],
        [
            {"gold": 6000},
            {"gold": 8000},
            {"gold": 10000}
        ]
    ],
    "Champion": [
        [
            {"cards": {"Champion": 1}},
            {"gold": 10000},
            {"gems": 100}
        ],
        [
            {"gold": 15000},
            {"gems": 100},
            {"gold": 25000}
        ]
        # No 3rd set for Champion
    ]
}

