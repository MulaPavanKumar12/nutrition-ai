from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import food_router, meal_plan_router

app = FastAPI(
    title="Nutrition & Diet Recommendation AI",
    description="Upload a food photo or pick foods manually to get calories/protein/fat/carbs, then generate a meal plan.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(food_router.router)
app.include_router(meal_plan_router.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "Nutrition & Diet Recommendation AI"}


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
