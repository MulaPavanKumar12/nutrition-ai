from fastapi import APIRouter

from app.schemas import MealPlanRequest
from app.services.meal_planner import generate_meal_plan

router = APIRouter(prefix="/api/meal-plan", tags=["meal-plan"])


@router.post("/generate")
def create_meal_plan(payload: MealPlanRequest):
    return generate_meal_plan(
        target_calories=payload.target_calories,
        target_protein=payload.target_protein,
        target_fat=payload.target_fat,
        target_carbs=payload.target_carbs,
        meals_per_day=payload.meals_per_day,
        exclude=payload.exclude,
    )
