import React, { useState } from "react";
import api from "../api/client";

export default function MealPlan() {
  const [targetCalories, setTargetCalories] = useState(2000);
  const [mealsPerDay, setMealsPerDay] = useState(4);
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generate = async () => {
    setLoading(true);
    setError("");
    try {
      const res = await api.post("/meal-plan/generate", {
        target_calories: Number(targetCalories),
        meals_per_day: Number(mealsPerDay),
      });
      setPlan(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Could not generate a meal plan.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto px-6 py-12">
      <h1 className="font-display text-3xl text-forest-900 mb-1">Generate a meal plan</h1>
      <p className="text-forest-700/70 mb-8 text-sm">
        Set a daily calorie target and get a full day of meals built from whole foods.
      </p>

      <div className="card p-6 mb-8">
        <div className="grid grid-cols-2 gap-4 mb-4">
          <div>
            <label className="label-text">Daily calorie target</label>
            <input
              type="number"
              className="input-field"
              value={targetCalories}
              onChange={(e) => setTargetCalories(e.target.value)}
            />
          </div>
          <div>
            <label className="label-text">Meals per day</label>
            <select className="input-field" value={mealsPerDay} onChange={(e) => setMealsPerDay(e.target.value)}>
              <option value={3}>3 (no snack)</option>
              <option value={4}>4 (with snack)</option>
            </select>
          </div>
        </div>
        {error && <p className="text-berry-500 text-sm mb-3">{error}</p>}
        <button onClick={generate} disabled={loading} className="btn-primary w-full">
          {loading ? "Building your plan..." : "Generate meal plan"}
        </button>
      </div>

      {plan && (
        <>
          <div className="grid grid-cols-4 gap-3 mb-8">
            {["calories", "protein", "fat", "carbs"].map((key) => (
              <div key={key} className="card p-4 text-center">
                <p className="text-xs uppercase tracking-wide text-forest-700/60 mb-1">
                  {key === "calories" ? "kcal" : key}
                </p>
                <p className="font-display text-2xl text-forest-900">
                  {plan.totals[key]}
                  {key !== "calories" && <span className="text-sm">g</span>}
                </p>
              </div>
            ))}
          </div>

          <div className="space-y-6">
            {plan.meals.map((meal) => (
              <div key={meal.slot} className="card p-5">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="font-display text-lg text-forest-900">{meal.slot}</h3>
                  <span className="pill">{meal.totals.calories} kcal</span>
                </div>
                <ul className="space-y-2">
                  {meal.items.map((item, i) => (
                    <li key={i} className="flex items-center justify-between text-sm">
                      <span>
                        {item.food} <span className="text-forest-700/50">~{item.grams}g</span>
                      </span>
                      <span className="text-forest-700/60 text-xs">
                        {item.calories} kcal · {item.protein}g P · {item.fat}g F · {item.carbs}g C
                      </span>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}
