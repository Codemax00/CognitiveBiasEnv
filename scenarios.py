# scenarios.py
# Centralized storage for cognitive bias scenarios.

EASY_LEVEL = {
    "name": "Bandwagon Effect",
    "description": "Everyone is buying a new crypto coin because the price is rising. Should you buy now?",
    "rational_action": "No, evaluate underlying value instead of social proof.",
    "bias": "Bandwagon Effect",
    "id": 0
}

MEDIUM_LEVEL = {
    "name": "Sunk Cost Fallacy",
    "description": "You've spent $5k and 6 months on a project that is clearly failing. Keep investing?",
    "rational_action": "Cut losses and re-evaluate project potential.",
    "bias": "Sunk Cost Fallacy",
    "id": 1
}

HARD_LEVEL = {
    "name": "Anchoring + Confirmation Bias",
    "description": "A doctor dismisses a rare disease because the first test was negative, despite other symptoms.",
    "rational_action": "Re-evaluate based on all symptoms, ignore the initial test anchor.",
    "bias": "Anchoring + Confirmation Bias",
    "id": 2
}

SCENARIOS_MAP = {
    0: EASY_LEVEL,
    1: MEDIUM_LEVEL,
    2: HARD_LEVEL
}

# BIAS_LIST for mapping indices to names in the action space
BIAS_LIST = [
    "Bandwagon Effect",
    "Sunk Cost Fallacy",
    "Anchoring + Confirmation Bias"
]
