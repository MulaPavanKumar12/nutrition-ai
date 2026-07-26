from fastapi import APIRouter, UploadFile, File, HTTPException

from app.schemas import ManualFoodRequest
from app.services import vision
from app.data.food_db import list_foods, compute_macros

router = APIRouter(prefix="/api/food", tags=["food"])

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


@router.get("/list")
def get_food_list():
    """Foods available for manual selection (no AI call needed)."""
    return {"foods": list_foods()}


@router.post("/select")
def select_foods(payload: ManualFoodRequest):
    """Compute macros for a manually chosen set of foods + gram amounts."""
    items = []
    for sel in payload.selections:
        result = compute_macros(sel.food, sel.grams)
        if result is None:
            raise HTTPException(status_code=400, detail=f"Unknown food: {sel.food}")
        items.append(result)

    total = {
        "calories": round(sum(i["calories"] for i in items), 1),
        "protein": round(sum(i["protein"] for i in items), 1),
        "fat": round(sum(i["fat"] for i in items), 1),
        "carbs": round(sum(i["carbs"] for i in items), 1),
    }
    return {"items": items, "total": total}


@router.post("/analyze-image")
async def analyze_image(file: UploadFile = File(...)):
    """Upload a food photo; Claude's vision identifies items and estimates macros."""
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file.content_type}. Use JPEG, PNG, or WebP.",
        )

    image_bytes = await file.read()
    if len(image_bytes) > 8 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image too large (max 8MB).")

    try:
        result = vision.analyze_food_image(image_bytes, media_type=file.content_type)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=502, detail=f"AI analysis failed: {e}")

    return result
