from pydantic import BaseModel
from typing import List, Optional


class FoodItem(BaseModel):
    name: str
    estimated_grams: float
    calories: float
    protein: float
    fat: float
    carbs: float


class ImageAnalysisResult(BaseModel):
    items: List[FoodItem]
    total: dict
    confidence_note: Optional[str] = None


class ManualFoodSelection(BaseModel):
    food: str
    grams: float


class ManualFoodRequest(BaseModel):
    selections: List[ManualFoodSelection]


class MealPlanRequest(BaseModel):
    target_calories: float
    target_protein: Optional[float] = None
    target_fat: Optional[float] = None
    target_carbs: Optional[float] = None
    meals_per_day: int = 4
    exclude: Optional[List[str]] = []
