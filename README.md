# 🍎 Nutrition & Diet Recommendation AI

Upload a food photo or select foods from a list, get an instant breakdown of
calories, protein, fat, and carbohydrates, and generate a full day's meal plan
around a calorie target.

## Tech stack

- **Frontend:** React (Vite), Tailwind CSS
- **Backend:** FastAPI
- **AI vision:** Claude (Anthropic API) — identifies food in photos and estimates macros
- **Meal planning:** built-in food database + heuristic planner
- **Deployment:** Docker + docker-compose

## Project structure

```
nutrition-ai/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI entrypoint
│   │   ├── schemas.py              # Pydantic request/response models
│   │   ├── data/food_db.py         # Built-in nutrition database (per 100g)
│   │   ├── services/
│   │   │   ├── vision.py           # Calls Claude to analyze food photos
│   │   │   └── meal_planner.py     # Generates a day's meal plan
│   │   └── routers/
│   │       ├── food_router.py      # /api/food/* endpoints
│   │       └── meal_plan_router.py # /api/meal-plan/* endpoints
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── pages/AnalyzeFood.jsx   # Upload photo OR pick foods manually
│   │   ├── pages/MealPlan.jsx      # Generate a meal plan from a calorie target
│   │   ├── components/
│   │   └── api/client.js
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## How food analysis works

- **Photo upload** → the image is sent to Claude's vision API, which identifies
  each food item, estimates portion size, and returns calories/protein/fat/carbs
  as structured JSON. This needs an Anthropic API key (see setup below).
- **Manual selection** → picks from a ~30-item built-in nutrition database,
  no AI call or API key required. Good fallback / offline path, and useful
  for foods the camera can't see clearly (e.g. already-plated mixed dishes).

AI-estimated nutrition from a photo is an approximation, not a lab measurement —
useful for everyday tracking, but not a substitute for a nutrition label or a
dietitian's guidance for medical conditions.

## Setup

### 1. Get an Anthropic API key

Sign up / log in at https://console.anthropic.com/ and create an API key.
This is required only for the photo-analysis feature — manual food selection
and meal planning work without it.

### 2. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# edit .env and paste your ANTHROPIC_API_KEY
uvicorn app.main:app --reload
```

API runs at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

App runs at `http://localhost:5173` and proxies `/api` calls to the backend.

## Running with Docker

```bash
# make sure backend/.env exists with your API key first
docker-compose up --build
```

- Frontend: http://localhost:4173
- Backend: http://localhost:8000

## Extending this project

- **Bigger food database**: swap `app/data/food_db.py` for a real nutrition API
  (USDA FoodData Central, Edamam, or Nutritionix) for far broader food coverage.
- **Smarter meal planning**: the current planner is a fast heuristic. For plans
  that hit exact protein/carb/fat targets, swap in a linear-programming solver
  (e.g. `PuLP`) that optimizes food quantities against your macro constraints.
- **User accounts & history**: add a database (e.g. PostgreSQL + SQLAlchemy, same
  pattern as the SleepSense AI project) to save daily logs and track trends over time.
- **Barcode scanning**: add a barcode lookup (Open Food Facts API) as a third,
  even-faster way to log packaged foods.

## License

MIT — see [LICENSE](LICENSE).
