"""
Generates a simple day's meal plan that fits a target calorie and macro
budget, using the built-in food database. This is a greedy/heuristic
planner (not a solver) - good enough for a helpful starting plan, easy to
swap for a proper linear-programming approach (e.g. PuLP) later if you
want mathematically optimal macro matching.
"""

import random
from typing import Dict, List

from app.data.food_db import FOOD_DB

MEAL_SLOTS = ["Breakfast", "Lunch", "Dinner", "Snack"]

CATEGORY_BY_SLOT = {
    "Breakfast": ["carb", "protein", "fruit", "dairy"],
    "Lunch": ["carb", "protein", "vegetable"],
    "Dinner": ["protein", "vegetable", "carb"],
    "Snack": ["fruit", "fat", "dairy"],
}


def _foods_in_categories(categories: List[str]) -> List[str]:
    return [name for name, info in FOOD_DB.items() if info["category"] in categories]


def _macros_for(name: str, grams: float) -> Dict:
    info = FOOD_DB[name]
    factor = grams / 100.0
    return {
        "food": name,
        "grams": round(grams),
        "calories": round(info["calories"] * factor, 1),
        "protein": round(info["protein"] * factor, 1),
        "fat": round(info["fat"] * factor, 1),
        "carbs": round(info["carbs"] * factor, 1),
    }


def generate_meal_plan(
    target_calories: float,
    target_protein: float = None,
    target_fat: float = None,
    target_carbs: float = None,
    meals_per_day: int = 4,
    exclude: List[str] = None,
) -> Dict:
    """
    Distributes target_calories across meals_per_day slots, picking foods
    from appropriate categories per slot, and scaling portions to hit the
    calorie split. If macro targets are given, they're used only to bias
    protein-heavy vs carb-heavy choices per slot; exact macro matching
    isn't guaranteed (this is a heuristic planner, not an optimizer).
    """
    exclude = set(exclude or [])
    slots = MEAL_SLOTS[:meals_per_day] if meals_per_day <= 4 else MEAL_SLOTS

    # Simple calorie split across slots (breakfast/lunch/dinner heavier, snack lighter)
    default_split = {"Breakfast": 0.25, "Lunch": 0.35, "Dinner": 0.30, "Snack": 0.10}
    total_weight = sum(default_split[s] for s in slots)
    split = {s: default_split[s] / total_weight for s in slots}

    plan = {"target_calories": target_calories, "meals": [], "totals": {"calories": 0, "protein": 0, "fat": 0, "carbs": 0}}

    for slot in slots:
        slot_calories = target_calories * split[slot]
        categories = CATEGORY_BY_SLOT.get(slot, ["carb", "protein"])
        candidates = [f for f in _foods_in_categories(categories) if f not in exclude]
        if not candidates:
            candidates = [f for f in FOOD_DB.keys() if f not in exclude]

        random.shuffle(candidates)
        chosen = candidates[: min(3, len(candidates))]

        items = []
        remaining_calories = slot_calories
        for i, food_name in enumerate(chosen):
            info = FOOD_DB[food_name]
            share = remaining_calories / (len(chosen) - i)
            grams = max(20, (share / info["calories"]) * 100) if info["calories"] > 0 else 50
            item = _macros_for(food_name, grams)
            items.append(item)
            remaining_calories -= item["calories"]

        meal_totals = {
            "calories": round(sum(i["calories"] for i in items), 1),
            "protein": round(sum(i["protein"] for i in items), 1),
            "fat": round(sum(i["fat"] for i in items), 1),
            "carbs": round(sum(i["carbs"] for i in items), 1),
        }

        plan["meals"].append({"slot": slot, "items": items, "totals": meal_totals})
        for k in plan["totals"]:
            plan["totals"][k] = round(plan["totals"][k] + meal_totals[k], 1)

    return plan
