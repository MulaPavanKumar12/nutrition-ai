"""
Small built-in nutrition database, used for:
1. The "select food from a list" path (no AI image call needed).
2. The meal-plan generator, which needs a pool of foods with known macros
   to assemble plans that hit a target calorie/macro budget.

All values are per 100g edible portion. This is intentionally a compact
starter set - swap in a full nutrition API (USDA FoodData Central, Edamam,
Nutritionix, etc.) for production-grade coverage.
"""

FOOD_DB = {
    "Rice (cooked)": {"calories": 130, "protein": 2.7, "fat": 0.3, "carbs": 28, "category": "carb"},
    "Chapati / Roti": {"calories": 297, "protein": 9.5, "fat": 6.9, "carbs": 50, "category": "carb"},
    "Brown Rice (cooked)": {"calories": 111, "protein": 2.6, "fat": 0.9, "carbs": 23, "category": "carb"},
    "Oats": {"calories": 389, "protein": 16.9, "fat": 6.9, "carbs": 66, "category": "carb"},
    "Sweet Potato": {"calories": 86, "protein": 1.6, "fat": 0.1, "carbs": 20, "category": "carb"},
    "Whole Wheat Bread": {"calories": 247, "protein": 13, "fat": 3.4, "carbs": 41, "category": "carb"},

    "Chicken Breast (grilled)": {"calories": 165, "protein": 31, "fat": 3.6, "carbs": 0, "category": "protein"},
    "Eggs (boiled)": {"calories": 155, "protein": 13, "fat": 11, "carbs": 1.1, "category": "protein"},
    "Salmon (grilled)": {"calories": 208, "protein": 20, "fat": 13, "carbs": 0, "category": "protein"},
    "Paneer": {"calories": 265, "protein": 18, "fat": 20, "carbs": 6, "category": "protein"},
    "Tofu": {"calories": 76, "protein": 8, "fat": 4.8, "carbs": 1.9, "category": "protein"},
    "Greek Yogurt": {"calories": 59, "protein": 10, "fat": 0.4, "carbs": 3.6, "category": "protein"},
    "Lentils (cooked)": {"calories": 116, "protein": 9, "fat": 0.4, "carbs": 20, "category": "protein"},
    "Chickpeas (cooked)": {"calories": 164, "protein": 8.9, "fat": 2.6, "carbs": 27, "category": "protein"},

    "Broccoli": {"calories": 34, "protein": 2.8, "fat": 0.4, "carbs": 7, "category": "vegetable"},
    "Spinach": {"calories": 23, "protein": 2.9, "fat": 0.4, "carbs": 3.6, "category": "vegetable"},
    "Mixed Salad": {"calories": 20, "protein": 1.5, "fat": 0.2, "carbs": 3.5, "category": "vegetable"},
    "Carrots": {"calories": 41, "protein": 0.9, "fat": 0.2, "carbs": 10, "category": "vegetable"},

    "Banana": {"calories": 89, "protein": 1.1, "fat": 0.3, "carbs": 23, "category": "fruit"},
    "Apple": {"calories": 52, "protein": 0.3, "fat": 0.2, "carbs": 14, "category": "fruit"},
    "Orange": {"calories": 47, "protein": 0.9, "fat": 0.1, "carbs": 12, "category": "fruit"},
    "Mango": {"calories": 60, "protein": 0.8, "fat": 0.4, "carbs": 15, "category": "fruit"},

    "Almonds": {"calories": 579, "protein": 21, "fat": 50, "carbs": 22, "category": "fat"},
    "Peanut Butter": {"calories": 588, "protein": 25, "fat": 50, "carbs": 20, "category": "fat"},
    "Avocado": {"calories": 160, "protein": 2, "fat": 15, "carbs": 9, "category": "fat"},
    "Olive Oil": {"calories": 884, "protein": 0, "fat": 100, "carbs": 0, "category": "fat"},

    "Milk (whole)": {"calories": 61, "protein": 3.2, "fat": 3.3, "carbs": 4.8, "category": "dairy"},
    "Cheese (cheddar)": {"calories": 403, "protein": 25, "fat": 33, "carbs": 1.3, "category": "dairy"},

    "Pizza": {"calories": 266, "protein": 11, "fat": 10, "carbs": 33, "category": "processed"},
    "French Fries": {"calories": 312, "protein": 3.4, "fat": 15, "carbs": 41, "category": "processed"},
    "Ice Cream": {"calories": 207, "protein": 3.5, "fat": 11, "carbs": 24, "category": "processed"},
    "Soda": {"calories": 42, "protein": 0, "fat": 0, "carbs": 10.6, "category": "processed"},
}


def list_foods():
    return sorted(FOOD_DB.keys())


def get_food(name: str):
    return FOOD_DB.get(name)


def compute_macros(food_name: str, grams: float):
    food = FOOD_DB.get(food_name)
    if not food:
        return None
    factor = grams / 100.0
    return {
        "food": food_name,
        "grams": grams,
        "calories": round(food["calories"] * factor, 1),
        "protein": round(food["protein"] * factor, 1),
        "fat": round(food["fat"] * factor, 1),
        "carbs": round(food["carbs"] * factor, 1),
    }
